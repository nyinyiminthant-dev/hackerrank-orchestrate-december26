# Campaign Allocation Agent

## Requirements

- Python 3.10 or later
- The supplied `dataset/` directory
- No third-party packages

## Generate output.csv

Run from the repository root:

```powershell
py code/main.py
```

The command reads `dataset/marketing_requests.csv`, writes `output.csv`, and updates:

- `code/evaluation/evaluation.md`
- `code/evaluation/usage_report.md`

For independent evaluation of a prepared CSV:

```powershell
py code/evaluation/main.py --output candidate_output.csv
```

## Determinism

The agent uses deterministic Python for SQLite joins, `as_of` filtering, secondary rates, budgets, caps, rounding and output validation. An external LLM is optional for creative synthesis only. Without `LLM_API_URL`, `LLM_API_KEY`, and `LLM_MODEL`, it uses deterministic creative fallback text based on supplied evidence.
No API key or credential is stored in source or submission files.

## Rules

- Do not use reports published after `as_of`.
- Match case scopes, deliveries, ads and outcome reports by their IDs.
- Require eligible scopes and passing settled secondary metrics before allocation.
- Reconcile every allocation with the request budget.
- Use one selected finalized/signed/replacement snapshot for each qualifying outcome.
- Use one selected settled snapshot for each secondary metric.
- Do not allocate pending or unavailable primary evidence.
- Read signed contribution/reservation terms from effective ad-limit evidence.

## Tests

```powershell
py -m unittest discover -s code/tests -v
```

## Candidate Output
Before final approval, generate a separate candidate with:

```powershell
py code/main.py --output candidate_output.csv
```
After explicit approval, run `py code/main.py` to regenerate `output.csv` through the solution. Do not copy candidate rows or post-process the CSV.

## Optional Creative LLM

The solution uses deterministic Python for financial calculations and metric constraints. Creative reasoning may optionally use an OpenAI-compatible endpoint through environment variables:

- `LLM_API_URL`
- `LLM_API_KEY`
- `LLM_MODEL`

The key must never be stored in source code or submission ZIP files. If no key or endpoint is configured, the solution uses its local deterministic creative analysis fallback.
