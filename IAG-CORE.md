# IAG Core — Prototype 0.1

IAG Core is a local Python simulation of a multi-role review process. It combines deterministic reviewers, a small constitutional policy gate, and a local JSON Lines audit log.

## What it demonstrates

- Three transparent, deterministic review roles: rights, safety, and transparency.
- A separate constitutional guardrail check.
- Explicit outcomes and reasons.
- A local audit log for experiments.
- Unit tests for blocking conditions and audit serialization.
- A GitHub Actions workflow for repeatable tests.

## What it does not do

- It does not contain autonomous, learning, or independent AI models.
- It does not connect to the internet or external AI APIs.
- It does not enact laws, control infrastructure, or make public decisions.
- It does not establish that a proposal is lawful, fair, safe, or constitutionally valid.
- A clear result means only that this small demonstration did not detect issues within its limited rules.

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

See [Testing and Validation](docs/testing-en.md) and [Prototype Architecture](docs/architecture-en.md).

## Safety boundary

The prototype has no real-world action executor. Any proposal requesting real-world execution is blocked. A simulation result is never an authorization or a substitute for qualified human, legal, and institutional review.
