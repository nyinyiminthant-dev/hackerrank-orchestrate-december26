from __future__ import annotations

from typing import Iterable


def rounded(value: float, places: int = 2) -> float:
    return None if value is None else round(value + 1e-12, places)


def select_snapshot(records: Iterable[dict], as_of: str, id_field: str) -> dict | None:
    candidates = []
    for report in records:
        reported = report.get("reported_on")
        settles = report.get("settles_on")
        if reported is None or reported > as_of:
            continue
        if settles is not None and settles > as_of:
            continue
        candidates.append(report)
    if not candidates:
        return None

    def rank(report: dict) -> tuple:
        text = " ".join(
            str(report.get(field) or "").lower()
            for field in ("measurement_definition", "reason")
        )
        explicit_replacement = int(
            "signed review replacing" in text
            or "signed replacement" in text
            or "replacing the cumulative snapshot" in text
            or ("signed" in text and "replaces" in text)
            or ("latest signed" in text and "reconciliation" in text)
        )
        finalized = int(
            explicit_replacement
            or "final unique" in text
            or "final attributed" in text
            or "final " in text
            or ("signed" in text and "reconciliation" in text)
        )
        return (
            explicit_replacement,
            finalized,
            str(report.get("reported_on") or ""),
            str(report.get(id_field) or ""),
        )

    return max(candidates, key=rank)


def snapshot_selection(
    records: Iterable[dict],
    as_of: str,
    id_field: str,
    allow_latest_settled: bool = False,
    allow_null_settlement: bool = True,
) -> tuple[dict | None, str]:
    candidates = []
    for report in records:
        reported = report.get("reported_on")
        settles = report.get("settles_on")
        if reported is None or reported > as_of:
            continue
        if settles is None and not allow_null_settlement:
            continue
        if settles is None:
            if allow_latest_settled:
                continue
        if settles is not None and settles > as_of:
            continue
        candidates.append(report)
    if not candidates:
        return None, "no_settled_snapshot"

    replacements = []
    finals = []
    for report in candidates:
        text = " ".join(
            str(report.get(field) or "").lower()
            for field in ("measurement_definition", "reason")
        )
        if (
            "signed review replacing" in text
            or "signed replacement" in text
            or "replacing the cumulative snapshot" in text
        ):
            replacements.append(report)
        if (
            "final unique" in text
            or "final attributed" in text
            or "final " in text
        ):
            finals.append(report)

    if len(replacements) == 1:
        return replacements[0], "explicit_signed_replacement"
    if len(replacements) > 1:
        replacement_ids = {str(r.get(id_field) or "") for r in replacements}
        if len(replacement_ids) == 1:
            return replacements[0], "explicit_signed_replacement"
        return None, "ambiguous_signed_replacements"

    if len(finals) == 1:
        return finals[0], "explicit_final_snapshot"
    if len(finals) > 1:
        return None, "ambiguous_final_snapshots"

    if len(candidates) == 1:
        return candidates[0], "single_settled_snapshot"
    if allow_latest_settled:
        latest = max(
            candidates,
            key=lambda r: (
                str(r.get("reported_on") or ""),
                str(r.get(id_field) or ""),
            ),
        )
        return latest, "latest_settled_snapshot"
    reported_dates = {str(r.get("reported_on") or "") for r in candidates}
    if len(reported_dates) == 1:
        counts = {str(r.get("count") if r.get("count") is not None else r.get("numerator")) for r in candidates}
        if len(counts) == 1:
            return candidates[0], "single_settled_snapshot"
    return None, "ambiguous_settled_snapshots"


def outcome_snapshot(outcomes: Iterable[dict], success_event: str, as_of: str) -> dict | None:
    matches = [
        report for report in outcomes
        if report.get("event") == success_event
    ]
    outcome_matches = [report for report in matches if report.get("stage") == "outcome"]
    snapshot, status = snapshot_selection(outcome_matches or matches, as_of, "report_id")
    return snapshot


def outcome_count(outcomes: Iterable[dict], success_event: str, as_of: str) -> int:
    selected = outcome_snapshot(outcomes, success_event, as_of)
    if selected is None or selected.get("count") is None:
        return 0
    return int(selected["count"])


def secondary_metric(reports: Iterable[dict], metric_name: str, operator: str, limit: float, as_of: str) -> dict:
    matches = [r for r in reports if r.get("metric") == metric_name]
    if not matches:
        return {"name": metric_name, "value": None, "unit": "percent", "status": "unavailable", "operator": operator, "limit": limit, "meets_limit": None}
    selected, status = snapshot_selection(
        matches,
        as_of,
        "report_id",
        allow_latest_settled=False,
        allow_null_settlement=False,
    )
    if selected is None:
        has_pending = any(
            r.get("reported_on") and r["reported_on"] <= as_of
            and r.get("settles_on") and r["settles_on"] > as_of
            for r in matches
        )
        status = "pending" if has_pending else "unavailable"
        return {
            "name": metric_name,
            "value": None,
            "unit": "percent",
            "status": status,
            "operator": operator,
            "limit": limit,
            "meets_limit": None,
        }
    numerator = int(selected.get("numerator") or 0)
    denominator = int(selected.get("denominator") or 0)
    if denominator <= 0:
        return {"name": metric_name, "value": None, "unit": "percent", "status": "unavailable", "operator": operator, "limit": limit, "meets_limit": None}
    value = numerator * 100.0 / denominator
    meets = value <= limit if operator == "<=" else value >= limit
    return {
        "name": metric_name,
        "value": rounded(value),
        "unit": "percent",
        "status": "confirmed",
        "operator": operator,
        "limit": limit,
        "meets_limit": meets,
    }
