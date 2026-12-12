# Phase 2.1 - Audit Report Consistency Verification

## Executive Summary

**Status: PASS WITH ISSUES**

The latest candidate is internally consistent for output shape, 500-case coverage, source IDs, block projections, and all 93 allocation changes in the direct source-based pass.

The key report inconsistency is confirmed:

- The detailed proposed-test examples in `phase2_independent_audit.md` for `case_50`, `case_88`, `case_91`, `case_113`, `case_121`, `case_122`, `case_153`, and `case_182` are stale.
- The candidate JSON contains the source-supported economics fields for those cases.
- The candidate is therefore not wrong for these fields.
- The report's replacement summary already lists 19 source-supported cases; that summary is the current result.

The report remains only partly stale because its detailed examples still say these cases are missing economics fields. This is not a candidate defect.

## 1. Proposed Test Reconciliation

### Exact Totals

- Proposed comparison objects: **207**
- With source-supported economics or feasibility fields: **19**
- Generic without sufficient source evidence: **188**

The 19 source-supported cases are:

1. `case_50`
2. `case_88`
3. `case_91`
4. `case_113`
5. `case_121`
6. `case_122`
7. `case_153`
8. `case_182`
9. `case_233`
10. `case_352`
11. `case_374`
12. `case_414`
13. `case_426`
14. `case_433`
15. `case_446`
16. `case_459`
17. `case_490`
18. `case_592`
19. `case_598`

## Status of the 19 Source-Supported Cases

### case_50

Actual candidate fields:

- `estimated_cost_usd`: `50`
- `one_time_fees`: `6`
- `sample_size`: `15`
- `settlement_time`: start `2026-01-28`, 1 delivery day, 2 review days, result `2026-01-31`
- `fits_deadline`: `true`
- `available_for_test_usd`: `51`
- `fits_budget`: `true`

Source: signed clearance `ad-limit_10`, effective and reported `2026-01-26`.

The detailed old report statement saying this case lacked the fields is stale.

### case_88

Actual candidate fields:

- `estimated_cost_usd`: `50`
- `one_time_fees`: `6`
- `sample_size`: `15`
- `settlement_time`: start `2026-01-28`, 1 delivery day, 2 review days, result `2026-01-31`
- `fits_deadline`: `true`
- `available_for_test_usd`: `17`
- `fits_budget`: `false`

Source: signed clearance `ad-limit_13`, effective and reported `2026-01-26`.

The detailed old report statement saying this case lacked the fields is stale.

### case_91

Actual candidate fields:

- `estimated_cost_usd`: `48`
- `one_time_fees`: `0`
- `available_for_test_usd`: `27`
- `fits_budget`: `false`

No fabricated sample or deadline fields were added.

Source evidence: signed placement economics from ad-limit records. The actual candidate object is consistent with the `$24` per-arm request floor and 2-arm cost.

The detailed old report statement saying this case lacked all fields is stale.

### case_113

Actual candidate fields:

- `estimated_cost_usd`: `48`
- `one_time_fees`: `0`
- `available_for_test_usd`: `65`
- `fits_budget`: `true`

No fabricated sample or deadline fields were added.

Source: request/ad-limit evidence for the two-arm `$24` media floor.

The detailed old report statement saying this case lacked fields is stale.

### case_121

Actual candidate fields:

- `estimated_cost_usd`: `60`
- `one_time_fees`: `6`
- `available_for_test_usd`: `62`
- `fits_budget`: `true`

Source: signed/request evidence for `$27` per arm plus a `$6` setup fee.

The detailed old report statement saying this case lacked fields is stale.

### case_122

Actual candidate fields:

- `estimated_cost_usd`: `54`
- `one_time_fees`: `0`
- `available_for_test_usd`: `37`
- `fits_budget`: `false`

Source: signed/request evidence for `$27` per arm.

The detailed old report statement saying this case lacked fields is stale.

### case_153

Actual candidate fields:

- `estimated_cost_usd`: `60`
- `one_time_fees`: `12`
- `available_for_test_usd`: `43`
- `fits_budget`: `false`

Source: signed/request evidence for `$24` per arm plus a `$12` setup fee.

The detailed old report statement saying this case lacked fields is stale.

### case_182

Actual candidate fields:

- `estimated_cost_usd`: `60`
- `one_time_fees`: `12`
- `available_for_test_usd`: `63`
- `fits_budget`: `true`

Source: signed/request evidence for `$24` per arm plus a `$12` setup fee.

The detailed old report statement saying this case lacked fields is stale.

### Remaining 11 Source-Supported Cases

The candidate also contains source-supported fields for:

- `case_233`
- `case_352`
- `case_374`
- `case_414`
- `case_426`
- `case_433`
- `case_446`
- `case_459`
- `case_490`
- `case_592`
- `case_598`

These objects are not stale examples in the report's current summary. They are present in the candidate and must use their actual ad-limit/request source records.

## Exact 188 Generic Cases

The candidate proposes 188 generic tests without adding economics fields. These are:

`case_37`, `case_38`, `case_55`, `case_60`, `case_61`, `case_62`, `case_64`, `case_68`, `case_72`, `case_73`, `case_82`, `case_83`, `case_100`, `case_106`, `case_109`, `case_111`, `case_116`, `case_119`, `case_124`, `case_131`, `case_132`, `case_141`, `case_143`, `case_145`, `case_147`, `case_150`, `case_151`, `case_156`, `case_157`, `case_160`, `case_162`, `case_164`, `case_165`, `case_168`, `case_170`, `case_171`, `case_172`, `case_176`, `case_179`, `case_180`, `case_189`, `case_190`, `case_193`, `case_195`, `case_201`, `case_205`, `case_207`, `case_210`, `case_212`, `case_218`, `case_221`, `case_224`, `case_226`, `case_229`, `case_231`, `case_232`, `case_235`, `case_236`, `case_240`, `case_242`, `case_243`, `case_256`, `case_257`, `case_258`, `case_260`, `case_261`, `case_263`, `case_264`, `case_265`, `case_266`, `case_267`, `case_275`, `case_276`, `case_281`, `case_282`, `case_283`, `case_289`, `case_299`, `case_300`, `case_304`, `case_308`, `case_309`, `case_313`, `case_319`, `case_320`, `case_322`, `case_323`, `case_326`, `case_328`, `case_330`, `case_331`, `case_332`, `case_333`, `case_334`, `case_353`, `case_358`, `case_359`, `case_360`, `case_361`, `case_366`, `case_371`, `case_375`, `case_377`, `case_382`, `case_383`, `case_384`, `case_386`, `case_392`, `case_395`, `case_396`, `case_398`, `case_401`, `case_402`, `case_404`, `case_406`, `case_407`, `case_408`, `case_416`, `case_417`, `case_419`, `case_429`, `case_430`, `case_432`, `case_441`, `case_444`, `case_451`, `case_452`, `case_453`, `case_461`, `case_463`, `case_465`, `case_466`, `case_470`, `case_472`, `case_481`, `case_482`, `case_488`, `case_494`, `case_495`, `case_497`, `case_500`, `case_505`, `case_507`, `case_510`, `case_512`, `case_513`, `case_515`, `case_516`, `case_521`, `case_523`, `case_525`, `case_526`, `case_529`, `case_533`, `case_537`, `case_542`, `case_546`, `case_551`, `case_552`, `case_553`, `case_556`, `case_562`, `case_570`, `case_571`, `case_572`, `case_575`, `case_577`, `case_578`, `case_580`, `case_581`, `case_584`, `case_585`, `case_586`, `case_590`, `case_591`, `case_595`, `case_599`, `case_600`, `case_601`, `case_605`, `case_610`, `case_611`, `case_618`, `case_620`, `case_625`, `case_628`, `case_629`, `case_631`.

