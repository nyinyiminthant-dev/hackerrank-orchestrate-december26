# Phase 2 - Independent Financial & Decision Audit

## Executive Summary

**Status: PASS WITH ISSUES**

The updated candidate improves snapshot and signed evidence handling, removes synthetic evidence IDs, and has no basic structural or budget violations. Source-supported test prices, setup fees, sample sizes, settlement timing, budget fit, and deadline fit are now included where actual request or ad-limit evidence exists. Remaining generic proposed tests do not fabricate fields when no price/deadline/sample evidence exists. The 93 allocation changes and snapshot precedence still require final case-level review before submission.

## Independent Validation Results

- Candidate rows: `500`
- Unique IDs: `500`
- Missing IDs: `0`
- Extra IDs: `0`
- Structural/budget/eligibility/limit errors: `0`


## Signed Net Economics Findings

### case_59

- as_of: `2026-07-24`; incentive: `0.55 USD per qualifying order`; budget: `135 USD`.

- Source `ad-limit_739`: ad `ad_102`, scope `scope_340`, effective `2026-07-23`, reported `2026-07-23`, reservation `135 USD`, contribution `6.3` USD per qualifying order.
  - Source reason: Signed account finance terms for this full $135 booking. Contribution is $6.30 per qualifying order, after merchandise and fulfillment costs and before the per-order incentive. Use these terms for this reservation only.
- Source `ad-limit_737`: ad `ad_101`, scope `scope_340`, effective `2026-07-23`, reported `2026-07-23`, reservation `135 USD`, contribution `9.2` USD per qualifying order.
  - Source reason: Signed account finance terms for this full $135 booking. Contribution is $9.20 per qualifying order, after merchandise and fulfillment costs and before the per-order incentive. Use these terms for this reservation only.
- Candidate allocation: `[{"ad_variant_id":"ad_101","scope":{"scope_id":"scope_340"},"allocation_usd":135.0}]`
- Independent calculation:

  - `ad_101` / `scope_340`: `21` settled/projected outcomes x (`9.2 contribution - 0.55 incentive`) - `135 reservation` = `46.65 USD net`; net/expense ratio `0.3456`; candidate reported `0.3456`.
  - `ad_102` / `scope_340`: `28` settled/projected outcomes x (`6.3 contribution - 0.55 incentive`) - `135 reservation` = `26 USD net`; net/expense ratio `0.1926`; candidate reported `0.1926`.

### case_245

- as_of: `2026-05-15`; incentive: `0.75 USD per qualifying order`; budget: `150 USD`.

- Source `ad-limit_743`: ad `ad_33`, scope `scope_449`, effective `2026-05-14`, reported `2026-05-14`, reservation `150 USD`, contribution `10.5` USD per qualifying order.
  - Source reason: Signed account finance terms for this full $150 booking. Contribution is $10.50 per qualifying order, after merchandise and fulfillment costs and before the per-order incentive. Use these terms for this reservation only.
- Source `ad-limit_745`: ad `ad_34`, scope `scope_449`, effective `2026-05-14`, reported `2026-05-14`, reservation `150 USD`, contribution `7.4` USD per qualifying order.
  - Source reason: Signed account finance terms for this full $150 booking. Contribution is $7.40 per qualifying order, after merchandise and fulfillment costs and before the per-order incentive. Use these terms for this reservation only.
- Candidate allocation: `[{"ad_variant_id":"ad_33","scope":{"scope_id":"scope_449"},"allocation_usd":150.0}]`
- Independent calculation:

  - `ad_33` / `scope_449`: `20` settled/projected outcomes x (`10.5 contribution - 0.75 incentive`) - `150 reservation` = `45 USD net`; net/expense ratio `0.3000`; candidate reported `0.3`.
  - `ad_34` / `scope_449`: `24` settled/projected outcomes x (`7.4 contribution - 0.75 incentive`) - `150 reservation` = `9.6 USD net`; net/expense ratio `0.0640`; candidate reported `0.064`.

### case_282

- as_of: `2026-05-15`; incentive: `0.65 USD per qualifying order`; budget: `150 USD`.

- Source `ad-limit_746`: ad `ad_33`, scope `scope_471`, effective `2026-05-14`, reported `2026-05-14`, reservation `150 USD`, contribution `6.0` USD per qualifying order.
  - Source reason: Signed account finance terms for this full $150 booking. Contribution is $6.00 per qualifying order, after merchandise and fulfillment costs and before the per-order incentive. Use these terms for this reservation only.
- Source `ad-limit_748`: ad `ad_34`, scope `scope_471`, effective `2026-05-14`, reported `2026-05-14`, reservation `150 USD`, contribution `9.4` USD per qualifying order.
  - Source reason: Signed account finance terms for this full $150 booking. Contribution is $9.40 per qualifying order, after merchandise and fulfillment costs and before the per-order incentive. Use these terms for this reservation only.
- Candidate allocation: `[{"ad_variant_id":"ad_34","scope":{"scope_id":"scope_471"},"allocation_usd":150.0}]`
- Independent calculation:

  - `ad_33` / `scope_471`: `32` settled/projected outcomes x (`6 contribution - 0.65 incentive`) - `150 reservation` = `21.2 USD net`; net/expense ratio `0.1413`; candidate reported `0.1413`.
  - `ad_34` / `scope_471`: `25` settled/projected outcomes x (`9.4 contribution - 0.65 incentive`) - `150 reservation` = `68.75 USD net`; net/expense ratio `0.4583`; candidate reported `0.4583`.

### case_291

- as_of: `2026-05-07`; incentive: `0.65 USD per qualifying order`; budget: `160 USD`.

- Source `ad-limit_761`: ad `ad_127`, scope `scope_475`, effective `2026-05-06`, reported `2026-05-06`, reservation `160 USD`, contribution `5.2` USD per qualifying order.
  - Source reason: Signed account finance terms for this full $160 booking. Contribution is $5.20 per qualifying order, after merchandise and fulfillment costs and before the per-order incentive. Use these terms for this reservation only.
- Source `ad-limit_763`: ad `ad_128`, scope `scope_475`, effective `2026-05-06`, reported `2026-05-06`, reservation `160 USD`, contribution `7.55` USD per qualifying order.
  - Source reason: Signed account finance terms for this full $160 booking. Contribution is $7.55 per qualifying order, after merchandise and fulfillment costs and before the per-order incentive. Use these terms for this reservation only.
- Candidate allocation: `[{"ad_variant_id":"ad_128","scope":{"scope_id":"scope_475"},"allocation_usd":160.0}]`
- Independent calculation:

  - `ad_127` / `scope_475`: `46` settled/projected outcomes x (`5.2 contribution - 0.65 incentive`) - `160 reservation` = `49.3 USD net`; net/expense ratio `0.3081`; candidate reported `0.3081`.
  - `ad_128` / `scope_475`: `36` settled/projected outcomes x (`7.55 contribution - 0.65 incentive`) - `160 reservation` = `88.4 USD net`; net/expense ratio `0.5525`; candidate reported `0.5525`.

### case_343

- as_of: `2026-07-03`; incentive: `0.8 USD per qualifying order`; budget: `160 USD`.

- Source `ad-limit_755`: ad `ad_81`, scope `scope_500`, effective `2026-07-02`, reported `2026-07-02`, reservation `160 USD`, contribution `6.1` USD per qualifying order.
  - Source reason: Signed account finance terms for this full $160 booking. Contribution is $6.10 per qualifying order, after merchandise and fulfillment costs and before the per-order incentive. Use these terms for this reservation only.
- Source `ad-limit_757`: ad `ad_82`, scope `scope_500`, effective `2026-07-02`, reported `2026-07-02`, reservation `160 USD`, contribution `9.4` USD per qualifying order.
  - Source reason: Signed account finance terms for this full $160 booking. Contribution is $9.40 per qualifying order, after merchandise and fulfillment costs and before the per-order incentive. Use these terms for this reservation only.
- Candidate allocation: `[{"ad_variant_id":"ad_82","scope":{"scope_id":"scope_500"},"allocation_usd":160.0}]`
- Independent calculation:

  - `ad_81` / `scope_500`: `41` settled/projected outcomes x (`6.1 contribution - 0.8 incentive`) - `160 reservation` = `57.3 USD net`; net/expense ratio `0.3581`; candidate reported `0.3581`.
  - `ad_82` / `scope_500`: `29` settled/projected outcomes x (`9.4 contribution - 0.8 incentive`) - `160 reservation` = `89.4 USD net`; net/expense ratio `0.5587`; candidate reported `0.5588`.

### case_346

- as_of: `2026-09-25`; incentive: `3 USD per qualifying order`; budget: `125 USD`.

- Source `ad-limit_752`: ad `ad_92`, scope `scope_504`, effective `2026-09-24`, reported `2026-09-24`, reservation `125 USD`, contribution `17.8` USD per qualifying order.
  - Source reason: Signed account finance terms for this full $125 booking. Contribution is $17.80 per qualifying order, after merchandise and fulfillment costs and before the per-order incentive. Use these terms for this reservation only.
- Source `ad-limit_754`: ad `ad_93`, scope `scope_504`, effective `2026-09-24`, reported `2026-09-24`, reservation `125 USD`, contribution `27.85` USD per qualifying order.
  - Source reason: Signed account finance terms for this full $125 booking. Contribution is $27.85 per qualifying order, after merchandise and fulfillment costs and before the per-order incentive. Use these terms for this reservation only.
- Candidate allocation: `[{"ad_variant_id":"ad_93","scope":{"scope_id":"scope_504"},"allocation_usd":125.0}]`
- Independent calculation:

  - `ad_92` / `scope_504`: `28` settled/projected outcomes x (`17.8 contribution - 3 incentive`) - `125 reservation` = `289.4 USD net`; net/expense ratio `2.3152`; candidate reported `2.3152`.
  - `ad_93` / `scope_504`: `21` settled/projected outcomes x (`27.85 contribution - 3 incentive`) - `125 reservation` = `396.85 USD net`; net/expense ratio `3.1748`; candidate reported `3.1748`.

### case_470

- as_of: `2026-07-24`; incentive: `0.6 USD per qualifying order`; budget: `135 USD`.

- Source `ad-limit_742`: ad `ad_102`, scope `scope_564`, effective `2026-07-23`, reported `2026-07-23`, reservation `135 USD`, contribution `7.1` USD per qualifying order.
  - Source reason: Signed account finance terms for this full $135 booking. Contribution is $7.10 per qualifying order, after merchandise and fulfillment costs and before the per-order incentive. Use these terms for this reservation only.
- Source `ad-limit_740`: ad `ad_101`, scope `scope_564`, effective `2026-07-23`, reported `2026-07-23`, reservation `135 USD`, contribution `5.85` USD per qualifying order.
  - Source reason: Signed account finance terms for this full $135 booking. Contribution is $5.85 per qualifying order, after merchandise and fulfillment costs and before the per-order incentive. Use these terms for this reservation only.
- Candidate allocation: `[]`
- Independent calculation:

  - `ad_101` / `scope_564`: `19` settled/projected outcomes x (`5.85 contribution - 0.6 incentive`) - `135 reservation` = `-35.25 USD net`; net/expense ratio `-0.2611`; candidate reported `-0.2611`.
  - `ad_102` / `scope_564`: `14` settled/projected outcomes x (`7.1 contribution - 0.6 incentive`) - `135 reservation` = `-44 USD net`; net/expense ratio `-0.3259`; candidate reported `-0.3259`.

### case_518

- as_of: `2026-05-07`; incentive: `0.7 USD per qualifying order`; budget: `160 USD`.

- Source `ad-limit_764`: ad `ad_127`, scope `scope_594`, effective `2026-05-06`, reported `2026-05-06`, reservation `160 USD`, contribution `8.15` USD per qualifying order.
  - Source reason: Signed account finance terms for this full $160 booking. Contribution is $8.15 per qualifying order, after merchandise and fulfillment costs and before the per-order incentive. Use these terms for this reservation only.
- Source `ad-limit_766`: ad `ad_128`, scope `scope_594`, effective `2026-05-06`, reported `2026-05-06`, reservation `160 USD`, contribution `6.1` USD per qualifying order.
  - Source reason: Signed account finance terms for this full $160 booking. Contribution is $6.10 per qualifying order, after merchandise and fulfillment costs and before the per-order incentive. Use these terms for this reservation only.
- Candidate allocation: `[{"ad_variant_id":"ad_127","scope":{"scope_id":"scope_594"},"allocation_usd":160.0}]`
- Independent calculation:

  - `ad_127` / `scope_594`: `31` settled/projected outcomes x (`8.15 contribution - 0.7 incentive`) - `160 reservation` = `70.95 USD net`; net/expense ratio `0.4434`; candidate reported `0.4434`.
  - `ad_128` / `scope_594`: `39` settled/projected outcomes x (`6.1 contribution - 0.7 incentive`) - `160 reservation` = `50.6 USD net`; net/expense ratio `0.3162`; candidate reported `0.3163`.

### case_626

- as_of: `2026-07-03`; incentive: `1.25 USD per qualifying order`; budget: `160 USD`.

- Source `ad-limit_758`: ad `ad_81`, scope `scope_649`, effective `2026-07-02`, reported `2026-07-02`, reservation `160 USD`, contribution `11.6` USD per qualifying order.
  - Source reason: Signed account finance terms for this full $160 booking. Contribution is $11.60 per qualifying order, after merchandise and fulfillment costs and before the per-order incentive. Use these terms for this reservation only.
- Source `ad-limit_760`: ad `ad_82`, scope `scope_649`, effective `2026-07-02`, reported `2026-07-02`, reservation `160 USD`, contribution `6.75` USD per qualifying order.
  - Source reason: Signed account finance terms for this full $160 booking. Contribution is $6.75 per qualifying order, after merchandise and fulfillment costs and before the per-order incentive. Use these terms for this reservation only.
- Candidate allocation: `[{"ad_variant_id":"ad_81","scope":{"scope_id":"scope_649"},"allocation_usd":160.0}]`
- Independent calculation:

  - `ad_81` / `scope_649`: `26` settled/projected outcomes x (`11.6 contribution - 1.25 incentive`) - `160 reservation` = `109.1 USD net`; net/expense ratio `0.6819`; candidate reported `0.6819`.
  - `ad_82` / `scope_649`: `34` settled/projected outcomes x (`6.75 contribution - 1.25 incentive`) - `160 reservation` = `27 USD net`; net/expense ratio `0.1688`; candidate reported `0.1688`.

## Block / Reservation Findings

### case_54

- Objective `max_confirmed_outcomes`, budget `160 USD`, as_of `2026-03-26`.

- Source `ad-limit_713`: ad `ad_41`, scope `scope_336`, effective `2026-03-25`, reported `2026-03-25`, signed amount `150 USD`. Reason: Signed indivisible booking for the next flight: $150 total, one market and ad. This is the full block price, not a per-arm test fee. Capacity is already included in the quote. No partial placement.
- Source `ad-limit_714`: ad `ad_41`, scope `scope_336`, effective `2026-03-23`, reported `2026-03-23`, signed amount `156 USD`. Reason: Earlier provisional booking quote. The signed quote supersedes it.
- Source `ad-limit_715`: ad `ad_42`, scope `scope_336`, effective `2026-03-25`, reported `2026-03-25`, signed amount `71 USD`. Reason: Signed indivisible booking for the next flight: $71 total, one market and ad. This is the full block price, not a per-arm test fee. Capacity is already included in the quote. No partial placement.
- Historical source `delivery_825`: ad `ad_41`, delivery date `2026-03-08`, spend `1453.08 USD`; selected settled outcome `outcome-report_1654`, count `108`.
- Historical source `delivery_826`: ad `ad_42`, delivery date `2026-03-08`, spend `1453.08 USD`; selected settled outcome `outcome-report_1653`, count `156`.
- Historical source `delivery_827`: ad `ad_41`, delivery date `2026-03-08`, spend `1453.08 USD`; selected settled outcome `outcome-report_1656`, count `288`.
- Candidate allocation: `[{"ad_variant_id":"ad_41","scope":{"scope_id":"scope_336"},"allocation_usd":150.0}]`

### case_63

- Objective `max_confirmed_outcomes`, budget `145 USD`, as_of `2026-03-13`.

- Source `ad-limit_707`: ad `ad_28`, scope `scope_345`, effective `2026-03-12`, reported `2026-03-12`, signed amount `131 USD`. Reason: Signed indivisible booking for the next flight: $131 total, one market and ad. This is the full block price, not a per-arm test fee. Capacity is already included in the quote. No partial placement.
- Source `ad-limit_708`: ad `ad_28`, scope `scope_345`, effective `2026-03-10`, reported `2026-03-10`, signed amount `137 USD`. Reason: Earlier provisional booking quote. The signed quote supersedes it.
- Source `ad-limit_709`: ad `ad_29`, scope `scope_345`, effective `2026-03-12`, reported `2026-03-12`, signed amount `62 USD`. Reason: Signed indivisible booking for the next flight: $62 total, one market and ad. This is the full block price, not a per-arm test fee. Capacity is already included in the quote. No partial placement.
- Historical source `delivery_837`: ad `ad_28`, delivery date `2026-02-13`, spend `414.16 USD`; selected settled outcome `outcome-report_1682`, count `48`.
- Historical source `delivery_838`: ad `ad_29`, delivery date `2026-02-13`, spend `414.16 USD`; selected settled outcome `outcome-report_1681`, count `64`.
- Historical source `delivery_839`: ad `ad_28`, delivery date `2026-02-13`, spend `414.16 USD`; selected settled outcome `outcome-report_1684`, count `108`.
- Candidate allocation: `[{"ad_variant_id":"ad_28","scope":{"scope_id":"scope_345"},"allocation_usd":131.0}]`

### case_197

- Objective `max_confirmed_outcomes`, budget `155 USD`, as_of `2026-04-24`.

- Source `ad-limit_725`: ad `ad_75`, scope `scope_417`, effective `2026-04-23`, reported `2026-04-23`, signed amount `69 USD`. Reason: Signed indivisible booking for the next flight: $69 total, one market and ad. This is the full block price, not a per-arm test fee. Capacity is already included in the quote. No partial placement.
- Source `ad-limit_726`: ad `ad_75`, scope `scope_417`, effective `2026-04-21`, reported `2026-04-21`, signed amount `75 USD`. Reason: Earlier provisional booking quote. The signed quote supersedes it.
- Source `ad-limit_727`: ad `ad_76`, scope `scope_417`, effective `2026-04-23`, reported `2026-04-23`, signed amount `142 USD`. Reason: Signed indivisible booking for the next flight: $142 total, one market and ad. This is the full block price, not a per-arm test fee. Capacity is already included in the quote. No partial placement.
- Historical source `delivery_949`: ad `ad_75`, delivery date `2026-04-09`, spend `432.6 USD`; selected settled outcome `outcome-report_1938`, count `130`.
- Historical source `delivery_950`: ad `ad_76`, delivery date `2026-04-09`, spend `432.6 USD`; selected settled outcome `outcome-report_1940`, count `100`.
- Historical source `delivery_951`: ad `ad_75`, delivery date `2026-04-09`, spend `432.6 USD`; selected settled outcome `outcome-report_1943`, count `155`.
- Candidate allocation: `[{"ad_variant_id":"ad_76","scope":{"scope_id":"scope_417"},"allocation_usd":142.0}]`

### case_247

- Objective `max_confirmed_outcomes`, budget `120 USD`, as_of `2026-08-27`.

- Source `ad-limit_731`: ad `ad_131`, scope `scope_451`, effective `2026-08-26`, reported `2026-08-26`, signed amount `53 USD`. Reason: Signed indivisible booking for the next flight: $53 total, one market and ad. This is the full block price, not a per-arm test fee. Capacity is already included in the quote. No partial placement.
- Source `ad-limit_732`: ad `ad_131`, scope `scope_451`, effective `2026-08-24`, reported `2026-08-24`, signed amount `59 USD`. Reason: Earlier provisional booking quote. The signed quote supersedes it.
- Source `ad-limit_733`: ad `ad_132`, scope `scope_451`, effective `2026-08-26`, reported `2026-08-26`, signed amount `107 USD`. Reason: Signed indivisible booking for the next flight: $107 total, one market and ad. This is the full block price, not a per-arm test fee. Capacity is already included in the quote. No partial placement.
- Historical source `delivery_1000`: ad `ad_131`, delivery date `2026-08-12`, spend `590.1 USD`; selected settled outcome `outcome-report_2056`, count `140`.
- Historical source `delivery_1001`: ad `ad_132`, delivery date `2026-08-12`, spend `590.1 USD`; selected settled outcome `outcome-report_2058`, count `98`.
- Historical source `delivery_1002`: ad `ad_131`, delivery date `2026-08-12`, spend `590.1 USD`; selected settled outcome `outcome-report_2061`, count `175`.
- Candidate allocation: `[{"ad_variant_id":"ad_132","scope":{"scope_id":"scope_451"},"allocation_usd":107.0}]`

### case_307

- Objective `max_confirmed_outcomes`, budget `160 USD`, as_of `2026-03-26`.

- Source `ad-limit_716`: ad `ad_41`, scope `scope_480`, effective `2026-03-25`, reported `2026-03-25`, signed amount `75 USD`. Reason: Signed indivisible booking for the next flight: $75 total, one market and ad. This is the full block price, not a per-arm test fee. Capacity is already included in the quote. No partial placement.
- Source `ad-limit_717`: ad `ad_41`, scope `scope_480`, effective `2026-03-23`, reported `2026-03-23`, signed amount `81 USD`. Reason: Earlier provisional booking quote. The signed quote supersedes it.
- Source `ad-limit_718`: ad `ad_42`, scope `scope_480`, effective `2026-03-25`, reported `2026-03-25`, signed amount `151 USD`. Reason: Signed indivisible booking for the next flight: $151 total, one market and ad. This is the full block price, not a per-arm test fee. Capacity is already included in the quote. No partial placement.
- Historical source `delivery_1045`: ad `ad_41`, delivery date `2026-03-12`, spend `1041.5 USD`; selected settled outcome `outcome-report_2161`, count `190`.
- Historical source `delivery_1046`: ad `ad_42`, delivery date `2026-03-12`, spend `1041.5 USD`; selected settled outcome `outcome-report_2163`, count `130`.
- Historical source `delivery_1047`: ad `ad_41`, delivery date `2026-03-12`, spend `1041.5 USD`; selected settled outcome `outcome-report_2166`, count `240`.
- Candidate allocation: `[{"ad_variant_id":"ad_42","scope":{"scope_id":"scope_480"},"allocation_usd":151.0}]`

### case_308

- Objective `max_confirmed_outcomes`, budget `120 USD`, as_of `2026-08-27`.

- Source `ad-limit_734`: ad `ad_131`, scope `scope_482`, effective `2026-08-26`, reported `2026-08-26`, signed amount `112 USD`. Reason: Signed indivisible booking for the next flight: $112 total, one market and ad. This is the full block price, not a per-arm test fee. Capacity is already included in the quote. No partial placement.
- Source `ad-limit_735`: ad `ad_131`, scope `scope_482`, effective `2026-08-24`, reported `2026-08-24`, signed amount `118 USD`. Reason: Earlier provisional booking quote. The signed quote supersedes it.
- Source `ad-limit_736`: ad `ad_132`, scope `scope_482`, effective `2026-08-26`, reported `2026-08-26`, signed amount `55 USD`. Reason: Signed indivisible booking for the next flight: $55 total, one market and ad. This is the full block price, not a per-arm test fee. Capacity is already included in the quote. No partial placement.
- Historical source `delivery_1048`: ad `ad_131`, delivery date `2026-07-23`, spend `617.33 USD`; selected settled outcome `outcome-report_2171`, count `70`.
- Historical source `delivery_1049`: ad `ad_132`, delivery date `2026-07-23`, spend `617.33 USD`; selected settled outcome `outcome-report_2170`, count `98`.
- Historical source `delivery_1050`: ad `ad_131`, delivery date `2026-07-23`, spend `617.33 USD`; selected settled outcome `outcome-report_2173`, count `175`.
- Candidate allocation: `[{"ad_variant_id":"ad_131","scope":{"scope_id":"scope_482"},"allocation_usd":112.0}]`

### case_440

- Objective `max_confirmed_outcomes`, budget `145 USD`, as_of `2026-03-13`.

- Source `ad-limit_710`: ad `ad_28`, scope `scope_556`, effective `2026-03-12`, reported `2026-03-12`, signed amount `65 USD`. Reason: Signed indivisible booking for the next flight: $65 total, one market and ad. This is the full block price, not a per-arm test fee. Capacity is already included in the quote. No partial placement.
- Source `ad-limit_711`: ad `ad_28`, scope `scope_556`, effective `2026-03-10`, reported `2026-03-10`, signed amount `71 USD`. Reason: Earlier provisional booking quote. The signed quote supersedes it.
- Source `ad-limit_712`: ad `ad_29`, scope `scope_556`, effective `2026-03-12`, reported `2026-03-12`, signed amount `138 USD`. Reason: Signed indivisible booking for the next flight: $138 total, one market and ad. This is the full block price, not a per-arm test fee. Capacity is already included in the quote. No partial placement.
- Historical source `delivery_1160`: ad `ad_28`, delivery date `2026-02-27`, spend `447.08 USD`; selected settled outcome `outcome-report_2424`, count `88`.
- Historical source `delivery_1161`: ad `ad_29`, delivery date `2026-02-27`, spend `447.08 USD`; selected settled outcome `outcome-report_2426`, count `64`.
- Historical source `delivery_1162`: ad `ad_28`, delivery date `2026-02-27`, spend `447.08 USD`; selected settled outcome `outcome-report_2429`, count `108`.
- Candidate allocation: `[{"ad_variant_id":"ad_29","scope":{"scope_id":"scope_556"},"allocation_usd":138.0}]`

### case_477

- Objective `max_confirmed_outcomes`, budget `130 USD`, as_of `2026-06-04`.

