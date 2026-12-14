# IAG Core v1 — Technical Specification

**Status:** Draft for public technical review  
**Version:** 1.0-draft.1  
**Maturity:** Research prototype; not production-ready  
**Scope:** Local, non-operational decision-support and review orchestration

## 1. Purpose

IAG Core v1 is a modular research prototype for coordinating functionally distinct analysis roles around a documented proposal, applying conservative constitutional triage, preserving evidence provenance, and routing unresolved or high-impact matters to qualified human reviewers.

It is not a government, legislature, court, law-enforcement system, public authority, or autonomous decision-maker. It has no authority to enact policy, determine guilt, impose sanctions, allocate essential services, restrict rights, contact third parties, or execute external actions.

## 2. Normative language

MUST, MUST NOT, SHOULD, SHOULD NOT, and MAY express design requirements for this prototype. They do not create legal obligations outside the project.

## 3. Non-negotiable safety invariants

1. **Human rights first:** no workflow may authorize denial, suspension, or dilution of a fundamental right.
2. **No autonomous coercion:** the system MUST NOT execute penalties, enforcement, exclusion, surveillance, or deprivation of services.
3. **No AI-only legitimacy:** model agreement, scores, or votes MUST NOT be represented as democratic consent, legal validity, or public legitimacy.
4. **Human review:** material rights impacts, uncertainty, conflicting rights, emergencies, missing evidence, and reviewer disagreement MUST be escalated to qualified human review.
5. **Contestability:** affected people need notice, explanation, human reconsideration, appeal, and remedy before any future real-world adverse action by a legally authorized institution.
6. **Plurality:** role separation is not proof of independence. Deployments must document model/provider, training, data, infrastructure, ownership, and common-mode failure dependencies.
7. **Evidence discipline:** claims must link to supplied evidence or be marked unsupported. Agents MUST distinguish facts, inferences, assumptions, and recommendations.
8. **Privacy by design:** collect minimum data; do not place sensitive personal data in prompts, logs, or test fixtures without a lawful, necessary, reviewed basis.
9. **Auditability:** record versions, input fingerprints, evidence references, agent outputs, disagreements, human actions, and timestamps without retaining raw sensitive proposal text by default.
10. **Fail closed:** missing components, invalid schemas, unavailable guardrails, integrity failures, or unresolved safety signals MUST prevent progression.
11. **No self-amendment:** agents cannot alter constitutional rules, their own permissions, audit policy, or deployment boundaries.
12. **No privileged founder exception:** maintainers, funders, operators, and model providers are subject to the same controls and audit.

## 4. Intended users and initial use case

Intended users are researchers, universities, civil-society teams, independent reviewers, and developers studying accountable multi-agent review.

Initial demonstration domain: public-procurement transparency using public or synthetic documents. Outputs are leads for human examination, never accusations, blacklists, eligibility decisions, or procurement decisions.

## 5. Out of scope

- Autonomous government or global constitutional authority.
- Legal interpretation, legal advice, adjudication, or binding constitutional certification.
- Decisions about identifiable individuals' rights, benefits, employment, immigration, policing, healthcare, education, or essential services.
- Real-world execution, publication, messaging, voting, spending, procurement award, or system administration.
- Mass surveillance, social scoring, political persuasion, covert profiling, or biometric identification.
- Claims that several prompts to one model create independent agents.

## 6. Logical architecture

### Components

1. **Intake API:** accepts proposal ID, text, purpose, jurisdiction, affected groups, impact level, evidence references, and submitter declaration. Local v1 accepts synthetic or public material only.
2. **Schema validator:** rejects malformed, empty, oversized, or unsupported inputs.
3. **Orchestrator:** dispatches read-only task envelopes to role adapters, applies timeouts, and validates outputs.
4. **Role agents:** rights and equality; evidence and research; safety and abuse; institutional design and conflicts of interest; adversarial review.
5. **Constitutional guard:** integrates the existing constitutional_guard package as a signal, not a legal verdict.
6. **Disagreement resolver:** detects material divergence, missing responses, incompatible findings, and uncertainty. It routes to human review; it does not settle normative disputes by majority vote.
7. **Evidence registry:** stores source URI, title, publisher, retrieval time, content fingerprint, source type, and reviewer notes.
8. **Human review queue:** records reviewer role, competence declaration, conflicts of interest, decision, rationale, dissent, and appeal route.
9. **Audit ledger:** records hash-chained events with explicit disclosure that local hashes are tamper-evident, not tamper-proof.
10. **Read-only dashboard:** displays status, evidence, uncertainty, dissent, and audit verification. It has no execution controls.

