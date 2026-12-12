# Official Challenge Contract

## Scope

This document extracts mandatory rules from the repository contract and dataset. It does not add assumptions that are not stated in the challenge or demonstrated by the supplied data.

## Mandatory Business Rules

1. Build an agent that recommends ad variants, placement scopes, and budget allocations across 30 client campaigns.
   - Source: `problem_statement.md`, "Build an agent".
2. Each plan must improve the request's objective while protecting the secondary metric limit.
   - Source: `problem_statement.md`, introduction and "What You Need to Build".
3. Unsupported spending must remain unallocated.
   - Source: `problem_statement.md`, introduction.
4. Use `case_id` to find case scopes, `scope_id` to find deliveries, and `campaign_id` to find the shared campaign brief.
   - Source: `problem_statement.md`, "Input".
5. Use `as_of` as the cutoff for historical evidence.
   - Source: `problem_statement.md`, "As of" behavior in the A/B section; `AGENTS.md`, "Checks before calling a run complete".
6. Join `delivery_report` to `ads` with `ad_id`.
   - Source: `problem_statement.md`, "What can compare".
7. Join performance reports to a delivery with `delivery_id`.
   - Source: `problem_statement.md`, "What can compare".
8. Use delivery dimensions to decide where to invest.
   - Source: `problem_statement.md`, "What can compare".
9. Use creative tags to decide what to keep or test.
   - Source: `problem_statement.md`, "What can compare".
10. Judge creative and performance evidence against the primary metric and secondary limit.
   - Source: `problem_statement.md`, "What can compare".
11. When a completed A/B result is relevant, use both arms to explain what changed, metric movement, and whether the recommendation changes.
   - Source: `problem_statement.md`, "When to use an A/B comparison".
12. When more evidence could change the decision, propose a future A/B test.
   - Source: `problem_statement.md`, "When to use an A/B comparison".
13. Base today's allocation on evidence available by `as_of`; a proposed test is for later consideration.
   - Source: `problem_statement.md`, "When to use an A/B comparison".
14. Match creative assets to placements and cite exact relevant timestamps, image details, or copy.
   - Source: `problem_statement.md`, "Match the creative to the placement".
15. For videos, timestamps are measured from the start of the linked original video.
   - Source: `problem_statement.md`, "How to use creatives and peer ads".
16. If a request depends on a portion of a video, include the segment bounds.
   - Source: `problem_statement.md`, "How to use creatives and peer ads".
17. Peer ad performance is only a benchmark when goal, audience, and measurement window are comparable.
   - Source: `problem_statement.md`, "How to use creatives and peer ads".
18. A peer ad or campaign record must not be used as a substitute for client evidence.
   - Source: `problem_statement.md`, `ads.ad_source` definition and campaign/peer separation.
19. For a language comparison, check both ad-copy language and audience language setting.
   - Source: `problem_statement.md`, "When to use an A/B comparison".
20. A single-element credit requires an isolated comparison.
   - Source: `problem_statement.md`, "When to use an A/B comparison".
21. Generate exactly one plan record per scored request.
   - Source: `problem_statement.md`, "Input" and "Required Output".
22. The submitted CSV header must match the official contract exactly.
   - Source: `problem_statement.md`, "Required Output"; `SUBMISSION.md`, "Output CSV".
23. Each `_json` CSV cell must contain a JSON array of objects.
   - Source: `dataset/output_json.md`.
24. Use `[]` for no entries, `null` for unreportable values, and numeric `0` for measured zero.
   - Source: `dataset/output_json.md`; `SUBMISSION.md`, "Output CSV".
25. The output CSV must be UTF-8, LF line endings, and compact single-line JSON in JSON cells.
   - Source: `SUBMISSION.md`, "Output CSV".
26. Do not edit the generated CSV by hand or post-process it to force a match.
   - Source: `SUBMISSION.md`, "Output CSV".