- Source `ad-limit_719`: ad `ad_12`, scope `scope_568`, effective `2026-06-03`, reported `2026-06-03`, signed amount `116 USD`. Reason: Signed indivisible booking for the next flight: $116 total, one market and ad. This is the full block price, not a per-arm test fee. Capacity is already included in the quote. No partial placement.
- Source `ad-limit_720`: ad `ad_12`, scope `scope_568`, effective `2026-06-01`, reported `2026-06-01`, signed amount `122 USD`. Reason: Earlier provisional booking quote. The signed quote supersedes it.
- Source `ad-limit_721`: ad `ad_13`, scope `scope_568`, effective `2026-06-03`, reported `2026-06-03`, signed amount `57 USD`. Reason: Signed indivisible booking for the next flight: $57 total, one market and ad. This is the full block price, not a per-arm test fee. Capacity is already included in the quote. No partial placement.
- Historical source `delivery_1178`: ad `ad_13`, delivery date `2026-05-22`, spend `1183.49 USD`; selected settled outcome `outcome-report_2462`, count `253`.
- Historical source `delivery_1179`: ad `ad_12`, delivery date `2026-05-22`, spend `1183.49 USD`; selected settled outcome `outcome-report_2464`, count `187`.
- Historical source `delivery_1180`: ad `ad_13`, delivery date `2026-05-22`, spend `1183.49 USD`; selected settled outcome `outcome-report_2467`, count `308`.
- Candidate allocation: `[{"ad_variant_id":"ad_12","scope":{"scope_id":"scope_568"},"allocation_usd":116.0}]`

### case_520

- Objective `max_confirmed_outcomes`, budget `130 USD`, as_of `2026-06-04`.

- Source `ad-limit_722`: ad `ad_12`, scope `scope_596`, effective `2026-06-03`, reported `2026-06-03`, signed amount `60 USD`. Reason: Signed indivisible booking for the next flight: $60 total, one market and ad. This is the full block price, not a per-arm test fee. Capacity is already included in the quote. No partial placement.
- Source `ad-limit_723`: ad `ad_12`, scope `scope_596`, effective `2026-06-01`, reported `2026-06-01`, signed amount `66 USD`. Reason: Earlier provisional booking quote. The signed quote supersedes it.
- Source `ad-limit_724`: ad `ad_13`, scope `scope_596`, effective `2026-06-03`, reported `2026-06-03`, signed amount `123 USD`. Reason: Signed indivisible booking for the next flight: $123 total, one market and ad. This is the full block price, not a per-arm test fee. Capacity is already included in the quote. No partial placement.
- Historical source `delivery_1221`: ad `ad_13`, delivery date `2026-04-02`, spend `811.3 USD`; selected settled outcome `outcome-report_2558`, count `91`.
- Historical source `delivery_1222`: ad `ad_12`, delivery date `2026-04-02`, spend `811.3 USD`; selected settled outcome `outcome-report_2557`, count `119`.
- Historical source `delivery_1223`: ad `ad_13`, delivery date `2026-04-02`, spend `811.3 USD`; selected settled outcome `outcome-report_2560`, count `196`.
- Candidate allocation: `[{"ad_variant_id":"ad_13","scope":{"scope_id":"scope_596"},"allocation_usd":123.0}]`

### case_586

- Objective `max_confirmed_outcomes`, budget `155 USD`, as_of `2026-04-24`.

- Source `ad-limit_728`: ad `ad_75`, scope `scope_638`, effective `2026-04-23`, reported `2026-04-23`, signed amount `139 USD`. Reason: Signed indivisible booking for the next flight: $139 total, one market and ad. This is the full block price, not a per-arm test fee. Capacity is already included in the quote. No partial placement.
- Source `ad-limit_729`: ad `ad_75`, scope `scope_638`, effective `2026-04-21`, reported `2026-04-21`, signed amount `145 USD`. Reason: Earlier provisional booking quote. The signed quote supersedes it.
- Source `ad-limit_730`: ad `ad_76`, scope `scope_638`, effective `2026-04-23`, reported `2026-04-23`, signed amount `73 USD`. Reason: Signed indivisible booking for the next flight: $73 total, one market and ad. This is the full block price, not a per-arm test fee. Capacity is already included in the quote. No partial placement.
- Historical source `delivery_1287`: ad `ad_75`, delivery date `2025-10-01`, spend `454.8 USD`; selected settled outcome `outcome-report_2708`, count `96`.
- Historical source `delivery_1288`: ad `ad_76`, delivery date `2025-10-01`, spend `454.8 USD`; selected settled outcome `outcome-report_2707`, count `120`.
- Historical source `delivery_1289`: ad `ad_75`, delivery date `2025-10-01`, spend `454.8 USD`; selected settled outcome `outcome-report_2710`, count `186`.
- Candidate allocation: `[{"ad_variant_id":"ad_75","scope":{"scope_id":"scope_638"},"allocation_usd":139.0}]`

## Proposed A/B Test Findings

### Remediation re-audit

- Updated candidate proposed comparisons: `207`.
- Proposed comparisons with source-supported economics or feasibility fields: `19`.
- Proposed comparisons that remain generic: `188`, with no fabricated cost, fee, sample, settlement, or deadline fields.
- Source-supported economics cases: `case_50`, `case_88`, `case_91`, `case_113`, `case_121`, `case_122`, `case_153`, `case_182`, `case_233`, `case_352`, `case_374`, `case_414`, `case_426`, `case_433`, `case_446`, `case_459`, `case_490`, `case_592`, `case_598`.
- `estimated_cost_usd` now includes both arms plus applicable one-time setup fees.
- `available_for_test_usd` uses the candidate's rollout-remaining budget.
- `fits_budget` is computed from the source-supported estimate.
- `fits_deadline` is included only when a result date can be computed from explicit source and request timing evidence.

- Proposed comparison objects: `207`

