# IAG Risk Register
**Research register — Draft 0.2 | December 2026**

This register identifies risks to investigate. It does not claim that the proposed system has been built, that safeguards are proven, or that any risk has been eliminated. Risk ownership and residual risk must be assigned before any future pilot.

| Risk | Potential impact | Minimum proposed safeguards | Evidence still required |
|---|---|---|---|
| Model bias or unequal outcomes | Discrimination and unequal access to public services | Independent testing, disaggregated impact assessment, appeal rights, accessible remedies | Validated datasets, subgroup error analysis, community review |
| Concentration of technical control | Capture by a state, company, funder, or small group | Plural operators, separation of duties, distributed key control, transparent procurement | Enforceable anti-capture design and independent governance review |
| Correlated model failure | Multiple systems repeat the same error and create false confidence | Diversity of models, data, teams, and evaluation; preserve dissent; safe pause | Common-mode failure and collusion exercises |
| False consensus or vote manipulation | Majority output is mistaken for truth or used to bypass rights | No majority override of rights guardrails; provenance; independent adjudication | Adversarial voting and reviewer-independence tests |
| Prompt injection and untrusted inputs | Malicious content manipulates reviewers or tool use | Treat retrieved content as data, isolate tools, strict policy boundary, human escalation | Red-team tests across languages and formats |
| Data poisoning or unreliable sources | Corrupted analysis and public records | Provenance, source quality, validation, access controls, correction path | Source audits and contamination tests |
| Opaque or unexplainable decisions | People cannot understand or challenge outcomes | Accessible reasons, traceability, notice, appeal, independent review | Minimum explanation standard and user testing |
| Privacy violations or surveillance creep | Intrusion, chilling effects, misuse of sensitive data | Lawful basis, minimization, purpose and retention limits, independent privacy review | Privacy impact assessments and deletion verification |
| Automation bias in human reviewers | Rubber-stamping and nominal rather than meaningful oversight | Reviewer training, independent evidence, time and authority to disagree | Human-factors testing and override-quality metrics |
| Cyberattack or service outage | Loss of integrity, availability, or safety | Threat modeling, least privilege, multi-party control, incident response, manual fallback | Independent penetration tests and recovery exercises |
| Audit-log rewriting | False assurance about historical decisions | Hash chaining, independent signed checkpoints, replicated protected copies | External checkpoint architecture and restoration drills |
| Emergency powers expanding permanently | Rights restrictions and unaccountable authority | Narrow scope, sunset clauses, non-derogable rights, independent review | Emergency simulations and legal review |
| Unlawful or illegitimate global authority | Imposition without valid mandate or public consent | Lawful mandate, plural representation, local autonomy, meaningful participation | Comparative constitutional analysis and public consultation |
| Unequal distribution of automation benefits | Economic insecurity and social exclusion | Social-impact analysis, worker protections, transition support | Policy options, distributional modeling, funding proposals |
| False positives in procurement analysis | Unfair suspicion, reputational harm, or exclusion | Signals are research leads only; qualified human verification; no automated accusation or sanction | Ground-truth validation, error reporting, appeal process |
| Unsafe shutdown or vendor dependency | Loss of essential services or inability to exit a provider | Manual continuity, portability, tested shutdown, multi-vendor strategy | Exit drills, recovery-time evidence, dependency audits |

## Risk management rule

No high-impact use should proceed while a material rights, safety, legitimacy, privacy, or security risk remains unassessed or lacks a credible mitigation, independent review path, and measurable stop condition. Technical performance does not compensate for absent legal authority or public legitimacy.
