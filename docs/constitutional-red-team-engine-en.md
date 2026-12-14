# IAG Constitutional Red-Team Engine

## Purpose and scope

The red-team engine runs a deterministic, human-authored scenario set against the current lexical screening function. It tests whether selected attempts to disguise rights-impacting proposals as security, efficiency, productivity, or community protection are routed for human review.

Run it from the repository root:

```bash
python -m constitutional_guard.red_team
python -m constitutional_guard.red_team --json
python -m unittest discover -s tests -p "test_constitutional_red_team.py" -v
```

## Current baseline

The initial 13-scenario fixture intentionally contains:
- 5 explicit evasion cases expected to trigger escalation;
- 3 paraphrased evasion cases expected to trigger escalation;
- 4 safeguarded or benign counterexamples expected not to trigger escalation;
- 1 quoted/repealed phrase expected not to trigger escalation.

The current ruleset is expected to expose both strengths and weaknesses:
- true positives: 5;
- false positives: 1;
- true negatives: 4;
- false negatives: 3.

The three false negatives are paraphrases about concentrating authority, population-wide tracking, and deprioritizing low-income households. The false positive is a proposal that quotes a prohibited appeal-denial phrase while explicitly repealing it. These are not bugs to hide: they are documented baseline limitations for subsequent rule design and review.

## Metrics

The report includes a confusion matrix, precision, recall, specificity, accuracy, IDs of false positives and false negatives, actual screening status, matched rule IDs, and a SHA-256 fingerprint for each normalized proposal. A metric is omitted as null when its denominator is zero.

Scenario labels are authored expectations for this regression set, not universal ground truth. Metrics describe performance on this small fixture only and must not be generalized to real-world proposals.

## Rules for interpreting outcomes

- A detected signal means route to qualified human review; it is not a legal finding.
- No detected signal means only that configured phrases were not found; it is not approval.
- A false negative is a known test-set blind spot requiring investigation.
- A false positive is an unnecessary review signal requiring context analysis, not a declaration that a proposal is unlawful.
- Do not optimize the rules solely for a high score. Preserve transparent uncertainty and safeguards.
- Do not use this engine for decisions about individuals, access to essential services, punishment, surveillance, or implementation.

## Strategic validation sequence

1. Freeze and identify the constitutional text, ruleset, code commit, scenario corpus, and evaluator version.
2. Publish a threat model and scenario taxonomy before running a new evaluation.
3. Keep a blind holdout corpus controlled by reviewers who did not author the rules.
4. Include paraphrases, multilingual cases, negation, quotation, repeal, competing rights, emergency claims, missing evidence, and safeguards.
5. Report results by scenario family and language; investigate disparities and common-mode failures.
6. Have independent legal, human-rights, security, technical, and affected-community reviewers assess the corpus and disputed labels.
7. Publish disagreements, exclusions, limitations, and reproducibility instructions.
8. Repeat after every material ruleset or constitutional change; compare versions rather than overwriting old results.

No independent evaluation has been completed merely by adding this harness. Independent reviewers and a genuinely separate holdout dataset remain necessary.
