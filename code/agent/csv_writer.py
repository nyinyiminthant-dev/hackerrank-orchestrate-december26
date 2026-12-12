from __future__ import annotations

import csv
import json
from pathlib import Path
from typing import Iterable


OUTPUT_COLUMNS = [
    "case_id", "allocations_json", "unallocated_budget_usd",
    "decision_metrics_json", "creative_recommendations_json",
    "comparisons_json", "evidence_refs_json", "rationale",
]


def compact_json(value) -> str:
    return json.dumps(value, ensure_ascii=False, separators=(",", ":"))


def write_output_csv(path: Path, plans: Iterable[dict]) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    with path.open("w", encoding="utf-8", newline="\n") as handle:
        writer = csv.DictWriter(handle, fieldnames=OUTPUT_COLUMNS, lineterminator="\n")
        writer.writeheader()
        for plan in plans:
            writer.writerow({
                "case_id": plan["case_id"],
                "allocations_json": compact_json(plan["allocations_json"]),
                "unallocated_budget_usd": plan["unallocated_budget_usd"],
                "decision_metrics_json": compact_json(plan["decision_metrics_json"]),
                "creative_recommendations_json": compact_json(plan["creative_recommendations_json"]),
                "comparisons_json": compact_json(plan["comparisons_json"]),
                "evidence_refs_json": compact_json(plan["evidence_refs_json"]),
                "rationale": plan["rationale"],
            })