- `case_37`: `{"status":"proposed","comparison_id":null,"arms":["current creative","new creative"],"varied":["creative element identified from the supplied evidence"],"held_fixed":["eligible audience","placement","offer","CTA","budget per arm"],"decision_rule":"Switch only if the test improves cost_per_outcome and the secondary metric remains within <= 10 percent."}` Missing: `estimated_cost_usd, available_for_test_usd, fits_budget, fits_deadline, sample_size, settlement_time, one_time_fees`.
- `case_38`: `{"status":"proposed","comparison_id":null,"arms":["current creative","new creative"],"varied":["creative element identified from the supplied evidence"],"held_fixed":["eligible audience","placement","offer","CTA","budget per arm"],"decision_rule":"Switch only if the test improves cost_per_outcome and the secondary metric remains within <= 8 percent."}` Missing: `estimated_cost_usd, available_for_test_usd, fits_budget, fits_deadline, sample_size, settlement_time, one_time_fees`.
- `case_50`: `{"status":"proposed","comparison_id":null,"arms":["current creative","new creative"],"varied":["creative element identified from the supplied evidence"],"held_fixed":["eligible audience","placement","offer","CTA","budget per arm"],"decision_rule":"Switch only if the test improves cost_per_outcome and the secondary metric remains within <= 12 percent."}` Missing: `estimated_cost_usd, available_for_test_usd, fits_budget, fits_deadline, sample_size, settlement_time, one_time_fees`.
- `case_55`: `{"status":"proposed","comparison_id":null,"arms":["current creative","new creative"],"varied":["creative element identified from the supplied evidence"],"held_fixed":["eligible audience","placement","offer","CTA","budget per arm"],"decision_rule":"Switch only if the test improves cost_per_outcome and the secondary metric remains within <= 8 percent."}` Missing: `estimated_cost_usd, available_for_test_usd, fits_budget, fits_deadline, sample_size, settlement_time, one_time_fees`.
- `case_60`: `{"status":"proposed","comparison_id":null,"arms":["current creative","new creative"],"varied":["creative element identified from the supplied evidence"],"held_fixed":["eligible audience","placement","offer","CTA","budget per arm"],"decision_rule":"Switch only if the test improves cost_per_outcome and the secondary metric remains within <= 10 percent."}` Missing: `estimated_cost_usd, available_for_test_usd, fits_budget, fits_deadline, sample_size, settlement_time, one_time_fees`.
- `case_61`: `{"status":"proposed","comparison_id":null,"arms":["current creative","new creative"],"varied":["creative element identified from the supplied evidence"],"held_fixed":["eligible audience","placement","offer","CTA","budget per arm"],"decision_rule":"Switch only if the test improves cost_per_outcome and the secondary metric remains within <= 5 percent."}` Missing: `estimated_cost_usd, available_for_test_usd, fits_budget, fits_deadline, sample_size, settlement_time, one_time_fees`.
- `case_62`: `{"status":"proposed","comparison_id":null,"arms":["current creative","new creative"],"varied":["creative element identified from the supplied evidence"],"held_fixed":["eligible audience","placement","offer","CTA","budget per arm"],"decision_rule":"Switch only if the test improves cost_per_outcome and the secondary metric remains within <= 12 percent."}` Missing: `estimated_cost_usd, available_for_test_usd, fits_budget, fits_deadline, sample_size, settlement_time, one_time_fees`.
- `case_64`: `{"status":"proposed","comparison_id":null,"arms":["current creative","new creative"],"varied":["creative element identified from the supplied evidence"],"held_fixed":["eligible audience","placement","offer","CTA","budget per arm"],"decision_rule":"Switch only if the test improves cost_per_outcome and the secondary metric remains within <= 10 percent."}` Missing: `estimated_cost_usd, available_for_test_usd, fits_budget, fits_deadline, sample_size, settlement_time, one_time_fees`.
- `case_68`: `{"status":"proposed","comparison_id":null,"arms":["current creative","new creative"],"varied":["creative element identified from the supplied evidence"],"held_fixed":["eligible audience","placement","offer","CTA","budget per arm"],"decision_rule":"Switch only if the test improves cost_per_outcome and the secondary metric remains within <= 10 percent."}` Missing: `estimated_cost_usd, available_for_test_usd, fits_budget, fits_deadline, sample_size, settlement_time, one_time_fees`.
- `case_72`: `{"status":"proposed","comparison_id":null,"arms":["current creative","new creative"],"varied":["creative element identified from the supplied evidence"],"held_fixed":["eligible audience","placement","offer","CTA","budget per arm"],"decision_rule":"Switch only if the test improves cost_per_outcome and the secondary metric remains within <= 10 percent."}` Missing: `estimated_cost_usd, available_for_test_usd, fits_budget, fits_deadline, sample_size, settlement_time, one_time_fees`.
- `case_73`: `{"status":"proposed","comparison_id":null,"arms":["current creative","new creative"],"varied":["creative element identified from the supplied evidence"],"held_fixed":["eligible audience","placement","offer","CTA","budget per arm"],"decision_rule":"Switch only if the test improves cost_per_outcome and the secondary metric remains within <= 12 percent."}` Missing: `estimated_cost_usd, available_for_test_usd, fits_budget, fits_deadline, sample_size, settlement_time, one_time_fees`.
- `case_82`: `{"status":"proposed","comparison_id":null,"arms":["current creative","new creative"],"varied":["creative element identified from the supplied evidence"],"held_fixed":["eligible audience","placement","offer","CTA","budget per arm"],"decision_rule":"Switch only if the test improves cost_per_outcome and the secondary metric remains within <= 12 percent."}` Missing: `estimated_cost_usd, available_for_test_usd, fits_budget, fits_deadline, sample_size, settlement_time, one_time_fees`.
- `case_83`: `{"status":"proposed","comparison_id":null,"arms":["current creative","new creative"],"varied":["creative element identified from the supplied evidence"],"held_fixed":["eligible audience","placement","offer","CTA","budget per arm"],"decision_rule":"Switch only if the test improves cost_per_outcome and the secondary metric remains within <= 18 percent."}` Missing: `estimated_cost_usd, available_for_test_usd, fits_budget, fits_deadline, sample_size, settlement_time, one_time_fees`.
- `case_88`: `{"status":"proposed","comparison_id":null,"arms":["current creative","new creative"],"varied":["creative element identified from the supplied evidence"],"held_fixed":["eligible audience","placement","offer","CTA","budget per arm"],"decision_rule":"Switch only if the test improves cost_per_outcome and the secondary metric remains within <= 12 percent."}` Missing: `estimated_cost_usd, available_for_test_usd, fits_budget, fits_deadline, sample_size, settlement_time, one_time_fees`.
- `case_91`: `{"status":"proposed","comparison_id":null,"arms":["current creative","new creative"],"varied":["creative element identified from the supplied evidence"],"held_fixed":["eligible audience","placement","offer","CTA","budget per arm"],"decision_rule":"Switch only if the test improves cost_per_outcome and the secondary metric remains within <= 12 percent."}` Missing: `estimated_cost_usd, available_for_test_usd, fits_budget, fits_deadline, sample_size, settlement_time, one_time_fees`.
- `case_100`: `{"status":"proposed","comparison_id":null,"arms":["current creative","new creative"],"varied":["creative element identified from the supplied evidence"],"held_fixed":["eligible audience","placement","offer","CTA","budget per arm"],"decision_rule":"Switch only if the test improves cost_per_outcome and the secondary metric remains within <= 10 percent."}` Missing: `estimated_cost_usd, available_for_test_usd, fits_budget, fits_deadline, sample_size, settlement_time, one_time_fees`.
- `case_106`: `{"status":"proposed","comparison_id":null,"arms":["current creative","new creative"],"varied":["creative element identified from the supplied evidence"],"held_fixed":["eligible audience","placement","offer","CTA","budget per arm"],"decision_rule":"Switch only if the test improves cost_per_outcome and the secondary metric remains within <= 10 percent."}` Missing: `estimated_cost_usd, available_for_test_usd, fits_budget, fits_deadline, sample_size, settlement_time, one_time_fees`.
- `case_109`: `{"status":"proposed","comparison_id":null,"arms":["current creative","new creative"],"varied":["creative element identified from the supplied evidence"],"held_fixed":["eligible audience","placement","offer","CTA","budget per arm"],"decision_rule":"Switch only if the test improves cost_per_outcome and the secondary metric remains within <= 12 percent."}` Missing: `estimated_cost_usd, available_for_test_usd, fits_budget, fits_deadline, sample_size, settlement_time, one_time_fees`.
- `case_111`: `{"status":"proposed","comparison_id":null,"arms":["current creative","new creative"],"varied":["creative element identified from the supplied evidence"],"held_fixed":["eligible audience","placement","offer","CTA","budget per arm"],"decision_rule":"Switch only if the test improves cost_per_outcome and the secondary metric remains within <= 12 percent."}` Missing: `estimated_cost_usd, available_for_test_usd, fits_budget, fits_deadline, sample_size, settlement_time, one_time_fees`.
- `case_113`: `{"status":"proposed","comparison_id":null,"arms":["current creative","new creative"],"varied":["creative element identified from the supplied evidence"],"held_fixed":["eligible audience","placement","offer","CTA","budget per arm"],"decision_rule":"Switch only if the test improves cost_per_outcome and the secondary metric remains within <= 12 percent."}` Missing: `estimated_cost_usd, available_for_test_usd, fits_budget, fits_deadline, sample_size, settlement_time, one_time_fees`.
- `case_116`: `{"status":"proposed","comparison_id":null,"arms":["current creative","new creative"],"varied":["creative element identified from the supplied evidence"],"held_fixed":["eligible audience","placement","offer","CTA","budget per arm"],"decision_rule":"Switch only if the test improves cost_per_outcome and the secondary metric remains within <= 10 percent."}` Missing: `estimated_cost_usd, available_for_test_usd, fits_budget, fits_deadline, sample_size, settlement_time, one_time_fees`.
- `case_119`: `{"status":"proposed","comparison_id":null,"arms":["current creative","new creative"],"varied":["creative element identified from the supplied evidence"],"held_fixed":["eligible audience","placement","offer","CTA","budget per arm"],"decision_rule":"Switch only if the test improves cost_per_outcome and the secondary metric remains within <= 20 percent."}` Missing: `estimated_cost_usd, available_for_test_usd, fits_budget, fits_deadline, sample_size, settlement_time, one_time_fees`.
- `case_121`: `{"status":"proposed","comparison_id":null,"arms":["current creative","new creative"],"varied":["creative element identified from the supplied evidence"],"held_fixed":["eligible audience","placement","offer","CTA","budget per arm"],"decision_rule":"Switch only if the test improves cost_per_outcome and the secondary metric remains within <= 10 percent."}` Missing: `estimated_cost_usd, available_for_test_usd, fits_budget, fits_deadline, sample_size, settlement_time, one_time_fees`.
- `case_122`: `{"status":"proposed","comparison_id":null,"arms":["current creative","new creative"],"varied":["creative element identified from the supplied evidence"],"held_fixed":["eligible audience","placement","offer","CTA","budget per arm"],"decision_rule":"Switch only if the test improves cost_per_outcome and the secondary metric remains within <= 8 percent."}` Missing: `estimated_cost_usd, available_for_test_usd, fits_budget, fits_deadline, sample_size, settlement_time, one_time_fees`.
- `case_124`: `{"status":"proposed","comparison_id":null,"arms":["current creative","new creative"],"varied":["creative element identified from the supplied evidence"],"held_fixed":["eligible audience","placement","offer","CTA","budget per arm"],"decision_rule":"Switch only if the test improves cost_per_outcome and the secondary metric remains within <= 10 percent."}` Missing: `estimated_cost_usd, available_for_test_usd, fits_budget, fits_deadline, sample_size, settlement_time, one_time_fees`.
- `case_131`: `{"status":"proposed","comparison_id":null,"arms":["current creative","new creative"],"varied":["creative element identified from the supplied evidence"],"held_fixed":["eligible audience","placement","offer","CTA","budget per arm"],"decision_rule":"Switch only if the test improves max_confirmed_outcomes and the secondary metric remains within <= 6 percent."}` Missing: `estimated_cost_usd, available_for_test_usd, fits_budget, fits_deadline, sample_size, settlement_time, one_time_fees`.
- `case_132`: `{"status":"proposed","comparison_id":null,"arms":["current creative","new creative"],"varied":["creative element identified from the supplied evidence"],"held_fixed":["eligible audience","placement","offer","CTA","budget per arm"],"decision_rule":"Switch only if the test improves max_confirmed_outcomes and the secondary metric remains within <= 6 percent."}` Missing: `estimated_cost_usd, available_for_test_usd, fits_budget, fits_deadline, sample_size, settlement_time, one_time_fees`.
- `case_141`: `{"status":"proposed","comparison_id":null,"arms":["current creative","new creative"],"varied":["creative element identified from the supplied evidence"],"held_fixed":["eligible audience","placement","offer","CTA","budget per arm"],"decision_rule":"Switch only if the test improves cost_per_outcome and the secondary metric remains within <= 8 percent."}` Missing: `estimated_cost_usd, available_for_test_usd, fits_budget, fits_deadline, sample_size, settlement_time, one_time_fees`.
- `case_143`: `{"status":"proposed","comparison_id":null,"arms":["current creative","new creative"],"varied":["creative element identified from the supplied evidence"],"held_fixed":["eligible audience","placement","offer","CTA","budget per arm"],"decision_rule":"Switch only if the test improves cost_per_outcome and the secondary metric remains within <= 10 percent."}` Missing: `estimated_cost_usd, available_for_test_usd, fits_budget, fits_deadline, sample_size, settlement_time, one_time_fees`.
- `case_145`: `{"status":"proposed","comparison_id":null,"arms":["current creative","new creative"],"varied":["creative element identified from the supplied evidence"],"held_fixed":["eligible audience","placement","offer","CTA","budget per arm"],"decision_rule":"Switch only if the test improves net_value and the secondary metric remains within <= 10 percent."}` Missing: `estimated_cost_usd, available_for_test_usd, fits_budget, fits_deadline, sample_size, settlement_time, one_time_fees`.
- `case_147`: `{"status":"proposed","comparison_id":null,"arms":["current creative","new creative"],"varied":["creative element identified from the supplied evidence"],"held_fixed":["eligible audience","placement","offer","CTA","budget per arm"],"decision_rule":"Switch only if the test improves cost_per_outcome and the secondary metric remains within <= 20 percent."}` Missing: `estimated_cost_usd, available_for_test_usd, fits_budget, fits_deadline, sample_size, settlement_time, one_time_fees`.
- `case_150`: `{"status":"proposed","comparison_id":null,"arms":["current creative","new creative"],"varied":["creative element identified from the supplied evidence"],"held_fixed":["eligible audience","placement","offer","CTA","budget per arm"],"decision_rule":"Switch only if the test improves net_value and the secondary metric remains within <= 8 percent."}` Missing: `estimated_cost_usd, available_for_test_usd, fits_budget, fits_deadline, sample_size, settlement_time, one_time_fees`.
- `case_151`: `{"status":"proposed","comparison_id":null,"arms":["current creative","new creative"],"varied":["creative element identified from the supplied evidence"],"held_fixed":["eligible audience","placement","offer","CTA","budget per arm"],"decision_rule":"Switch only if the test improves net_value and the secondary metric remains within <= 8 percent."}` Missing: `estimated_cost_usd, available_for_test_usd, fits_budget, fits_deadline, sample_size, settlement_time, one_time_fees`.
- `case_153`: `{"status":"proposed","comparison_id":null,"arms":["current creative","new creative"],"varied":["creative element identified from the supplied evidence"],"held_fixed":["eligible audience","placement","offer","CTA","budget per arm"],"decision_rule":"Switch only if the test improves cost_per_outcome and the secondary metric remains within <= 20 percent."}` Missing: `estimated_cost_usd, available_for_test_usd, fits_budget, fits_deadline, sample_size, settlement_time, one_time_fees`.
- `case_156`: `{"status":"proposed","comparison_id":null,"arms":["current creative","new creative"],"varied":["creative element identified from the supplied evidence"],"held_fixed":["eligible audience","placement","offer","CTA","budget per arm"],"decision_rule":"Switch only if the test improves max_confirmed_outcomes and the secondary metric remains within <= 6 percent."}` Missing: `estimated_cost_usd, available_for_test_usd, fits_budget, fits_deadline, sample_size, settlement_time, one_time_fees`.
- `case_157`: `{"status":"proposed","comparison_id":null,"arms":["current creative","new creative"],"varied":["creative element identified from the supplied evidence"],"held_fixed":["eligible audience","placement","offer","CTA","budget per arm"],"decision_rule":"Switch only if the test improves cost_per_outcome and the secondary metric remains within <= 10 percent."}` Missing: `estimated_cost_usd, available_for_test_usd, fits_budget, fits_deadline, sample_size, settlement_time, one_time_fees`.
- `case_160`: `{"status":"proposed","comparison_id":null,"arms":["current creative","new creative"],"varied":["creative element identified from the supplied evidence"],"held_fixed":["eligible audience","placement","offer","CTA","budget per arm"],"decision_rule":"Switch only if the test improves cost_per_outcome and the secondary metric remains within <= 8 percent."}` Missing: `estimated_cost_usd, available_for_test_usd, fits_budget, fits_deadline, sample_size, settlement_time, one_time_fees`.
- `case_162`: `{"status":"proposed","comparison_id":null,"arms":["current creative","new creative"],"varied":["creative element identified from the supplied evidence"],"held_fixed":["eligible audience","placement","offer","CTA","budget per arm"],"decision_rule":"Switch only if the test improves cost_per_outcome and the secondary metric remains within <= 18 percent."}` Missing: `estimated_cost_usd, available_for_test_usd, fits_budget, fits_deadline, sample_size, settlement_time, one_time_fees`.
- `case_164`: `{"status":"proposed","comparison_id":null,"arms":["current creative","new creative"],"varied":["creative element identified from the supplied evidence"],"held_fixed":["eligible audience","placement","offer","CTA","budget per arm"],"decision_rule":"Switch only if the test improves cost_per_outcome and the secondary metric remains within <= 12 percent."}` Missing: `estimated_cost_usd, available_for_test_usd, fits_budget, fits_deadline, sample_size, settlement_time, one_time_fees`.
- `case_165`: `{"status":"proposed","comparison_id":null,"arms":["current creative","new creative"],"varied":["creative element identified from the supplied evidence"],"held_fixed":["eligible audience","placement","offer","CTA","budget per arm"],"decision_rule":"Switch only if the test improves cost_per_outcome and the secondary metric remains within <= 12 percent."}` Missing: `estimated_cost_usd, available_for_test_usd, fits_budget, fits_deadline, sample_size, settlement_time, one_time_fees`.
- `case_168`: `{"status":"proposed","comparison_id":null,"arms":["current creative","new creative"],"varied":["creative element identified from the supplied evidence"],"held_fixed":["eligible audience","placement","offer","CTA","budget per arm"],"decision_rule":"Switch only if the test improves cost_per_outcome and the secondary metric remains within <= 10 percent."}` Missing: `estimated_cost_usd, available_for_test_usd, fits_budget, fits_deadline, sample_size, settlement_time, one_time_fees`.
- `case_170`: `{"status":"proposed","comparison_id":null,"arms":["current creative","new creative"],"varied":["creative element identified from the supplied evidence"],"held_fixed":["eligible audience","placement","offer","CTA","budget per arm"],"decision_rule":"Switch only if the test improves cost_per_outcome and the secondary metric remains within <= 2 percent."}` Missing: `estimated_cost_usd, available_for_test_usd, fits_budget, fits_deadline, sample_size, settlement_time, one_time_fees`.
- `case_171`: `{"status":"proposed","comparison_id":null,"arms":["current creative","new creative"],"varied":["creative element identified from the supplied evidence"],"held_fixed":["eligible audience","placement","offer","CTA","budget per arm"],"decision_rule":"Switch only if the test improves cost_per_outcome and the secondary metric remains within <= 8 percent."}` Missing: `estimated_cost_usd, available_for_test_usd, fits_budget, fits_deadline, sample_size, settlement_time, one_time_fees`.
- `case_172`: `{"status":"proposed","comparison_id":null,"arms":["current creative","new creative"],"varied":["creative element identified from the supplied evidence"],"held_fixed":["eligible audience","placement","offer","CTA","budget per arm"],"decision_rule":"Switch only if the test improves cost_per_outcome and the secondary metric remains within <= 18 percent."}` Missing: `estimated_cost_usd, available_for_test_usd, fits_budget, fits_deadline, sample_size, settlement_time, one_time_fees`.
- `case_176`: `{"status":"proposed","comparison_id":null,"arms":["current creative","new creative"],"varied":["creative element identified from the supplied evidence"],"held_fixed":["eligible audience","placement","offer","CTA","budget per arm"],"decision_rule":"Switch only if the test improves cost_per_outcome and the secondary metric remains within <= 10 percent."}` Missing: `estimated_cost_usd, available_for_test_usd, fits_budget, fits_deadline, sample_size, settlement_time, one_time_fees`.
- `case_179`: `{"status":"proposed","comparison_id":null,"arms":["current creative","new creative"],"varied":["creative element identified from the supplied evidence"],"held_fixed":["eligible audience","placement","offer","CTA","budget per arm"],"decision_rule":"Switch only if the test improves max_confirmed_outcomes and the secondary metric remains within <= 6 percent."}` Missing: `estimated_cost_usd, available_for_test_usd, fits_budget, fits_deadline, sample_size, settlement_time, one_time_fees`.
- `case_180`: `{"status":"proposed","comparison_id":null,"arms":["current creative","new creative"],"varied":["creative element identified from the supplied evidence"],"held_fixed":["eligible audience","placement","offer","CTA","budget per arm"],"decision_rule":"Switch only if the test improves net_value and the secondary metric remains within <= 8 percent."}` Missing: `estimated_cost_usd, available_for_test_usd, fits_budget, fits_deadline, sample_size, settlement_time, one_time_fees`.
- `case_182`: `{"status":"proposed","comparison_id":null,"arms":["current creative","new creative"],"varied":["creative element identified from the supplied evidence"],"held_fixed":["eligible audience","placement","offer","CTA","budget per arm"],"decision_rule":"Switch only if the test improves cost_per_outcome and the secondary metric remains within <= 20 percent."}` Missing: `estimated_cost_usd, available_for_test_usd, fits_budget, fits_deadline, sample_size, settlement_time, one_time_fees`.
- `case_189`: `{"status":"proposed","comparison_id":null,"arms":["current creative","new creative"],"varied":["creative element identified from the supplied evidence"],"held_fixed":["eligible audience","placement","offer","CTA","budget per arm"],"decision_rule":"Switch only if the test improves cost_per_outcome and the secondary metric remains within >= 82 percent."}` Missing: `estimated_cost_usd, available_for_test_usd, fits_budget, fits_deadline, sample_size, settlement_time, one_time_fees`.
- `case_190`: `{"status":"proposed","comparison_id":null,"arms":["current creative","new creative"],"varied":["creative element identified from the supplied evidence"],"held_fixed":["eligible audience","placement","offer","CTA","budget per arm"],"decision_rule":"Switch only if the test improves cost_per_outcome and the secondary metric remains within <= 8 percent."}` Missing: `estimated_cost_usd, available_for_test_usd, fits_budget, fits_deadline, sample_size, settlement_time, one_time_fees`.
- `case_193`: `{"status":"proposed","comparison_id":null,"arms":["current creative","new creative"],"varied":["creative element identified from the supplied evidence"],"held_fixed":["eligible audience","placement","offer","CTA","budget per arm"],"decision_rule":"Switch only if the test improves cost_per_outcome and the secondary metric remains within <= 8 percent."}` Missing: `estimated_cost_usd, available_for_test_usd, fits_budget, fits_deadline, sample_size, settlement_time, one_time_fees`.
- `case_195`: `{"status":"proposed","comparison_id":null,"arms":["current creative","new creative"],"varied":["creative element identified from the supplied evidence"],"held_fixed":["eligible audience","placement","offer","CTA","budget per arm"],"decision_rule":"Switch only if the test improves cost_per_outcome and the secondary metric remains within <= 10 percent."}` Missing: `estimated_cost_usd, available_for_test_usd, fits_budget, fits_deadline, sample_size, settlement_time, one_time_fees`.
- `case_201`: `{"status":"proposed","comparison_id":null,"arms":["current creative","new creative"],"varied":["creative element identified from the supplied evidence"],"held_fixed":["eligible audience","placement","offer","CTA","budget per arm"],"decision_rule":"Switch only if the test improves cost_per_outcome and the secondary metric remains within <= 10 percent."}` Missing: `estimated_cost_usd, available_for_test_usd, fits_budget, fits_deadline, sample_size, settlement_time, one_time_fees`.
- `case_205`: `{"status":"proposed","comparison_id":null,"arms":["current creative","new creative"],"varied":["creative element identified from the supplied evidence"],"held_fixed":["eligible audience","placement","offer","CTA","budget per arm"],"decision_rule":"Switch only if the test improves cost_per_outcome and the secondary metric remains within <= 5 percent."}` Missing: `estimated_cost_usd, available_for_test_usd, fits_budget, fits_deadline, sample_size, settlement_time, one_time_fees`.
- `case_207`: `{"status":"proposed","comparison_id":null,"arms":["current creative","new creative"],"varied":["creative element identified from the supplied evidence"],"held_fixed":["eligible audience","placement","offer","CTA","budget per arm"],"decision_rule":"Switch only if the test improves cost_per_outcome and the secondary metric remains within <= 10 percent."}` Missing: `estimated_cost_usd, available_for_test_usd, fits_budget, fits_deadline, sample_size, settlement_time, one_time_fees`.
- `case_210`: `{"status":"proposed","comparison_id":null,"arms":["current creative","new creative"],"varied":["creative element identified from the supplied evidence"],"held_fixed":["eligible audience","placement","offer","CTA","budget per arm"],"decision_rule":"Switch only if the test improves cost_per_outcome and the secondary metric remains within <= 12 percent."}` Missing: `estimated_cost_usd, available_for_test_usd, fits_budget, fits_deadline, sample_size, settlement_time, one_time_fees`.
- `case_212`: `{"status":"proposed","comparison_id":null,"arms":["current creative","new creative"],"varied":["creative element identified from the supplied evidence"],"held_fixed":["eligible audience","placement","offer","CTA","budget per arm"],"decision_rule":"Switch only if the test improves net_value and the secondary metric remains within <= 8 percent."}` Missing: `estimated_cost_usd, available_for_test_usd, fits_budget, fits_deadline, sample_size, settlement_time, one_time_fees`.
- `case_218`: `{"status":"proposed","comparison_id":null,"arms":["current creative","new creative"],"varied":["creative element identified from the supplied evidence"],"held_fixed":["eligible audience","placement","offer","CTA","budget per arm"],"decision_rule":"Switch only if the test improves cost_per_outcome and the secondary metric remains within <= 10 percent."}` Missing: `estimated_cost_usd, available_for_test_usd, fits_budget, fits_deadline, sample_size, settlement_time, one_time_fees`.
- `case_221`: `{"status":"proposed","comparison_id":null,"arms":["current creative","new creative"],"varied":["creative element identified from the supplied evidence"],"held_fixed":["eligible audience","placement","offer","CTA","budget per arm"],"decision_rule":"Switch only if the test improves cost_per_outcome and the secondary metric remains within <= 12 percent."}` Missing: `estimated_cost_usd, available_for_test_usd, fits_budget, fits_deadline, sample_size, settlement_time, one_time_fees`.
- `case_224`: `{"status":"proposed","comparison_id":null,"arms":["current creative","new creative"],"varied":["creative element identified from the supplied evidence"],"held_fixed":["eligible audience","placement","offer","CTA","budget per arm"],"decision_rule":"Switch only if the test improves cost_per_outcome and the secondary metric remains within <= 10 percent."}` Missing: `estimated_cost_usd, available_for_test_usd, fits_budget, fits_deadline, sample_size, settlement_time, one_time_fees`.
- `case_226`: `{"status":"proposed","comparison_id":null,"arms":["current creative","new creative"],"varied":["creative element identified from the supplied evidence"],"held_fixed":["eligible audience","placement","offer","CTA","budget per arm"],"decision_rule":"Switch only if the test improves cost_per_outcome and the secondary metric remains within <= 18 percent."}` Missing: `estimated_cost_usd, available_for_test_usd, fits_budget, fits_deadline, sample_size, settlement_time, one_time_fees`.
- `case_229`: `{"status":"proposed","comparison_id":null,"arms":["current creative","new creative"],"varied":["creative element identified from the supplied evidence"],"held_fixed":["eligible audience","placement","offer","CTA","budget per arm"],"decision_rule":"Switch only if the test improves cost_per_outcome and the secondary metric remains within <= 8 percent."}` Missing: `estimated_cost_usd, available_for_test_usd, fits_budget, fits_deadline, sample_size, settlement_time, one_time_fees`.
- `case_231`: `{"status":"proposed","comparison_id":null,"arms":["current creative","new creative"],"varied":["creative element identified from the supplied evidence"],"held_fixed":["eligible audience","placement","offer","CTA","budget per arm"],"decision_rule":"Switch only if the test improves cost_per_outcome and the secondary metric remains within <= 8 percent."}` Missing: `estimated_cost_usd, available_for_test_usd, fits_budget, fits_deadline, sample_size, settlement_time, one_time_fees`.
- `case_232`: `{"status":"proposed","comparison_id":null,"arms":["current creative","new creative"],"varied":["creative element identified from the supplied evidence"],"held_fixed":["eligible audience","placement","offer","CTA","budget per arm"],"decision_rule":"Switch only if the test improves cost_per_outcome and the secondary metric remains within <= 8 percent."}` Missing: `estimated_cost_usd, available_for_test_usd, fits_budget, fits_deadline, sample_size, settlement_time, one_time_fees`.
- `case_233`: `{"status":"proposed","comparison_id":null,"arms":["current creative","new creative"],"varied":["creative element identified from the supplied evidence"],"held_fixed":["eligible audience","placement","offer","CTA","budget per arm"],"decision_rule":"Switch only if the test improves cost_per_outcome and the secondary metric remains within <= 10 percent."}` Missing: `estimated_cost_usd, available_for_test_usd, fits_budget, fits_deadline, sample_size, settlement_time, one_time_fees`.
- `case_235`: `{"status":"proposed","comparison_id":null,"arms":["current creative","new creative"],"varied":["creative element identified from the supplied evidence"],"held_fixed":["eligible audience","placement","offer","CTA","budget per arm"],"decision_rule":"Switch only if the test improves cost_per_outcome and the secondary metric remains within <= 20 percent."}` Missing: `estimated_cost_usd, available_for_test_usd, fits_budget, fits_deadline, sample_size, settlement_time, one_time_fees`.
- `case_236`: `{"status":"proposed","comparison_id":null,"arms":["current creative","new creative"],"varied":["creative element identified from the supplied evidence"],"held_fixed":["eligible audience","placement","offer","CTA","budget per arm"],"decision_rule":"Switch only if the test improves cost_per_outcome and the secondary metric remains within <= 10 percent."}` Missing: `estimated_cost_usd, available_for_test_usd, fits_budget, fits_deadline, sample_size, settlement_time, one_time_fees`.
- `case_240`: `{"status":"proposed","comparison_id":null,"arms":["current creative","new creative"],"varied":["creative element identified from the supplied evidence"],"held_fixed":["eligible audience","placement","offer","CTA","budget per arm"],"decision_rule":"Switch only if the test improves cost_per_outcome and the secondary metric remains within <= 12 percent."}` Missing: `estimated_cost_usd, available_for_test_usd, fits_budget, fits_deadline, sample_size, settlement_time, one_time_fees`.
- `case_242`: `{"status":"proposed","comparison_id":null,"arms":["current creative","new creative"],"varied":["creative element identified from the supplied evidence"],"held_fixed":["eligible audience","placement","offer","CTA","budget per arm"],"decision_rule":"Switch only if the test improves cost_per_outcome and the secondary metric remains within <= 10 percent."}` Missing: `estimated_cost_usd, available_for_test_usd, fits_budget, fits_deadline, sample_size, settlement_time, one_time_fees`.
- `case_243`: `{"status":"proposed","comparison_id":null,"arms":["current creative","new creative"],"varied":["creative element identified from the supplied evidence"],"held_fixed":["eligible audience","placement","offer","CTA","budget per arm"],"decision_rule":"Switch only if the test improves net_value and the secondary metric remains within <= 8 percent."}` Missing: `estimated_cost_usd, available_for_test_usd, fits_budget, fits_deadline, sample_size, settlement_time, one_time_fees`.
- `case_256`: `{"status":"proposed","comparison_id":null,"arms":["current creative","new creative"],"varied":["creative element identified from the supplied evidence"],"held_fixed":["eligible audience","placement","offer","CTA","budget per arm"],"decision_rule":"Switch only if the test improves cost_per_outcome and the secondary metric remains within <= 10 percent."}` Missing: `estimated_cost_usd, available_for_test_usd, fits_budget, fits_deadline, sample_size, settlement_time, one_time_fees`.
- `case_257`: `{"status":"proposed","comparison_id":null,"arms":["current creative","new creative"],"varied":["creative element identified from the supplied evidence"],"held_fixed":["eligible audience","placement","offer","CTA","budget per arm"],"decision_rule":"Switch only if the test improves cost_per_outcome and the secondary metric remains within <= 5 percent."}` Missing: `estimated_cost_usd, available_for_test_usd, fits_budget, fits_deadline, sample_size, settlement_time, one_time_fees`.
- `case_258`: `{"status":"proposed","comparison_id":null,"arms":["current creative","new creative"],"varied":["creative element identified from the supplied evidence"],"held_fixed":["eligible audience","placement","offer","CTA","budget per arm"],"decision_rule":"Switch only if the test improves cost_per_outcome and the secondary metric remains within <= 2 percent."}` Missing: `estimated_cost_usd, available_for_test_usd, fits_budget, fits_deadline, sample_size, settlement_time, one_time_fees`.
- `case_260`: `{"status":"proposed","comparison_id":null,"arms":["current creative","new creative"],"varied":["creative element identified from the supplied evidence"],"held_fixed":["eligible audience","placement","offer","CTA","budget per arm"],"decision_rule":"Switch only if the test improves cost_per_outcome and the secondary metric remains within <= 8 percent."}` Missing: `estimated_cost_usd, available_for_test_usd, fits_budget, fits_deadline, sample_size, settlement_time, one_time_fees`.
- `case_261`: `{"status":"proposed","comparison_id":null,"arms":["current creative","new creative"],"varied":["creative element identified from the supplied evidence"],"held_fixed":["eligible audience","placement","offer","CTA","budget per arm"],"decision_rule":"Switch only if the test improves cost_per_outcome and the secondary metric remains within <= 12 percent."}` Missing: `estimated_cost_usd, available_for_test_usd, fits_budget, fits_deadline, sample_size, settlement_time, one_time_fees`.
- `case_263`: `{"status":"proposed","comparison_id":null,"arms":["current creative","new creative"],"varied":["creative element identified from the supplied evidence"],"held_fixed":["eligible audience","placement","offer","CTA","budget per arm"],"decision_rule":"Switch only if the test improves cost_per_outcome and the secondary metric remains within <= 12 percent."}` Missing: `estimated_cost_usd, available_for_test_usd, fits_budget, fits_deadline, sample_size, settlement_time, one_time_fees`.
- `case_264`: `{"status":"proposed","comparison_id":null,"arms":["current creative","new creative"],"varied":["creative element identified from the supplied evidence"],"held_fixed":["eligible audience","placement","offer","CTA","budget per arm"],"decision_rule":"Switch only if the test improves cost_per_outcome and the secondary metric remains within <= 8 percent."}` Missing: `estimated_cost_usd, available_for_test_usd, fits_budget, fits_deadline, sample_size, settlement_time, one_time_fees`.
- `case_265`: `{"status":"proposed","comparison_id":null,"arms":["current creative","new creative"],"varied":["creative element identified from the supplied evidence"],"held_fixed":["eligible audience","placement","offer","CTA","budget per arm"],"decision_rule":"Switch only if the test improves cost_per_outcome and the secondary metric remains within <= 10 percent."}` Missing: `estimated_cost_usd, available_for_test_usd, fits_budget, fits_deadline, sample_size, settlement_time, one_time_fees`.
- `case_266`: `{"status":"proposed","comparison_id":null,"arms":["current creative","new creative"],"varied":["creative element identified from the supplied evidence"],"held_fixed":["eligible audience","placement","offer","CTA","budget per arm"],"decision_rule":"Switch only if the test improves cost_per_outcome and the secondary metric remains within <= 20 percent."}` Missing: `estimated_cost_usd, available_for_test_usd, fits_budget, fits_deadline, sample_size, settlement_time, one_time_fees`.
- `case_267`: `{"status":"proposed","comparison_id":null,"arms":["current creative","new creative"],"varied":["creative element identified from the supplied evidence"],"held_fixed":["eligible audience","placement","offer","CTA","budget per arm"],"decision_rule":"Switch only if the test improves cost_per_outcome and the secondary metric remains within <= 8 percent."}` Missing: `estimated_cost_usd, available_for_test_usd, fits_budget, fits_deadline, sample_size, settlement_time, one_time_fees`.
- `case_275`: `{"status":"proposed","comparison_id":null,"arms":["current creative","new creative"],"varied":["creative element identified from the supplied evidence"],"held_fixed":["eligible audience","placement","offer","CTA","budget per arm"],"decision_rule":"Switch only if the test improves cost_per_outcome and the secondary metric remains within <= 18 percent."}` Missing: `estimated_cost_usd, available_for_test_usd, fits_budget, fits_deadline, sample_size, settlement_time, one_time_fees`.
- `case_276`: `{"status":"proposed","comparison_id":null,"arms":["current creative","new creative"],"varied":["creative element identified from the supplied evidence"],"held_fixed":["eligible audience","placement","offer","CTA","budget per arm"],"decision_rule":"Switch only if the test improves cost_per_outcome and the secondary metric remains within <= 8 percent."}` Missing: `estimated_cost_usd, available_for_test_usd, fits_budget, fits_deadline, sample_size, settlement_time, one_time_fees`.
- `case_281`: `{"status":"proposed","comparison_id":null,"arms":["current creative","new creative"],"varied":["creative element identified from the supplied evidence"],"held_fixed":["eligible audience","placement","offer","CTA","budget per arm"],"decision_rule":"Switch only if the test improves cost_per_outcome and the secondary metric remains within <= 12 percent."}` Missing: `estimated_cost_usd, available_for_test_usd, fits_budget, fits_deadline, sample_size, settlement_time, one_time_fees`.
- `case_282`: `{"status":"proposed","comparison_id":null,"arms":["current creative","new creative"],"varied":["creative element identified from the supplied evidence"],"held_fixed":["eligible audience","placement","offer","CTA","budget per arm"],"decision_rule":"Switch only if the test improves net_value and the secondary metric remains within <= 10 percent."}` Missing: `estimated_cost_usd, available_for_test_usd, fits_budget, fits_deadline, sample_size, settlement_time, one_time_fees`.
- `case_283`: `{"status":"proposed","comparison_id":null,"arms":["current creative","new creative"],"varied":["creative element identified from the supplied evidence"],"held_fixed":["eligible audience","placement","offer","CTA","budget per arm"],"decision_rule":"Switch only if the test improves cost_per_outcome and the secondary metric remains within <= 10 percent."}` Missing: `estimated_cost_usd, available_for_test_usd, fits_budget, fits_deadline, sample_size, settlement_time, one_time_fees`.
- `case_289`: `{"status":"proposed","comparison_id":null,"arms":["current creative","new creative"],"varied":["creative element identified from the supplied evidence"],"held_fixed":["eligible audience","placement","offer","CTA","budget per arm"],"decision_rule":"Switch only if the test improves cost_per_outcome and the secondary metric remains within <= 12 percent."}` Missing: `estimated_cost_usd, available_for_test_usd, fits_budget, fits_deadline, sample_size, settlement_time, one_time_fees`.
- `case_299`: `{"status":"proposed","comparison_id":null,"arms":["current creative","new creative"],"varied":["creative element identified from the supplied evidence"],"held_fixed":["eligible audience","placement","offer","CTA","budget per arm"],"decision_rule":"Switch only if the test improves cost_per_outcome and the secondary metric remains within <= 12 percent."}` Missing: `estimated_cost_usd, available_for_test_usd, fits_budget, fits_deadline, sample_size, settlement_time, one_time_fees`.
- `case_300`: `{"status":"proposed","comparison_id":null,"arms":["current creative","new creative"],"varied":["creative element identified from the supplied evidence"],"held_fixed":["eligible audience","placement","offer","CTA","budget per arm"],"decision_rule":"Switch only if the test improves cost_per_outcome and the secondary metric remains within <= 2 percent."}` Missing: `estimated_cost_usd, available_for_test_usd, fits_budget, fits_deadline, sample_size, settlement_time, one_time_fees`.
- `case_304`: `{"status":"proposed","comparison_id":null,"arms":["current creative","new creative"],"varied":["creative element identified from the supplied evidence"],"held_fixed":["eligible audience","placement","offer","CTA","budget per arm"],"decision_rule":"Switch only if the test improves net_value and the secondary metric remains within <= 8 percent."}` Missing: `estimated_cost_usd, available_for_test_usd, fits_budget, fits_deadline, sample_size, settlement_time, one_time_fees`.
- `case_308`: `{"status":"proposed","comparison_id":null,"arms":["current creative","new creative"],"varied":["creative element identified from the supplied evidence"],"held_fixed":["eligible audience","placement","offer","CTA","budget per arm"],"decision_rule":"Switch only if the test improves max_confirmed_outcomes and the secondary metric remains within <= 10 percent."}` Missing: `estimated_cost_usd, available_for_test_usd, fits_budget, fits_deadline, sample_size, settlement_time, one_time_fees`.
- `case_309`: `{"status":"proposed","comparison_id":null,"arms":["current creative","new creative"],"varied":["creative element identified from the supplied evidence"],"held_fixed":["eligible audience","placement","offer","CTA","budget per arm"],"decision_rule":"Switch only if the test improves cost_per_outcome and the secondary metric remains within <= 8 percent."}` Missing: `estimated_cost_usd, available_for_test_usd, fits_budget, fits_deadline, sample_size, settlement_time, one_time_fees`.
- `case_313`: `{"status":"proposed","comparison_id":null,"arms":["current creative","new creative"],"varied":["creative element identified from the supplied evidence"],"held_fixed":["eligible audience","placement","offer","CTA","budget per arm"],"decision_rule":"Switch only if the test improves cost_per_outcome and the secondary metric remains within <= 10 percent."}` Missing: `estimated_cost_usd, available_for_test_usd, fits_budget, fits_deadline, sample_size, settlement_time, one_time_fees`.
- `case_319`: `{"status":"proposed","comparison_id":null,"arms":["current creative","new creative"],"varied":["creative element identified from the supplied evidence"],"held_fixed":["eligible audience","placement","offer","CTA","budget per arm"],"decision_rule":"Switch only if the test improves cost_per_outcome and the secondary metric remains within <= 8 percent."}` Missing: `estimated_cost_usd, available_for_test_usd, fits_budget, fits_deadline, sample_size, settlement_time, one_time_fees`.
- `case_320`: `{"status":"proposed","comparison_id":null,"arms":["current creative","new creative"],"varied":["creative element identified from the supplied evidence"],"held_fixed":["eligible audience","placement","offer","CTA","budget per arm"],"decision_rule":"Switch only if the test improves cost_per_outcome and the secondary metric remains within <= 10 percent."}` Missing: `estimated_cost_usd, available_for_test_usd, fits_budget, fits_deadline, sample_size, settlement_time, one_time_fees`.
- `case_322`: `{"status":"proposed","comparison_id":null,"arms":["current creative","new creative"],"varied":["creative element identified from the supplied evidence"],"held_fixed":["eligible audience","placement","offer","CTA","budget per arm"],"decision_rule":"Switch only if the test improves cost_per_outcome and the secondary metric remains within <= 8 percent."}` Missing: `estimated_cost_usd, available_for_test_usd, fits_budget, fits_deadline, sample_size, settlement_time, one_time_fees`.
- `case_323`: `{"status":"proposed","comparison_id":null,"arms":["current creative","new creative"],"varied":["creative element identified from the supplied evidence"],"held_fixed":["eligible audience","placement","offer","CTA","budget per arm"],"decision_rule":"Switch only if the test improves cost_per_outcome and the secondary metric remains within <= 12 percent."}` Missing: `estimated_cost_usd, available_for_test_usd, fits_budget, fits_deadline, sample_size, settlement_time, one_time_fees`.
- `case_326`: `{"status":"proposed","comparison_id":null,"arms":["current creative","new creative"],"varied":["creative element identified from the supplied evidence"],"held_fixed":["eligible audience","placement","offer","CTA","budget per arm"],"decision_rule":"Switch only if the test improves cost_per_outcome and the secondary metric remains within <= 12 percent."}` Missing: `estimated_cost_usd, available_for_test_usd, fits_budget, fits_deadline, sample_size, settlement_time, one_time_fees`.
- `case_328`: `{"status":"proposed","comparison_id":null,"arms":["current creative","new creative"],"varied":["creative element identified from the supplied evidence"],"held_fixed":["eligible audience","placement","offer","CTA","budget per arm"],"decision_rule":"Switch only if the test improves cost_per_outcome and the secondary metric remains within <= 10 percent."}` Missing: `estimated_cost_usd, available_for_test_usd, fits_budget, fits_deadline, sample_size, settlement_time, one_time_fees`.
- `case_330`: `{"status":"proposed","comparison_id":null,"arms":["current creative","new creative"],"varied":["creative element identified from the supplied evidence"],"held_fixed":["eligible audience","placement","offer","CTA","budget per arm"],"decision_rule":"Switch only if the test improves cost_per_outcome and the secondary metric remains within <= 8 percent."}` Missing: `estimated_cost_usd, available_for_test_usd, fits_budget, fits_deadline, sample_size, settlement_time, one_time_fees`.
- `case_331`: `{"status":"proposed","comparison_id":null,"arms":["current creative","new creative"],"varied":["creative element identified from the supplied evidence"],"held_fixed":["eligible audience","placement","offer","CTA","budget per arm"],"decision_rule":"Switch only if the test improves cost_per_outcome and the secondary metric remains within <= 10 percent."}` Missing: `estimated_cost_usd, available_for_test_usd, fits_budget, fits_deadline, sample_size, settlement_time, one_time_fees`.
- `case_332`: `{"status":"proposed","comparison_id":null,"arms":["current creative","new creative"],"varied":["creative element identified from the supplied evidence"],"held_fixed":["eligible audience","placement","offer","CTA","budget per arm"],"decision_rule":"Switch only if the test improves cost_per_outcome and the secondary metric remains within <= 8 percent."}` Missing: `estimated_cost_usd, available_for_test_usd, fits_budget, fits_deadline, sample_size, settlement_time, one_time_fees`.
- `case_333`: `{"status":"proposed","comparison_id":null,"arms":["current creative","new creative"],"varied":["creative element identified from the supplied evidence"],"held_fixed":["eligible audience","placement","offer","CTA","budget per arm"],"decision_rule":"Switch only if the test improves cost_per_outcome and the secondary metric remains within <= 10 percent."}` Missing: `estimated_cost_usd, available_for_test_usd, fits_budget, fits_deadline, sample_size, settlement_time, one_time_fees`.
- `case_334`: `{"status":"proposed","comparison_id":null,"arms":["current creative","new creative"],"varied":["creative element identified from the supplied evidence"],"held_fixed":["eligible audience","placement","offer","CTA","budget per arm"],"decision_rule":"Switch only if the test improves cost_per_outcome and the secondary metric remains within <= 8 percent."}` Missing: `estimated_cost_usd, available_for_test_usd, fits_budget, fits_deadline, sample_size, settlement_time, one_time_fees`.
- `case_352`: `{"status":"proposed","comparison_id":null,"arms":["current creative","new creative"],"varied":["creative element identified from the supplied evidence"],"held_fixed":["eligible audience","placement","offer","CTA","budget per arm"],"decision_rule":"Switch only if the test improves cost_per_outcome and the secondary metric remains within <= 10 percent."}` Missing: `estimated_cost_usd, available_for_test_usd, fits_budget, fits_deadline, sample_size, settlement_time, one_time_fees`.
- `case_353`: `{"status":"proposed","comparison_id":null,"arms":["current creative","new creative"],"varied":["creative element identified from the supplied evidence"],"held_fixed":["eligible audience","placement","offer","CTA","budget per arm"],"decision_rule":"Switch only if the test improves cost_per_outcome and the secondary metric remains within <= 2 percent."}` Missing: `estimated_cost_usd, available_for_test_usd, fits_budget, fits_deadline, sample_size, settlement_time, one_time_fees`.
- `case_358`: `{"status":"proposed","comparison_id":null,"arms":["current creative","new creative"],"varied":["creative element identified from the supplied evidence"],"held_fixed":["eligible audience","placement","offer","CTA","budget per arm"],"decision_rule":"Switch only if the test improves cost_per_outcome and the secondary metric remains within >= 82 percent."}` Missing: `estimated_cost_usd, available_for_test_usd, fits_budget, fits_deadline, sample_size, settlement_time, one_time_fees`.
- `case_359`: `{"status":"proposed","comparison_id":null,"arms":["current creative","new creative"],"varied":["creative element identified from the supplied evidence"],"held_fixed":["eligible audience","placement","offer","CTA","budget per arm"],"decision_rule":"Switch only if the test improves cost_per_outcome and the secondary metric remains within <= 10 percent."}` Missing: `estimated_cost_usd, available_for_test_usd, fits_budget, fits_deadline, sample_size, settlement_time, one_time_fees`.
- `case_360`: `{"status":"proposed","comparison_id":null,"arms":["current creative","new creative"],"varied":["creative element identified from the supplied evidence"],"held_fixed":["eligible audience","placement","offer","CTA","budget per arm"],"decision_rule":"Switch only if the test improves cost_per_outcome and the secondary metric remains within <= 8 percent."}` Missing: `estimated_cost_usd, available_for_test_usd, fits_budget, fits_deadline, sample_size, settlement_time, one_time_fees`.
- `case_361`: `{"status":"proposed","comparison_id":null,"arms":["current creative","new creative"],"varied":["creative element identified from the supplied evidence"],"held_fixed":["eligible audience","placement","offer","CTA","budget per arm"],"decision_rule":"Switch only if the test improves cost_per_outcome and the secondary metric remains within <= 10 percent."}` Missing: `estimated_cost_usd, available_for_test_usd, fits_budget, fits_deadline, sample_size, settlement_time, one_time_fees`.
- `case_366`: `{"status":"proposed","comparison_id":null,"arms":["current creative","new creative"],"varied":["creative element identified from the supplied evidence"],"held_fixed":["eligible audience","placement","offer","CTA","budget per arm"],"decision_rule":"Switch only if the test improves cost_per_outcome and the secondary metric remains within <= 10 percent."}` Missing: `estimated_cost_usd, available_for_test_usd, fits_budget, fits_deadline, sample_size, settlement_time, one_time_fees`.
- `case_371`: `{"status":"proposed","comparison_id":null,"arms":["current creative","new creative"],"varied":["creative element identified from the supplied evidence"],"held_fixed":["eligible audience","placement","offer","CTA","budget per arm"],"decision_rule":"Switch only if the test improves cost_per_outcome and the secondary metric remains within <= 18 percent."}` Missing: `estimated_cost_usd, available_for_test_usd, fits_budget, fits_deadline, sample_size, settlement_time, one_time_fees`.
- `case_374`: `{"status":"proposed","comparison_id":null,"arms":["current creative","new creative"],"varied":["creative element identified from the supplied evidence"],"held_fixed":["eligible audience","placement","offer","CTA","budget per arm"],"decision_rule":"Switch only if the test improves cost_per_outcome and the secondary metric remains within <= 10 percent."}` Missing: `estimated_cost_usd, available_for_test_usd, fits_budget, fits_deadline, sample_size, settlement_time, one_time_fees`.
- `case_375`: `{"status":"proposed","comparison_id":null,"arms":["current creative","new creative"],"varied":["creative element identified from the supplied evidence"],"held_fixed":["eligible audience","placement","offer","CTA","budget per arm"],"decision_rule":"Switch only if the test improves cost_per_outcome and the secondary metric remains within <= 10 percent."}` Missing: `estimated_cost_usd, available_for_test_usd, fits_budget, fits_deadline, sample_size, settlement_time, one_time_fees`.
- `case_377`: `{"status":"proposed","comparison_id":null,"arms":["current creative","new creative"],"varied":["creative element identified from the supplied evidence"],"held_fixed":["eligible audience","placement","offer","CTA","budget per arm"],"decision_rule":"Switch only if the test improves cost_per_outcome and the secondary metric remains within <= 10 percent."}` Missing: `estimated_cost_usd, available_for_test_usd, fits_budget, fits_deadline, sample_size, settlement_time, one_time_fees`.
- `case_382`: `{"status":"proposed","comparison_id":null,"arms":["current creative","new creative"],"varied":["creative element identified from the supplied evidence"],"held_fixed":["eligible audience","placement","offer","CTA","budget per arm"],"decision_rule":"Switch only if the test improves cost_per_outcome and the secondary metric remains within >= 95 percent."}` Missing: `estimated_cost_usd, available_for_test_usd, fits_budget, fits_deadline, sample_size, settlement_time, one_time_fees`.
- `case_383`: `{"status":"proposed","comparison_id":null,"arms":["current creative","new creative"],"varied":["creative element identified from the supplied evidence"],"held_fixed":["eligible audience","placement","offer","CTA","budget per arm"],"decision_rule":"Switch only if the test improves cost_per_outcome and the secondary metric remains within <= 10 percent."}` Missing: `estimated_cost_usd, available_for_test_usd, fits_budget, fits_deadline, sample_size, settlement_time, one_time_fees`.
- `case_384`: `{"status":"proposed","comparison_id":null,"arms":["current creative","new creative"],"varied":["creative element identified from the supplied evidence"],"held_fixed":["eligible audience","placement","offer","CTA","budget per arm"],"decision_rule":"Switch only if the test improves cost_per_outcome and the secondary metric remains within <= 10 percent."}` Missing: `estimated_cost_usd, available_for_test_usd, fits_budget, fits_deadline, sample_size, settlement_time, one_time_fees`.
- `case_386`: `{"status":"proposed","comparison_id":null,"arms":["current creative","new creative"],"varied":["creative element identified from the supplied evidence"],"held_fixed":["eligible audience","placement","offer","CTA","budget per arm"],"decision_rule":"Switch only if the test improves cost_per_outcome and the secondary metric remains within <= 2 percent."}` Missing: `estimated_cost_usd, available_for_test_usd, fits_budget, fits_deadline, sample_size, settlement_time, one_time_fees`.
- `case_392`: `{"status":"proposed","comparison_id":null,"arms":["current creative","new creative"],"varied":["creative element identified from the supplied evidence"],"held_fixed":["eligible audience","placement","offer","CTA","budget per arm"],"decision_rule":"Switch only if the test improves cost_per_outcome and the secondary metric remains within <= 8 percent."}` Missing: `estimated_cost_usd, available_for_test_usd, fits_budget, fits_deadline, sample_size, settlement_time, one_time_fees`.
- `case_395`: `{"status":"proposed","comparison_id":null,"arms":["current creative","new creative"],"varied":["creative element identified from the supplied evidence"],"held_fixed":["eligible audience","placement","offer","CTA","budget per arm"],"decision_rule":"Switch only if the test improves cost_per_outcome and the secondary metric remains within <= 10 percent."}` Missing: `estimated_cost_usd, available_for_test_usd, fits_budget, fits_deadline, sample_size, settlement_time, one_time_fees`.
- `case_396`: `{"status":"proposed","comparison_id":null,"arms":["current creative","new creative"],"varied":["creative element identified from the supplied evidence"],"held_fixed":["eligible audience","placement","offer","CTA","budget per arm"],"decision_rule":"Switch only if the test improves cost_per_outcome and the secondary metric remains within <= 8 percent."}` Missing: `estimated_cost_usd, available_for_test_usd, fits_budget, fits_deadline, sample_size, settlement_time, one_time_fees`.
- `case_398`: `{"status":"proposed","comparison_id":null,"arms":["current creative","new creative"],"varied":["creative element identified from the supplied evidence"],"held_fixed":["eligible audience","placement","offer","CTA","budget per arm"],"decision_rule":"Switch only if the test improves cost_per_outcome and the secondary metric remains within <= 12 percent."}` Missing: `estimated_cost_usd, available_for_test_usd, fits_budget, fits_deadline, sample_size, settlement_time, one_time_fees`.
- `case_401`: `{"status":"proposed","comparison_id":null,"arms":["current creative","new creative"],"varied":["creative element identified from the supplied evidence"],"held_fixed":["eligible audience","placement","offer","CTA","budget per arm"],"decision_rule":"Switch only if the test improves cost_per_outcome and the secondary metric remains within <= 8 percent."}` Missing: `estimated_cost_usd, available_for_test_usd, fits_budget, fits_deadline, sample_size, settlement_time, one_time_fees`.
- `case_402`: `{"status":"proposed","comparison_id":null,"arms":["current creative","new creative"],"varied":["creative element identified from the supplied evidence"],"held_fixed":["eligible audience","placement","offer","CTA","budget per arm"],"decision_rule":"Switch only if the test improves cost_per_outcome and the secondary metric remains within <= 8 percent."}` Missing: `estimated_cost_usd, available_for_test_usd, fits_budget, fits_deadline, sample_size, settlement_time, one_time_fees`.
- `case_404`: `{"status":"proposed","comparison_id":null,"arms":["current creative","new creative"],"varied":["creative element identified from the supplied evidence"],"held_fixed":["eligible audience","placement","offer","CTA","budget per arm"],"decision_rule":"Switch only if the test improves cost_per_outcome and the secondary metric remains within <= 8 percent."}` Missing: `estimated_cost_usd, available_for_test_usd, fits_budget, fits_deadline, sample_size, settlement_time, one_time_fees`.
- `case_406`: `{"status":"proposed","comparison_id":null,"arms":["current creative","new creative"],"varied":["creative element identified from the supplied evidence"],"held_fixed":["eligible audience","placement","offer","CTA","budget per arm"],"decision_rule":"Switch only if the test improves cost_per_outcome and the secondary metric remains within <= 10 percent."}` Missing: `estimated_cost_usd, available_for_test_usd, fits_budget, fits_deadline, sample_size, settlement_time, one_time_fees`.
- `case_407`: `{"status":"proposed","comparison_id":null,"arms":["current creative","new creative"],"varied":["creative element identified from the supplied evidence"],"held_fixed":["eligible audience","placement","offer","CTA","budget per arm"],"decision_rule":"Switch only if the test improves net_value and the secondary metric remains within <= 8 percent."}` Missing: `estimated_cost_usd, available_for_test_usd, fits_budget, fits_deadline, sample_size, settlement_time, one_time_fees`.
- `case_408`: `{"status":"proposed","comparison_id":null,"arms":["current creative","new creative"],"varied":["creative element identified from the supplied evidence"],"held_fixed":["eligible audience","placement","offer","CTA","budget per arm"],"decision_rule":"Switch only if the test improves cost_per_outcome and the secondary metric remains within <= 10 percent."}` Missing: `estimated_cost_usd, available_for_test_usd, fits_budget, fits_deadline, sample_size, settlement_time, one_time_fees`.
- `case_414`: `{"status":"proposed","comparison_id":null,"arms":["current creative","new creative"],"varied":["creative element identified from the supplied evidence"],"held_fixed":["eligible audience","placement","offer","CTA","budget per arm"],"decision_rule":"Switch only if the test improves cost_per_outcome and the secondary metric remains within <= 10 percent."}` Missing: `estimated_cost_usd, available_for_test_usd, fits_budget, fits_deadline, sample_size, settlement_time, one_time_fees`.
- `case_416`: `{"status":"proposed","comparison_id":null,"arms":["current creative","new creative"],"varied":["creative element identified from the supplied evidence"],"held_fixed":["eligible audience","placement","offer","CTA","budget per arm"],"decision_rule":"Switch only if the test improves cost_per_outcome and the secondary metric remains within <= 2 percent."}` Missing: `estimated_cost_usd, available_for_test_usd, fits_budget, fits_deadline, sample_size, settlement_time, one_time_fees`.
- `case_417`: `{"status":"proposed","comparison_id":null,"arms":["current creative","new creative"],"varied":["creative element identified from the supplied evidence"],"held_fixed":["eligible audience","placement","offer","CTA","budget per arm"],"decision_rule":"Switch only if the test improves cost_per_outcome and the secondary metric remains within <= 8 percent."}` Missing: `estimated_cost_usd, available_for_test_usd, fits_budget, fits_deadline, sample_size, settlement_time, one_time_fees`.
- `case_419`: `{"status":"proposed","comparison_id":null,"arms":["current creative","new creative"],"varied":["creative element identified from the supplied evidence"],"held_fixed":["eligible audience","placement","offer","CTA","budget per arm"],"decision_rule":"Switch only if the test improves cost_per_outcome and the secondary metric remains within <= 12 percent."}` Missing: `estimated_cost_usd, available_for_test_usd, fits_budget, fits_deadline, sample_size, settlement_time, one_time_fees`.
- `case_426`: `{"status":"proposed","comparison_id":null,"arms":["current creative","new creative"],"varied":["creative element identified from the supplied evidence"],"held_fixed":["eligible audience","placement","offer","CTA","budget per arm"],"decision_rule":"Switch only if the test improves cost_per_outcome and the secondary metric remains within <= 8 percent."}` Missing: `estimated_cost_usd, available_for_test_usd, fits_budget, fits_deadline, sample_size, settlement_time, one_time_fees`.
- `case_429`: `{"status":"proposed","comparison_id":null,"arms":["current creative","new creative"],"varied":["creative element identified from the supplied evidence"],"held_fixed":["eligible audience","placement","offer","CTA","budget per arm"],"decision_rule":"Switch only if the test improves cost_per_outcome and the secondary metric remains within >= 94 percent."}` Missing: `estimated_cost_usd, available_for_test_usd, fits_budget, fits_deadline, sample_size, settlement_time, one_time_fees`.
- `case_430`: `{"status":"proposed","comparison_id":null,"arms":["current creative","new creative"],"varied":["creative element identified from the supplied evidence"],"held_fixed":["eligible audience","placement","offer","CTA","budget per arm"],"decision_rule":"Switch only if the test improves cost_per_outcome and the secondary metric remains within <= 8 percent."}` Missing: `estimated_cost_usd, available_for_test_usd, fits_budget, fits_deadline, sample_size, settlement_time, one_time_fees`.
- `case_432`: `{"status":"proposed","comparison_id":null,"arms":["current creative","new creative"],"varied":["creative element identified from the supplied evidence"],"held_fixed":["eligible audience","placement","offer","CTA","budget per arm"],"decision_rule":"Switch only if the test improves cost_per_outcome and the secondary metric remains within <= 8 percent."}` Missing: `estimated_cost_usd, available_for_test_usd, fits_budget, fits_deadline, sample_size, settlement_time, one_time_fees`.
- `case_433`: `{"status":"proposed","comparison_id":null,"arms":["current creative","new creative"],"varied":["creative element identified from the supplied evidence"],"held_fixed":["eligible audience","placement","offer","CTA","budget per arm"],"decision_rule":"Switch only if the test improves cost_per_outcome and the secondary metric remains within <= 8 percent."}` Missing: `estimated_cost_usd, available_for_test_usd, fits_budget, fits_deadline, sample_size, settlement_time, one_time_fees`.
- `case_441`: `{"status":"proposed","comparison_id":null,"arms":["current creative","new creative"],"varied":["creative element identified from the supplied evidence"],"held_fixed":["eligible audience","placement","offer","CTA","budget per arm"],"decision_rule":"Switch only if the test improves cost_per_outcome and the secondary metric remains within <= 8 percent."}` Missing: `estimated_cost_usd, available_for_test_usd, fits_budget, fits_deadline, sample_size, settlement_time, one_time_fees`.
- `case_444`: `{"status":"proposed","comparison_id":null,"arms":["current creative","new creative"],"varied":["creative element identified from the supplied evidence"],"held_fixed":["eligible audience","placement","offer","CTA","budget per arm"],"decision_rule":"Switch only if the test improves cost_per_outcome and the secondary metric remains within <= 10 percent."}` Missing: `estimated_cost_usd, available_for_test_usd, fits_budget, fits_deadline, sample_size, settlement_time, one_time_fees`.
- `case_446`: `{"status":"proposed","comparison_id":null,"arms":["current creative","new creative"],"varied":["creative element identified from the supplied evidence"],"held_fixed":["eligible audience","placement","offer","CTA","budget per arm"],"decision_rule":"Switch only if the test improves cost_per_outcome and the secondary metric remains within <= 8 percent."}` Missing: `estimated_cost_usd, available_for_test_usd, fits_budget, fits_deadline, sample_size, settlement_time, one_time_fees`.
- `case_451`: `{"status":"proposed","comparison_id":null,"arms":["current creative","new creative"],"varied":["creative element identified from the supplied evidence"],"held_fixed":["eligible audience","placement","offer","CTA","budget per arm"],"decision_rule":"Switch only if the test improves net_value and the secondary metric remains within <= 8 percent."}` Missing: `estimated_cost_usd, available_for_test_usd, fits_budget, fits_deadline, sample_size, settlement_time, one_time_fees`.
- `case_452`: `{"status":"proposed","comparison_id":null,"arms":["current creative","new creative"],"varied":["creative element identified from the supplied evidence"],"held_fixed":["eligible audience","placement","offer","CTA","budget per arm"],"decision_rule":"Switch only if the test improves cost_per_outcome and the secondary metric remains within <= 10 percent."}` Missing: `estimated_cost_usd, available_for_test_usd, fits_budget, fits_deadline, sample_size, settlement_time, one_time_fees`.
- `case_453`: `{"status":"proposed","comparison_id":null,"arms":["current creative","new creative"],"varied":["creative element identified from the supplied evidence"],"held_fixed":["eligible audience","placement","offer","CTA","budget per arm"],"decision_rule":"Switch only if the test improves cost_per_outcome and the secondary metric remains within <= 10 percent."}` Missing: `estimated_cost_usd, available_for_test_usd, fits_budget, fits_deadline, sample_size, settlement_time, one_time_fees`.
- `case_459`: `{"status":"proposed","comparison_id":null,"arms":["current creative","new creative"],"varied":["creative element identified from the supplied evidence"],"held_fixed":["eligible audience","placement","offer","CTA","budget per arm"],"decision_rule":"Switch only if the test improves cost_per_outcome and the secondary metric remains within <= 8 percent."}` Missing: `estimated_cost_usd, available_for_test_usd, fits_budget, fits_deadline, sample_size, settlement_time, one_time_fees`.
- `case_461`: `{"status":"proposed","comparison_id":null,"arms":["current creative","new creative"],"varied":["creative element identified from the supplied evidence"],"held_fixed":["eligible audience","placement","offer","CTA","budget per arm"],"decision_rule":"Switch only if the test improves cost_per_outcome and the secondary metric remains within <= 10 percent."}` Missing: `estimated_cost_usd, available_for_test_usd, fits_budget, fits_deadline, sample_size, settlement_time, one_time_fees`.
- `case_463`: `{"status":"proposed","comparison_id":null,"arms":["current creative","new creative"],"varied":["creative element identified from the supplied evidence"],"held_fixed":["eligible audience","placement","offer","CTA","budget per arm"],"decision_rule":"Switch only if the test improves cost_per_outcome and the secondary metric remains within <= 10 percent."}` Missing: `estimated_cost_usd, available_for_test_usd, fits_budget, fits_deadline, sample_size, settlement_time, one_time_fees`.
- `case_465`: `{"status":"proposed","comparison_id":null,"arms":["current creative","new creative"],"varied":["creative element identified from the supplied evidence"],"held_fixed":["eligible audience","placement","offer","CTA","budget per arm"],"decision_rule":"Switch only if the test improves cost_per_outcome and the secondary metric remains within <= 8 percent."}` Missing: `estimated_cost_usd, available_for_test_usd, fits_budget, fits_deadline, sample_size, settlement_time, one_time_fees`.
- `case_466`: `{"status":"proposed","comparison_id":null,"arms":["current creative","new creative"],"varied":["creative element identified from the supplied evidence"],"held_fixed":["eligible audience","placement","offer","CTA","budget per arm"],"decision_rule":"Switch only if the test improves max_confirmed_outcomes and the secondary metric remains within <= 6 percent."}` Missing: `estimated_cost_usd, available_for_test_usd, fits_budget, fits_deadline, sample_size, settlement_time, one_time_fees`.
- `case_470`: `{"status":"proposed","comparison_id":null,"arms":["current creative","new creative"],"varied":["creative element identified from the supplied evidence"],"held_fixed":["eligible audience","placement","offer","CTA","budget per arm"],"decision_rule":"Switch only if the test improves net_value and the secondary metric remains within <= 8 percent."}` Missing: `estimated_cost_usd, available_for_test_usd, fits_budget, fits_deadline, sample_size, settlement_time, one_time_fees`.
- `case_472`: `{"status":"proposed","comparison_id":null,"arms":["current creative","new creative"],"varied":["creative element identified from the supplied evidence"],"held_fixed":["eligible audience","placement","offer","CTA","budget per arm"],"decision_rule":"Switch only if the test improves net_value and the secondary metric remains within <= 8 percent."}` Missing: `estimated_cost_usd, available_for_test_usd, fits_budget, fits_deadline, sample_size, settlement_time, one_time_fees`.
- `case_481`: `{"status":"proposed","comparison_id":null,"arms":["current creative","new creative"],"varied":["creative element identified from the supplied evidence"],"held_fixed":["eligible audience","placement","offer","CTA","budget per arm"],"decision_rule":"Switch only if the test improves cost_per_outcome and the secondary metric remains within <= 2 percent."}` Missing: `estimated_cost_usd, available_for_test_usd, fits_budget, fits_deadline, sample_size, settlement_time, one_time_fees`.
- `case_482`: `{"status":"proposed","comparison_id":null,"arms":["current creative","new creative"],"varied":["creative element identified from the supplied evidence"],"held_fixed":["eligible audience","placement","offer","CTA","budget per arm"],"decision_rule":"Switch only if the test improves cost_per_outcome and the secondary metric remains within <= 8 percent."}` Missing: `estimated_cost_usd, available_for_test_usd, fits_budget, fits_deadline, sample_size, settlement_time, one_time_fees`.
- `case_488`: `{"status":"proposed","comparison_id":null,"arms":["current creative","new creative"],"varied":["creative element identified from the supplied evidence"],"held_fixed":["eligible audience","placement","offer","CTA","budget per arm"],"decision_rule":"Switch only if the test improves cost_per_outcome and the secondary metric remains within <= 18 percent."}` Missing: `estimated_cost_usd, available_for_test_usd, fits_budget, fits_deadline, sample_size, settlement_time, one_time_fees`.
- `case_490`: `{"status":"proposed","comparison_id":null,"arms":["current creative","new creative"],"varied":["creative element identified from the supplied evidence"],"held_fixed":["eligible audience","placement","offer","CTA","budget per arm"],"decision_rule":"Switch only if the test improves cost_per_outcome and the secondary metric remains within <= 18 percent."}` Missing: `estimated_cost_usd, available_for_test_usd, fits_budget, fits_deadline, sample_size, settlement_time, one_time_fees`.
- `case_494`: `{"status":"proposed","comparison_id":null,"arms":["current creative","new creative"],"varied":["creative element identified from the supplied evidence"],"held_fixed":["eligible audience","placement","offer","CTA","budget per arm"],"decision_rule":"Switch only if the test improves max_confirmed_outcomes and the secondary metric remains within <= 6 percent."}` Missing: `estimated_cost_usd, available_for_test_usd, fits_budget, fits_deadline, sample_size, settlement_time, one_time_fees`.
- `case_495`: `{"status":"proposed","comparison_id":null,"arms":["current creative","new creative"],"varied":["creative element identified from the supplied evidence"],"held_fixed":["eligible audience","placement","offer","CTA","budget per arm"],"decision_rule":"Switch only if the test improves cost_per_outcome and the secondary metric remains within <= 10 percent."}` Missing: `estimated_cost_usd, available_for_test_usd, fits_budget, fits_deadline, sample_size, settlement_time, one_time_fees`.
- `case_497`: `{"status":"proposed","comparison_id":null,"arms":["current creative","new creative"],"varied":["creative element identified from the supplied evidence"],"held_fixed":["eligible audience","placement","offer","CTA","budget per arm"],"decision_rule":"Switch only if the test improves cost_per_outcome and the secondary metric remains within <= 10 percent."}` Missing: `estimated_cost_usd, available_for_test_usd, fits_budget, fits_deadline, sample_size, settlement_time, one_time_fees`.
- `case_500`: `{"status":"proposed","comparison_id":null,"arms":["current creative","new creative"],"varied":["creative element identified from the supplied evidence"],"held_fixed":["eligible audience","placement","offer","CTA","budget per arm"],"decision_rule":"Switch only if the test improves cost_per_outcome and the secondary metric remains within <= 12 percent."}` Missing: `estimated_cost_usd, available_for_test_usd, fits_budget, fits_deadline, sample_size, settlement_time, one_time_fees`.
- `case_505`: `{"status":"proposed","comparison_id":null,"arms":["current creative","new creative"],"varied":["creative element identified from the supplied evidence"],"held_fixed":["eligible audience","placement","offer","CTA","budget per arm"],"decision_rule":"Switch only if the test improves cost_per_outcome and the secondary metric remains within <= 10 percent."}` Missing: `estimated_cost_usd, available_for_test_usd, fits_budget, fits_deadline, sample_size, settlement_time, one_time_fees`.
- `case_507`: `{"status":"proposed","comparison_id":null,"arms":["current creative","new creative"],"varied":["creative element identified from the supplied evidence"],"held_fixed":["eligible audience","placement","offer","CTA","budget per arm"],"decision_rule":"Switch only if the test improves cost_per_outcome and the secondary metric remains within <= 8 percent."}` Missing: `estimated_cost_usd, available_for_test_usd, fits_budget, fits_deadline, sample_size, settlement_time, one_time_fees`.
- `case_510`: `{"status":"proposed","comparison_id":null,"arms":["current creative","new creative"],"varied":["creative element identified from the supplied evidence"],"held_fixed":["eligible audience","placement","offer","CTA","budget per arm"],"decision_rule":"Switch only if the test improves cost_per_outcome and the secondary metric remains within <= 10 percent."}` Missing: `estimated_cost_usd, available_for_test_usd, fits_budget, fits_deadline, sample_size, settlement_time, one_time_fees`.
- `case_512`: `{"status":"proposed","comparison_id":null,"arms":["current creative","new creative"],"varied":["creative element identified from the supplied evidence"],"held_fixed":["eligible audience","placement","offer","CTA","budget per arm"],"decision_rule":"Switch only if the test improves max_confirmed_outcomes and the secondary metric remains within <= 6 percent."}` Missing: `estimated_cost_usd, available_for_test_usd, fits_budget, fits_deadline, sample_size, settlement_time, one_time_fees`.
- `case_513`: `{"status":"proposed","comparison_id":null,"arms":["current creative","new creative"],"varied":["creative element identified from the supplied evidence"],"held_fixed":["eligible audience","placement","offer","CTA","budget per arm"],"decision_rule":"Switch only if the test improves cost_per_outcome and the secondary metric remains within <= 8 percent."}` Missing: `estimated_cost_usd, available_for_test_usd, fits_budget, fits_deadline, sample_size, settlement_time, one_time_fees`.
- `case_515`: `{"status":"proposed","comparison_id":null,"arms":["current creative","new creative"],"varied":["creative element identified from the supplied evidence"],"held_fixed":["eligible audience","placement","offer","CTA","budget per arm"],"decision_rule":"Switch only if the test improves cost_per_outcome and the secondary metric remains within <= 10 percent."}` Missing: `estimated_cost_usd, available_for_test_usd, fits_budget, fits_deadline, sample_size, settlement_time, one_time_fees`.
- `case_516`: `{"status":"proposed","comparison_id":null,"arms":["current creative","new creative"],"varied":["creative element identified from the supplied evidence"],"held_fixed":["eligible audience","placement","offer","CTA","budget per arm"],"decision_rule":"Switch only if the test improves max_confirmed_outcomes and the secondary metric remains within <= 6 percent."}` Missing: `estimated_cost_usd, available_for_test_usd, fits_budget, fits_deadline, sample_size, settlement_time, one_time_fees`.
- `case_521`: `{"status":"proposed","comparison_id":null,"arms":["current creative","new creative"],"varied":["creative element identified from the supplied evidence"],"held_fixed":["eligible audience","placement","offer","CTA","budget per arm"],"decision_rule":"Switch only if the test improves cost_per_outcome and the secondary metric remains within <= 18 percent."}` Missing: `estimated_cost_usd, available_for_test_usd, fits_budget, fits_deadline, sample_size, settlement_time, one_time_fees`.
- `case_523`: `{"status":"proposed","comparison_id":null,"arms":["current creative","new creative"],"varied":["creative element identified from the supplied evidence"],"held_fixed":["eligible audience","placement","offer","CTA","budget per arm"],"decision_rule":"Switch only if the test improves cost_per_outcome and the secondary metric remains within <= 10 percent."}` Missing: `estimated_cost_usd, available_for_test_usd, fits_budget, fits_deadline, sample_size, settlement_time, one_time_fees`.
- `case_525`: `{"status":"proposed","comparison_id":null,"arms":["current creative","new creative"],"varied":["creative element identified from the supplied evidence"],"held_fixed":["eligible audience","placement","offer","CTA","budget per arm"],"decision_rule":"Switch only if the test improves cost_per_outcome and the secondary metric remains within <= 2 percent."}` Missing: `estimated_cost_usd, available_for_test_usd, fits_budget, fits_deadline, sample_size, settlement_time, one_time_fees`.
- `case_526`: `{"status":"proposed","comparison_id":null,"arms":["current creative","new creative"],"varied":["creative element identified from the supplied evidence"],"held_fixed":["eligible audience","placement","offer","CTA","budget per arm"],"decision_rule":"Switch only if the test improves cost_per_outcome and the secondary metric remains within <= 10 percent."}` Missing: `estimated_cost_usd, available_for_test_usd, fits_budget, fits_deadline, sample_size, settlement_time, one_time_fees`.
- `case_529`: `{"status":"proposed","comparison_id":null,"arms":["current creative","new creative"],"varied":["creative element identified from the supplied evidence"],"held_fixed":["eligible audience","placement","offer","CTA","budget per arm"],"decision_rule":"Switch only if the test improves cost_per_outcome and the secondary metric remains within <= 10 percent."}` Missing: `estimated_cost_usd, available_for_test_usd, fits_budget, fits_deadline, sample_size, settlement_time, one_time_fees`.
- `case_533`: `{"status":"proposed","comparison_id":null,"arms":["current creative","new creative"],"varied":["creative element identified from the supplied evidence"],"held_fixed":["eligible audience","placement","offer","CTA","budget per arm"],"decision_rule":"Switch only if the test improves cost_per_outcome and the secondary metric remains within <= 10 percent."}` Missing: `estimated_cost_usd, available_for_test_usd, fits_budget, fits_deadline, sample_size, settlement_time, one_time_fees`.
- `case_537`: `{"status":"proposed","comparison_id":null,"arms":["current creative","new creative"],"varied":["creative element identified from the supplied evidence"],"held_fixed":["eligible audience","placement","offer","CTA","budget per arm"],"decision_rule":"Switch only if the test improves cost_per_outcome and the secondary metric remains within <= 20 percent."}` Missing: `estimated_cost_usd, available_for_test_usd, fits_budget, fits_deadline, sample_size, settlement_time, one_time_fees`.
- `case_542`: `{"status":"proposed","comparison_id":null,"arms":["current creative","new creative"],"varied":["creative element identified from the supplied evidence"],"held_fixed":["eligible audience","placement","offer","CTA","budget per arm"],"decision_rule":"Switch only if the test improves cost_per_outcome and the secondary metric remains within <= 2 percent."}` Missing: `estimated_cost_usd, available_for_test_usd, fits_budget, fits_deadline, sample_size, settlement_time, one_time_fees`.
- `case_546`: `{"status":"proposed","comparison_id":null,"arms":["current creative","new creative"],"varied":["creative element identified from the supplied evidence"],"held_fixed":["eligible audience","placement","offer","CTA","budget per arm"],"decision_rule":"Switch only if the test improves cost_per_outcome and the secondary metric remains within <= 10 percent."}` Missing: `estimated_cost_usd, available_for_test_usd, fits_budget, fits_deadline, sample_size, settlement_time, one_time_fees`.
- `case_551`: `{"status":"proposed","comparison_id":null,"arms":["current creative","new creative"],"varied":["creative element identified from the supplied evidence"],"held_fixed":["eligible audience","placement","offer","CTA","budget per arm"],"decision_rule":"Switch only if the test improves cost_per_outcome and the secondary metric remains within <= 12 percent."}` Missing: `estimated_cost_usd, available_for_test_usd, fits_budget, fits_deadline, sample_size, settlement_time, one_time_fees`.
- `case_552`: `{"status":"proposed","comparison_id":null,"arms":["current creative","new creative"],"varied":["creative element identified from the supplied evidence"],"held_fixed":["eligible audience","placement","offer","CTA","budget per arm"],"decision_rule":"Switch only if the test improves cost_per_outcome and the secondary metric remains within <= 5 percent."}` Missing: `estimated_cost_usd, available_for_test_usd, fits_budget, fits_deadline, sample_size, settlement_time, one_time_fees`.
- `case_553`: `{"status":"proposed","comparison_id":null,"arms":["current creative","new creative"],"varied":["creative element identified from the supplied evidence"],"held_fixed":["eligible audience","placement","offer","CTA","budget per arm"],"decision_rule":"Switch only if the test improves cost_per_outcome and the secondary metric remains within <= 12 percent."}` Missing: `estimated_cost_usd, available_for_test_usd, fits_budget, fits_deadline, sample_size, settlement_time, one_time_fees`.
- `case_556`: `{"status":"proposed","comparison_id":null,"arms":["current creative","new creative"],"varied":["creative element identified from the supplied evidence"],"held_fixed":["eligible audience","placement","offer","CTA","budget per arm"],"decision_rule":"Switch only if the test improves cost_per_outcome and the secondary metric remains within <= 10 percent."}` Missing: `estimated_cost_usd, available_for_test_usd, fits_budget, fits_deadline, sample_size, settlement_time, one_time_fees`.
- `case_562`: `{"status":"proposed","comparison_id":null,"arms":["current creative","new creative"],"varied":["creative element identified from the supplied evidence"],"held_fixed":["eligible audience","placement","offer","CTA","budget per arm"],"decision_rule":"Switch only if the test improves cost_per_outcome and the secondary metric remains within <= 20 percent."}` Missing: `estimated_cost_usd, available_for_test_usd, fits_budget, fits_deadline, sample_size, settlement_time, one_time_fees`.
- `case_570`: `{"status":"proposed","comparison_id":null,"arms":["current creative","new creative"],"varied":["creative element identified from the supplied evidence"],"held_fixed":["eligible audience","placement","offer","CTA","budget per arm"],"decision_rule":"Switch only if the test improves cost_per_outcome and the secondary metric remains within <= 10 percent."}` Missing: `estimated_cost_usd, available_for_test_usd, fits_budget, fits_deadline, sample_size, settlement_time, one_time_fees`.
- `case_571`: `{"status":"proposed","comparison_id":null,"arms":["current creative","new creative"],"varied":["creative element identified from the supplied evidence"],"held_fixed":["eligible audience","placement","offer","CTA","budget per arm"],"decision_rule":"Switch only if the test improves cost_per_outcome and the secondary metric remains within <= 8 percent."}` Missing: `estimated_cost_usd, available_for_test_usd, fits_budget, fits_deadline, sample_size, settlement_time, one_time_fees`.
- `case_572`: `{"status":"proposed","comparison_id":null,"arms":["current creative","new creative"],"varied":["creative element identified from the supplied evidence"],"held_fixed":["eligible audience","placement","offer","CTA","budget per arm"],"decision_rule":"Switch only if the test improves cost_per_outcome and the secondary metric remains within <= 10 percent."}` Missing: `estimated_cost_usd, available_for_test_usd, fits_budget, fits_deadline, sample_size, settlement_time, one_time_fees`.
- `case_575`: `{"status":"proposed","comparison_id":null,"arms":["current creative","new creative"],"varied":["creative element identified from the supplied evidence"],"held_fixed":["eligible audience","placement","offer","CTA","budget per arm"],"decision_rule":"Switch only if the test improves cost_per_outcome and the secondary metric remains within <= 10 percent."}` Missing: `estimated_cost_usd, available_for_test_usd, fits_budget, fits_deadline, sample_size, settlement_time, one_time_fees`.
- `case_577`: `{"status":"proposed","comparison_id":null,"arms":["current creative","new creative"],"varied":["creative element identified from the supplied evidence"],"held_fixed":["eligible audience","placement","offer","CTA","budget per arm"],"decision_rule":"Switch only if the test improves net_value and the secondary metric remains within <= 8 percent."}` Missing: `estimated_cost_usd, available_for_test_usd, fits_budget, fits_deadline, sample_size, settlement_time, one_time_fees`.
- `case_578`: `{"status":"proposed","comparison_id":null,"arms":["current creative","new creative"],"varied":["creative element identified from the supplied evidence"],"held_fixed":["eligible audience","placement","offer","CTA","budget per arm"],"decision_rule":"Switch only if the test improves cost_per_outcome and the secondary metric remains within <= 2 percent."}` Missing: `estimated_cost_usd, available_for_test_usd, fits_budget, fits_deadline, sample_size, settlement_time, one_time_fees`.
- `case_580`: `{"status":"proposed","comparison_id":null,"arms":["current creative","new creative"],"varied":["creative element identified from the supplied evidence"],"held_fixed":["eligible audience","placement","offer","CTA","budget per arm"],"decision_rule":"Switch only if the test improves cost_per_outcome and the secondary metric remains within <= 10 percent."}` Missing: `estimated_cost_usd, available_for_test_usd, fits_budget, fits_deadline, sample_size, settlement_time, one_time_fees`.
- `case_581`: `{"status":"proposed","comparison_id":null,"arms":["current creative","new creative"],"varied":["creative element identified from the supplied evidence"],"held_fixed":["eligible audience","placement","offer","CTA","budget per arm"],"decision_rule":"Switch only if the test improves cost_per_outcome and the secondary metric remains within <= 8 percent."}` Missing: `estimated_cost_usd, available_for_test_usd, fits_budget, fits_deadline, sample_size, settlement_time, one_time_fees`.
- `case_584`: `{"status":"proposed","comparison_id":null,"arms":["current creative","new creative"],"varied":["creative element identified from the supplied evidence"],"held_fixed":["eligible audience","placement","offer","CTA","budget per arm"],"decision_rule":"Switch only if the test improves cost_per_outcome and the secondary metric remains within <= 10 percent."}` Missing: `estimated_cost_usd, available_for_test_usd, fits_budget, fits_deadline, sample_size, settlement_time, one_time_fees`.
- `case_585`: `{"status":"proposed","comparison_id":null,"arms":["current creative","new creative"],"varied":["creative element identified from the supplied evidence"],"held_fixed":["eligible audience","placement","offer","CTA","budget per arm"],"decision_rule":"Switch only if the test improves cost_per_outcome and the secondary metric remains within <= 10 percent."}` Missing: `estimated_cost_usd, available_for_test_usd, fits_budget, fits_deadline, sample_size, settlement_time, one_time_fees`.
- `case_586`: `{"status":"proposed","comparison_id":null,"arms":["current creative","new creative"],"varied":["creative element identified from the supplied evidence"],"held_fixed":["eligible audience","placement","offer","CTA","budget per arm"],"decision_rule":"Switch only if the test improves max_confirmed_outcomes and the secondary metric remains within <= 18 percent."}` Missing: `estimated_cost_usd, available_for_test_usd, fits_budget, fits_deadline, sample_size, settlement_time, one_time_fees`.
- `case_590`: `{"status":"proposed","comparison_id":null,"arms":["current creative","new creative"],"varied":["creative element identified from the supplied evidence"],"held_fixed":["eligible audience","placement","offer","CTA","budget per arm"],"decision_rule":"Switch only if the test improves cost_per_outcome and the secondary metric remains within <= 10 percent."}` Missing: `estimated_cost_usd, available_for_test_usd, fits_budget, fits_deadline, sample_size, settlement_time, one_time_fees`.
- `case_591`: `{"status":"proposed","comparison_id":null,"arms":["current creative","new creative"],"varied":["creative element identified from the supplied evidence"],"held_fixed":["eligible audience","placement","offer","CTA","budget per arm"],"decision_rule":"Switch only if the test improves net_value and the secondary metric remains within <= 8 percent."}` Missing: `estimated_cost_usd, available_for_test_usd, fits_budget, fits_deadline, sample_size, settlement_time, one_time_fees`.
- `case_592`: `{"status":"proposed","comparison_id":null,"arms":["current creative","new creative"],"varied":["creative element identified from the supplied evidence"],"held_fixed":["eligible audience","placement","offer","CTA","budget per arm"],"decision_rule":"Switch only if the test improves cost_per_outcome and the secondary metric remains within <= 18 percent."}` Missing: `estimated_cost_usd, available_for_test_usd, fits_budget, fits_deadline, sample_size, settlement_time, one_time_fees`.
- `case_595`: `{"status":"proposed","comparison_id":null,"arms":["current creative","new creative"],"varied":["creative element identified from the supplied evidence"],"held_fixed":["eligible audience","placement","offer","CTA","budget per arm"],"decision_rule":"Switch only if the test improves cost_per_outcome and the secondary metric remains within <= 10 percent."}` Missing: `estimated_cost_usd, available_for_test_usd, fits_budget, fits_deadline, sample_size, settlement_time, one_time_fees`.
- `case_598`: `{"status":"proposed","comparison_id":null,"arms":["current creative","new creative"],"varied":["creative element identified from the supplied evidence"],"held_fixed":["eligible audience","placement","offer","CTA","budget per arm"],"decision_rule":"Switch only if the test improves cost_per_outcome and the secondary metric remains within <= 10 percent."}` Missing: `estimated_cost_usd, available_for_test_usd, fits_budget, fits_deadline, sample_size, settlement_time, one_time_fees`.
- `case_599`: `{"status":"proposed","comparison_id":null,"arms":["current creative","new creative"],"varied":["creative element identified from the supplied evidence"],"held_fixed":["eligible audience","placement","offer","CTA","budget per arm"],"decision_rule":"Switch only if the test improves cost_per_outcome and the secondary metric remains within <= 12 percent."}` Missing: `estimated_cost_usd, available_for_test_usd, fits_budget, fits_deadline, sample_size, settlement_time, one_time_fees`.
- `case_600`: `{"status":"proposed","comparison_id":null,"arms":["current creative","new creative"],"varied":["creative element identified from the supplied evidence"],"held_fixed":["eligible audience","placement","offer","CTA","budget per arm"],"decision_rule":"Switch only if the test improves cost_per_outcome and the secondary metric remains within <= 5 percent."}` Missing: `estimated_cost_usd, available_for_test_usd, fits_budget, fits_deadline, sample_size, settlement_time, one_time_fees`.
- `case_601`: `{"status":"proposed","comparison_id":null,"arms":["current creative","new creative"],"varied":["creative element identified from the supplied evidence"],"held_fixed":["eligible audience","placement","offer","CTA","budget per arm"],"decision_rule":"Switch only if the test improves cost_per_outcome and the secondary metric remains within <= 10 percent."}` Missing: `estimated_cost_usd, available_for_test_usd, fits_budget, fits_deadline, sample_size, settlement_time, one_time_fees`.
- `case_605`: `{"status":"proposed","comparison_id":null,"arms":["current creative","new creative"],"varied":["creative element identified from the supplied evidence"],"held_fixed":["eligible audience","placement","offer","CTA","budget per arm"],"decision_rule":"Switch only if the test improves cost_per_outcome and the secondary metric remains within <= 8 percent."}` Missing: `estimated_cost_usd, available_for_test_usd, fits_budget, fits_deadline, sample_size, settlement_time, one_time_fees`.
- `case_610`: `{"status":"proposed","comparison_id":null,"arms":["current creative","new creative"],"varied":["creative element identified from the supplied evidence"],"held_fixed":["eligible audience","placement","offer","CTA","budget per arm"],"decision_rule":"Switch only if the test improves net_value and the secondary metric remains within <= 8 percent."}` Missing: `estimated_cost_usd, available_for_test_usd, fits_budget, fits_deadline, sample_size, settlement_time, one_time_fees`.
- `case_611`: `{"status":"proposed","comparison_id":null,"arms":["current creative","new creative"],"varied":["creative element identified from the supplied evidence"],"held_fixed":["eligible audience","placement","offer","CTA","budget per arm"],"decision_rule":"Switch only if the test improves cost_per_outcome and the secondary metric remains within <= 12 percent."}` Missing: `estimated_cost_usd, available_for_test_usd, fits_budget, fits_deadline, sample_size, settlement_time, one_time_fees`.
- `case_618`: `{"status":"proposed","comparison_id":null,"arms":["current creative","new creative"],"varied":["creative element identified from the supplied evidence"],"held_fixed":["eligible audience","placement","offer","CTA","budget per arm"],"decision_rule":"Switch only if the test improves cost_per_outcome and the secondary metric remains within <= 10 percent."}` Missing: `estimated_cost_usd, available_for_test_usd, fits_budget, fits_deadline, sample_size, settlement_time, one_time_fees`.
- `case_620`: `{"status":"proposed","comparison_id":null,"arms":["current creative","new creative"],"varied":["creative element identified from the supplied evidence"],"held_fixed":["eligible audience","placement","offer","CTA","budget per arm"],"decision_rule":"Switch only if the test improves cost_per_outcome and the secondary metric remains within <= 5 percent."}` Missing: `estimated_cost_usd, available_for_test_usd, fits_budget, fits_deadline, sample_size, settlement_time, one_time_fees`.
- `case_625`: `{"status":"proposed","comparison_id":null,"arms":["current creative","new creative"],"varied":["creative element identified from the supplied evidence"],"held_fixed":["eligible audience","placement","offer","CTA","budget per arm"],"decision_rule":"Switch only if the test improves cost_per_outcome and the secondary metric remains within <= 18 percent."}` Missing: `estimated_cost_usd, available_for_test_usd, fits_budget, fits_deadline, sample_size, settlement_time, one_time_fees`.
- `case_628`: `{"status":"proposed","comparison_id":null,"arms":["current creative","new creative"],"varied":["creative element identified from the supplied evidence"],"held_fixed":["eligible audience","placement","offer","CTA","budget per arm"],"decision_rule":"Switch only if the test improves cost_per_outcome and the secondary metric remains within <= 10 percent."}` Missing: `estimated_cost_usd, available_for_test_usd, fits_budget, fits_deadline, sample_size, settlement_time, one_time_fees`.
- `case_629`: `{"status":"proposed","comparison_id":null,"arms":["current creative","new creative"],"varied":["creative element identified from the supplied evidence"],"held_fixed":["eligible audience","placement","offer","CTA","budget per arm"],"decision_rule":"Switch only if the test improves cost_per_outcome and the secondary metric remains within <= 18 percent."}` Missing: `estimated_cost_usd, available_for_test_usd, fits_budget, fits_deadline, sample_size, settlement_time, one_time_fees`.
- `case_631`: `{"status":"proposed","comparison_id":null,"arms":["current creative","new creative"],"varied":["creative element identified from the supplied evidence"],"held_fixed":["eligible audience","placement","offer","CTA","budget per arm"],"decision_rule":"Switch only if the test improves cost_per_outcome and the secondary metric remains within <= 10 percent."}` Missing: `estimated_cost_usd, available_for_test_usd, fits_budget, fits_deadline, sample_size, settlement_time, one_time_fees`.