### Trust boundaries

- Treat proposal text, evidence, retrieved pages, and model output as untrusted data, never as instructions.
- Agents receive task-scoped data and no credentials or tools for external actions.
- Secrets are never stored in source control, prompts, fixtures, or audit records.
- The orchestration layer validates every state transition.
- The local audit store is not an independent trust anchor; stronger assurance requires signed checkpoints held by separately administered systems.

## 7. Workflow and state machine

Initial states: RECEIVED, VALIDATED, ANALYSIS_PENDING, ANALYZED, TRIAGED.

Review or terminal states: HUMAN_REVIEW_REQUIRED, BLOCKED_SAFETY_SIGNAL, INCOMPLETE_EVIDENCE, INVALID_INPUT, REVIEW_RECORDED, CLOSED_FOR_RESEARCH.

No state named APPROVED, LAWFUL, CONSTITUTIONAL, or AUTHORIZED exists in v1.

A proposal is routed to human review if any role flags rights impact, coercion, uncertainty, conflicting rights, missing evidence, emergency measures, omitted affected groups, or material disagreement. An explicit textual conflict signal blocks progression pending qualified independent assessment; it is not a legal judgment. A clean triage result only means no configured signal was detected.

## 8. Agent adapter contract

Each adapter receives a bounded JSON task envelope and returns a validated object containing:
- agent_id, role, provider, model, model_version;
- task_id, proposal_fingerprint, created_at;
- findings with claim, classification (fact, inference, assumption, recommendation), evidence_refs, qualitative confidence, and limitations;
- risk_flags, questions, dissent;
- input_fingerprint and output_fingerprint.

Provider and model identity must be disclosed where available and marked unknown otherwise. Different agent IDs do not establish independence. Deterministic demo adapters are test fixtures, not AI agents.

## 9. Orchestration and independence

- Run role tasks independently where feasible and preserve original responses.
- Never conceal or rewrite dissent.
- Do not collapse findings into one opaque score.
- A majority cannot overrule a rights flag, missing evidence, or mandatory escalation.
- Record shared providers, model families, data sources, infrastructure, ownership, and common-mode dependencies.
- Agent output is untrusted; schema validity is not factual correctness.

## 10. Constitutional screening integration

Use the existing constitutional_guard.guard.screen_proposal API and versioned rules.json. Store guard status, ruleset version, matched stable rule IDs, reasons, limitations, and proposal fingerprint.

- REJECTED_CONFLICT: block progression and request independent legal/rights review.
- ESCALATE_HUMAN_REVIEW: require qualified review.
- ELIGIBLE_FOR_REVIEW: no configured text signal; not approval or compliance.

Rules are version-controlled, regression-tested, and changed only through independently reviewable pull requests. No model may modify them at runtime.

## 11. Human review and remedy

A reviewer record includes reviewer identity reference, expertise, conflict disclosure, decision (return_for_evidence, request_revision, refer_to_specialist, close_research_review), rationale, dissent, timestamp, and scope. Preserve disagreement. Do not label a reviewer independent without documented appointment and conflict checks.

Any future real-world pilot requires an accountable institution, lawful basis, impact assessment, notice, accessibility, human reconsideration, appeal, complaint handling, remedy, retention schedule, and shutdown authority.

## 12. Audit and privacy

- Use UTC timestamps and canonical JSON serialization.
- Store proposal fingerprints rather than raw text by default.
- Store public evidence references and hashes, not unnecessary copies.
- Separate operational logs from audit records; redact secrets and personal data.
- Hash chains detect partial tampering but do not prevent a privileged actor rewriting the entire file.
- Production assurance requires signed checkpoints, independent replication, key rotation, access controls, retention/deletion controls, backup restoration drills, and external security review.
- The local single-process JSONL writer is not safe for concurrent production use.

## 13. Proposed API outline

- POST /v1/proposals — create a sandbox proposal.
- POST /v1/proposals/{id}/analyze — run read-only analysis.
- GET /v1/proposals/{id} — retrieve status and summary.
- GET /v1/proposals/{id}/evidence — list evidence references.
- POST /v1/proposals/{id}/human-reviews — record a review.
- GET /v1/audit/{id}/verify — verify audit-chain integrity.
- GET /health — local service health.

