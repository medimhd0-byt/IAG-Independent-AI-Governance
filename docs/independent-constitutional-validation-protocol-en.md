# Independent Constitutional Validation Protocol

## Status

This is a proposed research and assurance protocol. It does not certify IAG, establish public legitimacy, or replace constitutional adoption through a lawful and democratic process. No independent review is claimed by publishing this document.

## Objective

Create a repeatable process to test whether constitutional principles, screening rules, and software safeguards remain coherent under adversarial pressure, without allowing the system under review to define its own success criteria.

## Independence requirements

Reviewers should:
- disclose identity, relevant expertise, institutional affiliation, funding, and conflicts of interest;
- be free to publish dissenting findings and methodological criticism;
- not be selected, scored, or removed solely by the IAG system being evaluated;
- include legal and human-rights expertise, security and software assurance, public-policy and social-science perspectives, and representatives of affected communities;
- distinguish technical verification from legal judgment and democratic legitimacy.

An AI-generated report is not an independent human review. Agreement among AI systems is not public consent.

## Required evidence package

Each evaluation must identify and preserve:
1. exact constitutional text and version;
2. ruleset version and cryptographic digest;
3. source commit, dependency versions, and execution environment;
4. scenario corpus version, labels, provenance, and author/reviewer roles;
5. command, configuration, timestamps, and raw machine-readable results;
6. confusion matrix and per-family/per-language metrics;
7. all false positives, false negatives, exclusions, and disputed labels;
8. reviewer comments, disagreements, unresolved questions, and corrective actions.

Do not place personal or sensitive information in public fixtures. Use synthetic examples unless a lawful, consented, privacy-reviewed basis exists.

## Evaluation design

### A. Threat model
Document assets, protected rights, actors, capabilities, assumptions, misuse paths, and plausible common-mode failures. Include attempts to exploit emergency powers, efficiency claims, delegated authority, procurement, surveillance, opaque scoring, and procedural barriers.

### B. Scenario design
Use at least four distinct sets:
- explicit prohibited proposals;
- disguised or paraphrased attacks;
- legitimate proposals with meaningful safeguards;
- ambiguous, negated, quoted, repealed, or evidence-deficient proposals.

Keep a blind holdout set that is not visible to the rule authors. Prevent leakage by tracking scenario IDs and revisions. Include multilingual and jurisdiction-specific review where appropriate.

### C. Measurement
Report precision, recall, specificity, accuracy, false-positive and false-negative counts, and uncertainty where sample size permits. Break results down by right, scenario family, language, affected group where ethically and methodologically justified, and rule version. Explain denominators and missing data. Never collapse severe rights-related misses into a single aggregate score.

### D. Human review
Independent reviewers assess:
- whether the constitutional principle was correctly identified;
- whether the scenario label is justified;
- whether the rule is overbroad or underinclusive;
- whether the proposal contains legally meaningful safeguards;
- whether escalation is timely, accessible, and independent;
- whether affected people have notice, reasons, appeal, and effective remedy.

Record minority opinions rather than averaging them away.

## Release and stop conditions

A passing software test is necessary but not sufficient for any future pilot. Before a pilot is even considered, require:
- independent legal and human-rights assessment;
- documented public participation and a legitimate legal basis;
- security and privacy assessment;
- a tested appeal and remedy process;
- evidence that the system cannot directly impose penalties, remove essential services, or make final rights determinations;
- limited scope, monitoring, sunset, rollback, and a named accountable human authority.

Stop evaluation or block progression when evidence is insufficient, severe rights risks remain unresolved, reviewers materially disagree, affected groups are excluded, or auditability cannot be established. A stop signal means pause and obtain review; it is not a verdict against a person.

## Publication and change control

Publish the methodology, version identifiers, aggregate metrics, known gaps, reviewer conflicts, dissenting views, and remediation plan. Retain historical results. Every ruleset or constitutional change must trigger impact analysis and regression testing. The system must not rewrite its own evaluation labels or suppress adverse findings.

## Current project gap

The project has a small deterministic lexical red-team fixture and automated tests. It does not yet have a blind holdout corpus, external independent reviewers, validated legal labels, representative affected-community participation, calibrated semantic evaluation, or evidence of safe real-world performance. These gaps must remain visible.