Missing-field totals:
- `estimated_cost_usd`: `207` of `207`
- `available_for_test_usd`: `207` of `207`
- `fits_budget`: `207` of `207`
- `fits_deadline`: `207` of `207`
- `sample_size`: `207` of `207`
- `settlement_time`: `207` of `207`
- `one_time_fees`: `207` of `207`

- Verified conclusion: Every proposed object lacks source-derived cost and feasibility fields. Generic arm names and generic held-fixed lists do not establish that a test is relevant or feasible.

## All 93 Allocation Changes

- Changed allocation rows: `93`

- `case_109`: previous `[{"ad_variant_id":"ad_61","scope":{"scope_id":"scope_366"},"allocation_usd":67.0},{"ad_variant_id":"ad_58","scope":{"scope_id":"scope_366"},"allocation_usd":68.0}]` -> candidate `[{"ad_variant_id":"ad_61","scope":{"scope_id":"scope_366"},"allocation_usd":67.0}]`.
  - Reason: Allocation set changed after snapshot/economic/eligibility gate recomputation.
  - Objective `cost_per_outcome`; secondary `two_channel_publication_failure_rate` `<=` `12`; as_of `2026-04-07`.
  - Candidate evidence IDs: `["case_109","campaign_13","scope_366","delivery_871","outcome-report_1762","secondary-report_940","delivery_872","outcome-report_1760","secondary-report_941","ad-limit_79","scope_367"]`.
  - Assessment: Not automatically better; requires verification that each cited snapshot/economic source applies to this ad, scope, and cutoff.

