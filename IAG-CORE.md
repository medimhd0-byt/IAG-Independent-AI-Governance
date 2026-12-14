# IAG Core — Prototype 0.1

IAG Core is the first executable research prototype in this repository. It is a local Python simulation of a multi-role review process with a small constitutional policy gate and a JSON Lines audit log.

## What it demonstrates
- Three transparent, deterministic review roles: rights, safety, and transparency.
- A separate constitutional guardrail check.
- Explicit outcomes and reasons.
- A local append-only audit log for experiments.
- Unit tests for basic blocking conditions.

## What it does not do
- It does not contain autonomous or learning AI models.
- It does not connect to the internet or external AI APIs.
- It does not enact laws, control infrastructure, or make public decisions.
- It does not establish that a proposal is lawful, fair, safe, or constitutionally valid.
- A clear result means only that this small demonstration did not detect its limited set of issues.

## Requirements
Python 3.10 or later. No third-party packages are required.

## Run the demonstration
From the repository root:

```bash
python -m examples.demo
```

The example writes a local audit entry to `data/audit.jsonl`.

## Run tests
```bash
python -m unittest discover -s tests -v
```

## Next research steps
1. Replace keyword heuristics with documented, testable policy rules.
2. Define a versioned constitutional rule schema and formal review process.
3. Add adversarial and property-based tests.
4. Evaluate disagreement handling and correlated failures.
5. Only later consider pluggable model adapters, with no decision authority and with strict data controls.

All outputs are experimental and must remain subject to qualified human review.
