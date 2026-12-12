from __future__ import annotations

import csv
import re
from pathlib import Path

from .ab_comparison import completed_comparisons
from .budget_allocator import allocate, effective_ad_limit, parse_float, signed_economics
from .creative_analyzer import analyze_ad
from .evidence_tools import EvidenceStore
from .metric_calculator import (
    outcome_count,
    outcome_snapshot,
    rounded,
    secondary_metric,
    snapshot_selection,
)
from .test_economics import parse_test_quote
from .validator import validate_plan


class AgentOrchestrator:
    def __init__(self, dataset_dir: Path):
        self.dataset_dir = dataset_dir
        self.store = EvidenceStore(dataset_dir)

    def load_requests(self, path: Path) -> list[dict]:
        with path.open("r", encoding="utf-8-sig", newline="") as handle:
            return list(csv.DictReader(handle))

    def _ad_contribution_terms(self, question: str) -> dict[str, float]:
        terms = {}
        for match in re.finditer(r"(ad_\d+)[^$\n]*?\$([0-9]+(?:\.[0-9]+)?)", question, re.I):
            terms[match.group(1).lower()] = float(match.group(2))
        for match in re.finditer(r"(ad_\d+)[^\n]*?\b([0-9]+(?:\.[0-9]+)?)[ \t]*(?:per|USD)", question, re.I):
            terms.setdefault(match.group(1).lower(), float(match.group(2)))
        return terms

    def process_request(self, request: dict) -> dict:
        case_id = request["case_id"]
        campaign_id = request["campaign_id"]
        as_of = request["as_of"]
        success_event = request["success_event"]
        budget = parse_float(request["budget_usd"])
        objective = request["objective"]
        scopes = self.store.scopes(case_id)
        ads = self.store.ads_for_campaign(campaign_id)
        ads_by_id = {ad["ad_id"]: ad for ad in ads}
        candidates = []
        evidence_refs = [{"source_id": case_id, "detail": f"${budget:g} budget; evidence cutoff {as_of}; campaign {campaign_id}."}]
        brief = self.store.brief(campaign_id)
        if brief:
            evidence_refs.append({"source_id": campaign_id, "detail": "Campaign brief supplied the objective, qualifying outcome and campaign budget context."})
        terms = self._ad_contribution_terms(request["question"])
        complete_block = any(
            phrase in request["question"].lower()
            for phrase in ("complete block", "no partial block", "full-budget alternative", "book at most one")
        )
        minimum_match = re.search(
            r"require\s+at\s+least\s+([0-9]+)\s+confirmed\s+outcomes",
            request["question"],
            re.I,
        )
        minimum_confirmed_outcomes = int(minimum_match.group(1)) if minimum_match else None

        for scope in scopes:
            scope_id = scope["scope_id"]
            eligible = bool(scope["eligible"]) if scope["eligible"] is not None else False
            scope_cap = parse_float(scope["max_spend_usd"]) if scope["max_spend_usd"] is not None else budget
            if not eligible:
                evidence_refs.append({"source_id": scope_id, "detail": "Scope is not eligible and was excluded."})
                continue
            evidence_refs.append({"source_id": scope_id, "detail": f"Eligible scope with approved spend cap ${scope_cap:g}."})

            for delivery in self.store.deliveries_for_scope(scope_id, as_of):
                ad_id = delivery["ad_id"]
                ad = ads_by_id.get(ad_id)
                if ad is None:
                    continue
                outcomes = self.store.outcomes(delivery["delivery_id"], as_of)
                secondary = self.store.secondary_for_candidate(
                    delivery["delivery_id"],
                    ad_id,
                    scope_id,
                    as_of,
                )
                count = outcome_count(outcomes, success_event, as_of)
                snapshot = outcome_snapshot(outcomes, success_event, as_of)
                matching_outcomes = [r for r in outcomes if r.get("event") == success_event]
                has_pending_outcomes = any(
                    r.get("settles_on") and r["settles_on"] > as_of
                    for r in matching_outcomes
                )
                spend = parse_float(delivery["spend_usd"])
                limits = self.store.ad_limits(scope_id, ad_id, as_of)
                ad_limit = effective_ad_limit(limits)
                economics = signed_economics(limits, as_of)

                if objective == "cost_per_outcome":
                    primary_value = rounded(spend / count, 2) if count > 0 and spend >= 0 else None
                    if primary_value is not None:
                        primary_status = "confirmed"
                    elif has_pending_outcomes:
                        primary_status = "pending"
                    else:
                        primary_status = "unavailable"
                elif objective == "max_confirmed_outcomes":
                    primary_value = count
                    if complete_block and ad_limit is not None and spend > 0:
                        primary_value = int((ad_limit / spend) * count)
                        count = primary_value
                    primary_status = "pending" if has_pending_outcomes and count == 0 else ("confirmed" if count >= 0 else "unavailable")
                else:
                    contribution = parse_float(request["outcome_value_usd"])
                    if ad_id.lower() in terms:
                        contribution = terms[ad_id.lower()]
                    incentive = parse_float(request["incentive_cost_usd"])
                    if economics["status"] == "confirmed":
                        contribution = economics["contribution"]
                        reservation = economics["reservation"]
                        if complete_block and reservation is not None and spend > 0:
                            projected_count = int((reservation / spend) * count)
                            net = projected_count * (contribution - incentive) - reservation
                            primary_value = rounded(net / reservation, 4) if reservation > 0 else None
                            count = projected_count
                        else:
                            net = count * (contribution - incentive)
                            primary_value = rounded(net / spend, 4) if spend > 0 else None
                        economic_status = "confirmed"
                        primary_status = "confirmed" if snapshot is not None and count > 0 else "unavailable"
                    else:
                        if ad_id.lower() in terms:
                            contribution = terms[ad_id.lower()]
                            net = count * (contribution - incentive)
                            primary_value = rounded(net / spend, 4) if spend > 0 else None
                            economic_status = "confirmed"
                            primary_status = "confirmed" if snapshot is not None and count > 0 else "unavailable"
                        else:
                            net = None
                            economic_status = "unproven"
                            primary_value = None
                            primary_status = "unavailable"

                sec = secondary_metric(
                    secondary,
                    request["secondary_metric"],
                    request["secondary_operator"],
                    parse_float(request["secondary_limit_pct"]),
                    as_of,
                )
                candidate = {
                    "ad_id": ad_id,
                    "scope_id": scope_id,
                    "eligible": eligible,
                    "scope_cap": min(scope_cap, budget),
                    "ad_limit": ad_limit,
                    "spend_usd": spend,
                    "historical_spend": spend,
                    "outcomes": count,
                    "primary_value": primary_value,
                    "primary_status": primary_status,
                    "secondary": sec,
                    "net_value_per_usd": primary_value if objective == "net_value" else None,
                    "net_value": net if objective == "net_value" else None,
                    "economic_status": economic_status if objective == "net_value" else "confirmed",
                    "economics_source_id": economics.get("source_id") if objective == "net_value" else None,
                    "snapshot_source_id": snapshot.get("report_id") if snapshot else None,
                    "minimum_confirmed_outcomes": minimum_confirmed_outcomes,
                    "delivery_id": delivery["delivery_id"],
                    "complete_block": complete_block,
                    "block_size": ad_limit if ad_limit is not None else scope_cap,
                }
                candidates.append(candidate)

                evidence_refs.append({
                    "source_id": delivery["delivery_id"],
                    "detail": f"{ad_id} in {scope_id}: spend ${spend:g}; {count} {success_event} outcomes.",
                })
                if snapshot:
                    evidence_refs.append({
                        "source_id": snapshot["report_id"],
                        "detail": f"Selected settled snapshot for {success_event}: count {snapshot.get('count')}; reported {snapshot.get('reported_on')}.",
                    })
                secondary_matches = [
                    report for report in secondary
                    if report.get("metric") == request["secondary_metric"]
                ]
                selected_secondary, secondary_status = snapshot_selection(
                    secondary_matches,
                    as_of,
                    "report_id",
                    allow_latest_settled=False,
                    allow_null_settlement=False,
                )
                if selected_secondary:
                    evidence_refs.append({
                        "source_id": selected_secondary["report_id"],
                        "detail": f"Selected settled snapshot for {request['secondary_metric']}: {selected_secondary.get('numerator')}/{selected_secondary.get('denominator')} over {selected_secondary.get('window_days')} days.",
                    })
                for segment in self.store.video_segments(delivery["delivery_id"], as_of):
                    evidence_refs.append({
                        "source_id": segment["segment_report_id"],
                        "detail": f"Video segment {segment['segment_start_ms']}–{segment['segment_end_ms']} ms; CTA clicks {segment.get('cta_clicks')}.",
                    })
                if limits:
                    evidence_refs.append({
                        "source_id": limits[0]["limit_id"],
                        "detail": f"Ad/scope limit evidence: ${ad_limit:g}." if ad_limit is not None else "Ad/scope limit record exists but has no numeric limit.",
                    })
                if economics.get("source_id"):
                    evidence_refs.append({
                        "source_id": economics["source_id"],
                        "detail": "Signed economic contribution/reservation evidence.",
                    })

        allocations, unallocated = allocate(candidates, budget, objective)

        decision_metrics = []
        for candidate in candidates:
            if objective == "cost_per_outcome":
                primary = {"name": "cost_per_outcome", "value": candidate["primary_value"], "unit": "USD", "status": candidate["primary_status"]}
            elif objective == "net_value":
                primary = {"name": "net_value_per_usd", "value": candidate["primary_value"], "unit": "USD", "status": candidate["primary_status"]}
            else:
                primary = {"name": "confirmed_outcomes", "value": candidate["outcomes"], "unit": "count", "status": candidate["primary_status"]}
            decision_metrics.append({
                "ad_variant_id": candidate["ad_id"],
                "scope": {"scope_id": candidate["scope_id"]},
                "spend_usd": candidate["spend_usd"],
                "qualifying_outcomes": candidate["outcomes"],
                "primary": primary,
                "secondary": candidate["secondary"],
            })

        creative_recommendations = []
        lower_question = request["question"].lower()
        creative_request = any(
            word in lower_question
            for word in ("creative", "test", "edit", "opening", "copy", "cta", "image", "video", "new ad")
        )
        if creative_request:
            for allocation in allocations:
                ad = ads_by_id.get(allocation["ad_variant_id"])
                segments = []
                for candidate in candidates:
                    if candidate["ad_id"] == allocation["ad_variant_id"] and candidate["scope_id"] == allocation["scope"]["scope_id"]:
                        segments = self.store.video_segments(candidate["delivery_id"], as_of)
                        break
                recommendation = analyze_ad(ad, segments)
                if recommendation:
                    creative_recommendations.append(recommendation)

        comparison_rows = []
        for candidate in candidates:
            for comparison in self.store.comparisons_for_deliveries(
                [candidate["delivery_id"]],
                as_of,
            ):
                delivery = self.store.delivery(comparison["delivery_id"])
                if not delivery:
                    continue
                outcomes = self.store.outcomes(comparison["delivery_id"], as_of)
                secondary = self.store.secondary(comparison["delivery_id"], as_of)
                outcome_count_value = outcome_count(
                    outcomes,
                    success_event,
                    as_of,
                )
                secondary_value = secondary_metric(
                    secondary,
                    request["secondary_metric"],
                    request["secondary_operator"],
                    parse_float(request["secondary_limit_pct"]),
                    as_of,
                )
                enriched = dict(comparison)
                enriched["_arm_metrics"] = {
                    "spend_usd": parse_float(delivery.get("spend_usd")),
                    "qualifying_outcomes": outcome_count_value,
                    "secondary": secondary_value,
                }
                comparison_rows.append(enriched)
        comparisons = completed_comparisons(comparison_rows, as_of)
        if not comparisons and any(word in lower_question for word in ("test", "compare", "opening", "creative")):
            proposed = {
                "status": "proposed",
                "comparison_id": None,
                "arms": ["current creative", "new creative"],
                "varied": ["creative element identified from the supplied evidence"],
                "held_fixed": ["eligible audience", "placement", "offer", "CTA", "budget per arm"],
                "decision_rule": f"Switch only if the test improves {objective} and the secondary metric remains within {request['secondary_operator']} {request['secondary_limit_pct']} percent.",
            }
            quote_records = []
            for candidate in candidates:
                quote_records.extend(
                    self.store.ad_limits(
                        candidate["scope_id"],
                        candidate["ad_id"],
                        as_of,
                    )
                )
            test_economics = parse_test_quote(request, quote_records)
            if test_economics:
                test_economics["available_for_test_usd"] = unallocated
                test_economics["fits_budget"] = (
                    test_economics["estimated_cost_usd"] <= unallocated
                )
                for source_id in test_economics.pop("source_ids", []):
                    evidence_refs.append({
                        "source_id": source_id,
                        "detail": "Approved test cost, sample, delivery, or settlement evidence.",
                    })
                proposed.update({
                    key: value
                    for key, value in test_economics.items()
                    if value is not None
                })
            comparisons.append(proposed)

        if allocations:
            summary = ", ".join(f"{a['ad_variant_id']} in {a['scope']['scope_id']} for ${a['allocation_usd']:g}" for a in allocations)
            rationale = f"Fund {summary}. The plan follows eligible {objective} evidence available by {as_of} and preserves the secondary limit."
        else:
            rationale = f"No ad or placement met the eligibility and secondary-limit evidence available by {as_of}; leave the remaining ${budget:g} unallocated."

        plan = {
            "case_id": case_id,
            "allocations_json": allocations,
            "unallocated_budget_usd": unallocated,
            "decision_metrics_json": decision_metrics,
            "creative_recommendations_json": creative_recommendations,
            "comparisons_json": comparisons,
            "evidence_refs_json": evidence_refs,
            "rationale": rationale,
        }
        errors = validate_plan(plan, budget)
        if errors:
            plan["rationale"] += " Validation: " + "; ".join(errors)
        return plan