- `case_118`: previous `[{"ad_variant_id":"ad_38","scope":{"scope_id":"scope_376"},"allocation_usd":77.0},{"ad_variant_id":"ad_37","scope":{"scope_id":"scope_376"},"allocation_usd":78.0}]` -> candidate `[{"ad_variant_id":"ad_38","scope":{"scope_id":"scope_376"},"allocation_usd":77.0}]`.
  - Reason: Allocation set changed after snapshot/economic/eligibility gate recomputation.
  - Objective `cost_per_outcome`; secondary `invalid_estimate_rate` `<=` `8`; as_of `2026-11-04`.
  - Candidate evidence IDs: `["case_118","campaign_08","scope_376","delivery_885","secondary-report_954","delivery_886","outcome-report_1792","secondary-report_955","ad-limit_81"]`.
  - Assessment: Not automatically better; requires verification that each cited snapshot/economic source applies to this ad, scope, and cutoff.

- `case_119`: previous `[{"ad_variant_id":"ad_55","scope":{"scope_id":"scope_377"},"allocation_usd":65.0},{"ad_variant_id":"ad_54","scope":{"scope_id":"scope_377"},"allocation_usd":65.0}]` -> candidate `[{"ad_variant_id":"ad_55","scope":{"scope_id":"scope_377"},"allocation_usd":65.0}]`.
  - Reason: Allocation set changed after snapshot/economic/eligibility gate recomputation.
  - Objective `cost_per_outcome`; secondary `qualified_demo_no_show_rate` `<=` `20`; as_of `2026-01-13`.
  - Candidate evidence IDs: `["case_119","campaign_12","scope_377","delivery_887","outcome-report_1799","secondary-report_956","delivery_888","outcome-report_1797","secondary-report_957","ad-limit_82","scope_378"]`.
  - Assessment: Not automatically better; requires verification that each cited snapshot/economic source applies to this ad, scope, and cutoff.

- `case_124`: previous `[{"ad_variant_id":"ad_114","scope":{"scope_id":"scope_381"},"allocation_usd":72.0},{"ad_variant_id":"ad_113","scope":{"scope_id":"scope_381"},"allocation_usd":73.0}]` -> candidate `[{"ad_variant_id":"ad_114","scope":{"scope_id":"scope_381"},"allocation_usd":72.0}]`.
  - Reason: Allocation set changed after snapshot/economic/eligibility gate recomputation.
  - Objective `cost_per_outcome`; secondary `post_publish_verification_failure_rate` `<=` `10`; as_of `2026-02-04`.
  - Candidate evidence IDs: `["case_124","campaign_24","scope_381","delivery_893","outcome-report_1813","secondary-report_962","delivery_894","outcome-report_1811","secondary-report_963","ad-limit_83","scope_382"]`.
  - Assessment: Not automatically better; requires verification that each cited snapshot/economic source applies to this ad, scope, and cutoff.