27. Run an evaluator over the 500 scored requests.
   - Source: `problem_statement.md`, "evaluation.md".
28. Include one evaluator verdict per scored `case_id`.
   - Source: `problem_statement.md`, "evaluation.md".
29. Include the final full-run token and cost report.
   - Source: `problem_statement.md`, "Token Usage and Cost Analysis".
30. Preserve the genuine development transcript and coding-agent traces.
   - Source: `AGENTS.md`, "Development transcript"; `SUBMISSION.md`; `agent_trace_instructions.md`.

## Input Source of Truth

The scored request file is `dataset/marketing_requests.csv`.

Important request columns:

- `case_id`: exact output row identity
- `campaign_id`: campaign brief and ad campaign identity
- `question`: client-specific instruction
- `as_of`: evidence cutoff
- `decision_deadline`: result/use deadline
- `budget_usd`: rollout budget
- `objective`: primary optimization objective
- `success_event`: exact qualifying outcome event
- `outcome_value_usd`: signed or fixed outcome value when supplied
- `incentive_cost_usd`: per-outcome or per-order incentive when supplied
- `secondary_metric`: protected metric
- `secondary_operator`: limit comparison operator
- `secondary_limit_pct`: limit value

Source: `marketing_requests.csv` header and `problem_statement.md`, "Input".

## Primary Metrics

The request CSV demonstrates these primary objective values:

1. `cost_per_outcome`
2. `net_value`
3. `max_confirmed_outcomes`

Source: `marketing_requests.csv` `objective` values; `problem_statement.md`, objective examples.

The primary metric name, value, unit, and status belong in `decision_metrics_json`. Status values defined in the JSON guide are:

- `confirmed`
- `pending`
- `unavailable`
- `partial_window`
- `projected`

Source: `dataset/output_json.md`, `decision_metrics_json`.

## Secondary Metric Types

Secondary metric names are request-specific. The CSV contains 33 distinct names and the operators are:

- `<=`
- `>=`

Source: `marketing_requests.csv`, `secondary_metric` and `secondary_operator`.

The JSON guide requires:

- `operator`
- `limit`
- `meets_limit`
- `meets_limit=true` for pass
- `meets_limit=false` for fail
- `meets_limit=null` when evidence cannot establish pass/fail

Source: `dataset/output_json.md`, `decision_metrics_json`.

## Temporal Rules

1. Delivery evidence must not come after `as_of`.
2. Outcome and secondary report publication must not be after `as_of`.
3. Reports with a future `settles_on` are pending at cutoff.
4. A report that is missing, denominator zero, or otherwise unusable is unavailable.
5. Partial-window values must be identified as partial window rather than confirmed.
6. Projected values must be identified as projected.
7. Completed A/B evidence must be available by `as_of`.
8. Proposed test evidence is excluded from today's settled allocation evidence.

Source: `delivery_report.delivery_date`, `outcome_reports.reported_on/settles_on`, `secondary_reports.reported_on/settles_on`, `ab_tests.reported_on`, and `dataset/output_json.md`.

## Snapshot Replacement Rules

The official contract requires outcome snapshots to be reconciled rather than blindly combined. The exact precedence is demonstrated by signed/final reports and measurement definitions in SQLite, but a single universal rule is not written in `problem_statement.md`.

Dataset evidence categories:

- Pending review report: `count=NULL`, future `settles_on`
- Final reconciled report: count and no `settles_on`
- Signed replacement report: "Signed review replacing the cumulative snapshot"
- Rolling/dashboard export: may be distinguished by measurement definition

Classification:

- **Confirmed evidence integrity issue:** summing multiple duplicate success or secondary snapshots can double count or combine superseded snapshots.
- **Requires further dataset investigation:** exact selection/preference rule across every case; do not create a universal rule without validating sample worked plans and signed replacements.

Source: `outcome_reports.sqlite`, `secondary_reports.sqlite`, `measurement_definition`, and worked sample data.

## Signed Contribution and Reservation Economics

