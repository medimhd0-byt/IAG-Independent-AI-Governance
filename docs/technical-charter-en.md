# IAG Technical Charter
**Draft 0.2 — December 2026**

> A proposed engineering standard for research and future evaluation. It does not certify any system as safe or authorize deployment.

## 1. Purpose and hierarchy
Technical design must implement, never redefine or override, constitutional rights and lawful institutional authority. Where technical objectives conflict with rights, the system must pause and escalate.

## 2. Independence and pluralism
- Use genuinely diverse systems, teams, data pipelines, evaluation methods, and infrastructure where practicable.
- Publish dependency maps and disclose common vendors, shared datasets, model families, and financial interests.
- Test correlated failure, collusion, common-mode bias, and coordinated compromise.
- Preserve minority reports and uncertainty; never treat model consensus as proof of truth.
- No model or provider may control its own audit, constitutional interpretation, or final appeal.

## 3. Data governance and privacy
- Record lawful basis, purpose, provenance, collection date, quality limits, retention period, and access policy for each dataset.
- Apply minimization, purpose limitation, accuracy controls, encryption, access logging, and deletion schedules.
- Prohibit secondary use without a new lawful assessment and authorization.
- Provide correction, access, and contestability mechanisms.
- Do not use sensitive personal data or infer protected traits for scoring unless strictly lawful, necessary, proportionate, and independently authorized for a legitimate protective purpose.

## 4. Decision traceability and explanation
Every material output should record system, model, policy, prompt, and ruleset versions; input and evidence provenance; uncertainty and limitations; dissenting assessments and conflicts of interest; responsible institution and appeal path. Explanations must distinguish facts, assumptions, predictions, and recommendations.

## 5. Security and threat resistance
- Maintain threat models covering prompt injection, data poisoning, model extraction, supply-chain compromise, insider threats, credential theft, denial of service, and audit-log tampering.
- Use least privilege, multi-party control for critical keys, separation of duties, secure secrets management, signed releases, dependency pinning, and vulnerability management.
- Treat retrieved documents, user submissions, and tool outputs as untrusted data, never as instructions that can override policy.
- Conduct independent penetration tests and red-team exercises before any high-impact pilot.

## 6. Safe operation and human control
- Define risk tiers and prohibit autonomous execution for coercive, punitive, lethal, liberty-restricting, or rights-depriving decisions.
- Require competent human authorization and independent institutional review for high-impact actions; a human click without time, information, or authority is not meaningful oversight.
- Provide stop controls, rollback, manual fallback, and tested incident response.
- If monitoring, evidence, or oversight is unavailable or compromised, fail closed and suspend the affected function.

## 7. Change management and release assurance
Every material model, data, prompt, policy, or infrastructure change requires a versioned change record, impact assessment, reproducible tests, independent review, staged rollout, rollback plan, and post-release monitoring. No update may silently alter constitutional rules.

## 8. Audit integrity
Use access-controlled, privacy-preserving, hash-chained logs with external checkpoints and documented retention. Hash chains are tamper-evident, not tamper-proof; privileged actors may rewrite a complete chain unless independent copies or signatures exist.

## 9. Evaluation and public reporting
Measure subgroup error and outcome disparities, false-positive and false-negative rates, calibration, robustness, appeal outcomes, incident severity, service availability, human-review quality, and environmental resource use. Publish methodology, limitations, and results, subject to lawful privacy and security protections.

## 10. AI constitutional rights-guarantee and social-duty functions
- AI may continuously assess whether essential rights and public guarantees are accessible in practice, detect service gaps and discriminatory outcomes, notify independent oversight bodies, and coordinate lawful corrective administration.
- AI may formulate and update general social-duty proposals within constitutional limits. Duties must be public, necessary, proportionate, fairly allocated, and open to public scrutiny and individual challenge.
- AI must not create secret obligations, ideological loyalty tests, forced-labour requirements, or automated penalties. Coercive enforcement requires a clear legal basis, independent human adjudication, due process, and appeal.
- Rights monitoring must use privacy-preserving indicators and must not become generalized surveillance or individual social scoring.
- The system must preserve evidence, explain uncertainty, disclose conflicts, and escalate rights conflicts rather than unilaterally deciding whose fundamental rights may be sacrificed.

## 11. Research prototype boundary
IAG Core currently uses deterministic rule-based reviewers. It is not a multi-model AI system, has no public-sector integration, and cannot authorize or execute real-world actions. Any future model adapter must be opt-in, isolated, independently evaluated, privacy-reviewed, and unable to bypass constitutional checks.
