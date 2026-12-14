# IAG Core — Prototype Architecture

**Status:** Research design note, Draft 0.3  
**Scope:** Local, deterministic simulation only.

## Components

1. **Proposal model** — structured input describing a proposal, affected groups, evidence, rights impact, and whether it requests real-world action.
2. **Role-based reviewers** — deterministic reviewers for rights, safety, and transparency. They are rule-based Python classes, not AI models.
3. **Versioned constitutional gate** — blocking checks with stable rule IDs and a ruleset identifier. Current rules are intentionally narrow and incomplete.
4. **Review engine** — combines reviewer concerns and blocking findings into a traceable status. Reviewer sets can be injected for controlled tests; reviewer names must be unique.
5. **Disagreement escalation** — differing reviewer positions are recorded explicitly and require human review. Majority voting never overrides a constitutional block or silently erases dissent.
6. **Hash-chained audit writer** — appends local JSON Lines records with SHA-256 links and verifies the chain before subsequent writes.

## Current ruleset

The prototype uses `IAG-CORE-GUARDRAILS-0.3`:
- `IAG-GOV-001`: real-world execution is outside prototype scope.
- `IAG-RGT-001`: a documented human-rights impact assessment is required.
- `IAG-PAR-001`: affected groups must be identified.
- `IAG-EVD-001`: evidence or an explicit research reference is required.

These checks are not a complete constitutional interpretation. A clear result is not approval, legal authorization, or proof of safety.

## Review statuses

- `REJECTED_BY_GUARDRAILS`: one or more blocking conditions were detected.
- `REQUIRES_HUMAN_REVIEW`: reviewer concerns or disagreement remain.
- `SIMULATION_CLEAR_NOT_APPROVAL`: the limited checks found no issue. This is not legal approval, a policy authorization, or evidence of safety.

## Trust boundaries

The core has no network client, external model adapter, privileged operating-system integration, or real-world action executor. Inputs and reviewer outputs are untrusted research data. The audit chain is tamper-evident, not tamper-proof, and the local writer is intended for single-process experiments rather than concurrent production use.

## Required future work

- Add structured evidence provenance, quality, and uncertainty metadata.
- Add adversarial tests for malformed input, prompt injection at future adapter boundaries, correlated errors, and reviewer manipulation.
- Add independent signed audit checkpoints and controlled export.
- Add data retention, redaction, and privacy controls.
- Add a human-readable audit verification view and accessibility testing.
- Obtain independent legal, human-rights, safety, and security review before any pilot.

## Non-goals

IAG Core must not make binding decisions about people, determine guilt, impose penalties, rank individuals for enforcement, or execute public-administration actions.
