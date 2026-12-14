# Testing and Validation

## Local test command

Requires Python 3.10 or later and uses only the Python standard library:

```bash
python -m unittest discover -s tests -v
```

## Automated checks

GitHub Actions runs the unit-test suite on pushes, pull requests, and manual dispatches, across Python 3.10, 3.11, and 3.12.

## What the current tests cover

- A complete illustrative proposal reaches only the non-approval simulation status.
- Missing evidence is blocked.
- Requests for real-world action are blocked.
- Unknown rights impact is blocked.
- Missing affected groups are blocked.
- Audit entries can be parsed as JSON and retain the proposal identifier and result status.

## What passing tests do not prove

Passing tests demonstrate only that these specific examples behave as coded. They do not prove constitutional validity, legal compliance, fairness, security, robustness, or suitability for public-sector use. Independent review and broader adversarial testing remain necessary.
