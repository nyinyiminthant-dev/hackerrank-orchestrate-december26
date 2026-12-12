from __future__ import annotations

import argparse
import sys
from pathlib import Path

from agent.orchestrator import AgentOrchestrator
from agent.csv_writer import write_output_csv
from agent.evaluator import evaluate_run


def parse_args() -> argparse.Namespace:
    repo_root = Path(__file__).resolve().parent.parent
    parser = argparse.ArgumentParser(description="Generate campaign allocation plans.")
    parser.add_argument("--requests", type=Path, default=repo_root / "dataset" / "marketing_requests.csv")
    parser.add_argument("--dataset", type=Path, default=repo_root / "dataset")
    parser.add_argument("--output", type=Path, default=repo_root / "output.csv")
    parser.add_argument("--evaluator-output", type=Path, default=repo_root / "code" / "evaluation" / "evaluation.md")
    parser.add_argument("--usage-output", type=Path, default=repo_root / "code" / "evaluation" / "usage_report.md")
    return parser.parse_args()


def main() -> int:
    args = parse_args()
    orchestrator = AgentOrchestrator(args.dataset)
    plans = [orchestrator.process_request(request) for request in orchestrator.load_requests(args.requests)]
    write_output_csv(args.output, plans)
    evaluate_run(args.requests, args.output, args.dataset, args.evaluator_output)
    usage_text = (
        "# Token Usage and Cost Analysis\n\n"
        "- **Execution mode:** deterministic Python only\n"
        "- **Model providers:** none\n"
        "- **Model calls:** 0\n"
        "- **Input tokens:** 0\n"
        "- **Output tokens:** 0\n"
        "- **Total tokens:** 0\n"
        "- **Average tokens per request:** 0\n"
        "- **Estimated total cost:** $0.0000\n"
        "- **Estimated cost per request:** $0.0000\n"
    )
    args.usage_output.parent.mkdir(parents=True, exist_ok=True)
    args.usage_output.write_text(usage_text, encoding="utf-8", newline="\n")
    print(f"Wrote {len(plans)} rows to {args.output}")
    return 0


if __name__ == "__main__":
    sys.exit(main())