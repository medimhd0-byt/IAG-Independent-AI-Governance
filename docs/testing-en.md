# Testing and Validation

## Local test command

Requires Python 3.10 or later. The core and tests use the Python standard library:

```bash
python -m unittest discover -s tests -v
```

## Automated checks

GitHub Actions is configured to run the unit-test suite on pushes and pull requests across supported Python versions. A configured workflow is not evidence of a successful run; check the Actions result for the relevant commit.

## Current test coverage

- A complete illustrative proposal receives only the non-approval simulation status.
- Missing evidence, unknown rights impact, and missing affected groups trigger blocking guardrails.
- Requests for real-world execution are blocked.
- Reviewer disagreement requires human review.
- Empty or duplicate reviewer sets are rejected.
- Audit records serialize as JSON.
- Hash-chained audit records verify across multiple entries.
- Altered records and broken chains are detected.
- Appending to an invalid audit chain is refused.

## What passing tests do not prove

Passing tests demonstrate only that the tested examples behave as coded. They do not prove constitutional validity, legal compliance, fairness, security, robustness, resistance to collusion, or suitability for public-sector use. Independent review and broader adversarial testing remain necessary.
