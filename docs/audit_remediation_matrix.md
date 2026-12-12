# Independent Audit Remediation Matrix

## Classification Legend

- **Confirmed contract violation**: Official contract or exact JSON/submission rule is violated.
- **Confirmed evidence integrity issue**: Evidence join, cutoff, snapshot, or source citation is demonstrably incorrect.
- **Potential scoring weakness**: May reduce score, but the exact result is not established by the official contract alone.
- **Requires further dataset investigation**: Dataset evidence exists, but a universal fix cannot yet be inferred safely.
- **Not supported by official contract**: The Independent Audit Report recommended a rule that is not stated by the contract.

## Findings

| Finding | Classification | Evidence/source | Current implementation | Case examples |
|---|---|---|---|---|
| Sums duplicate success-event snapshots instead of selecting signed/final snapshot | Confirmed evidence integrity issue; Requires further dataset investigation | `outcome_reports.sqlite.measurement_definition`; final/signed review wording | `metric_calculator.outcome_count()` sums all settled matching rows | `case_54`, `case_63`, `case_67`, `case_101` |
| Zero settled qualifying outcomes are allocated | Confirmed evidence integrity issue; Potential scoring weakness | `dataset/output_json.md`, `unavailable/pending` statuses; `problem_statement.md`, confirmed outcome evidence | Candidate remains eligible based on secondary pass and is allocated | `case_55`, `case_83`, `case_227` |
| Pending outcome row is cited in evidence refs | Confirmed evidence integrity issue | `outcome_reports.settles_on > as_of` | Outcome loop cites any report published by cutoff, without excluding future settlement | `case_83`, `case_87`, `case_118`, `case_129` |
| Future reports are used for current allocation | Confirmed contract violation | Official as-of rule; `outcome_reports.settles_on` | Count filter excludes unsettled reports, but candidate allocation gates are too weak | `case_227`, `case_83` |
| Signed contribution terms are not read from ad limits | Confirmed contract violation for affected signed-request cases | `marketing_requests.csv.question`; `ad_limits.sqlite.reason` | Only request question regex/outcome value used | `case_59`, `case_145`, `case_245`, `case_282`, `case_291`, `case_343`, `case_346`, `case_470`, `case_518`, `case_626` |
| Negative net-value option can be allocated | Confirmed contract violation for affected "leave unallocated if neither positive" requests | `marketing_requests.csv.question` explicitly says leave unallocated | Allocator ranks negative/incorrect values and allocates | `case_59`, `case_145`, `case_245`, `case_282` |
| Complete-block formula is not reconstructed | Confirmed contract violation for requests stating the formula | `marketing_requests.csv.question`; `ad_limits.sqlite.reason` | Historical outcomes are used without scaling by quoted budget | `case_54`, `case_63`, `case_197`, `case_307` |
| Net-value formula is not request-specific | Potential scoring weakness; Requires further dataset investigation | Special request text; `ad_limits.reason` | `outcome_value_usd` or regex only | `case_59`, `case_145`, `case_282` |
| Secondary snapshots are summed instead of superseded | Confirmed evidence integrity issue; Requires further dataset investigation | `secondary_reports.sqlite` duplicate/signed snapshot records | `secondary_metric()` sums all settled matching rows | `case_209`, `case_513` |
| Secondary pass/fail is correct in many cases but may use wrong snapshot | Potential scoring weakness | Official metric limit; dataset snapshot records | Latest/settled filter absent for duplicate snapshots | `case_209`, `case_513` |
| A/B analyzed output lacks arm primary/secondary results | Confirmed contract violation | `dataset/output_json.md`, completed comparison requirements | Generic finding text | `case_41`, `case_71`, `case_78` |
| A/B output ignores comparison publication cutoff | Confirmed contract violation/evidence integrity | `as_of` rule; `ab_tests.reported_on` | `comparisons_for_deliveries()` has no cutoff filter | No confirmed future row in current output, but implementation risk remains |
| Arm delivery records are not pooled or identified | Potential scoring weakness | `dataset/output_json.md`, pool only with supported evidence | Arm IDs only | Multiple completed comparison cases |
| Proposed test omits price fields when prices supplied | Confirmed contract violation | `problem_statement.md`; `dataset/output_json.md` | Proposed comparison builder omits cost/deadline fields | `case_50`, `case_145`, `case_164`, `case_182` |
| Proposed test omits deadline feasibility when result deadline supplied | Confirmed contract violation | `problem_statement.md`; `dataset/output_json.md` | No `fits_deadline` or timing calculation | `case_50`, `case_88`, `case_91` |
| Generic proposed test arms | Potential scoring weakness | Specific question and A/B design contract | `current creative/new creative` | 207 proposed comparisons |
| Generic creative recommendations without request relevance | Potential scoring weakness | Creative section is conditional on request/detail; not every funded ad requires one | Adds recommendation for every allocation | 150 cases in audit |
| Creative timestamp/reference is not actual source evidence | Potential scoring weakness | `problem_statement.md`, exact timestamp/image/copy citation | For video, picks arbitrary shortest segment; for images uses filename | `case_38`, `case_41`, `case_71` |
| Synthetic `scope:ad` source IDs | Confirmed contract violation | `dataset/output_json.md` requires record `source_id` | `scope_417:ad_75` style IDs emitted | 415 references |
| `rationale_mismatch` check found no mismatch | Not a scoring proof; Potential scoring weakness | `problem_statement.md`, rationale must explain objective/budget/limit | Implementation rationale follows allocation summary but does not calculate every metric | All allocated cases |
| Minimum confirmed outcome threshold logic must not be invented | Not supported by official contract | No request-agnostic minimum rule in `problem_statement.md` | No generic threshold in official contract | Any audit finding assuming an 8/9/11 minimum is request-specific only |
| Minimum qualification should allocate only proven/unproven options by request text | Requires further dataset investigation | Some questions explicitly require minimum counts; formula text must be read per request | Allocator ignores request-specific minimum count language | `case_43`, `case_70`, `case_74` |
| One ad/pair should receive every remaining dollar because allocator rank | Not supported by official contract | Contract says recommend split; sample answers vary | Greedy cost ranking | Not a general contract defect |
| Exact sample worked plans | Potential scoring weakness | Samples are worked plans, not necessarily general evaluator algorithm | 21/37 exact allocation matches | 16 mismatched sample cases |
| Evaluator currently only shape/budget | Confirmed contract violation | `problem_statement.md`, evaluator must check evidence/reasoning/decision | `evaluator.py` lacks eligibility/metric/limit/evidence checks | All 500 verdicts |
| Token report says deterministic/no model | Confirmed submission requirement check; Potential validity issue | Usage report must reflect final run/model calls | It accurately reflects no model calls if this is true | Full run |
| README lacks snapshot/special-case documentation | Potential scoring weakness | README should explain setup/run and nondeterminism | Basic instructions exist | Submission reproducibility |
| Missing dependencies manifest | Not a violation | Python standard-library implementation; no third-party dependencies | `requirements.txt` is comment-only | Reproduction |
| No production implementation changes in audit phase | Confirmed process compliance | User instruction | No source changes in this task | N/A |
