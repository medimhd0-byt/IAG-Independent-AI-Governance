# Constitutional Gate and Auditable Screening — 0.2.0

## Scope
The gate is a conservative, versioned triage prototype. It is not a legal interpreter and does not prove that a proposal or code change is constitutional. It records a SHA-256 fingerprint of submitted text, not the raw text, and emits stable rule IDs, reasons, and a ruleset version.

## Outcomes
- `REJECTED_CONFLICT`: a configured explicit textual signal indicates a possible direct conflict with a protected core safeguard. The proposal must not progress automatically. This is a screening result, not a judicial finding.
- `ESCALATE_HUMAN_REVIEW`: uncertainty, missing evidence, unknown rights impact, unidentified affected groups, competing rights, emergency measures, automated coercion, or AI-only approval requires qualified independent human review.
- `ELIGIBLE_FOR_REVIEW`: no configured signal was detected. It is not approval, certification, legal authorization, or proof of compliance.

## Required test cases
The unit suite covers explicit rights violations, ambiguity, competing rights, missing evidence, AI-only approval, emergency measures, absent rights-impact information, unidentified affected groups, independent human review, rights-expanding proposals, ordinary proposals, input validation, privacy-preserving fingerprints, audit verification, and tamper detection.

## Audit trail
`constitutional_guard.audit` writes JSON Lines records containing UTC timestamp, optional non-personal proposal ID, proposal fingerprint, status, ruleset version, matched rule IDs, reasons, previous hash, and record hash. Verification detects altered records and broken links. This is tamper-evident, not tamper-proof: an attacker able to rewrite the whole file can recompute the chain. For stronger assurance, export signed checkpoints to separately administered storage. The local writer is not designed for concurrent production workloads.

## Software changes and CI
GitHub Actions runs the repository's unit tests on pull requests and pushes. A passing test suite only proves that the coded examples pass. Repository administrators should require the relevant CI status check and independent review before merging changes to constitutional documents, rules, or gate code. This repository automation cannot itself change branch protection settings or decide the legal effect of a patch.

## Privacy and human authority
Do not submit personal or sensitive information. The audit stores a one-way fingerprint and screening metadata; fingerprints may still be sensitive if proposal text is guessable. No result may trigger penalties, denial of services, surveillance, or real-world execution. Human institutions with lawful authority retain all adjudicative powers and must provide reasons, appeal, and effective remedy.

## Run
```bash
python -m unittest discover -s tests -v
```
