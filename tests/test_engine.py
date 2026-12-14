import tempfile
import unittest
from pathlib import Path

from core.audit import append_audit
from core.engine import review
from core.models import Proposal


class EngineTests(unittest.TestCase):
    def test_missing_rights_assessment_is_blocked(self):
        proposal = Proposal(
            title="Example", description="Test proposal",
            affected_groups=["citizens"], evidence=["test source"]
        )
        result = review(proposal)
        self.assertEqual(result.status, "REJECTED_BY_GUARDRAILS")
        self.assertTrue(any("human-rights" in reason for reason in result.reasons))

    def test_real_world_action_is_blocked(self):
        proposal = Proposal(
            title="Execute action", description="Out of scope",
            affected_groups=["people"], rights_impact="assessed",
            evidence=["test"], requires_real_world_action=True
        )
        result = review(proposal)
        self.assertEqual(result.status, "REJECTED_BY_GUARDRAILS")

    def test_review_result_is_audited(self):
        proposal = Proposal(
            title="Research proposal", description="A bounded study",
            affected_groups=["research participants"],
            rights_impact="No personal data will be used in this example.",
            evidence=["test reference"]
        )
        result = review(proposal)
        with tempfile.TemporaryDirectory() as directory:
            target = append_audit(result, str(Path(directory) / "audit.jsonl"))
            self.assertTrue(target.exists())
            self.assertIn(result.proposal_id, target.read_text(encoding="utf-8"))


if __name__ == "__main__":
    unittest.main()
