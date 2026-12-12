from __future__ import annotations

from collections import defaultdict


def completed_comparisons(rows: list[dict], as_of: str | None = None) -> list[dict]:
    grouped = defaultdict(list)
    for row in rows:
        grouped[row["comparison_id"]].append(row)
    results = []
    for comparison_id, arms in grouped.items():
        if as_of:
            arms = [
                row for row in arms
                if not row.get("reported_on") or row["reported_on"] <= as_of
            ]
            if not arms:
                continue
        arm_ids = sorted({r["arm_id"] for r in arms})
        changed = sorted({r["changed_element"] for r in arms if r.get("changed_element")})
        held_fixed = sorted({
            item.strip()
            for r in arms
            for item in str(r.get("held_fixed") or "").split(",")
            if item.strip()
        })
        arm_metrics = {}
        for row in arms:
            arm_id = row["arm_id"]
            metric = row.get("_arm_metrics")
            if metric:
                arm_metrics.setdefault(arm_id, [])
                arm_metrics[arm_id].append(metric)
        finding_parts = []
        for arm_id in arm_ids:
            metrics = arm_metrics.get(arm_id, [])
            if not metrics:
                finding_parts.append(
                    f"{arm_id}: arm metrics unavailable at the cutoff"
                )
                continue
            spend = sum(float(item["spend_usd"] or 0) for item in metrics)
            outcomes = sum(int(item["qualifying_outcomes"] or 0) for item in metrics)
            cost = round(spend / outcomes, 2) if outcomes > 0 else None
            secondary_values = [
                item["secondary"] for item in metrics
                if item.get("secondary") and item["secondary"].get("status") == "confirmed"
            ]
            if secondary_values:
                passes = sum(1 for item in secondary_values if item.get("meets_limit") is True)
                secondary_text = (
                    f"{passes}/{len(secondary_values)} secondary records pass"
                )
            else:
                secondary_text = "secondary result pending or unavailable"
            finding_parts.append(
                f"{arm_id}: ${spend:.2f} spend, {outcomes} qualifying outcomes"
                + (f", ${cost:.2f} per outcome" if cost is not None else ", cost per outcome unavailable")
                + f", {secondary_text}"
            )
        results.append({
            "status": "analyzed",
            "comparison_id": comparison_id,
            "arms": arm_ids,
            "varied": changed or ["creative assignment"],
            "held_fixed": held_fixed or ["audience", "placement", "offer", "CTA", "spend"],
            "finding": "; ".join(finding_parts) + ".",
        })
    return results
