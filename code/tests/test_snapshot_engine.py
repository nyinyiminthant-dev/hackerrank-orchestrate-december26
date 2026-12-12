import unittest
import sys
import sqlite3
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(ROOT / "code"))

from agent.metric_calculator import outcome_count, outcome_snapshot, secondary_metric
from agent.budget_allocator import signed_economics
from agent.test_economics import parse_test_quote


class SnapshotEngineTests(unittest.TestCase):
    def test_all_signed_outcome_replacements_are_explicit_and_settleable(self):
        dataset = ROOT / "dataset"
        con = sqlite3.connect(dataset / "outcome_reports.sqlite")
        replacements = list(con.execute(
            """SELECT report_id, delivery_id, event, reported_on, settles_on,
                      measurement_definition
               FROM outcome_reports
               WHERE lower(measurement_definition) LIKE '%signed review replacing%'
                  OR lower(measurement_definition) LIKE '%signed replacement%'"""
        ))
        self.assertEqual(len(replacements), 44)
        for report in replacements:
            report_id, delivery_id, event, reported_on, settles_on, definition = report
            self.assertTrue(reported_on <= "2027-12-31")
            self.assertTrue(settles_on is None or settles_on <= "2027-12-31")
            self.assertIn("replacing", definition.lower())
        con.close()
    def test_required_delivery_snapshots_use_signed_or_final_report(self):
        dataset = ROOT / "dataset"
        con = sqlite3.connect(dataset / "outcome_reports.sqlite")
        con.row_factory = sqlite3.Row
        expected = {
            "delivery_825": "outcome-report_1654",
            "delivery_837": "outcome-report_1682",
            "delivery_843": "outcome-report_1696",
            "delivery_1019": "outcome-report_2105",
        }
        for delivery_id, report_id in expected.items():
            reports = [
                dict(row) for row in con.execute(
                    "SELECT * FROM outcome_reports WHERE delivery_id=?",
                    (delivery_id,),
                )
            ]
            event = next(
                row["event"] for row in reports
                if row.get("measurement_definition")
                and (
                    "Signed review" in str(row["measurement_definition"])
                    or "signed" in str(row["measurement_definition"]).lower()
                    or "Final" in str(row["measurement_definition"])
                )
            )
            selected = outcome_snapshot(reports, event, "2027-01-01")
            self.assertEqual(selected["report_id"], report_id)
        con.close()
    def test_signed_replacement_supersedes_original(self):
        reports = [
            {
                "report_id": "outcome-original",
                "event": "success",
                "stage": "outcome",
                "count": 228,
                "reported_on": "2026-03-16",
                "settles_on": None,
                "measurement_definition": "Original cumulative snapshot.",
            },
            {
                "report_id": "outcome-signed",
                "event": "success",
                "stage": "outcome",
                "count": 108,
                "reported_on": "2026-03-18",
                "settles_on": None,
                "measurement_definition": "Signed review replacing the cumulative snapshot.",
            },
        ]
        selected = outcome_snapshot(reports, "success", "2026-03-26")
        self.assertEqual(selected["report_id"], "outcome-signed")
        self.assertEqual(outcome_count(reports, "success", "2026-03-26"), 108)

    def test_pending_replacement_is_not_confirmed(self):
        reports = [
            {
                "report_id": "outcome-pending",
                "event": "success",
                "stage": "outcome",
                "count": None,
                "reported_on": "2026-08-16",
                "settles_on": "2026-08-18",
                "measurement_definition": "Qualification review still open.",
            },
            {
                "report_id": "outcome-final",
                "event": "success",
                "stage": "outcome",
                "count": 0,
                "reported_on": "2026-08-19",
                "settles_on": None,
                "measurement_definition": "Final unique qualifying outcomes after reconciliation.",
            },
        ]
        self.assertEqual(outcome_count(reports, "success", "2026-08-17"), 0)
        selected = outcome_snapshot(reports, "success", "2026-08-17")
        self.assertIsNone(selected)

    def test_secondary_uses_one_selected_snapshot(self):
        reports = [
            {
                "report_id": "secondary-original",
                "metric": "rate",
                "numerator": 18,
                "denominator": 348,
                "reported_on": "2026-07-14",
                "settles_on": None,
            },
            {
                "report_id": "secondary-later",
                "metric": "rate",
                "numerator": 31,
                "denominator": 348,
                "reported_on": "2026-07-23",
                "settles_on": None,
            },
        ]
        metric = secondary_metric(reports, "rate", "<=", 8.0, "2026-07-24")
        self.assertIsNone(metric["value"])
        self.assertEqual(metric["status"], "unavailable")
        self.assertIsNone(metric["meets_limit"])

    def test_secondary_database_has_duplicate_snapshot_groups(self):
        dataset = ROOT / "dataset"
        con = sqlite3.connect(dataset / "secondary_reports.sqlite")
        ambiguous = 0
        for (delivery_id,) in con.execute(
            "SELECT DISTINCT delivery_id FROM secondary_reports"
        ):
            for (metric,) in con.execute(
                "SELECT DISTINCT metric FROM secondary_reports WHERE delivery_id=?",
                (delivery_id,),
            ):
                count = con.execute(
                    """SELECT COUNT(*)
                       FROM secondary_reports
                       WHERE delivery_id=? AND metric=?""",
                    (delivery_id, metric),
                ).fetchone()[0]
                if count > 1:
                    ambiguous += 1
        con.close()
        self.assertGreaterEqual(ambiguous, 76)

    def test_missing_signed_economics_is_unproven(self):
        economics = signed_economics(
            [
                {
                    "limit_id": "ad-limit-provisional",
                    "reason": "Provisional contribution estimate.",
                    "effective_on": "2026-07-23",
                    "reported_on": "2026-07-23",
                    "max_spend_usd": 135,
                }
            ],
            "2026-07-24",
        )
        self.assertEqual(economics["status"], "unproven")

    def test_signed_economics_uses_signed_record(self):
        economics = signed_economics(
            [
                {
                    "limit_id": "ad-limit-signed",
                    "reason": "Signed account finance terms for this full $135 booking. Contribution is $9.20 per qualifying order.",
                    "effective_on": "2026-07-23",
                    "reported_on": "2026-07-23",
                    "max_spend_usd": 135,
                }
            ],
            "2026-07-24",
        )
        self.assertEqual(economics["status"], "confirmed")
        self.assertEqual(economics["contribution"], 9.20)
        self.assertEqual(economics["reservation"], 135)

    def test_signed_new_york_test_quote_is_parsed(self):
        request = {
            "question": "IKEA wants a New York City test and decide whether both arms can report by January 31.",
            "as_of": "2026-01-27",
        }
        quote = {
            "limit_id": "ad-limit_10",
            "effective_on": "2026-01-26",
            "reported_on": "2026-01-26",
            "reason": (
                "Signed placement clearance for the current rollout. "
                "The separate New York test slot is January 28. "
                "The agreed media floor is $22 for each arm and the "
                "experiment readout setup is $6 once. Each arm must book "
                "15 distinct eligible recipients, with 34 available per arm "
                "in total and 18 assigned per arm per day. Allow two days "
                "after delivery for fulfillment and eligibility reports."
            ),
        }
        test = parse_test_quote(request, [quote])
        self.assertEqual(test["estimated_cost_usd"], 50)
        self.assertEqual(test["one_time_fees"], 6)
        self.assertEqual(test["sample_size"], 15)
        self.assertEqual(test["settlement_time"]["result_date"], "2026-01-31")
        self.assertTrue(test["fits_deadline"])

    def test_generic_request_does_not_fabricate_price(self):
        request = {
            "question": "Design a test for the next campaign.",
            "as_of": "2026-05-01",
        }
        self.assertIsNone(parse_test_quote(request, []))

    def test_request_media_and_setup_fee_are_separate(self):
        request = {
            "question": (
                "A useful comparison requires at least $27 of media per arm "
                "plus a one-time $6 setup fee."
            ),
            "as_of": "2026-09-23",
        }
        test = parse_test_quote(request, [])
        self.assertEqual(test["estimated_cost_usd"], 60)
        self.assertEqual(test["one_time_fees"], 6)

    def test_null_secondary_settlement_is_not_confirmed(self):
        reports = [
            {
                "report_id": "secondary-null",
                "metric": "return_rate",
                "numerator": 27,
                "denominator": 215,
                "reported_on": "2026-09-25",
                "settles_on": None,
            }
        ]
        metric = secondary_metric(
            reports,
            "return_rate",
            "<=",
            10.0,
            "2026-09-26",
        )
        self.assertEqual(metric["status"], "unavailable")
        self.assertIsNone(metric["value"])
        self.assertIsNone(metric["meets_limit"])


if __name__ == "__main__":
    unittest.main()