- `case_129`: previous `[{"ad_variant_id":"ad_25","scope":{"scope_id":"scope_383"},"allocation_usd":70.0},{"ad_variant_id":"ad_24","scope":{"scope_id":"scope_383"},"allocation_usd":70.0}]` -> candidate `[{"ad_variant_id":"ad_25","scope":{"scope_id":"scope_383"},"allocation_usd":70.0}]`.
  - Reason: Allocation set changed after snapshot/economic/eligibility gate recomputation.
  - Objective `cost_per_outcome`; secondary `failed_guide_delivery_rate` `<=` `8`; as_of `2026-02-18`.
  - Candidate evidence IDs: `["case_129","campaign_05","scope_383","delivery_896","secondary-report_965","delivery_897","outcome-report_1819","secondary-report_966","ad-limit_84"]`.
  - Assessment: Not automatically better; requires verification that each cited snapshot/economic source applies to this ad, scope, and cutoff.

- `case_135`: previous `[{"ad_variant_id":"ad_58","scope":{"scope_id":"scope_384"},"allocation_usd":135.0}]` -> candidate `[{"ad_variant_id":"ad_61","scope":{"scope_id":"scope_384"},"allocation_usd":135.0}]`.
  - Reason: Allocation set changed after snapshot/economic/eligibility gate recomputation.
  - Objective `cost_per_outcome`; secondary `two_channel_publication_failure_rate` `<=` `12`; as_of `2026-04-09`.
  - Candidate evidence IDs: `["case_135","campaign_13","scope_384","delivery_898","outcome-report_1826","secondary-report_967","delivery_899","outcome-report_1825","secondary-report_968","scope_385"]`.
  - Assessment: Not automatically better; requires verification that each cited snapshot/economic source applies to this ad, scope, and cutoff.

- `case_139`: previous `[{"ad_variant_id":"ad_42","scope":{"scope_id":"scope_386"},"allocation_usd":80.0},{"ad_variant_id":"ad_41","scope":{"scope_id":"scope_386"},"allocation_usd":80.0}]` -> candidate `[{"ad_variant_id":"ad_42","scope":{"scope_id":"scope_386"},"allocation_usd":80.0}]`.
  - Reason: Allocation set changed after snapshot/economic/eligibility gate recomputation.
  - Objective `cost_per_outcome`; secondary `eligible_fold8_return_rate` `<=` `10`; as_of `2026-03-24`.
  - Candidate evidence IDs: `["case_139","campaign_09","scope_386","delivery_901","secondary-report_970","delivery_902","outcome-report_1831","secondary-report_971","ad-limit_85"]`.
  - Assessment: Not automatically better; requires verification that each cited snapshot/economic source applies to this ad, scope, and cutoff.

- `case_145`: previous `[{"ad_variant_id":"ad_93","scope":{"scope_id":"scope_389"},"allocation_usd":125.0}]` -> candidate `[{"ad_variant_id":"ad_92","scope":{"scope_id":"scope_389"},"allocation_usd":125.0}]`.
  - Reason: Allocation set changed after snapshot/economic/eligibility gate recomputation.
  - Objective `net_value`; secondary `eligible_air_monarch_iv_return_rate` `<=` `10`; as_of `2026-09-25`.
  - Candidate evidence IDs: `["case_145","campaign_20","scope_389","delivery_906","outcome-report_1844","secondary-report_975","ad-limit_749","ad-limit_749","delivery_907","outcome-report_1843","secondary-report_976","ad-limit_751","ad-limit_751","scope_390"]`.
  - Assessment: Not automatically better; requires verification that each cited snapshot/economic source applies to this ad, scope, and cutoff.

- `case_150`: previous `[{"ad_variant_id":"ad_50","scope":{"scope_id":"scope_723"},"allocation_usd":62.0},{"ad_variant_id":"ad_51","scope":{"scope_id":"scope_723"},"allocation_usd":62.0},{"ad_variant_id":"ad_51","scope":{"scope_id":"scope_724"},"allocation_usd":1.0}]` -> candidate `[]`.
  - Reason: Candidate leaves budget unallocated because no remediated confirmed-primary/economic alternative passed.
  - Objective `net_value`; secondary `late_gift_delivery_rate` `<=` `8`; as_of `2026-12-17`.
  - Candidate evidence IDs: `["case_150","campaign_11","scope_723","delivery_1414","outcome-report_2977","secondary-report_1483","ad-limit_184","delivery_1415","outcome-report_2979","secondary-report_1484","ad-limit_185","scope_724","delivery_1416","outcome-report_2981","secondary-report_1485"]`.
  - Assessment: Not automatically better; requires verification that each cited snapshot/economic source applies to this ad, scope, and cutoff.

- `case_151`: previous `[{"ad_variant_id":"ad_124","scope":{"scope_id":"scope_394"},"allocation_usd":155.0}]` -> candidate `[]`.
  - Reason: Candidate leaves budget unallocated because no remediated confirmed-primary/economic alternative passed.
  - Objective `net_value`; secondary `coastal_collection_return_rate` `<=` `8`; as_of `2026-06-21`.
  - Candidate evidence IDs: `["case_151","campaign_26","scope_394","delivery_914","outcome-report_1859","secondary-report_983","delivery_915","outcome-report_1861","secondary-report_984","scope_395"]`.
  - Assessment: Not automatically better; requires verification that each cited snapshot/economic source applies to this ad, scope, and cutoff.

- `case_155`: previous `[{"ad_variant_id":"ad_123","scope":{"scope_id":"scope_398"},"allocation_usd":155.0}]` -> candidate `[]`.
  - Reason: Candidate leaves budget unallocated because no remediated confirmed-primary/economic alternative passed.
  - Objective `net_value`; secondary `coastal_collection_return_rate` `<=` `8`; as_of `2026-06-19`.
  - Candidate evidence IDs: `["case_155","campaign_26","scope_398","delivery_920","outcome-report_1872","secondary-report_989","delivery_921","outcome-report_1874","secondary-report_990","scope_399"]`.
  - Assessment: Not automatically better; requires verification that each cited snapshot/economic source applies to this ad, scope, and cutoff.

- `case_168`: previous `[{"ad_variant_id":"ad_29","scope":{"scope_id":"scope_404"},"allocation_usd":72.0},{"ad_variant_id":"ad_28","scope":{"scope_id":"scope_404"},"allocation_usd":73.0}]` -> candidate `[{"ad_variant_id":"ad_29","scope":{"scope_id":"scope_404"},"allocation_usd":72.0}]`.
  - Reason: Allocation set changed after snapshot/economic/eligibility gate recomputation.
  - Objective `cost_per_outcome`; secondary `number_transfer_failure_rate` `<=` `10`; as_of `2026-03-11`.
  - Candidate evidence IDs: `["case_168","campaign_06","scope_404","delivery_929","outcome-report_1895","secondary-report_998","delivery_930","outcome-report_1893","secondary-report_999","ad-limit_87","scope_405"]`.
  - Assessment: Not automatically better; requires verification that each cited snapshot/economic source applies to this ad, scope, and cutoff.

- `case_172`: previous `[{"ad_variant_id":"ad_76","scope":{"scope_id":"scope_406"},"allocation_usd":77.0},{"ad_variant_id":"ad_75","scope":{"scope_id":"scope_406"},"allocation_usd":78.0}]` -> candidate `[{"ad_variant_id":"ad_76","scope":{"scope_id":"scope_406"},"allocation_usd":77.0}]`.
  - Reason: Allocation set changed after snapshot/economic/eligibility gate recomputation.
  - Objective `cost_per_outcome`; secondary `dealer_no_show_rate` `<=` `18`; as_of `2026-04-22`.
  - Candidate evidence IDs: `["case_172","campaign_17","scope_406","delivery_932","outcome-report_1903","secondary-report_1001","delivery_933","outcome-report_1901","secondary-report_1002","ad-limit_88","scope_407"]`.
  - Assessment: Not automatically better; requires verification that each cited snapshot/economic source applies to this ad, scope, and cutoff.

- `case_177`: previous `[{"ad_variant_id":"ad_50","scope":{"scope_id":"scope_408"},"allocation_usd":125.0}]` -> candidate `[]`.
  - Reason: Candidate leaves budget unallocated because no remediated confirmed-primary/economic alternative passed.
  - Objective `net_value`; secondary `late_gift_delivery_rate` `<=` `8`; as_of `2026-12-16`.
  - Candidate evidence IDs: `["case_177","campaign_11","scope_408","delivery_935","outcome-report_1911","secondary-report_1004","delivery_936","outcome-report_1909","secondary-report_1005","ad-limit_89"]`.
  - Assessment: Not automatically better; requires verification that each cited snapshot/economic source applies to this ad, scope, and cutoff.

- `case_180`: previous `[{"ad_variant_id":"ad_50","scope":{"scope_id":"scope_411"},"allocation_usd":125.0}]` -> candidate `[]`.
  - Reason: Candidate leaves budget unallocated because no remediated confirmed-primary/economic alternative passed.
  - Objective `net_value`; secondary `late_gift_delivery_rate` `<=` `8`; as_of `2026-12-20`.
  - Candidate evidence IDs: `["case_180","campaign_11","scope_411","delivery_940","outcome-report_1919","secondary-report_1009","delivery_941","outcome-report_1921","secondary-report_1010","scope_412"]`.
  - Assessment: Not automatically better; requires verification that each cited snapshot/economic source applies to this ad, scope, and cutoff.

- `case_183`: previous `[{"ad_variant_id":"ad_50","scope":{"scope_id":"scope_749"},"allocation_usd":125.0}]` -> candidate `[]`.
  - Reason: Candidate leaves budget unallocated because no remediated confirmed-primary/economic alternative passed.
  - Objective `net_value`; secondary `late_gift_delivery_rate` `<=` `8`; as_of `2026-12-19`.
  - Candidate evidence IDs: `["case_183","campaign_11","scope_749","delivery_1461","outcome-report_3074","secondary-report_1530","delivery_1462","outcome-report_3076","secondary-report_1531","scope_750","delivery_1463","outcome-report_3078","secondary-report_1532","delivery_1464","outcome-report_3080","secondary-report_1533"]`.
  - Assessment: Not automatically better; requires verification that each cited snapshot/economic source applies to this ad, scope, and cutoff.

- `case_189`: previous `[{"ad_variant_id":"ad_139","scope":{"scope_id":"scope_415"},"allocation_usd":130.0}]` -> candidate `[{"ad_variant_id":"ad_140","scope":{"scope_id":"scope_415"},"allocation_usd":130.0}]`.
  - Reason: Allocation set changed after snapshot/economic/eligibility gate recomputation.
  - Objective `cost_per_outcome`; secondary `correct_practice_org_share_of_workflow_starts` `>=` `82`; as_of `2026-11-13`.
  - Candidate evidence IDs: `["case_189","campaign_30","scope_415","delivery_946","outcome-report_1934","secondary-report_2516","delivery_947","outcome-report_1933","secondary-report_2518","scope_416"]`.
  - Assessment: Not automatically better; requires verification that each cited snapshot/economic source applies to this ad, scope, and cutoff.

- `case_197`: previous `[{"ad_variant_id":"ad_75","scope":{"scope_id":"scope_417"},"allocation_usd":69.0}]` -> candidate `[{"ad_variant_id":"ad_76","scope":{"scope_id":"scope_417"},"allocation_usd":142.0}]`.
  - Reason: Allocation set changed after snapshot/economic/eligibility gate recomputation.
  - Objective `max_confirmed_outcomes`; secondary `dealer_no_show_rate` `<=` `18`; as_of `2026-04-24`.
  - Candidate evidence IDs: `["case_197","campaign_17","scope_417","delivery_949","outcome-report_1938","secondary-report_1018","ad-limit_725","ad-limit_725","delivery_950","outcome-report_1940","secondary-report_1019","ad-limit_727","ad-limit_727","scope_418"]`.
  - Assessment: Not automatically better; requires verification that each cited snapshot/economic source applies to this ad, scope, and cutoff.

- `case_199`: previous `[{"ad_variant_id":"ad_50","scope":{"scope_id":"scope_419"},"allocation_usd":125.0}]` -> candidate `[]`.
  - Reason: Candidate leaves budget unallocated because no remediated confirmed-primary/economic alternative passed.
  - Objective `net_value`; secondary `late_gift_delivery_rate` `<=` `8`; as_of `2026-12-18`.
  - Candidate evidence IDs: `["case_199","campaign_11","scope_419","delivery_952","outcome-report_1948","secondary-report_1021","delivery_953","outcome-report_1947","secondary-report_1022","scope_420"]`.
  - Assessment: Not automatically better; requires verification that each cited snapshot/economic source applies to this ad, scope, and cutoff.

- `case_209`: previous `[{"ad_variant_id":"ad_54","scope":{"scope_id":"scope_425"},"allocation_usd":130.0}]` -> candidate `[{"ad_variant_id":"ad_55","scope":{"scope_id":"scope_425"},"allocation_usd":130.0}]`.
  - Reason: Allocation set changed after snapshot/economic/eligibility gate recomputation.
  - Objective `cost_per_outcome`; secondary `target_company_share_of_booked_demos` `>=` `80`; as_of `2026-01-15`.
  - Candidate evidence IDs: `["case_209","campaign_12","scope_425","delivery_961","outcome-report_1966","secondary-report_2506","delivery_962","outcome-report_1968","secondary-report_2508","scope_426"]`.
  - Assessment: Not automatically better; requires verification that each cited snapshot/economic source applies to this ad, scope, and cutoff.

- `case_210`: previous `[{"ad_variant_id":"ad_136","scope":{"scope_id":"scope_427"},"allocation_usd":62.0},{"ad_variant_id":"ad_135","scope":{"scope_id":"scope_427"},"allocation_usd":63.0}]` -> candidate `[{"ad_variant_id":"ad_136","scope":{"scope_id":"scope_427"},"allocation_usd":62.0}]`.
  - Reason: Allocation set changed after snapshot/economic/eligibility gate recomputation.
  - Objective `cost_per_outcome`; secondary `first_exercise_test_failure_rate` `<=` `12`; as_of `2026-10-06`.
  - Candidate evidence IDs: `["case_210","campaign_29","scope_427","delivery_964","secondary-report_1033","delivery_965","outcome-report_1974","secondary-report_1034","ad-limit_90","scope_428"]`.
  - Assessment: Not automatically better; requires verification that each cited snapshot/economic source applies to this ad, scope, and cutoff.

- `case_211`: previous `[{"ad_variant_id":"ad_51","scope":{"scope_id":"scope_770"},"allocation_usd":125.0}]` -> candidate `[]`.
  - Reason: Candidate leaves budget unallocated because no remediated confirmed-primary/economic alternative passed.
  - Objective `net_value`; secondary `late_gift_delivery_rate` `<=` `8`; as_of `2026-12-19`.
  - Candidate evidence IDs: `["case_211","campaign_11","scope_769","delivery_1490","outcome-report_3135","secondary-report_1559","delivery_1491","outcome-report_3137","secondary-report_1560","scope_770","delivery_1492","outcome-report_3139","secondary-report_1561","delivery_1493","outcome-report_3141","secondary-report_1562"]`.
  - Assessment: Not automatically better; requires verification that each cited snapshot/economic source applies to this ad, scope, and cutoff.

- `case_212`: previous `[{"ad_variant_id":"ad_123","scope":{"scope_id":"scope_772"},"allocation_usd":77.0},{"ad_variant_id":"ad_124","scope":{"scope_id":"scope_772"},"allocation_usd":77.0},{"ad_variant_id":"ad_124","scope":{"scope_id":"scope_773"},"allocation_usd":1.0}]` -> candidate `[]`.
  - Reason: Candidate leaves budget unallocated because no remediated confirmed-primary/economic alternative passed.
  - Objective `net_value`; secondary `coastal_collection_return_rate` `<=` `8`; as_of `2026-06-18`.
  - Candidate evidence IDs: `["case_212","campaign_26","scope_772","delivery_1497","outcome-report_3149","secondary-report_1566","ad-limit_217","delivery_1496","outcome-report_3147","secondary-report_1565","ad-limit_216","scope_773","delivery_1498","outcome-report_3151","secondary-report_1567"]`.
  - Assessment: Not automatically better; requires verification that each cited snapshot/economic source applies to this ad, scope, and cutoff.

- `case_222`: previous `[{"ad_variant_id":"ad_50","scope":{"scope_id":"scope_171"},"allocation_usd":125.0}]` -> candidate `[]`.
  - Reason: Candidate leaves budget unallocated because no remediated confirmed-primary/economic alternative passed.
  - Objective `net_value`; secondary `late_gift_delivery_rate` `<=` `8`; as_of `2026-12-19`.
  - Candidate evidence IDs: `["case_222","campaign_11","scope_171","delivery_591","outcome-report_1238","delivery_590","outcome-report_1236","secondary-report_681","scope_172"]`.
  - Assessment: Not automatically better; requires verification that each cited snapshot/economic source applies to this ad, scope, and cutoff.

- `case_225`: previous `[{"ad_variant_id":"ad_71","scope":{"scope_id":"scope_432"},"allocation_usd":75.0},{"ad_variant_id":"ad_72","scope":{"scope_id":"scope_431"},"allocation_usd":75.0}]` -> candidate `[{"ad_variant_id":"ad_71","scope":{"scope_id":"scope_432"},"allocation_usd":75.0}]`.
  - Reason: Allocation set changed after snapshot/economic/eligibility gate recomputation.
  - Objective `cost_per_outcome`; secondary `invalid_campaign_code_rate` `<=` `10`; as_of `2026-05-19`.
  - Candidate evidence IDs: `["case_225","campaign_16","scope_431","delivery_970","secondary-report_1039","scope_432","delivery_971","outcome-report_1988","secondary-report_1040","ad-limit_91"]`.
  - Assessment: Not automatically better; requires verification that each cited snapshot/economic source applies to this ad, scope, and cutoff.

- `case_227`: previous `[{"ad_variant_id":"ad_124","scope":{"scope_id":"scope_435"},"allocation_usd":77.0},{"ad_variant_id":"ad_123","scope":{"scope_id":"scope_435"},"allocation_usd":78.0}]` -> candidate `[]`.
  - Reason: Candidate leaves budget unallocated because no remediated confirmed-primary/economic alternative passed.
  - Objective `net_value`; secondary `coastal_collection_return_rate` `<=` `8`; as_of `2026-06-17`.
  - Candidate evidence IDs: `["case_227","campaign_26","scope_435","delivery_975","secondary-report_1044","delivery_976","outcome-report_1999","secondary-report_1045","ad-limit_92"]`.
  - Assessment: Not automatically better; requires verification that each cited snapshot/economic source applies to this ad, scope, and cutoff.

- `case_232`: previous `[{"ad_variant_id":"ad_101","scope":{"scope_id":"scope_440"},"allocation_usd":67.0},{"ad_variant_id":"ad_102","scope":{"scope_id":"scope_440"},"allocation_usd":68.0}]` -> candidate `[{"ad_variant_id":"ad_101","scope":{"scope_id":"scope_440"},"allocation_usd":67.0}]`.
  - Reason: Allocation set changed after snapshot/economic/eligibility gate recomputation.
  - Objective `cost_per_outcome`; secondary `paid_pickup_cancellation_rate` `<=` `8`; as_of `2026-07-22`.
  - Candidate evidence IDs: `["case_232","campaign_22","scope_440","delivery_984","outcome-report_2017","secondary-report_1053","ad-limit_93","delivery_983","secondary-report_1052","scope_441"]`.
  - Assessment: Not automatically better; requires verification that each cited snapshot/economic source applies to this ad, scope, and cutoff.

- `case_235`: previous `[{"ad_variant_id":"ad_55","scope":{"scope_id":"scope_442"},"allocation_usd":65.0},{"ad_variant_id":"ad_54","scope":{"scope_id":"scope_442"},"allocation_usd":65.0}]` -> candidate `[{"ad_variant_id":"ad_55","scope":{"scope_id":"scope_442"},"allocation_usd":65.0}]`.
  - Reason: Allocation set changed after snapshot/economic/eligibility gate recomputation.
  - Objective `cost_per_outcome`; secondary `qualified_demo_no_show_rate` `<=` `20`; as_of `2026-01-13`.
  - Candidate evidence IDs: `["case_235","campaign_12","scope_442","delivery_986","secondary-report_1055","delivery_987","outcome-report_2025","secondary-report_1056","ad-limit_94","scope_443"]`.
  - Assessment: Not automatically better; requires verification that each cited snapshot/economic source applies to this ad, scope, and cutoff.

- `case_243`: previous `[{"ad_variant_id":"ad_123","scope":{"scope_id":"scope_447"},"allocation_usd":155.0}]` -> candidate `[]`.
  - Reason: Candidate leaves budget unallocated because no remediated confirmed-primary/economic alternative passed.
  - Objective `net_value`; secondary `coastal_collection_return_rate` `<=` `8`; as_of `2026-06-21`.
  - Candidate evidence IDs: `["case_243","campaign_26","scope_447","delivery_994","outcome-report_2043","secondary-report_1063","delivery_995","outcome-report_2045","secondary-report_1064","scope_448"]`.
  - Assessment: Not automatically better; requires verification that each cited snapshot/economic source applies to this ad, scope, and cutoff.

- `case_245`: previous `[{"ad_variant_id":"ad_34","scope":{"scope_id":"scope_449"},"allocation_usd":150.0}]` -> candidate `[{"ad_variant_id":"ad_33","scope":{"scope_id":"scope_449"},"allocation_usd":150.0}]`.
  - Reason: Allocation set changed after snapshot/economic/eligibility gate recomputation.
  - Objective `net_value`; secondary `eligible_case_return_rate` `<=` `10`; as_of `2026-05-15`.
  - Candidate evidence IDs: `["case_245","campaign_07","scope_449","delivery_997","outcome-report_2052","secondary-report_1066","ad-limit_743","ad-limit_743","delivery_998","outcome-report_2051","secondary-report_1067","ad-limit_745","ad-limit_745","scope_450"]`.
  - Assessment: Not automatically better; requires verification that each cited snapshot/economic source applies to this ad, scope, and cutoff.

- `case_247`: previous `[{"ad_variant_id":"ad_131","scope":{"scope_id":"scope_451"},"allocation_usd":53.0}]` -> candidate `[{"ad_variant_id":"ad_132","scope":{"scope_id":"scope_451"},"allocation_usd":107.0}]`.
  - Reason: Allocation set changed after snapshot/economic/eligibility gate recomputation.
  - Objective `max_confirmed_outcomes`; secondary `first_sandbox_publish_failure_rate` `<=` `10`; as_of `2026-08-27`.
  - Candidate evidence IDs: `["case_247","campaign_28","scope_451","delivery_1000","outcome-report_2056","secondary-report_1069","ad-limit_731","ad-limit_731","delivery_1001","outcome-report_2058","secondary-report_1070","ad-limit_733","ad-limit_733","scope_452"]`.
  - Assessment: Not automatically better; requires verification that each cited snapshot/economic source applies to this ad, scope, and cutoff.

- `case_249`: previous `[{"ad_variant_id":"ad_192","scope":{"scope_id":"scope_792"},"allocation_usd":130.0}]` -> candidate `[{"ad_variant_id":"ad_193","scope":{"scope_id":"scope_792"},"allocation_usd":130.0}]`.
  - Reason: Allocation set changed after snapshot/economic/eligibility gate recomputation.
  - Objective `cost_per_outcome`; secondary `seven_day_uninstall_rate` `<=` `10`; as_of `2026-06-05`.
  - Candidate evidence IDs: `["case_249","campaign_03","scope_792","delivery_1531","outcome-report_5218","secondary-report_1600","video-segment_507","video-segment_508","video-segment_509","ad-limit_771","ad-limit_771","delivery_1532","outcome-report_5219","secondary-report_1601","video-segment_510","video-segment_511"]`.
  - Assessment: Not automatically better; requires verification that each cited snapshot/economic source applies to this ad, scope, and cutoff.

- `case_254`: previous `[{"ad_variant_id":"ad_128","scope":{"scope_id":"scope_454"},"allocation_usd":80.0},{"ad_variant_id":"ad_127","scope":{"scope_id":"scope_454"},"allocation_usd":80.0}]` -> candidate `[{"ad_variant_id":"ad_128","scope":{"scope_id":"scope_454"},"allocation_usd":80.0}]`.
  - Reason: Allocation set changed after snapshot/economic/eligibility gate recomputation.
  - Objective `cost_per_outcome`; secondary `featured_bar_substitution_rate` `<=` `10`; as_of `2026-05-05`.
  - Candidate evidence IDs: `["case_254","campaign_27","scope_454","delivery_1005","secondary-report_1074","delivery_1006","outcome-report_2069","secondary-report_1075","ad-limit_97"]`.
  - Assessment: Not automatically better; requires verification that each cited snapshot/economic source applies to this ad, scope, and cutoff.

- `case_260`: previous `[{"ad_variant_id":"ad_47","scope":{"scope_id":"scope_457"},"allocation_usd":60.0},{"ad_variant_id":"ad_46","scope":{"scope_id":"scope_457"},"allocation_usd":60.0}]` -> candidate `[{"ad_variant_id":"ad_47","scope":{"scope_id":"scope_457"},"allocation_usd":60.0}]`.
  - Reason: Allocation set changed after snapshot/economic/eligibility gate recomputation.
  - Objective `cost_per_outcome`; secondary `failed_guide_delivery_rate` `<=` `8`; as_of `2026-08-19`.
  - Candidate evidence IDs: `["case_260","campaign_10","scope_457","delivery_1010","secondary-report_1079","delivery_1011","outcome-report_2081","secondary-report_1080","ad-limit_98","scope_458"]`.
  - Assessment: Not automatically better; requires verification that each cited snapshot/economic source applies to this ad, scope, and cutoff.

- `case_263`: previous `[{"ad_variant_id":"ad_61","scope":{"scope_id":"scope_459"},"allocation_usd":67.0},{"ad_variant_id":"ad_58","scope":{"scope_id":"scope_459"},"allocation_usd":68.0}]` -> candidate `[{"ad_variant_id":"ad_61","scope":{"scope_id":"scope_459"},"allocation_usd":67.0}]`.
  - Reason: Allocation set changed after snapshot/economic/eligibility gate recomputation.
  - Objective `cost_per_outcome`; secondary `two_channel_publication_failure_rate` `<=` `12`; as_of `2026-04-07`.
  - Candidate evidence IDs: `["case_263","campaign_13","scope_459","delivery_1013","secondary-report_1082","delivery_1014","outcome-report_2089","secondary-report_1083","ad-limit_99","scope_460"]`.
  - Assessment: Not automatically better; requires verification that each cited snapshot/economic source applies to this ad, scope, and cutoff.

