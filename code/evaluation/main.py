from __future__ import annotations

import argparse
import sys
from pathlib import Path

CODE_ROOT = Path(__file__).resolve().parent.parent
if str(CODE_ROOT) not in sys.path:
    sys.path.insert(0, str(CODE_ROOT))

from agent.evaluator import evaluate_run


def parse_args() -> argparse.Namespace:
    repository_root = Path(__file__).resolve().parents[2]
    parser = argparse.ArgumentParser(
        description="Evaluate a campaign allocation output independently."
    )
    parser.add_argument(
        "--requests",
        type=Path,
        default=repository_root / "dataset" / "marketing_requests.csv",
    )
    parser.add_argument(
        "--output",
        type=Path,
        default=repository_root / "candidate_output.csv",
    )
    parser.add_argument(
        "--dataset",
        type=Path,
        default=repository_root / "dataset",
    )
    parser.add_argument(
        "--report",
        type=Path,
        default=repository_root / "code" / "evaluation" / "evaluation.md",
    )
    return parser.parse_args()


def main() -> int:
    args = parse_args()
    result = evaluate_run(
        args.requests,
        args.output,
        args.dataset,
        args.report,
    )
    failed = [
        verdict
        for verdict in result["verdicts"]
        if verdict["verdict"] == "fail"
    ]
    print(
        f"Evaluated {len(result['verdicts'])} cases; "
        f"{len(failed)} failed."
    )
    return 1 if failed or result["missing"] or result["duplicates"] else 0


if __name__ == "__main__":
    sys.exit(main())