from __future__ import annotations

from math import floor
import re


def parse_float(value) -> float:
    try:
        return float(value)
    except (TypeError, ValueError):
        return 0.0


def effective_ad_limit(rows: list[dict]) -> float | None:
    valid = [r for r in rows if r.get("max_spend_usd") is not None]
    if not valid:
        return None
    valid.sort(
        key=lambda r: (
            r.get("effective_on") or "",
            r.get("reported_on") or "",
            r.get("limit_id") or "",
        ),
        reverse=True,
    )
    return parse_float(valid[0]["max_spend_usd"])


def signed_economics(rows: list[dict], as_of: str) -> dict:
    candidates = []
    for row in rows:
        effective = row.get("effective_on")
        reported = row.get("reported_on")
        reason = str(row.get("reason") or "")
        if effective is None or effective > as_of:
            continue
        if reported is not None and reported > as_of:
            continue
        match = re.search(
            r"contribution(?:\s+is)?\s*\$?\s*([0-9]+(?:\.[0-9]+)?)",
            reason,
            re.I,
        )
        if "signed" not in reason.lower():
            continue
        candidates.append({
            "contribution": float(match.group(1)) if match else None,
            "reservation": parse_float(row.get("max_spend_usd")),
            "effective": effective,
            "reported": reported or "",
            "limit_id": row.get("limit_id") or "",
        })
    if not candidates:
        return {"status": "unproven", "contribution": None, "reservation": None, "source_id": None}
    candidates.sort(
        key=lambda item: (
            item["effective"],
            item["reported"],
            item["limit_id"],
        ),
        reverse=True,
    )
    selected = candidates[0]
    if selected["contribution"] is None:
        return {
            "status": "unproven",
            "contribution": None,
            "reservation": selected["reservation"],
            "source_id": selected["limit_id"],
        }
    return {
        "status": "confirmed",
        "contribution": selected["contribution"],
        "reservation": selected["reservation"],
        "source_id": selected["limit_id"],
    }


def allocate(candidates: list[dict], budget: float, objective: str) -> tuple[list[dict], float]:
    remaining = round(budget, 2)
    allocations = []
    eligible = [
        c for c in candidates
        if c["eligible"] and c["secondary"].get("meets_limit") is True
        and c["spend_usd"] >= 0
        and c["primary_status"] == "confirmed"
        and c["outcomes"] > 0
    ]
    for candidate in list(eligible):
        if candidate.get("complete_block") and candidate.get("ad_limit") is None:
            eligible.remove(candidate)
    for candidate in list(eligible):
        minimum = candidate.get("minimum_confirmed_outcomes")
        if minimum is not None and candidate["outcomes"] < minimum:
            eligible.remove(candidate)
    if objective == "net_value":
        eligible = [
            c for c in eligible
            if c.get("economic_status") == "confirmed"
            and c.get("net_value") is not None
            and c["net_value"] > 0
        ]
    if objective == "cost_per_outcome":
        eligible.sort(key=lambda c: (c["primary_value"] if c["primary_value"] is not None else float("inf"), c["scope_id"], c["ad_id"]))
    elif objective == "net_value":
        eligible.sort(key=lambda c: (-(c["net_value_per_usd"] if c["net_value_per_usd"] is not None else float("-inf")), c["scope_id"], c["ad_id"]))
    else:
        eligible.sort(key=lambda c: (-c["outcomes"], c["scope_id"], c["ad_id"]))

    used_pairs = set()
    for candidate in eligible:
        if remaining <= 0:
            break
        pair = (candidate["ad_id"], candidate["scope_id"])
        if pair in used_pairs:
            continue
        cap = candidate["scope_cap"]
        if candidate["ad_limit"] is not None:
            cap = min(cap, candidate["ad_limit"])
        cap = min(cap, remaining)
        if cap <= 0:
            continue
        complete_block = bool(candidate.get("complete_block"))
        amount = candidate["block_size"] if complete_block else cap
        if complete_block and (amount > remaining or amount > cap):
            amount = 0
        if amount <= 0:
            continue
        allocations.append({"ad_variant_id": candidate["ad_id"], "scope": {"scope_id": candidate["scope_id"]}, "allocation_usd": round(amount, 2)})
        remaining = round(remaining - amount, 2)
        used_pairs.add(pair)
    return allocations, round(remaining, 2)
