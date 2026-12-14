# IAG Core — Research Prototype 0.3

IAG Core is a local Python simulation of a multi-role review process. It combines deterministic reviewers, versioned constitutional guardrails, and a hash-chained local JSON Lines audit log.

## What it demonstrates
- Three transparent, deterministic review roles: rights, safety, and transparency.
- A separate constitutional blocking gate with stable rule identifiers.
- A ruleset version attached to every review result.
- Explicit outcomes, reasons, disagreement escalation, and reviewer assessments.
- A local audit chain with integrity verification.
- Unit tests for blocking conditions, reviewer disagreement, serialization, and audit tampering.

## What it does not do
- It does not contain autonomous, learning, or independent AI models.
- It does not connect to external AI APIs or execute real-world actions.
- It does not enact laws, control infrastructure, or make public decisions.
- It does not establish that a proposal is lawful, fair, safe, or constitutionally valid.
- A clear result means only that this limited demonstration did not detect issues within its current rules.

## Requirements and commands

Python 3.10 or later. The core and test suite use only the Python standard library.

Run the demonstration:

```bash
python -m examples.demo
```

Run tests:

```bash
python -m unittest discover -s tests -v
```

Run the optional local interface:

```bash
pip install -r requirements.txt
streamlit run app.py
```

## Versioned constitutional guardrails

The current prototype ruleset is `IAG-CORE-GUARDRAILS-0.3`. Findings carry stable IDs, including:
- `IAG-GOV-001`: real-world execution is outside the prototype scope.
- `IAG-RGT-001`: a documented human-rights impact assessment is required.
- `IAG-PAR-001`: affected groups must be identified.
- `IAG-EVD-001`: evidence or an explicit research reference is required.

These are narrow software checks, not a complete interpretation of the Constitution. Passing them is not approval or legal authorization.

## Audit integrity

Audit entries are linked using SHA-256 hashes. `verify_audit()` detects changed records and broken links. This is tamper-evident, not tamper-proof: a privileged person could rewrite the complete file and recompute the chain. Stronger assurance requires independently controlled signed checkpoints or replicated storage. The current writer is intended for single-process local research, not concurrent production workloads.

## Safety boundary

The prototype has no real-world action executor. Any proposal requesting real-world execution is blocked. A simulation result is never authorization or a substitute for qualified human, legal, and institutional review.


## Constitutional text-screening and audit prototype 0.2

The separate `constitutional_guard/` package provides conservative text triage with three outcomes, stable rule IDs, a versioned rules file, a privacy-minimizing SHA-256 proposal fingerprint, and a local hash-chained JSONL audit log. It is deliberately separate from IAG Core's reviewer simulation. Run its focused tests with:

```bash
python -m unittest discover -s tests -p "test_constitutional_guard.py" -v
```

This component does not parse legal meaning, inspect arbitrary code diffs for constitutional implications, or certify amendments. It cannot guarantee that every harmful proposal is detected. Human review remains mandatory for flagged or uncertain cases; passing CI is not constitutional approval.
