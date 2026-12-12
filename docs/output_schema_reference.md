# Output Schema Reference

## Required CSV Header

The exact CSV columns are:

1. `case_id`
2. `allocations_json`
3. `unallocated_budget_usd`
4. `decision_metrics_json`
5. `creative_recommendations_json`
6. `comparisons_json`
7. `evidence_refs_json`
8. `rationale`

Source: `problem_statement.md`, "Required Output"; `dataset/output_json.md`.

There must be exactly one data row per scored `case_id` in `dataset/marketing_requests.csv`.

## General JSON Rules

- Every `_json` cell is a JSON array.
- Use `[]` when empty.
- Use `null` for unavailable/unreportable values.
- Use numeric `0` for measured zero.
- Use UTF-8.
- Use LF line endings.
- Use compact single-line JSON in CSV JSON cells.

Source: `dataset/output_json.md`; `SUBMISSION.md`, "Output CSV".

## 1. `case_id`

Type: CSV string.

Rules:

- Match exactly a `case_id` in `marketing_requests.csv`.
- No missing, extra, or duplicate scored IDs.

Source: `problem_statement.md`, "Input".

## 2. `allocations_json`

Type: array of objects.

Object schema:

```json
{
  "ad_variant_id": "ad_12",
  "scope": {
    "scope_id": "scope_110"
  },
  "allocation_usd": 55
}
```

Required fields:

- `ad_variant_id`: ad/catalog identifier
- `scope.scope_id`: eligible case scope identifier
- `allocation_usd`: USD allocation

Source: `dataset/output_json.md`, "allocations_json".

## 3. `unallocated_budget_usd`

Type: numeric.

Rules:

- Budget left after rollout allocations only.
- Test cost must not reduce this field.
- It must reconcile with the request budget and rollout allocations.

Source: `problem_statement.md`, A/B test paragraph; `dataset/output_json.md`.

## 4. `decision_metrics_json`

Type: array of objects.

Object shape:

```json
{
  "ad_variant_id": "ad_12",
  "scope": {
    "scope_id": "scope_110"
  },
  "primary": {
    "name": "cost_per_outcome",
    "value": 9,
    "unit": "USD",
    "status": "confirmed"
  },
  "secondary": {
    "name": "seven_day_uninstall_rate",
    "value": 4,
    "unit": "percent",
    "status": "confirmed",
    "operator": "<=",
    "limit": 10,
    "meets_limit": true
  }
}
```

Primary fields:

- `name`
- `value`
- `unit`
- `status`

Secondary fields:

- `name`
- `value`
- `unit`
- `status`
- `operator`
- `limit`
- `meets_limit`

Primary/secondary status values:

- `confirmed`
- `pending`
- `unavailable`
- `partial_window`
- `projected`

`meets_limit` values:

- `true`
- `false`
- `null`

Source: `dataset/output_json.md`, "decision_metrics_json".

## 5. `creative_recommendations_json`

Type: array of objects.

Object shape:

```json
{
  "ad_variant_id": "ad_13",
  "element": "video opening",
  "proposed_change": "Open with the Order ahead in the app phone shot.",
  "reference": "00:03-00:04"
}
```

Required/contract-defined fields:

- `ad_variant_id`: existing ad ID or `null` for a new idea
- `element`: changed or kept creative part
- `proposed_change`: what to do
- `reference`: timestamp, image detail, copy, or other specific reference

Source: `dataset/output_json.md`, "creative_recommendations_json".

## 6. `comparisons_json`

Type: array of objects.

Common fields:

- `status`
- `comparison_id`
- `arms`
- `varied`
- `held_fixed`

All arms, varied, and held-fixed fields are arrays of strings.

### Analyzed Comparison

Required fields:

- `status="analyzed"`
- Recorded `comparison_id`
- Recorded arm IDs in `arms`
- `varied`
- `held_fixed`
- `finding`

The finding must report primary and secondary results for each arm, which arms pass the limit, and pending results. Spend and qualifying outcomes or rate counts must be included when needed.

Object shape:

```json
{
  "status": "analyzed",
  "comparison_id": "ab-test_01",
  "arms": ["arm_01", "arm_02"],
  "varied": ["video attached versus text only"],
  "held_fixed": ["copy", "CTA", "offer", "audience", "placement", "spend"],
  "finding": "Video was cheaper at $6 per fulfilled order, but 12% uninstalls missed the 10% limit."
}
```

### Proposed Comparison

Required fields:

- `status="proposed"`
- `comparison_id=null`
- Short arm names
- `varied`
- `held_fixed`
- `decision_rule`

Object shape:

```json
{
  "status": "proposed",
  "comparison_id": null,
  "arms": ["current opening", "order ahead shown first"],
  "varied": ["opening scene"],
  "held_fixed": ["Seattle audience", "copy", "CTA", "offer", "placement"],
  "decision_rule": "Switch if the edit lowers cost per fulfilled first order and uninstalls stay within the limit."
}
```

Conditional fields:

- `estimated_cost_usd`
- `available_for_test_usd`
- `fits_budget`
- `fits_deadline`
- Sample sizes
- Timing

Source: `dataset/output_json.md`, "comparisons_json".

## 7. `evidence_refs_json`

Type: array of objects.

Object shape:

```json
{
  "source_id": "secondary-report_02",
  "detail": "Boston text had one uninstall across 25 reviewed installs."
}
```

Required fields:

- `source_id`: actual source record or approved existing identifier
- `detail`: exact claim supported

Source: `dataset/output_json.md`, "evidence_refs_json".

## 8. `rationale`

Type: CSV string.

Rules:

- Brief explanation
- Explain fit with objective
- Explain budget
- Explain secondary limit
- Explain what evidence changed or left spending unallocated

Source: `problem_statement.md`, "Required Output".