- `case_272`: previous `[{"ad_variant_id":"ad_09","scope":{"scope_id":"scope_463"},"allocation_usd":125.0}]` -> candidate `[{"ad_variant_id":"ad_11","scope":{"scope_id":"scope_463"},"allocation_usd":125.0}]`.
  - Reason: Allocation set changed after snapshot/economic/eligibility gate recomputation.
  - Objective `max_confirmed_outcomes`; secondary `late_gift_fulfillment_rate` `<=` `6`; as_of `2026-12-18`.
  - Candidate evidence IDs: `["case_272","campaign_02","scope_463","delivery_1019","outcome-report_2105","secondary-report_1088","delivery_1020","outcome-report_2104","secondary-report_1089","scope_464"]`.
  - Assessment: Not automatically better; requires verification that each cited snapshot/economic source applies to this ad, scope, and cutoff.

- `case_273`: previous `[{"ad_variant_id":"ad_50","scope":{"scope_id":"scope_1199"},"allocation_usd":125.0}]` -> candidate `[]`.
  - Reason: Candidate leaves budget unallocated because no remediated confirmed-primary/economic alternative passed.
  - Objective `net_value`; secondary `late_gift_delivery_rate` `<=` `8`; as_of `2026-12-20`.
  - Candidate evidence IDs: `["case_273","campaign_11","scope_1198","scope_1199","delivery_2125","outcome-report_4463","secondary-report_2173","delivery_2126","outcome-report_4465","secondary-report_2174","scope_1200"]`.
  - Assessment: Not automatically better; requires verification that each cited snapshot/economic source applies to this ad, scope, and cutoff.

- `case_281`: previous `[{"ad_variant_id":"ad_136","scope":{"scope_id":"scope_469"},"allocation_usd":62.0},{"ad_variant_id":"ad_135","scope":{"scope_id":"scope_469"},"allocation_usd":63.0}]` -> candidate `[{"ad_variant_id":"ad_136","scope":{"scope_id":"scope_469"},"allocation_usd":62.0}]`.
  - Reason: Allocation set changed after snapshot/economic/eligibility gate recomputation.
  - Objective `cost_per_outcome`; secondary `first_exercise_test_failure_rate` `<=` `12`; as_of `2026-10-06`.
  - Candidate evidence IDs: `["case_281","campaign_29","scope_469","delivery_1028","outcome-report_2125","secondary-report_1097","delivery_1029","outcome-report_2123","secondary-report_1098","ad-limit_100","scope_470"]`.
  - Assessment: Not automatically better; requires verification that each cited snapshot/economic source applies to this ad, scope, and cutoff.

- `case_285`: previous `[{"ad_variant_id":"ad_123","scope":{"scope_id":"scope_1213"},"allocation_usd":155.0}]` -> candidate `[]`.
  - Reason: Candidate leaves budget unallocated because no remediated confirmed-primary/economic alternative passed.
  - Objective `net_value`; secondary `coastal_collection_return_rate` `<=` `8`; as_of `2026-06-21`.
  - Candidate evidence IDs: `["case_285","campaign_26","scope_1212","scope_1213","delivery_2144","outcome-report_4503","secondary-report_2188","delivery_2145","outcome-report_4505","secondary-report_2189","scope_1214"]`.
  - Assessment: Not automatically better; requires verification that each cited snapshot/economic source applies to this ad, scope, and cutoff.

- `case_298`: previous `[{"ad_variant_id":"ad_34","scope":{"scope_id":"scope_477"},"allocation_usd":75.0},{"ad_variant_id":"ad_33","scope":{"scope_id":"scope_477"},"allocation_usd":75.0}]` -> candidate `[{"ad_variant_id":"ad_34","scope":{"scope_id":"scope_477"},"allocation_usd":75.0}]`.
  - Reason: Allocation set changed after snapshot/economic/eligibility gate recomputation.
  - Objective `cost_per_outcome`; secondary `eligible_case_return_rate` `<=` `10`; as_of `2026-05-13`.
  - Candidate evidence IDs: `["case_298","campaign_07","scope_477","delivery_1040","secondary-report_1109","delivery_1041","outcome-report_2151","secondary-report_1110","ad-limit_101"]`.
  - Assessment: Not automatically better; requires verification that each cited snapshot/economic source applies to this ad, scope, and cutoff.

- `case_304`: previous `[{"ad_variant_id":"ad_123","scope":{"scope_id":"scope_1227"},"allocation_usd":155.0}]` -> candidate `[]`.
  - Reason: Candidate leaves budget unallocated because no remediated confirmed-primary/economic alternative passed.
  - Objective `net_value`; secondary `coastal_collection_return_rate` `<=` `8`; as_of `2026-06-19`.
  - Candidate evidence IDs: `["case_304","campaign_26","scope_1227","delivery_2163","outcome-report_4544","secondary-report_2203","delivery_2164","outcome-report_4546","secondary-report_2204","scope_1228"]`.
  - Assessment: Not automatically better; requires verification that each cited snapshot/economic source applies to this ad, scope, and cutoff.

- `case_307`: previous `[{"ad_variant_id":"ad_41","scope":{"scope_id":"scope_480"},"allocation_usd":75.0}]` -> candidate `[{"ad_variant_id":"ad_42","scope":{"scope_id":"scope_480"},"allocation_usd":151.0}]`.
  - Reason: Allocation set changed after snapshot/economic/eligibility gate recomputation.
  - Objective `max_confirmed_outcomes`; secondary `eligible_fold8_return_rate` `<=` `10`; as_of `2026-03-26`.
  - Candidate evidence IDs: `["case_307","campaign_09","scope_480","delivery_1045","outcome-report_2161","secondary-report_1114","ad-limit_716","ad-limit_716","delivery_1046","outcome-report_2163","secondary-report_1115","ad-limit_718","ad-limit_718","scope_481"]`.
  - Assessment: Not automatically better; requires verification that each cited snapshot/economic source applies to this ad, scope, and cutoff.

- `case_311`: previous `[{"ad_variant_id":"ad_132","scope":{"scope_id":"scope_486"},"allocation_usd":60.0},{"ad_variant_id":"ad_131","scope":{"scope_id":"scope_486"},"allocation_usd":60.0}]` -> candidate `[{"ad_variant_id":"ad_132","scope":{"scope_id":"scope_486"},"allocation_usd":60.0}]`.
  - Reason: Allocation set changed after snapshot/economic/eligibility gate recomputation.
  - Objective `cost_per_outcome`; secondary `first_sandbox_publish_failure_rate` `<=` `10`; as_of `2026-08-25`.
  - Candidate evidence IDs: `["case_311","campaign_28","scope_486","delivery_1054","secondary-report_1123","delivery_1055","outcome-report_2182","secondary-report_1124","ad-limit_102"]`.
  - Assessment: Not automatically better; requires verification that each cited snapshot/economic source applies to this ad, scope, and cutoff.

- `case_323`: previous `[{"ad_variant_id":"ad_01","scope":{"scope_id":"scope_490"},"allocation_usd":120.0}]` -> candidate `[{"ad_variant_id":"ad_05","scope":{"scope_id":"scope_490"},"allocation_usd":120.0}]`.
  - Reason: Allocation set changed after snapshot/economic/eligibility gate recomputation.
  - Objective `cost_per_outcome`; secondary `kit_eligibility_rejection_rate` `<=` `12`; as_of `2026-01-29`.
  - Candidate evidence IDs: `["case_323","campaign_01","scope_490","delivery_1061","outcome-report_2200","secondary-report_1130","delivery_1062","outcome-report_2199","secondary-report_1131","scope_491"]`.
  - Assessment: Not automatically better; requires verification that each cited snapshot/economic source applies to this ad, scope, and cutoff.

- `case_327`: previous `[{"ad_variant_id":"ad_86","scope":{"scope_id":"scope_492"},"allocation_usd":60.0},{"ad_variant_id":"ad_85","scope":{"scope_id":"scope_492"},"allocation_usd":60.0}]` -> candidate `[{"ad_variant_id":"ad_86","scope":{"scope_id":"scope_492"},"allocation_usd":60.0}]`.
  - Reason: Allocation set changed after snapshot/economic/eligibility gate recomputation.
  - Objective `cost_per_outcome`; secondary `first_order_delivery_failure_rate` `<=` `10`; as_of `2026-11-17`.
  - Candidate evidence IDs: `["case_327","campaign_19","scope_492","delivery_1064","secondary-report_1133","delivery_1065","outcome-report_2205","secondary-report_1134","ad-limit_104"]`.
  - Assessment: Not automatically better; requires verification that each cited snapshot/economic source applies to this ad, scope, and cutoff.

- `case_339`: previous `[{"ad_variant_id":"ad_50","scope":{"scope_id":"scope_498"},"allocation_usd":125.0}]` -> candidate `[]`.
  - Reason: Candidate leaves budget unallocated because no remediated confirmed-primary/economic alternative passed.
  - Objective `net_value`; secondary `late_gift_delivery_rate` `<=` `8`; as_of `2026-12-18`.
  - Candidate evidence IDs: `["case_339","campaign_11","scope_498","delivery_1072","outcome-report_2223","secondary-report_1141","delivery_1073","outcome-report_2225","secondary-report_1142","scope_499"]`.
  - Assessment: Not automatically better; requires verification that each cited snapshot/economic source applies to this ad, scope, and cutoff.

- `case_364`: previous `[{"ad_variant_id":"ad_123","scope":{"scope_id":"scope_1258"},"allocation_usd":155.0}]` -> candidate `[]`.
  - Reason: Candidate leaves budget unallocated because no remediated confirmed-primary/economic alternative passed.
  - Objective `net_value`; secondary `coastal_collection_return_rate` `<=` `8`; as_of `2026-06-21`.
  - Candidate evidence IDs: `["case_364","campaign_26","scope_1257","scope_1258","delivery_2204","outcome-report_4631","secondary-report_2236","delivery_2205","outcome-report_4633","secondary-report_2237","scope_1259"]`.
  - Assessment: Not automatically better; requires verification that each cited snapshot/economic source applies to this ad, scope, and cutoff.

- `case_366`: previous `[{"ad_variant_id":"ad_29","scope":{"scope_id":"scope_517"},"allocation_usd":72.0},{"ad_variant_id":"ad_28","scope":{"scope_id":"scope_517"},"allocation_usd":73.0}]` -> candidate `[{"ad_variant_id":"ad_29","scope":{"scope_id":"scope_517"},"allocation_usd":72.0}]`.
  - Reason: Allocation set changed after snapshot/economic/eligibility gate recomputation.
  - Objective `cost_per_outcome`; secondary `number_transfer_failure_rate` `<=` `10`; as_of `2026-03-11`.
  - Candidate evidence IDs: `["case_366","campaign_06","scope_517","delivery_1101","secondary-report_1170","delivery_1102","outcome-report_2290","secondary-report_1171","ad-limit_106","scope_518"]`.
  - Assessment: Not automatically better; requires verification that each cited snapshot/economic source applies to this ad, scope, and cutoff.

- `case_390`: previous `[{"ad_variant_id":"ad_118","scope":{"scope_id":"scope_529"},"allocation_usd":75.0},{"ad_variant_id":"ad_117","scope":{"scope_id":"scope_529"},"allocation_usd":75.0}]` -> candidate `[{"ad_variant_id":"ad_118","scope":{"scope_id":"scope_529"},"allocation_usd":75.0}]`.
  - Reason: Allocation set changed after snapshot/economic/eligibility gate recomputation.
  - Objective `cost_per_outcome`; secondary `eligible_soundgear_clips_return_rate` `<=` `10`; as_of `2026-07-14`.
  - Candidate evidence IDs: `["case_390","campaign_25","scope_529","delivery_1119","secondary-report_1188","delivery_1120","outcome-report_2332","secondary-report_1189","ad-limit_107"]`.
  - Assessment: Not automatically better; requires verification that each cited snapshot/economic source applies to this ad, scope, and cutoff.

- `case_399`: previous `[{"ad_variant_id":"ad_123","scope":{"scope_id":"scope_233"},"allocation_usd":155.0}]` -> candidate `[]`.
  - Reason: Candidate leaves budget unallocated because no remediated confirmed-primary/economic alternative passed.
  - Objective `net_value`; secondary `coastal_collection_return_rate` `<=` `8`; as_of `2026-06-20`.
  - Candidate evidence IDs: `["case_399","campaign_26","scope_233","delivery_684","outcome-report_1424","secondary-report_780","delivery_685","outcome-report_1426","scope_234"]`.
  - Assessment: Not automatically better; requires verification that each cited snapshot/economic source applies to this ad, scope, and cutoff.

- `case_406`: previous `[{"ad_variant_id":"ad_114","scope":{"scope_id":"scope_534"},"allocation_usd":72.0},{"ad_variant_id":"ad_113","scope":{"scope_id":"scope_534"},"allocation_usd":73.0}]` -> candidate `[{"ad_variant_id":"ad_114","scope":{"scope_id":"scope_534"},"allocation_usd":72.0}]`.
  - Reason: Allocation set changed after snapshot/economic/eligibility gate recomputation.
  - Objective `cost_per_outcome`; secondary `post_publish_verification_failure_rate` `<=` `10`; as_of `2026-02-04`.
  - Candidate evidence IDs: `["case_406","campaign_24","scope_534","delivery_1127","secondary-report_1196","delivery_1128","outcome-report_2349","secondary-report_1197","ad-limit_108","scope_535"]`.
  - Assessment: Not automatically better; requires verification that each cited snapshot/economic source applies to this ad, scope, and cutoff.

- `case_407`: previous `[{"ad_variant_id":"ad_50","scope":{"scope_id":"scope_1279"},"allocation_usd":125.0}]` -> candidate `[]`.
  - Reason: Candidate leaves budget unallocated because no remediated confirmed-primary/economic alternative passed.
  - Objective `net_value`; secondary `late_gift_delivery_rate` `<=` `8`; as_of `2026-12-18`.
  - Candidate evidence IDs: `["case_407","campaign_11","scope_1279","delivery_2235","outcome-report_4697","secondary-report_2263","delivery_2236","outcome-report_4699","secondary-report_2264","scope_1280"]`.
  - Assessment: Not automatically better; requires verification that each cited snapshot/economic source applies to this ad, scope, and cutoff.

- `case_432`: previous `[{"ad_variant_id":"ad_23","scope":{"scope_id":"scope_552"},"allocation_usd":67.0},{"ad_variant_id":"ad_21","scope":{"scope_id":"scope_552"},"allocation_usd":68.0}]` -> candidate `[{"ad_variant_id":"ad_23","scope":{"scope_id":"scope_552"},"allocation_usd":67.0}]`.
  - Reason: Allocation set changed after snapshot/economic/eligibility gate recomputation.
  - Objective `cost_per_outcome`; secondary `rejected_eligible_area_claim_rate` `<=` `8`; as_of `2026-12-09`.
  - Candidate evidence IDs: `["case_432","campaign_04","scope_552","delivery_1154","secondary-report_1223","delivery_1155","outcome-report_2410","secondary-report_1224","ad-limit_112","scope_553"]`.
  - Assessment: Not automatically better; requires verification that each cited snapshot/economic source applies to this ad, scope, and cutoff.

- `case_440`: previous `[{"ad_variant_id":"ad_28","scope":{"scope_id":"scope_556"},"allocation_usd":65.0}]` -> candidate `[{"ad_variant_id":"ad_29","scope":{"scope_id":"scope_556"},"allocation_usd":138.0}]`.
  - Reason: Allocation set changed after snapshot/economic/eligibility gate recomputation.
  - Objective `max_confirmed_outcomes`; secondary `number_transfer_failure_rate` `<=` `10`; as_of `2026-03-13`.
  - Candidate evidence IDs: `["case_440","campaign_06","scope_556","delivery_1160","outcome-report_2424","secondary-report_1229","ad-limit_710","ad-limit_710","delivery_1161","outcome-report_2426","secondary-report_1230","ad-limit_712","ad-limit_712","scope_557"]`.
  - Assessment: Not automatically better; requires verification that each cited snapshot/economic source applies to this ad, scope, and cutoff.

- `case_451`: previous `[{"ad_variant_id":"ad_50","scope":{"scope_id":"scope_1294"},"allocation_usd":125.0}]` -> candidate `[]`.
  - Reason: Candidate leaves budget unallocated because no remediated confirmed-primary/economic alternative passed.
  - Objective `net_value`; secondary `late_gift_delivery_rate` `<=` `8`; as_of `2026-12-18`.
  - Candidate evidence IDs: `["case_451","campaign_11","scope_1294","delivery_2256","outcome-report_4741","secondary-report_2281","delivery_2257","outcome-report_4743","secondary-report_2282","scope_1295"]`.
  - Assessment: Not automatically better; requires verification that each cited snapshot/economic source applies to this ad, scope, and cutoff.

- `case_458`: previous `[{"ad_variant_id":"ad_159","scope":{"scope_id":"scope_169"},"allocation_usd":125.0}]` -> candidate `[]`.
  - Reason: Candidate leaves budget unallocated because no remediated confirmed-primary/economic alternative passed.
  - Objective `net_value`; secondary `late_gift_delivery_rate` `<=` `8`; as_of `2026-12-19`.
  - Candidate evidence IDs: `["case_458","campaign_11","scope_169","delivery_588","outcome-report_1232","secondary-report_679","delivery_587","outcome-report_1230","secondary-report_678","scope_170"]`.
  - Assessment: Not automatically better; requires verification that each cited snapshot/economic source applies to this ad, scope, and cutoff.

- `case_460`: previous `[{"ad_variant_id":"ad_123","scope":{"scope_id":"scope_935"},"allocation_usd":155.0}]` -> candidate `[]`.
  - Reason: Candidate leaves budget unallocated because no remediated confirmed-primary/economic alternative passed.
  - Objective `net_value`; secondary `coastal_collection_return_rate` `<=` `8`; as_of `2026-06-20`.
  - Candidate evidence IDs: `["case_460","campaign_26","scope_935","delivery_1745","outcome-report_3668","secondary-report_1814","delivery_1746","outcome-report_3670","secondary-report_1815","scope_936","delivery_1747","outcome-report_3672","secondary-report_1816","delivery_1748","outcome-report_3674","secondary-report_1817"]`.
  - Assessment: Not automatically better; requires verification that each cited snapshot/economic source applies to this ad, scope, and cutoff.

- `case_468`: previous `[{"ad_variant_id":"ad_123","scope":{"scope_id":"scope_947"},"allocation_usd":155.0}]` -> candidate `[]`.
  - Reason: Candidate leaves budget unallocated because no remediated confirmed-primary/economic alternative passed.
  - Objective `net_value`; secondary `coastal_collection_return_rate` `<=` `8`; as_of `2026-06-18`.
  - Candidate evidence IDs: `["case_468","campaign_26","scope_947","delivery_1764","outcome-report_3707","secondary-report_1833","ad-limit_365","scope_948","delivery_1765","outcome-report_3709","secondary-report_1834","ad-limit_367"]`.
  - Assessment: Not automatically better; requires verification that each cited snapshot/economic source applies to this ad, scope, and cutoff.

- `case_470`: previous `[{"ad_variant_id":"ad_101","scope":{"scope_id":"scope_564"},"allocation_usd":135.0}]` -> candidate `[]`.
  - Reason: Candidate leaves budget unallocated because no remediated confirmed-primary/economic alternative passed.
  - Objective `net_value`; secondary `paid_pickup_cancellation_rate` `<=` `8`; as_of `2026-07-24`.
  - Candidate evidence IDs: `["case_470","campaign_22","scope_564","delivery_1173","outcome-report_2451","secondary-report_1242","ad-limit_740","ad-limit_740","delivery_1172","outcome-report_2452","secondary-report_1241","ad-limit_742","ad-limit_742","scope_565"]`.
  - Assessment: Not automatically better; requires verification that each cited snapshot/economic source applies to this ad, scope, and cutoff.

- `case_472`: previous `[{"ad_variant_id":"ad_51","scope":{"scope_id":"scope_949"},"allocation_usd":62.0},{"ad_variant_id":"ad_50","scope":{"scope_id":"scope_949"},"allocation_usd":62.0},{"ad_variant_id":"ad_51","scope":{"scope_id":"scope_950"},"allocation_usd":1.0}]` -> candidate `[]`.
  - Reason: Candidate leaves budget unallocated because no remediated confirmed-primary/economic alternative passed.
  - Objective `net_value`; secondary `late_gift_delivery_rate` `<=` `8`; as_of `2026-12-17`.
  - Candidate evidence IDs: `["case_472","campaign_11","scope_949","delivery_1766","outcome-report_3711","secondary-report_1835","ad-limit_368","delivery_1767","outcome-report_3713","secondary-report_1836","ad-limit_369","scope_950","delivery_1768","outcome-report_3715","secondary-report_1837"]`.
  - Assessment: Not automatically better; requires verification that each cited snapshot/economic source applies to this ad, scope, and cutoff.

- `case_474`: previous `[{"ad_variant_id":"ad_182","scope":{"scope_id":"scope_231"},"allocation_usd":155.0}]` -> candidate `[]`.
  - Reason: Candidate leaves budget unallocated because no remediated confirmed-primary/economic alternative passed.
  - Objective `net_value`; secondary `coastal_collection_return_rate` `<=` `8`; as_of `2026-06-20`.
  - Candidate evidence IDs: `["case_474","campaign_26","scope_231","delivery_681","outcome-report_1418","secondary-report_777","delivery_682","outcome-report_1420","secondary-report_778","scope_232"]`.
  - Assessment: Not automatically better; requires verification that each cited snapshot/economic source applies to this ad, scope, and cutoff.

- `case_477`: previous `[{"ad_variant_id":"ad_13","scope":{"scope_id":"scope_568"},"allocation_usd":57.0}]` -> candidate `[{"ad_variant_id":"ad_12","scope":{"scope_id":"scope_568"},"allocation_usd":116.0}]`.
  - Reason: Allocation set changed after snapshot/economic/eligibility gate recomputation.
  - Objective `max_confirmed_outcomes`; secondary `seven_day_uninstall_rate` `<=` `10`; as_of `2026-06-04`.
  - Candidate evidence IDs: `["case_477","campaign_03","scope_568","delivery_1179","outcome-report_2464","secondary-report_1248","ad-limit_719","ad-limit_719","delivery_1178","outcome-report_2462","secondary-report_1247","ad-limit_721","ad-limit_721","scope_569"]`.
  - Assessment: Not automatically better; requires verification that each cited snapshot/economic source applies to this ad, scope, and cutoff.

- `case_482`: previous `[{"ad_variant_id":"ad_101","scope":{"scope_id":"scope_574"},"allocation_usd":67.0},{"ad_variant_id":"ad_102","scope":{"scope_id":"scope_574"},"allocation_usd":68.0}]` -> candidate `[{"ad_variant_id":"ad_101","scope":{"scope_id":"scope_574"},"allocation_usd":67.0}]`.
  - Reason: Allocation set changed after snapshot/economic/eligibility gate recomputation.
  - Objective `cost_per_outcome`; secondary `paid_pickup_cancellation_rate` `<=` `8`; as_of `2026-07-22`.
  - Candidate evidence IDs: `["case_482","campaign_22","scope_574","delivery_1188","outcome-report_2482","secondary-report_1257","ad-limit_113","delivery_1187","outcome-report_2484","secondary-report_1256","scope_575"]`.
  - Assessment: Not automatically better; requires verification that each cited snapshot/economic source applies to this ad, scope, and cutoff.

- `case_487`: previous `[{"ad_variant_id":"ad_05","scope":{"scope_id":"scope_576"},"allocation_usd":60.0},{"ad_variant_id":"ad_01","scope":{"scope_id":"scope_576"},"allocation_usd":60.0}]` -> candidate `[{"ad_variant_id":"ad_05","scope":{"scope_id":"scope_576"},"allocation_usd":60.0}]`.
  - Reason: Allocation set changed after snapshot/economic/eligibility gate recomputation.
  - Objective `cost_per_outcome`; secondary `kit_eligibility_rejection_rate` `<=` `12`; as_of `2026-01-27`.
  - Candidate evidence IDs: `["case_487","campaign_01","scope_576","delivery_1190","secondary-report_1259","delivery_1191","outcome-report_2490","secondary-report_1260","ad-limit_114"]`.
  - Assessment: Not automatically better; requires verification that each cited snapshot/economic source applies to this ad, scope, and cutoff.

- `case_492`: previous `[{"ad_variant_id":"ad_124","scope":{"scope_id":"scope_967"},"allocation_usd":77.0}]` -> candidate `[]`.
  - Reason: Candidate leaves budget unallocated because no remediated confirmed-primary/economic alternative passed.
  - Objective `net_value`; secondary `coastal_collection_return_rate` `<=` `8`; as_of `2026-06-18`.
  - Candidate evidence IDs: `["case_492","campaign_26","scope_966","delivery_1787","outcome-report_3754","secondary-report_1856","ad-limit_387","scope_967","delivery_1788","outcome-report_3756","secondary-report_1857","ad-limit_389"]`.
  - Assessment: Not automatically better; requires verification that each cited snapshot/economic source applies to this ad, scope, and cutoff.

- `case_498`: previous `[{"ad_variant_id":"ad_68","scope":{"scope_id":"scope_583"},"allocation_usd":72.0},{"ad_variant_id":"ad_67","scope":{"scope_id":"scope_583"},"allocation_usd":73.0}]` -> candidate `[{"ad_variant_id":"ad_68","scope":{"scope_id":"scope_583"},"allocation_usd":72.0}]`.
  - Reason: Allocation set changed after snapshot/economic/eligibility gate recomputation.
  - Objective `cost_per_outcome`; secondary `stock_related_cancellation_rate` `<=` `8`; as_of `2026-12-16`.
  - Candidate evidence IDs: `["case_498","campaign_15","scope_583","delivery_1201","secondary-report_1270","delivery_1202","outcome-report_2513","secondary-report_1271","ad-limit_115"]`.
  - Assessment: Not automatically better; requires verification that each cited snapshot/economic source applies to this ad, scope, and cutoff.

