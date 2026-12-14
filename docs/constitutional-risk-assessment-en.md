# Constitutional and Human-Rights Risk Assessment — Prototype 0.1

## Purpose and boundary

This prototype creates a structured review-priority indicator from ratings explicitly supplied by human reviewers. It is not an automated constitutional interpreter, legal expert, fact-finder, policy approver, or public authority. It must never be used to determine guilt, eligibility for essential services, legal status, or an individual's rights.

The assessment complements lexical screening and multidisciplinary review. It does not replace either.

## Dimensions

Each dimension is rated from **0 to 4**:

- **0 — No concern identified within the stated scope and evidence.** This does not prove absence of risk.
- **1 — Limited concern.**
- **2 — Material concern requiring analysis and mitigation.**
- **3 — High concern requiring escalation.**
- **4 — Critical concern requiring escalation and potentially redesign or rejection.**
- **Unknown — Insufficient information.** Unknown is not zero and forces escalation.

Dimensions:
1. Rights and equality.
2. Concentration of power.
3. Coercion and due process.
4. Privacy and surveillance.
5. Security and misuse.
6. Distributional and essential-service impact.
7. Reversibility and access to remedy.
8. Evidence quality and uncertainty.

The dimensions are equally weighted in this initial prototype. This is a transparent convenience, not a scientifically validated model of constitutional harm. A high score in any single dimension cannot be cancelled out by low scores elsewhere.

## Non-compensatory red-line concerns

The following reviewer-declared concerns trigger `STOP_AND_ESCALATE` regardless of the average:
- proposed denial of a core right;
- automated punishment without independent process;
- deprivation of essential rights without effective appeal;
- mass surveillance without lawful necessity and oversight.

These flags are prompts for urgent independent assessment, not automatic legal findings. The tool does not infer them from prose; reviewers must provide the flag and supporting reasons. New flags require documented governance and review.

## Routing outcomes

- `STOP_AND_ESCALATE`: a declared red-line concern exists. Do not progress automatically; obtain qualified independent assessment.
- `ESCALATE_HUMAN_REVIEW`: unknown ratings, missing evidence, unidentified affected groups, absent independent review, material disagreement, a dimension rated 3 or 4, or an elevated average.
- `ROUTINE_REVIEW_ONLY`: no configured escalation trigger was supplied. This is only a lower review-priority route, never approval, clearance, certification, or authorization.

A numeric average is withheld if any dimension is unknown. Missing evidence or an incomplete review cannot be converted into a low score.

## Required reviewer record

For every dimension, reviewers should record:
- rating and reasons;
- evidence and its source, date/version, and limitations;
- affected groups and likely unequal effects;
- mitigation options and residual risk;
- reviewer competence and conflicts of interest;
- confidence and unresolved disagreement.

Ratings should be entered independently before group discussion where practical. Preserve individual reports and dissent; do not replace them with a single consensus number.

## Use and safety restrictions

- Never use the score to automate decisions about individuals.
- Never use it as a substitute for legal advice, court review, democratic authorization, or public consultation.
- Never interpret a lower score as proof of constitutionality, safety, or legitimacy.
- Do not hide unknowns, minority reports, or missing evidence.
- Do not collect personal or sensitive data in this prototype.
- For high-impact proposals, require external expert and affected-community review through legitimate processes.
- Any real deployment requires independent validation, bias and reliability studies, security assessment, accessible procedures, and a documented shutdown path.

## Validation status

Version 0.1 is an unvalidated research prototype. Equal weighting, rating anchors, red-line categories, and routing thresholds are provisional design choices. They require review by constitutional lawyers, human-rights practitioners, statisticians, domain experts, and affected communities. Do not claim predictive validity or calibrated risk probabilities.
