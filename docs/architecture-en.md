# IAG Core — Prototype Architecture

**Status:** Research design note, Draft 0.2  
**Scope:** Local, deterministic simulation only.

## Components

1. **Proposal model** — structured input describing a proposal, affected groups, evidence, rights impact, and whether it requests real-world action.
2. **Role-based reviewers** — deterministic reviewers for rights, safety, and transparency. They are rule-based Python classes, not AI models.
3. **Constitutional gate** — a separate blocking check for missing impact assessment, missing affected groups, missing evidence, and any request for real-world execution.
4. **Review engine** — combines reviewer concerns and blocking reasons into a traceable status. Reviewer sets can be injected for controlled tests; reviewer names must be unique.
5. **Disagreement escalation** — differing reviewer positions are recorded explicitly and require human review. A majority vote never overrides a constitutional block or silently erases dissent.
6. **Audit writer** — appends a JSON record to a local JSON Lines file for experiments.

## Review statuses

- `REJECTED_BY_GUARDRAILS`: one or more blocking conditions were detected.
- `REQUIRES_HUMAN_REVIEW`: reviewer concerns or disagreement remain.
- `SIMULATION_CLEAR_NOT_APPROVAL`: the limited checks found no issue. This is not legal approval, a policy authorization, or evidence of safety.

## Trust boundaries

The prototype has no network client, external model adapter, privileged operating-system integration, or real-world action executor. Inputs and reviewer outputs are untrusted research data. The audit file is a local experiment log, not tamper-proof evidence.

## Required future work

- Version constitutional rules and record the rule-set version with every result.
- Define a structured evidence model with provenance and quality ratings.
- Add independent reviewer implementations and explicit disagreement reporting.
- Add privacy controls, retention rules, redaction, and integrity verification for audit exports.
- Test adversarial inputs, false positives, correlated errors, and reviewer manipulation.
- Obtain independent legal, human-rights, safety, and security review before any pilot.

## Non-goals

IAG Core must not make binding decisions about people, determine guilt, impose penalties, rank individuals for enforcement, or execute public-administration actions.