Some request questions and `ad_limits.reason` records explicitly provide signed per-order contribution terms and full-budget reservation terms.

The contract requires using the signed terms in those requests.

It does not provide a generic contribution formula outside the request text and dataset. Special formulas must be read from the request/question and corresponding ad-limit record.

Source: `marketing_requests.csv.question`, `ad_limits.sqlite.reason`, and `dataset/output_json.md` (projected metric status).

## Block and Reservation Projection

Only requests that explicitly describe block/reservation formulas require such calculations.

The request-level text controls:

- Whether partial blocks are allowed
- Whether exactly one full reservation is permitted
- Whether projected qualifying outcomes require floor rounding
- Whether reservation/contribution economics apply
- Whether test result timing is relevant

Source: individual rows in `marketing_requests.csv.question` and `ad_limits.sqlite.reason`.

General rule: do not invent block formulas for requests that do not state them.

## Completed A/B Requirements

For an analyzed comparison:

- `status="analyzed"`
- `comparison_id` recorded
- `arms` recorded arm IDs
- `varied` list
- `held_fixed` list
- `finding` explains the observed result
- Report primary and secondary results for each arm
- Report which arms pass the secondary limit
- Report pending results
- Include spend and qualifying outcomes for cost-per-outcome when needed
- Include counts behind rates when needed
- If multiple deliveries support pooling, identify and pool only when supported

Source: `dataset/output_json.md`, "comparisons_json".

## Proposed Test Requirements

For a proposed comparison:

- `status="proposed"`
- `comparison_id=null`
- Short arm names
- `varied` list
- `held_fixed` list
- `decision_rule` states what result changes the plan

If prices are supplied:

- `estimated_cost_usd`
- `available_for_test_usd`
- `fits_budget`

If a deadline for result use is supplied:

- `fits_deadline`
- Include delivery and reporting time

Include sample sizes and timing when relevant.

Source: `problem_statement.md`, "When to use an A/B comparison"; `dataset/output_json.md`, "comparisons_json".

## Creative and Citation Requirements

- Inspect creative if it may change funding or testing.
- Cite exact timestamp, image detail, or line of copy.
- For video segment requests, include millisecond or timestamp window bounds.
- A credit for a specific element requires isolation.
- For a new creative request, describe scene/image/video, headline/copy, and CTA as applicable.
- Cite campaign results and creative evidence.

Source: `problem_statement.md`, "Match the creative to the placement" and "How to use creatives and peer ads".

## Evidence Reference Requirements

Each reference requires:

- `source_id`
- `detail`

`source_id` must identify the record relied on:

- report ID
- comparison ID
- delivery ID
- scope or campaign ID
- creative or segment ID

Source: `dataset/output_json.md`, "evidence_refs_json".

## Evaluator Requirements

Evaluator evidence checks:

- Relevant brief and records retrieved
- Correct scope
- Evidence no later than cutoff

Evaluator reasoning checks:

- Metrics from right records
- Creative claims supported
- Proposed tests answer request and include cost/timing if specified

Evaluator decision checks:

- Objective
- Eligibility
- Budget
- Secondary limit

Source: `problem_statement.md`, "evaluation.md".

## Submission Packaging Requirements

Required uploads:

- `code.zip`
- `output.csv`
- `chat_transcript.zip`

`code.zip` must contain:

- Runnable agent
- Evaluator
- Tools
- Prompts if used
- Runtime configuration templates
- Dependency manifest or lockfile
- Solution README
- Scored agent traces
- `evaluation/evaluation.md`
- `evaluation/usage_report.md`

Exclusions:

- installed dependencies
- virtual environments
- caches/build artifacts
- editor files
- `.git`
- supplied dataset
- generated submission artifacts
- secrets

`chat_transcript.zip` root entries:

- `log.txt`
- `agent-trace.zip`

Source: `SUBMISSION.md`; `AGENTS.md`; `agent_trace_instructions.md`.
