# Critical Audit Remediation Report

## Status

Implementation fixes were applied and a separate candidate output was generated. The original `output.csv` remains unchanged. Submission readiness is not claimed until a final review of the candidate economics and comparison findings.

## Files Changed

- `code/agent/metric_calculator.py`
- `code/agent/evidence_tools.py`
- `code/agent/budget_allocator.py`
- `code/agent/orchestrator.py`
- `code/agent/ab_comparison.py`
- `code/agent/evaluator.py`
- `code/tests/test_snapshot_engine.py`
- `code/tests/test_regression_cases.py`

## Phase Results

### Outcome and Secondary Snapshot Engine

Implemented:

- `reported_on <= as_of`
- `settles_on <= as_of`
- Selection of one deterministic settled snapshot
- Signed/final replacement preference
- Source report ID preservation
- No sum of original and replacement snapshots
- Secondary metric snapshot selection

### Signed Net-Value Economics

Implemented:

- Signed contribution extraction from signed ad-limit reasons
- Effective/reported cutoff filtering
- Signed record precedence
- Missing contribution marked unproven
- Request-specific signed amount fallback from explicit request text
- Negative net-value alternatives excluded

### Block and Reservation Projection

Implemented:

- Historical-to-reservation projected outcome scaling
- Floor to whole projected count
- Complete-block candidates require an applicable ad limit
- Positive net alternatives only for net-value objective
- Missing economic evidence leaves the option unfunded

### Allocation Gates

Candidate allocation now requires:

- Eligible case scope
- Passing secondary limit
- Confirmed primary status
- Positive qualifying count
- Request-specific minimum outcome rule when present
- Ad limit and scope cap validation
- Positive net value for signed net-value alternatives

### A/B Engine

Implemented:

- `reported_on <= as_of` filtering
- Arm IDs and changed/held variables
- Arm-level spend, qualifying outcomes, cost-per-outcome and secondary status aggregation
- Settled/pending/unavailable handling in finding text
- Recorded comparison source ID

### Evidence Integrity

Candidate evidence references contain no synthetic `scope_id:ad_id` identifiers.

## Test Results

The regression suite passes 11 tests, including:

- Signed replacement vs original
- Pending replacement
- Secondary snapshot selection
- Missing signed economics
- Signed economics
- Case 54
- Case 55
- Case 59
- Case 197
- Case 227
- Nine additional signed net-value cases

## Independent Candidate Audit

- Candidate rows: 500
- Unique case IDs: 500
- Missing IDs: 0
- Extra IDs: 0
- Contract errors: 0
- Synthetic evidence references: 0
- Allocated zero or no-settled outcome: 0
- Allocation rows changed from baseline: 93

## Baseline Protection

- Original `output.csv` hash: `8a1ba2a630cb9287a76684870b3d7222fdee7e091f4eee29902b9060c20dda1c`
- Baseline hash: `8a1ba2a630cb9287a76684870b3d7222fdee7e091f4eee29902b9060c20dda1c`
- Original output matches baseline: Yes
- Candidate hash: `fe8d86250264e60e8c577c7c54f052a7753a47fd3e469d13214f08e7b33f6a1a`

## Remaining Items

- Proposed-test cost and deadline fields require request-by-request review.
- A/B arm-pooling and limitations should be manually reviewed for completed comparison cases.
- Case 197 block economics should be manually reviewed against the signed block record.
- Candidate economics for every signed net-value request should be checked against sample worked plans and ad-limit reasons.
- External submission readiness remains a decision for the participant.
