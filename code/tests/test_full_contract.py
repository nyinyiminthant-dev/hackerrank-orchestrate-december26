import csv
import json
import sqlite3
import sys
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(ROOT / "code"))

from agent.orchestrator import AgentOrchestrator
from agent.evidence_tools import EvidenceStore


REMOVAL_CASE_IDS = {
    "case_150", "case_151", "case_155", "case_177", "case_180",
    "case_183", "case_199", "case_211", "case_212", "case_222",
    "case_227", "case_243", "case_273", "case_285", "case_304",
    "case_339", "case_364", "case_399", "case_407", "case_451",
    "case_458", "case_460", "case_468", "case_470", "case_472",
    "case_474", "case_492", "case_547", "case_557", "case_559",
    "case_577", "case_589", "case_591", "case_606", "case_610",
    "case_67", "case_81",
}

NET_VALUE_CASE_IDS = {
    "case_145", "case_150", "case_151", "case_155", "case_158",
    "case_177", "case_180", "case_183", "case_199", "case_211",
    "case_212", "case_222", "case_227", "case_243", "case_245",
    "case_273", "case_282", "case_285", "case_291", "case_296",
    "case_304", "case_339", "case_343", "case_346", "case_36",
    "case_364", "case_399", "case_407", "case_44", "case_451",
    "case_458", "case_460", "case_468", "case_470", "case_472",
    "case_474", "case_492", "case_518", "case_532", "case_547",
    "case_557", "case_559", "case_569", "case_577", "case_589",
    "case_59", "case_591", "case_606", "case_610", "case_626",
    "case_67", "case_81",
}


class FullContractTests(unittest.TestCase):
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

    def test_37_removal_cases_leave_no_unsupported_allocation(self):
        for case_id in sorted(REMOVAL_CASE_IDS):
            plan = self.plan(case_id)
            self.assertEqual(
                plan["allocations_json"],
                [],
                f"{case_id} should be unallocated under the candidate economics gate",
            )

    def test_52_net_value_cases_have_economics_or_unavailable_status(self):
        for case_id in sorted(NET_VALUE_CASE_IDS):
            plan = self.plan(case_id)
            for metric in plan["decision_metrics_json"]:
                primary = metric["primary"]
                if primary["status"] == "confirmed":
                    self.assertIsNotNone(primary["value"])
                if primary["status"] == "unavailable":
                    self.assertIsNone(primary["value"])

    def test_all_207_proposed_comparisons_have_required_schema(self):
        proposed_count = 0
        for case_id, request in self.requests.items():
            plan = self.agent.process_request(request)
            for comparison in plan["comparisons_json"]:
                if comparison["status"] != "proposed":
                    continue
                proposed_count += 1
                self.assertIsNone(comparison["comparison_id"])
                self.assertIsInstance(comparison["arms"], list)
                self.assertIsInstance(comparison["varied"], list)
                self.assertIsInstance(comparison["held_fixed"], list)
                self.assertIn("decision_rule", comparison)
        self.assertEqual(proposed_count, 207)

    def test_sample_requests_and_worked_output_contract(self):
        sample_requests = self.dataset / "sample_marketing_requests.csv"
        sample_output = self.dataset / "sample_output.csv"
        with sample_requests.open("r", encoding="utf-8-sig", newline="") as handle:
            requests = list(csv.DictReader(handle))
        with sample_output.open("r", encoding="utf-8-sig", newline="") as handle:
            worked = list(csv.DictReader(handle))
        self.assertEqual(len(requests), 37)
        self.assertEqual(len(worked), 37)
        worked_ids = {row["case_id"] for row in worked}
        request_ids = {row["case_id"] for row in requests}
        self.assertEqual(worked_ids, request_ids)
        for row in worked:
            for column in (
                "allocations_json",
                "decision_metrics_json",
                "creative_recommendations_json",
                "comparisons_json",
                "evidence_refs_json",
            ):
                self.assertIsInstance(json.loads(row[column]), list)

    def test_six_null_settlement_cases_require_exact_delivery_owner(self):
        store = EvidenceStore(self.dataset)
        cases = (
            ("case_161", "delivery_649", "scope_208", "ad_173", "secondary-report_2500"),
            ("case_189", "delivery_947", "scope_415", "ad_140", "secondary-report_2518"),
            ("case_209", "delivery_961", "scope_425", "ad_54", "secondary-report_2506"),
            ("case_380", "delivery_1108", "scope_521", "ad_23", "secondary-report_2514"),
            ("case_431", "delivery_1152", "scope_550", "ad_25", "secondary-report_2504"),
            ("case_513", "delivery_2296", "scope_1323", "ad_101", "secondary-report_2499"),
        )
        for case_id, delivery_id, scope_id, ad_id, report_id in cases:
            as_of = self.requests[case_id]["as_of"]
            records = store.secondary_for_candidate(
                delivery_id,
                ad_id,
                scope_id,
                as_of,
            )
            self.assertTrue(
                any(record["report_id"] == report_id for record in records),
                f"{case_id} exact owner record missing",
            )
            wrong_ad_records = store.secondary_for_candidate(
                delivery_id,
                "ad_999999",
                scope_id,
                as_of,
            )
            wrong_scope_records = store.secondary_for_candidate(
                delivery_id,
                ad_id,
                "scope_999999",
                as_of,
            )
            self.assertEqual(wrong_ad_records, [])
            self.assertEqual(wrong_scope_records, [])

    def test_all_evidence_refs_use_real_source_ids(self):
        conns = {
            "scope": sqlite3.connect(self.dataset / "case_scopes.sqlite"),
            "delivery": sqlite3.connect(self.dataset / "delivery_report.sqlite"),
            "outcome": sqlite3.connect(self.dataset / "outcome_reports.sqlite"),
            "secondary": sqlite3.connect(self.dataset / "secondary_reports.sqlite"),
            "limit": sqlite3.connect(self.dataset / "ad_limits.sqlite"),
            "comparison": sqlite3.connect(self.dataset / "ab_tests.sqlite"),
            "segment": sqlite3.connect(self.dataset / "video_segment_metrics.sqlite"),
        }
        try:
            for case_id, request in self.requests.items():
                plan = self.plan(case_id)
                for ref in plan["evidence_refs_json"]:
                    source_id = str(ref["source_id"])
                    if source_id in (case_id, request["campaign_id"]):
                        continue
                    if ":" in source_id:
                        self.fail(f"{case_id} has synthetic source ID {source_id}")
                    found = False
                    checks = (
                        ("scope", "SELECT 1 FROM case_scopes WHERE scope_id=?", source_id),
                        ("delivery", "SELECT 1 FROM delivery_report WHERE delivery_id=?", source_id),
                        ("outcome", "SELECT 1 FROM outcome_reports WHERE report_id=?", source_id),
                        ("secondary", "SELECT 1 FROM secondary_reports WHERE report_id=?", source_id),
                        ("limit", "SELECT 1 FROM ad_limits WHERE limit_id=?", source_id),
                        ("comparison", "SELECT 1 FROM ab_tests WHERE comparison_id=?", source_id),
                        (
                            "segment",
                            "SELECT 1 FROM video_segment_metrics WHERE segment_report_id=?",
                            source_id,
                        ),
                    )
                    for name, sql, value in checks:
                        if conns[name].execute(sql, (value,)).fetchone():
                            found = True
                            break
                    self.assertTrue(found, f"{case_id} has unknown source ID {source_id}")
        finally:
            for con in conns.values():
                con.close()


if __name__ == "__main__":
    unittest.main()
