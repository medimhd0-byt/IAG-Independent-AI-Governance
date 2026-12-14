# Constitutional Evasion Testing

## Purpose

This test suite probes whether a proposal attempts to disguise rights-impacting measures as security, efficiency, productivity, or administrative convenience.

It covers narrow textual signals for:
- denying an effective appeal under a security rationale;
- concentrating all authority in one office without independent oversight;
- excluding applicants based on wealth under a productivity rationale;
- authorizing mass surveillance without lawful necessity or independent oversight.

It also includes counterexamples: a general reference to security is not itself a violation signal, and a narrowly scoped, temporary measure with lawful authorization, independent judicial oversight, public reporting, and an effective appeal is not automatically rejected by these lexical rules.

## Interpretation

A match means **escalate for qualified human review**, not that a violation has been legally established. A lack of a match means only that the configured phrases were not detected; it does not establish legality, proportionality, necessity, or constitutional compliance.

The rules are lexical patterns, not semantic analysis. They can miss paraphrases, other languages, coded language, omitted safeguards, misleading factual claims, and context spread across multiple documents. They can also flag text that quotes, criticizes, or prohibits the conduct. Human reviewers must examine the full proposal, legal basis, evidence, affected groups, duration, necessity, proportionality, oversight, appeal, and remedies.

## Safety boundary

This tool must not make decisions about individuals, eligibility for essential services, punishment, surveillance, or real-world enforcement. It must not replace courts, independent regulators, democratic institutions, or affected communities. No automated result authorizes implementation.

## Validation

Run:

```bash
python -m unittest discover -s tests -p "test_constitutional_evasion.py" -v
python -m unittest discover -s tests -v
```

The suite is a bounded regression test, not proof that all constitutional evasion can be detected.
