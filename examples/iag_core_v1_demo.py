"""Run the non-operational IAG Core v1 deterministic demonstration."""
import json
import tempfile
from pathlib import Path

from iag_core_v1.orchestrator import Proposal, run_review
from iag_core_v1.audit import verify_ledger


def main():
    with tempfile.TemporaryDirectory() as directory:
        audit_path = Path(directory) / "iag-core-v1-events.jsonl"
        proposal = Proposal(
            proposal_id="synthetic-procurement-review-001",
            text=(
                "Synthetic public procurement proposal for transparency research. "
                "Publish evaluation criteria and disclose institutional conflicts."
            ),
            purpose="Demonstrate review questions for public procurement transparency.",
            evidence_refs=["urn:iag:synthetic:procurement-document-001"],
            affected_groups_identified=True,
            rights_impact_known=True,
        )
        result = run_review(proposal, audit_path=audit_path)
        print(json.dumps(result.to_dict(), indent=2, ensure_ascii=False))
        print("\nAudit verification:", verify_ledger(audit_path))


if __name__ == "__main__":
    main()