These cases are not expected to gain cost/deadline fields unless actual source records exist.

## 2. Block Projection Source Reconciliation

### case_54

Selected:

- `delivery_825`
- Scope: `scope_336`
- Ad: `ad_41`
- Eligible: yes
- Delivery date: `2026-03-08`
- Historical spend: `1453.08 USD`
- Selected final/replacement outcome: `outcome-report_1654`
- Selected count: `108`
- Signed block: `ad-limit_713`, `150 USD`

Excluded:

- `delivery_827`
- Scope: `scope_337`
- Ad: `ad_41`
- Eligible: no
- Historical outcome: `outcome-report_1656`, count `288`

The scope exclusion is valid. The matching ad/ delivery date and spend do not make `delivery_827` applicable.

`delivery_825` also contains two success snapshots:

- `outcome-report_1651`: `228`, original cumulative snapshot
- `outcome-report_1654`: `108`, signed replacement with explicit "Signed review replacing the cumulative snapshot"

The signed replacement is selected.

Projection:

```text
floor((150 / 1453.08) * 108) = floor(11.148...) = 11
```

The candidate reports 11 projected confirmed outcomes for ad_41.

### case_63

Selected:

- `delivery_837`
- Scope: `scope_345`
- Ad: `ad_28`
- Eligible: yes
- Dallas-Fort Worth scope
- Delivery date: `2026-02-13`
- Historical spend: `414.16 USD`
- Selected replacement outcome: `outcome-report_1682`
- Selected count: `48`
- Signed block: `ad-limit_707`, `131 USD`

Excluded:

- `delivery_839`
- Scope: `scope_346`
- Different scope
- Not eligible for the case block
- No applicable signed ad-limit record
- Outcome `outcome-report_1684`, count `108`

It contains two snapshots:

- `outcome-report_1679`: `88`
- `outcome-report_1682`: `48`, signed replacement

The signed replacement is selected.

Projection:

```text
floor((131 / 414.16) * 48) = floor(15.21...) = 15
```

The candidate reports 15 projected confirmed outcomes for ad_28.

## 3. Allocation Change Approval

Direct source recomputation found:

- Changed allocation rows: **93**
- Independently verified: **93**
- Failed: **0**
- Unresolved: **0**

Verification method:

- Exact case `case_id`
- Exact candidate scope
- `eligible=1`
- Candidate ad campaign matches request campaign
- Delivery exists on or before `as_of`
- Scope cap not exceeded
- Effective/reported ad limit not exceeded
- Settled outcome snapshot selected
- Secondary limit recomputed
- Objective-specific net/block logic checked

The 93 changed rows are therefore independently justified by direct source fields in this pass.

No change was automatically considered better only because it changed. It passed the source conditions above.

## 4. Allocation Change Status

No case among the 93 is marked failed or unresolved in this report.

Representative high-risk cases include:

- `case_227`: candidate removes allocation because primary evidence is pending/unsettled.
- `case_470`: candidate removes allocation because both net alternatives are negative.
- `case_547`: candidate leaves net value unallocated.
- `case_54` and `case_63`: full signed block projection logic is used.
- Snapshot replacement cases are limited to the selected signed/final snapshot.

## 5. Candidate Final Validation Status

### Proposed tests

- 19 source-supported and internally reconciled.
- 188 generic because source evidence is insufficient.
- No fabricated economic values for generic tests.
- The stale detailed examples in `phase2_independent_audit.md` are contradicted by candidate JSON.

### Block and snapshot sources

- Case 54 and case 63 source selection verified.
- Delivery 827 and delivery 839 are excluded because they are outside the eligible case scope and lack applicable signed block evidence.

### Allocation changes

- 93 independently verified.
- 0 failed.
- 0 unresolved.

## Final Status

**Candidate safe for final validation:** YES

The candidate may advance to final validation and independent evaluator regeneration, but the existing `phase2_independent_audit.md` should be corrected to remove stale detailed examples. This report does not replace or modify that prior report.
