# PART 5 Combined Remediation Design

## A. Contract Findings

The challenge contract defines these secondary metric states in `dataset/output_json.md`:

- `confirmed`: the result has settled by the cutoff.
- `pending`: the result is still expected.
- `unavailable`: no usable value exists at the cutoff.
- `partial_window`: the value covers part of the measurement window.
- `projected`: the value comes from a forecast.

For `meets_limit`:

- `true`: pass
- `false`: fail
- `null`: evidence cannot establish pass/fail

The contract does not define `settles_on=NULL`. It therefore does not authorize treating a NULL settlement as confirmed.

## B. Evidence Ownership

The repository relationship is:

```text
secondary_report.delivery_id
  -> delivery_report.delivery_id
  -> delivery_report.ad_id
  -> delivery_report.scope_id
  -> candidate ad_id/scope_id
```

Secondary evidence is delivery-specific and must belong to the delivery/ad/scope used for the candidate allocation. A matching scope alone is insufficient.

Cross-ad secondary evidence is not valid for an allocated ad's direct secondary-limit check.

## C. Corrected Join Behavior

For every candidate delivery:

1. Verify `delivery_id` exists.
2. Verify `delivery.scope_id == candidate.scope_id`.
3. Verify `delivery.ad_id == candidate.ad_id`.
4. Load secondary reports only for that `delivery_id`.
5. Verify the secondary metric name equals the request metric.
6. Filter `reported_on <= as_of`.
7. Reject `settles_on > as_of`.
8. Reject `settles_on=NULL` unless authoritative final/signed metadata is added and verified.
9. Never sum competing snapshots.

## D. NULL Settlement Status

For unsupported NULL settlement:

```json
{
  "name": "secondary_metric_name",
  "value": null,
  "unit": "percent",
  "status": "unavailable",
  "operator": "<=",
  "limit": 10,
  "meets_limit": null
}
```

This representation is supported by the JSON guide's `unavailable` and `meets_limit=null` rules.

## E. Six-Case Impact Matrix

| case_id | selected report | owner ad/scope | candidate ad/scope | current allocation | settled evidence available | required result |
|---|---|---|---|---|---|---|
| case_161 | secondary-report_2500 | ad_173 / scope_208 | ad_92 / scope_208 | ad_92/$125 | Unknown for ad_92 | Reevaluate against ad_92 evidence |
| case_189 | secondary-report_2518 | ad_140 / scope_415 | ad_140 / scope_415 | ad_140/$130 | Recheck competing/settled records | Reevaluate; record is NULL |
| case_209 | secondary-report_2506 | ad_54 / scope_425 | ad_55 / scope_425 | ad_55/$130 | Recheck ad_55 evidence | Cross-ad mismatch; revalidate |
| case_380 | secondary-report_2514 | ad_23 / scope_521 | ad_21 / scope_521 | ad_21/$135 | Recheck ad_21 evidence | Cross-ad mismatch; revalidate |
| case_431 | secondary-report_2504 | ad_25 / scope_550 | ad_24 / scope_550 | ad_24/$140 | Recheck ad_24 evidence | Cross-ad mismatch; revalidate |
| case_513 | secondary-report_2499 | ad_101 / scope_1323 | ad_102 / scope_1323 | ad_102/$135 | Recheck ad_102 evidence | Cross-ad mismatch; revalidate |

No allocation should be removed or retained automatically without rechecking the exact ad/scope evidence.

## F. Minimal File Changes

### evidence_tools.py

Add a candidate-ownership-aware method:

```python
secondary_for_candidate(delivery_id, ad_id, scope_id, as_of)
```

It must query:

```text
delivery_report.delivery_id = secondary_request delivery_id
delivery_report.scope_id = candidate.scope_id
delivery_report.ad_id = candidate.ad_id
```

### metric_calculator.py

- Add finality validation for secondary records.
- Return unavailable for NULL settlement.
- Do not use latest-NULL fallback.
- Keep outcome snapshot logic unchanged.

### orchestrator.py

- Call `secondary_for_candidate()`.
- Add unresolved evidence labels.
- Do not call a NULL record `"Selected settled snapshot"`.
- Add `meets_limit=null` to decision metrics.

### budget_allocator.py

No new allocation rule is necessary if unresolved evidence correctly returns `meets_limit=null`.

Existing eligibility will exclude:

```python
c["secondary"].get("meets_limit") == True
```

### evaluator.py

Independently:

- Verify delivery/ad/scope ownership.
- Reject NULL settlement as confirmed.
- Recompute secondary numerator/denominator.
- Recompute `meets_limit`.
- Reject cross-ad/cross-scope evidence refs.
- Recheck budget reconciliation.

## G. Regression Tests

Add:

1. `test_null_secondary_settlement_is_unavailable`
2. `test_future_secondary_settlement_is_not_confirmed`
3. `test_future_secondary_report_is_excluded`
4. `test_secondary_delivery_ad_scope_exact_match`
5. `test_cross_ad_secondary_rejected`
6. `test_cross_scope_secondary_rejected`
7. `test_settled_secondary_remains_confirmed`
8. `test_unresolved_secondary_cannot_allocate`
9. `test_evaluator_rejects_cross_ad_secondary`
10. `test_case_161_exact_owner`
11. `test_case_189_exact_owner`
12. `test_case_209_exact_owner`
13. `test_case_380_exact_owner`
14. `test_case_431_exact_owner`
15. `test_case_513_exact_owner`
16. `test_budget_reconciliation_after_unresolved_secondary`
17. `test_outcome_replacement_logic_unchanged`

## H. Risks and Backward Compatibility

Risks:

- Some candidate allocations may become unallocated.
- Some secondary values may become unavailable.
- Alternate valid evidence may require reallocation rather than removal.
- Cross-ad evidence references will become invalid.

Preserve:

- Outcome snapshot replacement logic.
- CSV output structure.
- Existing sample request behavior.
- Budget reconciliation.
- Valid settled secondary records.

## I. Implementation Plan

1. Add exact delivery/ad/scope retrieval.
2. Add secondary finality validation.
3. Update `secondary_metric()` to return unavailable for unsupported NULL status.
4. Update evidence references to distinguish unresolved evidence.
5. Update allocation eligibility through `meets_limit=null`.
6. Add cross-ad/cross-scope evaluator checks.
7. Add six-case and full contract tests.
8. Generate candidate only.
9. Reevaluate all 500 cases.
10. Replace `output.csv` only after explicit approval.

No files or databases were modified while preparing this report.
