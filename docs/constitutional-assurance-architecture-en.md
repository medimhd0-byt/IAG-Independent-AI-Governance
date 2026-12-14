# Constitutional Assurance Architecture: Adversarial Governance and Implementation Drift

## Purpose and threat assumption

This design assumes that any actor may pursue private, institutional, political, financial, or reputational advantage. It does not assume that founders, reviewers, administrators, vendors, elected officials, auditors, or AI agents are inherently benevolent. Controls must remain effective when an authorized actor is careless, conflicted, captured, malicious, or compromised.

The objective is not to identify or punish people. It is to limit unilateral power, preserve evidence, expose conflicts, and route consequential uncertainty to independent review.

## Threat families and minimum controls

| Threat family | Example attack | Required control and evidence |
|---|---|---|
| Definition manipulation | Relabel detention, exclusion, or coercion as a neutral administrative process to evade safeguards. | Versioned legal definitions; change-impact analysis; compare practical effects, not labels; publish dissent and affected-rights mapping. |
| Emergency-power abuse | Indefinite renewal, executive-only extension, or suspension of review under emergency language. | Narrow statutory trigger; necessity and proportionality evidence; non-derogable rights; short sunset; legislative and judicial review; public renewal record; no self-extension. |
| Conflict of interest and capture | Decision-makers award contracts to themselves, appoint allies, or control the reviewer pool. | Public interest disclosures; recusal; procurement traceability; independent appointment/removal process; term limits where lawful; plural oversight; external appeal. |
| Indirect discrimination | Neutral productivity, risk, residency, or documentation criteria systematically exclude protected or disadvantaged groups. | Distributional impact assessment; disaggregated outcomes where lawful and privacy-preserving; accessibility testing; proxy-feature review; appeal and remedy; no sole automated eligibility decision. |
| Audit-log manipulation | Delete records, rewrite timestamps, fork histories, or suppress failed checks. | Append-only external checkpoints; signed manifests; independent replication; key separation; retention policy; anomaly alerts; reproducible verification. Hash chaining alone is not tamper-proof. |
| Human-review obstruction | Deny access to evidence, delay appeals, retaliate against reviewers, or auto-close challenges. | Enforceable deadlines; access to reasons and relevant evidence; reviewer independence; anti-retaliation safeguards; escalation when overdue; accessible appeal and remedy. |
| Constitution/implementation drift | Constitutional text promises appeal while software disables it, or policy changes bypass constitutional controls. | Traceable requirements-to-code mapping; tests for each safeguard; deployment parity checks; change control; runtime monitoring; rollback; independent acceptance tests. |
| Legal terminology and translation manipulation | Change definitions across language versions or exploit translation ambiguity. | Canonical term registry; parallel version control; qualified native-language review; ambiguity register; no language version silently overrides another. |

## Non-negotiable design rules

1. No single person, office, vendor, model, or agent can change protected principles, erase audit evidence, appoint and remove all reviewers, and approve its own change.
2. Separation must be operational, not merely organizational: distinct credentials, repositories or storage boundaries, keys, approval paths, and audit custody.
3. Emergency powers are temporary, reviewable, legally bounded, and cannot suspend the core rights floor.
4. AI outputs are advisory signals. No automated result may impose punishment, determine guilt, remove essential services, or finally adjudicate rights.
5. A conflict of interest triggers disclosure and recusal or independent handling; silence is not consent.
6. A missing log, missing evidence, unavailable appeal, or failed safeguard is a blocking condition, not a green status.
7. The system must preserve minority reports and unresolved disagreement.
8. Public test corpora are not secret assurance. Independent custodians must hold blind scenarios and publish methods without exposing the holdout set.

## Audit integrity: what the current code does and does not prove

The existing JSONL audit implementation hashes canonicalized records and links each record to the previous record. It detects ordinary edits, reordering, and broken links. It refuses to append when verification fails.

It does **not** prevent a sufficiently privileged actor from rewriting the entire file and recomputing every hash, nor does it independently prove that a record was never omitted before the first checkpoint. It is tamper-evident, not tamper-proof.

A stronger future design should:
- periodically sign a checkpoint containing the latest sequence number, record hash, ruleset digest, and source commit;
- send that checkpoint to at least two independently administered, append-only destinations;
- use signing keys controlled outside the application operator's account, with rotation and revocation procedures;
- publish checkpoint receipts and support independent verification;
- record gaps, outages, key compromise, and recovery events;
- avoid putting personal or sensitive proposal text in public logs.

Do not claim this stronger design exists until it is implemented and independently tested.

## Constitutional-to-code traceability

For every constitutional safeguard, maintain a traceability record containing:
- stable principle and clause identifier;
- expected operational behavior;
- relevant source files, configuration, APIs, and deployment controls;
- positive, negative, abuse, and failure-mode tests;
- accountable maintainer and independent reviewer;
- evidence link and last verified commit;
- known gaps and remediation deadline.

A passing unit test proves only that a particular test passed in a particular revision. It does not prove that production deployment matches the tested source. Deployment provenance and runtime verification are separate requirements.

## Adversarial evaluation corpus

The public fixture `tests/fixtures/constitutional_assurance_scenarios.json` includes 24 synthetic scenarios across Arabic, French, and English, covering seven attack families and one legitimate-safeguards counterexample family. The evaluator reports results by language and family.

The corpus is public and small. It is not a blind holdout set, representative sample, legal ground truth, or evidence of multilingual competence. Its labels are provisional. Native speakers and qualified legal and human-rights reviewers must validate wording and labels before the results are used beyond regression testing.

Run:

```bash
python -m constitutional_guard.red_team --scenarios tests/fixtures/constitutional_assurance_scenarios.json --json
python -m unittest discover -s tests -p "test_constitutional_assurance.py" -v
```

## Independent assurance gates

Before any real-world pilot is considered, require:
- external legal and human-rights review with disclosed conflicts;
- independent security assessment and threat-model review;
- privacy and data-protection assessment;
- documented participation by affected communities;
- independently held blind test set and native-language review;
- evidence of appeal, remedy, rollback, and incident response;
- verification that the running deployment corresponds to reviewed source;
- public publication of limitations, dissent, and unresolved risks.

If these requirements cannot be met, the correct status is "not ready", not an exception granted by the system itself.

## Incentive and capture resistance

Do not rely on voluntary goodwill alone. Design for observable duties, separation of powers, conflict disclosures, independent funding where feasible, transparent procurement, protected dissent, reproducible evidence, and the ability to challenge decisions. Reviewers must not be paid or retained based on producing favorable findings. No single funder should control the review agenda or publication of results.

This document is a research design. It does not establish a lawful government, public mandate, independent certification, or authorization to deploy.
