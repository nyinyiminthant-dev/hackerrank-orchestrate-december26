from __future__ import annotations


def validate_plan(plan: dict, budget: float) -> list[str]:
    errors = []
    total = sum(float(a["allocation_usd"]) for a in plan["allocations_json"])
    remaining = float(plan["unallocated_budget_usd"])
    if abs(total + remaining - budget) > 0.011:
        errors.append(f"budget reconciliation failed: {total}+{remaining}!={budget}")
    if remaining < -0.001:
        errors.append("unallocated budget is negative")
    for column in ("allocations_json", "decision_metrics_json", "creative_recommendations_json", "comparisons_json", "evidence_refs_json"):
        if not isinstance(plan[column], list):
            errors.append(f"{column} is not an array")
    return errors