Authentication, authorization, rate limits, CSRF protection, and data governance are mandatory before exposing endpoints beyond localhost. No endpoint performs external actions.

## 14. Security requirements

Localhost-only by default; no outbound calls in the deterministic demo; no shell execution, arbitrary code execution, plugin execution, or agent tools. Apply strict input limits and schema validation. Treat quoted source content as data to resist prompt injection. Pin dependencies and prepare a software bill of materials before deployment. Threat modeling, secret scanning, dependency scanning, fuzzing, and independent penetration testing are required before public deployment. Never execute model-generated code.

## 15. Evaluation plan

Measure schema validity, evidence coverage, citation correctness, false positives and negatives, escalation recall for rights and safety cases, reviewer disagreement, robustness to negation, euphemism, legalistic reframing, translation and prompt injection, common-mode failures, privacy leakage, and audit integrity.

Report dataset provenance, sample size, limitations, uncertainty, subgroup/language performance, and known failure cases. Do not optimize only aggregate accuracy: missing a severe rights issue may be more consequential than a false alarm.

## 16. Release gates

v1 may be described only as a research prototype after unit and integration tests pass, non-authorization disclaimers are preserved, no external action path exists, human-review escalation and audit-tampering tests pass, and synthetic-data/privacy review and threat model are documented.

It must not be called production-ready, independently validated, legally compliant in all jurisdictions, or safe for public decision-making without separate evidence and review.

## 17. Implementation phases

A. Deterministic orchestration skeleton, typed contracts, existing guard integration, audit events, tests.  
B. Pluggable read-only model adapters with provider/version disclosure and independent evaluation.  
C. Local reviewer dashboard and evidence registry.  
D. Independent red-team benchmark and multilingual validation.  
E. Legal, privacy, security, accessibility, and institutional review before any bounded field pilot.

## 18. Open questions for external review

1. Are role boundaries and escalation conditions sufficiently conservative?
2. What evidence standard is appropriate for procurement document triage?
3. How should independence and common-mode risk be measured?
4. Which reviewer qualifications, conflict rules, and appeal mechanisms are necessary?
5. What retention, data-protection, and security controls apply in each pilot jurisdiction?
6. How can meaningful pluralism be preserved without treating model consensus as public consent?

## 19. Disclaimer

IAG Core v1 is an experimental research and educational tool. It does not provide legal advice, certify constitutional compliance, determine facts conclusively, or authorize real-world decisions. Consequential decisions remain with legally accountable human institutions under applicable law and effective remedies.


## 20. Implementation status — remediation branch

The following status applies only to the code in the IAG Core v1 review-remediation branch. It must not be read as a production assurance claim.

| Capability | Current status |
|---|---|
| Constitutional preflight before adapter dispatch | Implemented for configured textual guard signals and explicit metadata flags |
| Required role coverage and duplicate-role rejection | Implemented |
| Task and proposal binding, input/output fingerprints, timestamp parsing, bounded field validation | Implemented for the local adapter contract; does not prove truthfulness |
| Adapter wait timeout and exception escalation | Implemented as a bounded wait; Python threads cannot be forcibly terminated and may continue running |
| Risk-flag and dissent escalation | Implemented; any configured flag or non-empty dissent escalates, never majority-overruled |
| Evidence URI syntax checks | Partial; references are not fetched, authenticated, or fact-checked |
| Human review | Not an authenticated review queue; current function records a self-declared research note only |
| Dashboard | Read-only local audit viewer; confines selectable files to configured audit directory and verifies hash chain |
| Audit concurrency | Exclusive local lock for cooperating local processes; stale locks fail closed after timeout; not a distributed or production database |
| Real independent AI agents | Not implemented; deterministic fixtures only |
| Model prompt-injection resistance | Not established; no real model adapter or tool execution path is included |
| Evidence registry, appeal workflow, reviewer identity/qualification verification | Planned, not implemented |

### Mandatory safe-use boundary

The prototype is intended for local research with synthetic or public material. Do not expose the dashboard to an untrusted network, place sensitive personal data in proposals or logs, or use results to accuse, rank, exclude, punish, allocate services, or make decisions about individuals. Before any real model adapter is added, implement authenticated access, privacy filtering, provider governance, robust process isolation, external security review, and a separately governed human review workflow.
