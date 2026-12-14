# Constitutional Screening Prototype — 0.1.0

## Purpose
This experimental Python component performs conservative, keyword-based triage of proposed policy text. It is intended to flag some obvious risk signals and route uncertainty to qualified independent human review.

## Outcomes
- `REJECTED_CONFLICT`: a configured high-confidence textual signal appears to describe an explicit conflict with a protected core safeguard. This is **not** a legal judgment; the proposal must not be treated as approved, and qualified humans must assess the facts and context.
- `ESCALATE_HUMAN_REVIEW`: a risk signal, missing evidence, emergency measure, rights conflict, or AI-only approval requires independent human assessment.
- `ELIGIBLE_FOR_REVIEW`: no configured signal was detected. This is **not** approval, certification, legality, or constitutional compliance.

## What is tested
Explicit rights-denial language; automated coercion; secret or unreviewable power; potentially discriminatory exclusion; ambiguity; competing rights; missing evidence; emergency claims; AI-only approval; independent review; rights-expanding proposals; and ordinary administrative proposals.

## Limitations and safeguards
This is a lexical prototype, not a legal expert system. It cannot understand context, jurisdiction, intent, factual truth, implication, translation nuance, or evolving case law. It can miss harmful proposals and flag benign text. The rules are incomplete and versioned. No regex result may impose a penalty, deny a service, or replace a human decision-maker. Do not submit personal or sensitive data. Any real-world use requires legal authorization, privacy and security assessment, qualified independent review, appeal, and public accountability.

## Run
```bash
python -m unittest discover -s tests -v
```