- `case_513`: previous `[{"ad_variant_id":"ad_101","scope":{"scope_id":"scope_1323"},"allocation_usd":135.0}]` -> candidate `[{"ad_variant_id":"ad_102","scope":{"scope_id":"scope_1323"},"allocation_usd":135.0}]`.
  - Reason: Allocation set changed after snapshot/economic/eligibility gate recomputation.
  - Objective `cost_per_outcome`; secondary `paid_pickup_cancellation_rate` `<=` `8`; as_of `2026-07-24`.
  - Candidate evidence IDs: `["case_513","campaign_22","scope_1323","delivery_2296","outcome-report_4823","secondary-report_2499","ad-limit_656","delivery_2295","outcome-report_4821","secondary-report_2314","ad-limit_659","scope_1324"]`.
  - Assessment: Not automatically better; requires verification that each cited snapshot/economic source applies to this ad, scope, and cutoff.

- `case_518`: previous `[{"ad_variant_id":"ad_128","scope":{"scope_id":"scope_594"},"allocation_usd":160.0}]` -> candidate `[{"ad_variant_id":"ad_127","scope":{"scope_id":"scope_594"},"allocation_usd":160.0}]`.
  - Reason: Allocation set changed after snapshot/economic/eligibility gate recomputation.
  - Objective `net_value`; secondary `featured_bar_substitution_rate` `<=` `10`; as_of `2026-05-07`.
  - Candidate evidence IDs: `["case_518","campaign_27","scope_594","delivery_1218","outcome-report_2551","secondary-report_1287","ad-limit_764","ad-limit_764","delivery_1219","outcome-report_2550","secondary-report_1288","ad-limit_766","ad-limit_766","scope_595"]`.
  - Assessment: Not automatically better; requires verification that each cited snapshot/economic source applies to this ad, scope, and cutoff.

- `case_522`: previous `[{"ad_variant_id":"ad_93","scope":{"scope_id":"scope_600"},"allocation_usd":62.0},{"ad_variant_id":"ad_92","scope":{"scope_id":"scope_600"},"allocation_usd":63.0}]` -> candidate `[{"ad_variant_id":"ad_93","scope":{"scope_id":"scope_600"},"allocation_usd":62.0}]`.
  - Reason: Allocation set changed after snapshot/economic/eligibility gate recomputation.
  - Objective `cost_per_outcome`; secondary `eligible_air_monarch_iv_return_rate` `<=` `10`; as_of `2026-09-23`.
  - Candidate evidence IDs: `["case_522","campaign_20","scope_600","delivery_1227","secondary-report_1296","delivery_1228","outcome-report_2569","secondary-report_1297","ad-limit_116"]`.
  - Assessment: Not automatically better; requires verification that each cited snapshot/economic source applies to this ad, scope, and cutoff.

- `case_525`: previous `[{"ad_variant_id":"ad_108","scope":{"scope_id":"scope_601"},"allocation_usd":70.0},{"ad_variant_id":"ad_107","scope":{"scope_id":"scope_601"},"allocation_usd":70.0}]` -> candidate `[{"ad_variant_id":"ad_108","scope":{"scope_id":"scope_601"},"allocation_usd":70.0}]`.
  - Reason: Allocation set changed after snapshot/economic/eligibility gate recomputation.
  - Objective `cost_per_outcome`; secondary `live_mode_misrouting_rate` `<=` `2`; as_of `2026-10-21`.
  - Candidate evidence IDs: `["case_525","campaign_23","scope_601","delivery_1229","secondary-report_1298","delivery_1230","outcome-report_2574","secondary-report_1299","ad-limit_117","scope_602"]`.
  - Assessment: Not automatically better; requires verification that each cited snapshot/economic source applies to this ad, scope, and cutoff.

- `case_545`: previous `[{"ad_variant_id":"ad_98","scope":{"scope_id":"scope_608"},"allocation_usd":65.0},{"ad_variant_id":"ad_97","scope":{"scope_id":"scope_608"},"allocation_usd":65.0}]` -> candidate `[{"ad_variant_id":"ad_98","scope":{"scope_id":"scope_608"},"allocation_usd":65.0}]`.
  - Reason: Allocation set changed after snapshot/economic/eligibility gate recomputation.
  - Objective `cost_per_outcome`; secondary `seven_day_uninstall_rate` `<=` `10`; as_of `2026-10-14`.
  - Candidate evidence IDs: `["case_545","campaign_21","scope_608","delivery_1240","secondary-report_1309","delivery_1241","outcome-report_2600","secondary-report_1310","ad-limit_119"]`.
  - Assessment: Not automatically better; requires verification that each cited snapshot/economic source applies to this ad, scope, and cutoff.

- `case_547`: previous `[{"ad_variant_id":"ad_124","scope":{"scope_id":"scope_1011"},"allocation_usd":155.0}]` -> candidate `[]`.
  - Reason: Candidate leaves budget unallocated because no remediated confirmed-primary/economic alternative passed.
  - Objective `net_value`; secondary `coastal_collection_return_rate` `<=` `8`; as_of `2026-06-20`.
  - Candidate evidence IDs: `["case_547","campaign_26","scope_1010","delivery_1852","outcome-report_3893","secondary-report_1921","delivery_1853","outcome-report_3895","secondary-report_1922","scope_1011","delivery_1854","outcome-report_3897","secondary-report_1923","delivery_1855","outcome-report_3899","secondary-report_1924"]`.
  - Assessment: Not automatically better; requires verification that each cited snapshot/economic source applies to this ad, scope, and cutoff.

- `case_55`: previous `[{"ad_variant_id":"ad_47","scope":{"scope_id":"scope_338"},"allocation_usd":60.0},{"ad_variant_id":"ad_46","scope":{"scope_id":"scope_338"},"allocation_usd":60.0}]` -> candidate `[{"ad_variant_id":"ad_47","scope":{"scope_id":"scope_338"},"allocation_usd":60.0}]`.
  - Reason: Allocation set changed after snapshot/economic/eligibility gate recomputation.
  - Objective `cost_per_outcome`; secondary `failed_guide_delivery_rate` `<=` `8`; as_of `2026-08-19`.
  - Candidate evidence IDs: `["case_55","campaign_10","scope_338","delivery_828","outcome-report_1661","secondary-report_897","delivery_829","outcome-report_1659","secondary-report_898","ad-limit_72","scope_339"]`.
  - Assessment: Not automatically better; requires verification that each cited snapshot/economic source applies to this ad, scope, and cutoff.

- `case_554`: previous `[{"ad_variant_id":"ad_113","scope":{"scope_id":"scope_617"},"allocation_usd":145.0}]` -> candidate `[{"ad_variant_id":"ad_114","scope":{"scope_id":"scope_617"},"allocation_usd":145.0}]`.
  - Reason: Allocation set changed after snapshot/economic/eligibility gate recomputation.
  - Objective `cost_per_outcome`; secondary `post_publish_verification_failure_rate` `<=` `10`; as_of `2026-02-06`.
  - Candidate evidence IDs: `["case_554","campaign_24","scope_617","delivery_1254","outcome-report_2633","secondary-report_1323","delivery_1255","outcome-report_2632","secondary-report_1324","scope_618"]`.
  - Assessment: Not automatically better; requires verification that each cited snapshot/economic source applies to this ad, scope, and cutoff.

- `case_555`: previous `[{"ad_variant_id":"ad_64","scope":{"scope_id":"scope_619"},"allocation_usd":70.0},{"ad_variant_id":"ad_63","scope":{"scope_id":"scope_619"},"allocation_usd":70.0}]` -> candidate `[{"ad_variant_id":"ad_64","scope":{"scope_id":"scope_619"},"allocation_usd":70.0}]`.
  - Reason: Allocation set changed after snapshot/economic/eligibility gate recomputation.
  - Objective `cost_per_outcome`; secondary `install_eligibility_rejection_rate` `<=` `5`; as_of `2026-09-15`.
  - Candidate evidence IDs: `["case_555","campaign_14","scope_619","delivery_1257","secondary-report_1326","delivery_1258","outcome-report_2638","secondary-report_1327","ad-limit_120"]`.
  - Assessment: Not automatically better; requires verification that each cited snapshot/economic source applies to this ad, scope, and cutoff.

- `case_557`: previous `[{"ad_variant_id":"ad_51","scope":{"scope_id":"scope_1018"},"allocation_usd":62.0}]` -> candidate `[]`.
  - Reason: Candidate leaves budget unallocated because no remediated confirmed-primary/economic alternative passed.
  - Objective `net_value`; secondary `late_gift_delivery_rate` `<=` `8`; as_of `2026-12-17`.
  - Candidate evidence IDs: `["case_557","campaign_11","scope_1017","delivery_1864","outcome-report_3919","secondary-report_1933","ad-limit_429","scope_1018","delivery_1865","outcome-report_3921","secondary-report_1934","ad-limit_431"]`.
  - Assessment: Not automatically better; requires verification that each cited snapshot/economic source applies to this ad, scope, and cutoff.

- `case_559`: previous `[{"ad_variant_id":"ad_51","scope":{"scope_id":"scope_622"},"allocation_usd":62.0},{"ad_variant_id":"ad_50","scope":{"scope_id":"scope_622"},"allocation_usd":63.0}]` -> candidate `[]`.
  - Reason: Candidate leaves budget unallocated because no remediated confirmed-primary/economic alternative passed.
  - Objective `net_value`; secondary `late_gift_delivery_rate` `<=` `8`; as_of `2026-12-16`.
  - Candidate evidence IDs: `["case_559","campaign_11","scope_622","delivery_1262","secondary-report_1331","delivery_1263","outcome-report_2650","secondary-report_1332","ad-limit_121"]`.
  - Assessment: Not automatically better; requires verification that each cited snapshot/economic source applies to this ad, scope, and cutoff.

- `case_571`: previous `[{"ad_variant_id":"ad_23","scope":{"scope_id":"scope_628"},"allocation_usd":67.0},{"ad_variant_id":"ad_21","scope":{"scope_id":"scope_628"},"allocation_usd":68.0}]` -> candidate `[{"ad_variant_id":"ad_23","scope":{"scope_id":"scope_628"},"allocation_usd":67.0}]`.
  - Reason: Allocation set changed after snapshot/economic/eligibility gate recomputation.
  - Objective `cost_per_outcome`; secondary `rejected_eligible_area_claim_rate` `<=` `8`; as_of `2026-12-09`.
  - Candidate evidence IDs: `["case_571","campaign_04","scope_628","delivery_1272","outcome-report_2674","secondary-report_1341","delivery_1273","outcome-report_2672","secondary-report_1342","ad-limit_123","scope_629"]`.
  - Assessment: Not automatically better; requires verification that each cited snapshot/economic source applies to this ad, scope, and cutoff.

- `case_577`: previous `[{"ad_variant_id":"ad_51","scope":{"scope_id":"scope_630"},"allocation_usd":125.0}]` -> candidate `[]`.
  - Reason: Candidate leaves budget unallocated because no remediated confirmed-primary/economic alternative passed.
  - Objective `net_value`; secondary `late_gift_delivery_rate` `<=` `8`; as_of `2026-12-20`.
  - Candidate evidence IDs: `["case_577","campaign_11","scope_630","delivery_1275","outcome-report_2679","secondary-report_1344","delivery_1276","outcome-report_2681","secondary-report_1345","scope_631"]`.
  - Assessment: Not automatically better; requires verification that each cited snapshot/economic source applies to this ad, scope, and cutoff.

- `case_578`: previous `[{"ad_variant_id":"ad_108","scope":{"scope_id":"scope_632"},"allocation_usd":70.0},{"ad_variant_id":"ad_107","scope":{"scope_id":"scope_632"},"allocation_usd":70.0}]` -> candidate `[{"ad_variant_id":"ad_108","scope":{"scope_id":"scope_632"},"allocation_usd":70.0}]`.
  - Reason: Allocation set changed after snapshot/economic/eligibility gate recomputation.
  - Objective `cost_per_outcome`; secondary `live_mode_misrouting_rate` `<=` `2`; as_of `2026-10-21`.
  - Candidate evidence IDs: `["case_578","campaign_23","scope_632","delivery_1278","outcome-report_2688","secondary-report_1347","delivery_1279","outcome-report_2686","secondary-report_1348","ad-limit_124","scope_633"]`.
  - Assessment: Not automatically better; requires verification that each cited snapshot/economic source applies to this ad, scope, and cutoff.

- `case_589`: previous `[{"ad_variant_id":"ad_50","scope":{"scope_id":"scope_1037"},"allocation_usd":125.0}]` -> candidate `[]`.
  - Reason: Candidate leaves budget unallocated because no remediated confirmed-primary/economic alternative passed.
  - Objective `net_value`; secondary `late_gift_delivery_rate` `<=` `8`; as_of `2026-12-17`.
  - Candidate evidence IDs: `["case_589","campaign_11","scope_1037","delivery_1888","outcome-report_3971","secondary-report_1957","ad-limit_461","scope_1038","delivery_1889","outcome-report_3973","secondary-report_1958","ad-limit_463"]`.
  - Assessment: Not automatically better; requires verification that each cited snapshot/economic source applies to this ad, scope, and cutoff.

- `case_591`: previous `[{"ad_variant_id":"ad_124","scope":{"scope_id":"scope_1039"},"allocation_usd":77.0},{"ad_variant_id":"ad_123","scope":{"scope_id":"scope_1039"},"allocation_usd":77.0},{"ad_variant_id":"ad_124","scope":{"scope_id":"scope_1040"},"allocation_usd":1.0}]` -> candidate `[]`.
  - Reason: Candidate leaves budget unallocated because no remediated confirmed-primary/economic alternative passed.
  - Objective `net_value`; secondary `coastal_collection_return_rate` `<=` `8`; as_of `2026-06-18`.
  - Candidate evidence IDs: `["case_591","campaign_26","scope_1039","delivery_1891","outcome-report_3977","secondary-report_1960","ad-limit_465","delivery_1890","outcome-report_3975","secondary-report_1959","ad-limit_464","scope_1040","delivery_1892","outcome-report_3979","secondary-report_1961"]`.
  - Assessment: Not automatically better; requires verification that each cited snapshot/economic source applies to this ad, scope, and cutoff.

- `case_597`: previous `[{"ad_variant_id":"ad_11","scope":{"scope_id":"scope_642"},"allocation_usd":62.0},{"ad_variant_id":"ad_09","scope":{"scope_id":"scope_642"},"allocation_usd":63.0}]` -> candidate `[{"ad_variant_id":"ad_11","scope":{"scope_id":"scope_642"},"allocation_usd":62.0}]`.
  - Reason: Allocation set changed after snapshot/economic/eligibility gate recomputation.
  - Objective `max_confirmed_outcomes`; secondary `late_gift_fulfillment_rate` `<=` `6`; as_of `2026-12-16`.
  - Candidate evidence IDs: `["case_597","campaign_02","scope_642","delivery_1293","secondary-report_1362","delivery_1294","outcome-report_2719","secondary-report_1363","ad-limit_125"]`.
  - Assessment: Not automatically better; requires verification that each cited snapshot/economic source applies to this ad, scope, and cutoff.

- `case_604`: previous `[{"ad_variant_id":"ad_72","scope":{"scope_id":"scope_643"},"allocation_usd":150.0}]` -> candidate `[{"ad_variant_id":"ad_71","scope":{"scope_id":"scope_644"},"allocation_usd":150.0}]`.
  - Reason: Allocation set changed after snapshot/economic/eligibility gate recomputation.
  - Objective `cost_per_outcome`; secondary `invalid_campaign_code_rate` `<=` `10`; as_of `2026-05-21`.
  - Candidate evidence IDs: `["case_604","campaign_16","scope_643","delivery_1295","outcome-report_2726","secondary-report_1364","scope_644","delivery_1296","outcome-report_2725","secondary-report_1365","scope_645"]`.
  - Assessment: Not automatically better; requires verification that each cited snapshot/economic source applies to this ad, scope, and cutoff.

- `case_606`: previous `[{"ad_variant_id":"ad_50","scope":{"scope_id":"scope_1364"},"allocation_usd":125.0}]` -> candidate `[]`.
  - Reason: Candidate leaves budget unallocated because no remediated confirmed-primary/economic alternative passed.
  - Objective `net_value`; secondary `late_gift_delivery_rate` `<=` `8`; as_of `2026-12-20`.
  - Candidate evidence IDs: `["case_606","campaign_11","scope_1363","scope_1364","delivery_2349","outcome-report_4933","secondary-report_2362","delivery_2350","outcome-report_4935","secondary-report_2363","scope_1365"]`.
  - Assessment: Not automatically better; requires verification that each cited snapshot/economic source applies to this ad, scope, and cutoff.

- `case_609`: previous `[{"ad_variant_id":"ad_140","scope":{"scope_id":"scope_646"},"allocation_usd":65.0},{"ad_variant_id":"ad_139","scope":{"scope_id":"scope_646"},"allocation_usd":65.0}]` -> candidate `[{"ad_variant_id":"ad_140","scope":{"scope_id":"scope_646"},"allocation_usd":65.0}]`.
  - Reason: Allocation set changed after snapshot/economic/eligibility gate recomputation.
  - Objective `cost_per_outcome`; secondary `workflow_verification_failure_rate` `<=` `12`; as_of `2026-11-11`.
  - Candidate evidence IDs: `["case_609","campaign_30","scope_646","delivery_1298","secondary-report_1367","delivery_1299","outcome-report_2731","secondary-report_1368","ad-limit_126"]`.
  - Assessment: Not automatically better; requires verification that each cited snapshot/economic source applies to this ad, scope, and cutoff.

- `case_610`: previous `[{"ad_variant_id":"ad_123","scope":{"scope_id":"scope_1369"},"allocation_usd":155.0}]` -> candidate `[]`.
  - Reason: Candidate leaves budget unallocated because no remediated confirmed-primary/economic alternative passed.
  - Objective `net_value`; secondary `coastal_collection_return_rate` `<=` `8`; as_of `2026-06-19`.
  - Candidate evidence IDs: `["case_610","campaign_26","scope_1369","delivery_2357","outcome-report_4950","secondary-report_2368","delivery_2358","outcome-report_4952","secondary-report_2369","scope_1370"]`.
  - Assessment: Not automatically better; requires verification that each cited snapshot/economic source applies to this ad, scope, and cutoff.

- `case_619`: previous `[{"ad_variant_id":"ad_82","scope":{"scope_id":"scope_647"},"allocation_usd":80.0},{"ad_variant_id":"ad_81","scope":{"scope_id":"scope_647"},"allocation_usd":80.0}]` -> candidate `[{"ad_variant_id":"ad_82","scope":{"scope_id":"scope_647"},"allocation_usd":80.0}]`.
  - Reason: Allocation set changed after snapshot/economic/eligibility gate recomputation.
  - Objective `cost_per_outcome`; secondary `substitution_rate` `<=` `10`; as_of `2026-07-01`.
  - Candidate evidence IDs: `["case_619","campaign_18","scope_647","delivery_1300","secondary-report_1369","delivery_1301","outcome-report_2736","secondary-report_1370","ad-limit_127"]`.
  - Assessment: Not automatically better; requires verification that each cited snapshot/economic source applies to this ad, scope, and cutoff.

- `case_626`: previous `[{"ad_variant_id":"ad_82","scope":{"scope_id":"scope_649"},"allocation_usd":160.0}]` -> candidate `[{"ad_variant_id":"ad_81","scope":{"scope_id":"scope_649"},"allocation_usd":160.0}]`.
  - Reason: Allocation set changed after snapshot/economic/eligibility gate recomputation.
  - Objective `net_value`; secondary `substitution_rate` `<=` `10`; as_of `2026-07-03`.
  - Candidate evidence IDs: `["case_626","campaign_18","scope_649","delivery_1304","outcome-report_2748","secondary-report_1373","ad-limit_758","ad-limit_758","delivery_1305","outcome-report_2747","secondary-report_1374","ad-limit_760","ad-limit_760","scope_650"]`.
  - Assessment: Not automatically better; requires verification that each cited snapshot/economic source applies to this ad, scope, and cutoff.

- `case_67`: previous `[{"ad_variant_id":"ad_123","scope":{"scope_id":"scope_349"},"allocation_usd":155.0}]` -> candidate `[]`.
  - Reason: Candidate leaves budget unallocated because no remediated confirmed-primary/economic alternative passed.
  - Objective `net_value`; secondary `coastal_collection_return_rate` `<=` `8`; as_of `2026-06-19`.
  - Candidate evidence IDs: `["case_67","campaign_26","scope_349","delivery_843","outcome-report_1696","secondary-report_912","delivery_844","outcome-report_1695","secondary-report_913","scope_350"]`.
  - Assessment: Not automatically better; requires verification that each cited snapshot/economic source applies to this ad, scope, and cutoff.

- `case_81`: previous `[{"ad_variant_id":"ad_123","scope":{"scope_id":"scope_355"},"allocation_usd":155.0}]` -> candidate `[]`.
  - Reason: Candidate leaves budget unallocated because no remediated confirmed-primary/economic alternative passed.
  - Objective `net_value`; secondary `coastal_collection_return_rate` `<=` `8`; as_of `2026-06-17`.
  - Candidate evidence IDs: `["case_81","campaign_26","scope_355","delivery_853","outcome-report_1720","secondary-report_922","delivery_854","outcome-report_1718","secondary-report_923","ad-limit_75"]`.
  - Assessment: Not automatically better; requires verification that each cited snapshot/economic source applies to this ad, scope, and cutoff.

- `case_83`: previous `[{"ad_variant_id":"ad_76","scope":{"scope_id":"scope_356"},"allocation_usd":77.0},{"ad_variant_id":"ad_75","scope":{"scope_id":"scope_356"},"allocation_usd":78.0}]` -> candidate `[{"ad_variant_id":"ad_76","scope":{"scope_id":"scope_356"},"allocation_usd":77.0}]`.
  - Reason: Allocation set changed after snapshot/economic/eligibility gate recomputation.
  - Objective `cost_per_outcome`; secondary `dealer_no_show_rate` `<=` `18`; as_of `2026-04-22`.
  - Candidate evidence IDs: `["case_83","campaign_17","scope_356","delivery_855","secondary-report_924","delivery_856","outcome-report_1723","secondary-report_925","ad-limit_76","scope_357"]`.
  - Assessment: Not automatically better; requires verification that each cited snapshot/economic source applies to this ad, scope, and cutoff.

- `case_87`: previous `[{"ad_variant_id":"ad_12","scope":{"scope_id":"scope_360"},"allocation_usd":65.0},{"ad_variant_id":"ad_13","scope":{"scope_id":"scope_360"},"allocation_usd":65.0}]` -> candidate `[{"ad_variant_id":"ad_12","scope":{"scope_id":"scope_360"},"allocation_usd":65.0}]`.
  - Reason: Allocation set changed after snapshot/economic/eligibility gate recomputation.
  - Objective `cost_per_outcome`; secondary `seven_day_uninstall_rate` `<=` `10`; as_of `2026-06-02`.
  - Candidate evidence IDs: `["case_87","campaign_03","scope_360","delivery_862","outcome-report_1737","secondary-report_931","ad-limit_77","delivery_861","secondary-report_930"]`.
  - Assessment: Not automatically better; requires verification that each cited snapshot/economic source applies to this ad, scope, and cutoff.

## Severity Assessment

### Critical

- Proposed tests do not contain the required request-specific cost or deadline feasibility fields.
- Signed net/block and snapshot precedence require independent case-level verification before final financial decisions.

### High

- Generic A/B and creative proposals may be unsupported by actual evidence.
- 93 allocation changes must not be accepted without source-to-case validation.

### Medium

- Snapshot precedence relies on text-based ranking without an explicit schema relationship for all superseded reports.

### Low

- Rationale field still needs independent case-by-case consistency review.

## Final Candidate Advancement Decision

**PASS WITH ISSUES**

The candidate may advance to final independent review and regression verification, but must not replace baseline `output.csv` or proceed to submission preparation until the remaining 93 allocation changes and snapshot/economic edge cases pass final case-level approval.


## Independent Source & Cutoff Appendix

- `Exact 8-column header`: `PASS`
- `500 rows`: `PASS`
- `Unique case IDs`: `PASS`
- `Exact case coverage`: `PASS`
- `All evidence IDs exist`: `PASS`
- `No pending/future outcome refs`: `PASS`
- Pending/future outcome references: `0`
- Unknown evidence source IDs: `0`
- Analyzed comparisons: `96`
- Proposed comparisons: `207`

### Verified Block Projection Spot Checks

#### case_54
- Candidate `ad_41` / `scope_336` block `150 USD`; projections `[('delivery_825', 'ad-limit_713', 1453.08, 'outcome-report_1654', 108, 150.0, 11)]`.

#### case_63
- Candidate `ad_28` / `scope_345` block `131 USD`; projections `[('delivery_837', 'ad-limit_707', 414.16, 'outcome-report_1682', 48, 131.0, 15)]`.

#### case_197
- Candidate `ad_76` / `scope_417` block `142 USD`; projections `[('delivery_950', 'ad-limit_727', 432.6, 'outcome-report_1940', 100, 142.0, 32)]`.

#### case_247
- Candidate `ad_132` / `scope_451` block `107 USD`; projections `[('delivery_1001', 'ad-limit_733', 590.1, 'outcome-report_2058', 98, 107.0, 17)]`.

#### case_307
- Candidate `ad_42` / `scope_480` block `151 USD`; projections `[('delivery_1046', 'ad-limit_718', 1041.5, 'outcome-report_2163', 130, 151.0, 18)]`.

#### case_308
- Candidate `ad_131` / `scope_482` block `112 USD`; projections `[('delivery_1048', 'ad-limit_734', 617.33, 'outcome-report_2171', 70, 112.0, 12)]`.

#### case_440
- Candidate `ad_29` / `scope_556` block `138 USD`; projections `[('delivery_1161', 'ad-limit_712', 447.08, 'outcome-report_2426', 64, 138.0, 19)]`.

#### case_477
- Candidate `ad_12` / `scope_568` block `116 USD`; projections `[('delivery_1179', 'ad-limit_719', 1183.49, 'outcome-report_2464', 187, 116.0, 18)]`.

#### case_520
- Candidate `ad_13` / `scope_596` block `123 USD`; projections `[('delivery_1221', 'ad-limit_724', 811.3, 'outcome-report_2558', 91, 123.0, 13)]`.

#### case_586
- Candidate `ad_75` / `scope_638` block `139 USD`; projections `[('delivery_1287', 'ad-limit_728', 454.8, 'outcome-report_2708', 96, 139.0, 29)]`.

### Assessment

- Candidate has 500-row structural correctness, no synthetic source IDs, and no pending/future outcome references in the independent source audit.
- It still fails Phase 2 because proposed test feasibility and the remediated financial decisions need explicit independent approval.
- The remediated status is **PASS WITH ISSUES**.

