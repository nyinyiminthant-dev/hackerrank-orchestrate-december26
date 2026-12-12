import csv
import sys
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(ROOT / "code"))

from agent.orchestrator import AgentOrchestrator


class RepresentativeRegressionTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.dataset = ROOT / "dataset"
        cls.agent = AgentOrchestrator(cls.dataset)
        with (cls.dataset / "marketing_requests.csv").open(
            "r", encoding="utf-8-sig", newline=""
        ) as handle:
            cls.requests = {
                row["case_id"]: row
                for row in csv.DictReader(handle)
            }

    def plan(self, case_id: str) -> dict:
        return self.agent.process_request(self.requests[case_id])

    def test_case_54_uses_signed_block_and_settled_evidence(self):
        plan = self.plan("case_54")
        self.assertTrue(plan["evidence_refs_json"])
        for metric in plan["decision_metrics_json"]:
            secondary = metric["secondary"]
            if secondary["value"] is None:
                self.assertEqual(secondary["status"], "unavailable")
                self.assertIsNone(secondary["meets_limit"])

    def test_case_55_pending_or_zero_outcome_is_not_confirmed_success(self):
        plan = self.plan("case_55")
        for metric in plan["decision_metrics_json"]:
            if metric["primary"]["name"] == "cost_per_outcome":
                if metric["qualifying_outcomes"] == 0:
                    self.assertIn(
                        metric["primary"]["status"],
                        ("pending", "unavailable"),
                    )

    def test_case_59_uses_signed_economic_records(self):
        plan = self.plan("case_59")
        economics_refs = [
            ref for ref in plan["evidence_refs_json"]
            if "Signed economic" in ref["detail"]
        ]
        self.assertTrue(economics_refs)
        for allocation in plan["allocations_json"]:
            self.assertIn(allocation["ad_variant_id"], ("ad_101", "ad_102"))

    def test_case_197_full_block_is_not_partial(self):
        plan = self.plan("case_197")
        for allocation in plan["allocations_json"]:
            self.assertNotEqual(allocation["allocation_usd"], 1)

    def test_case_227_pending_outcome_is_not_confirmed(self):
        plan = self.plan("case_227")
        for metric in plan["decision_metrics_json"]:
            if metric["qualifying_outcomes"] == 0:
                self.assertNotEqual(metric["primary"]["status"], "confirmed")

    def test_representative_signed_net_value_cases_have_real_economic_refs(self):
        for case_id in (
            "case_145",
            "case_245",
            "case_282",
            "case_291",
            "case_343",
            "case_346",
            "case_470",
            "case_518",
            "case_626",
        ):
            plan = self.plan(case_id)
            real_ids = {
                ref["source_id"] for ref in plan["evidence_refs_json"]
            }
            self.assertTrue(real_ids)
            self.assertFalse(
                any(":" in str(source_id) for source_id in real_ids)
            )


if __name__ == "__main__":
    unittest.main()
