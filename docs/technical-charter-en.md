# IAG Technical Charter
**Draft 0.1 — December 2026**

## 1. Purpose
Define minimum technical requirements for a governance framework composed of multiple AI systems, making safety, rights protection, and auditability prerequisites for any public-sector use.

## 2. Multiplicity and independence
- Operate multiple functionally independent systems, with diversity in models, data sources, and development teams.
- Prevent a single point of failure or a single central control key.
- Separate development, testing, and production environments.
- Use mutual verification so that no system can solely authorize its own high-impact decisions.

## 3. Data and privacy
- Minimize data collection to what is necessary.
- Define purpose, retention period, and access permissions.
- Encrypt data in transit and at rest, and manage keys separately.
- Log data access and review unusual usage.
- Provide mechanisms to correct data and challenge its use.

## 4. Explainable and auditable decisions
- Record the system version, applicable policies, and relevant data sources for each material decision.
- Provide affected people with an understandable explanation, not merely a score or technical output.
- Preserve tamper-resistant records to the greatest extent possible while protecting privacy.
- Conduct independent tests for bias, accuracy, and robustness before and after deployment.

## 5. Security and resilience
- Perform threat modeling, penetration testing, and software supply-chain reviews.
- Maintain incident-response, recovery, and safe-failure plans.
- Apply least-privilege access and periodically review accounts and keys.
- Support responsible vulnerability disclosure and document remediation.

## 6. Limits on autonomous decisions
A system may not make an unreviewable final decision affecting life, liberty, physical safety, or fundamental rights. High-risk decisions require independent institutional and legal review before implementation.

## 7. Changes and releases
Every material update must undergo documented testing, independent review, and a rollback plan to a safe version. No technical update may alter or override the constitutional principles.

## 8. Measurement
Safety should be assessed through error rates, disparities between groups, appeal-processing times, security incidents, the proportion of decisions that can be explained and audited, and service availability.
