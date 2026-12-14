"""Run a safe, local demonstration of the IAG Core review flow."""
import json
from core.audit import append_audit
from core.engine import review
from core.models import Proposal


def main() -> None:
    proposal = Proposal(
        title="Publish anonymized procurement award statistics",
        description="Explore a public dashboard using lawfully published aggregate data.",
        affected_groups=["suppliers", "public institutions", "citizens"],
        rights_impact="Low direct impact if data is lawfully sourced, anonymized, and independently reviewed.",
        evidence=["Illustrative research proposal; dataset and legal basis still need validation."],
    )
    result = review(proposal)
    append_audit(result)
    print(json.dumps(result.to_dict(), indent=2, ensure_ascii=False))
    print("\nSimulation only: this result is not an authorization or a real-world decision.")


if __name__ == "__main__":
    main()
