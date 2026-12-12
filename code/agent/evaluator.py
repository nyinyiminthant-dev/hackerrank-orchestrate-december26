from __future__ import annotations

import csv
import json
import sqlite3
from pathlib import Path

from .csv_writer import OUTPUT_COLUMNS
from .metric_calculator import snapshot_selection
from .budget_allocator import signed_economics


def evaluate_run(request_path: Path, output_path: Path, dataset_dir: Path, report_path: Path) -> dict:
    with request_path.open("r", encoding="utf-8-sig", newline="") as handle:
        requests = list(csv.DictReader(handle))
    with output_path.open("r", encoding="utf-8-sig", newline="") as handle:
        rows = list(csv.DictReader(handle))
    request_ids = {r["case_id"] for r in requests}
    row_ids = [r["case_id"] for r in rows]
    missing = sorted(request_ids - set(row_ids))
    duplicates = sorted({case_id for case_id in row_ids if row_ids.count(case_id) > 1})

    verdicts = []
    scope_db = sqlite3.connect(dataset_dir / "case_scopes.sqlite")
    scope_db.row_factory = sqlite3.Row
    ads_db = sqlite3.connect(dataset_dir / "ads.sqlite")
    ads_db.row_factory = sqlite3.Row
    delivery_db = sqlite3.connect(dataset_dir / "delivery_report.sqlite")
    delivery_db.row_factory = sqlite3.Row
    outcome_db = sqlite3.connect(dataset_dir / "outcome_reports.sqlite")
    outcome_db.row_factory = sqlite3.Row
    secondary_db = sqlite3.connect(dataset_dir / "secondary_reports.sqlite")
    secondary_db.row_factory = sqlite3.Row
    limit_db = sqlite3.connect(dataset_dir / "ad_limits.sqlite")
    limit_db.row_factory = sqlite3.Row
    ab_db = sqlite3.connect(dataset_dir / "ab_tests.sqlite")
    ab_db.row_factory = sqlite3.Row
    segment_db = sqlite3.connect(dataset_dir / "video_segment_metrics.sqlite")
    segment_db.row_factory = sqlite3.Row

    source_exists = {
        "scope": lambda source_id: scope_db.execute(
            "SELECT 1 FROM case_scopes WHERE scope_id=?", (source_id,)
        ).fetchone() is not None,
        "delivery": lambda source_id: delivery_db.execute(
            "SELECT 1 FROM delivery_report WHERE delivery_id=?", (source_id,)
        ).fetchone() is not None,
        "outcome": lambda source_id: outcome_db.execute(
            "SELECT 1 FROM outcome_reports WHERE report_id=?", (source_id,)
        ).fetchone() is not None,
        "secondary": lambda source_id: secondary_db.execute(
            "SELECT 1 FROM secondary_reports WHERE report_id=?", (source_id,)
        ).fetchone() is not None,
        "limit": lambda source_id: limit_db.execute(
            "SELECT 1 FROM ad_limits WHERE limit_id=?", (source_id,)
        ).fetchone() is not None,
        "ab": lambda source_id: ab_db.execute(
            "SELECT 1 FROM ab_tests WHERE comparison_id=?", (source_id,)
        ).fetchone() is not None,
        "segment": lambda source_id: segment_db.execute(
            "SELECT 1 FROM video_segment_metrics WHERE segment_report_id=?", (source_id,)
        ).fetchone() is not None,
    }

    for request in requests:
        case_id = request["case_id"]
        row = next((r for r in rows if r["case_id"] == case_id), None)
        passed = True
        reasons = []
        if row is None:
            passed = False
            reasons.append("Missing scored output row.")
        else:
            for column in OUTPUT_COLUMNS[1:-1]:
                if column.endswith("_json"):
                    try:
                        value = json.loads(row[column])
                        if not isinstance(value, list):
                            raise ValueError("not an array")
                    except Exception as exc:
                        passed = False
                        reasons.append(f"{column} failed JSON-array validation: {exc}")
            try:
                budget = float(request["budget_usd"])
                allocations = json.loads(row["allocations_json"])
                allocated = sum(float(item["allocation_usd"]) for item in allocations)
                remaining = float(row["unallocated_budget_usd"])
                if abs(allocated + remaining - budget) > 0.011:
                    passed = False
                    reasons.append("Budget does not reconcile to the requested budget.")
                for allocation in allocations:
                    scope_id = allocation["scope"]["scope_id"]
                    ad_id = allocation["ad_variant_id"]
                    amount = float(allocation["allocation_usd"])
                    scope = scope_db.execute(
                        "SELECT eligible,max_spend_usd,case_id FROM case_scopes WHERE scope_id=?",
                        (scope_id,),
                    ).fetchone()
                    if scope is None:
                        passed = False
                        reasons.append(f"Unknown scope {scope_id}.")
                    else:
                        eligible, scope_cap, scope_case = scope
                        if eligible != 1:
                            passed = False
                            reasons.append(f"Scope {scope_id} is ineligible.")
                        if scope_case not in (None, case_id):
                            passed = False
                            reasons.append(f"Scope {scope_id} belongs to another case.")
                        if scope_cap is not None and amount > float(scope_cap) + 0.011:
                            passed = False
                            reasons.append(f"Allocation exceeds scope cap {scope_id}.")
                    ad = ads_db.execute(
                        "SELECT campaign_id FROM ads WHERE ad_id=?",
                        (ad_id,),
                    ).fetchone()
                    if ad is None:
                        passed = False
                        reasons.append(f"Unknown ad {ad_id}.")
                    elif ad[0] != request["campaign_id"]:
                        passed = False
                        reasons.append(f"Ad {ad_id} is outside campaign {request['campaign_id']}.")
                    limits = limit_db.execute(
                        """SELECT max_spend_usd FROM ad_limits
                           WHERE scope_id=? AND ad_id=? AND effective_on<=? AND reported_on<=?
                           ORDER BY effective_on DESC, reported_on DESC, limit_id DESC LIMIT 1""",
                        (scope_id, ad_id, request["as_of"], request["as_of"]),
                    ).fetchone()
                    if limits and amount > float(limits[0]) + 0.011:
                        passed = False
                        reasons.append(f"Allocation exceeds ad limit for {ad_id}/{scope_id}.")
                    deliveries = delivery_db.execute(
                        """SELECT * FROM delivery_report
                           WHERE scope_id=? AND ad_id=? AND delivery_date<=?
                           ORDER BY delivery_id""",
                        (scope_id, ad_id, request["as_of"]),
                    ).fetchall()
                    if not deliveries:
                        passed = False
                        reasons.append(
                            f"No cutoff-valid delivery for {ad_id}/{scope_id}."
                        )
                    for delivery in deliveries:
                        outcome_rows = [
                            dict(row)
                            for row in outcome_db.execute(
                                """SELECT * FROM outcome_reports
                                   WHERE delivery_id=? AND event=?""",
                                (delivery["delivery_id"], request["success_event"]),
                            ).fetchall()
                        ]
                        selected_outcome, outcome_status = snapshot_selection(
                            outcome_rows,
                            request["as_of"],
                            "report_id",
                        )
                        if not selected_outcome:
                            passed = False
                            reasons.append(
                                f"No confirmed outcome snapshot for "
                                f"{delivery['delivery_id']}."
                            )
                        elif selected_outcome["count"] is None or selected_outcome["count"] == 0:
                            passed = False
                            reasons.append(
                                f"Zero or unavailable confirmed outcome in "
                                f"{selected_outcome['report_id']}."
                            )
                        secondary_rows = [
                            dict(row)
                            for row in secondary_db.execute(
                                """SELECT * FROM secondary_reports
                                   WHERE delivery_id=? AND metric=?""",
                                (
                                    delivery["delivery_id"],
                                    request["secondary_metric"],
                                ),
                            ).fetchall()
                        ]
                        selected_secondary, secondary_status = snapshot_selection(
                            secondary_rows,
                            request["as_of"],
                            "report_id",
                            allow_latest_settled=False,
                            allow_null_settlement=False,
                        )
                        if not selected_secondary:
                            passed = False
                            reasons.append(
                                f"No confirmed secondary snapshot for "
                                f"{delivery['delivery_id']}."
                            )
                        else:
                            denominator = selected_secondary["denominator"] or 0
                            if denominator <= 0:
                                passed = False
                                reasons.append(
                                    f"Invalid secondary denominator in "
                                    f"{selected_secondary['report_id']}."
                                )
                            else:
                                value = (
                                    (selected_secondary["numerator"] or 0)
                                    * 100.0
                                    / denominator
                                )
                                if request["secondary_operator"] == "<=":
                                    meets = value <= float(request["secondary_limit_pct"])
                                else:
                                    meets = value >= float(request["secondary_limit_pct"])
                                if not meets:
                                    passed = False
                                    reasons.append(
                                        f"Secondary limit failed for "
                                        f"{delivery['delivery_id']}."
                                    )
            except Exception as exc:
                passed = False
                reasons.append(f"Budget validation failed: {exc}")
        try:
            refs = json.loads(row["evidence_refs_json"]) if row else []
            for ref in refs:
                source_id = ref.get("source_id")
                if source_id in (None, request["case_id"], request["campaign_id"]):
                    continue
                if not any(check(source_id) for check in source_exists.values()):
                    passed = False
                    reasons.append(f"Evidence source ID does not exist: {source_id}.")
        except Exception as exc:
            passed = False
            reasons.append(f"Evidence reference validation failed: {exc}")
        verdicts.append({"case_id": case_id, "verdict": "pass" if passed else "fail", "reason": " ".join(reasons) if reasons else "Output shape and budget reconciliation passed."})

    lines = [
        "# Evaluation Results",
        "",
        f"- **Scored requests:** {len(requests)}",
        f"- **Output rows:** {len(rows)}",
        f"- **Missing case IDs:** {len(missing)}",
        f"- **Duplicate case IDs:** {len(duplicates)}",
        "",
    ]
    for verdict in verdicts:
        lines.extend([
            f"## {verdict['case_id']}",
            f"- Verdict: **{verdict['verdict']}**",
            f"- Reason: {verdict['reason']}",
            "",
        ])
    scope_db.close()
    ads_db.close()
    delivery_db.close()
    outcome_db.close()
    secondary_db.close()
    limit_db.close()
    ab_db.close()
    segment_db.close()
    report_path.parent.mkdir(parents=True, exist_ok=True)
    report_path.write_text("\n".join(lines), encoding="utf-8", newline="\n")
    return {"missing": missing, "duplicates": duplicates, "verdicts": verdicts}
