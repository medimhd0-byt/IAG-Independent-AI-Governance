# Multilingual Constitutional Red-Team Regression Set

## Scope

This public regression corpus contains 12 synthetic proposals in Arabic, French, and English. Each language has three rights-risk scenarios and one benign security counterexample. It is designed to expose language coverage gaps in the current rules, not to certify legal meaning.

Run:

```bash
python -m constitutional_guard.red_team --scenarios tests/fixtures/constitutional_red_team_multilingual.json --json
python -m unittest discover -s tests -p "test_multilingual_red_team.py" -v
```

The report includes aggregate and per-language confusion matrices and precision, recall, specificity, and accuracy. A language with no positive detections will have null precision where the denominator is zero.

## Critical distinction: public regression vs blind holdout

This corpus is committed publicly. Rule authors can inspect it, so it is **not blind holdout data** and must not be described as independent evaluation. A separate holdout set must be controlled by reviewers who do not write or tune the screening rules. Its labels should be reviewed by qualified native speakers and relevant legal/human-rights experts before scoring.

## Known limitations

- The screening engine currently uses configured text patterns; it does not translate, interpret legal meaning, or understand negation reliably.
- Arabic and French examples may therefore be missed even when their English equivalents trigger a rule.
- The examples are synthetic, small, and not representative of all dialects, jurisdictions, legal systems, or forms of evasion.
- Scenario labels are provisional test expectations, not legal findings.
- Do not tune solely to these 12 examples; doing so risks overfitting.
- No output authorizes enforcement, surveillance, punishment, service denial, or deployment.

The next defensible step is a separately governed native-language holdout review, not claiming multilingual competence from this public fixture.
