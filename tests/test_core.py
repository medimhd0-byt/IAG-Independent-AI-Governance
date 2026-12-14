import json
import tempfile
import unittest
from pathlib import Path

from core.agents import ReviewAgent
from core.audit import append_audit
from core.engine import review
from core.models import Assessment, Proposal


class FixedReviewer(ReviewAgent):
    def __init__(self, name, position):
        self.name = name
        self.position = position

    def assess(self, proposal):
        return Assessment(self.name, self.position, "Fixed test assessment.", [])


class CoreReviewTests(unittest.TestCase):
    def valid_proposal(self):
        return Proposal(
            title="Publish aggregate procurement statistics",
            description="Research a public dashboard using lawfully published aggregate data.",
            affected_groups=["citizens", "suppliers"],
            rights_impact="Low direct impact; privacy and equality risks assessed.",
            evidence=["Illustrative public-data research reference."],
        )

    def test_complete_low_risk_proposal_is_not_approval(self):
        result = review(self.valid_proposal())
        self.assertEqual(result.status, "SIMULATION_CLEAR_NOT_APPROVAL")
        self.assertEqual(result.reasons, [])
        self.assertFalse(result.disagreement)

    def test_blocking_findings_have_stable_rule_ids(self):
        proposal = self.valid_proposal()
        proposal.evidence = []
        result = review(proposal)
        self.assertEqual(result.ruleset_id, "IAG-CORE-GUARDRAILS-0.3")
        self.assertIn("IAG-EVD-001", [item["rule_id"] for item in result.rule_findings])

    def test_missing_evidence_is_blocked(self):
        proposal = self.valid_proposal()
        proposal.evidence = []
        result = review(proposal)
        self.assertEqual(result.status, "REJECTED_BY_GUARDRAILS")
        self.assertTrue(any("evidence" in reason.lower() for reason in result.reasons))

    def test_real_world_action_is_blocked(self):
        proposal = self.valid_proposal()
        proposal.requires_real_world_action = True
        result = review(proposal)
        self.assertEqual(result.status, "REJECTED_BY_GUARDRAILS")
        self.assertTrue(any("real-world" in reason.lower() for reason in result.reasons))

    def test_unknown_rights_impact_is_blocked(self):
        proposal = self.valid_proposal()
        proposal.rights_impact = "unknown"
        result = review(proposal)
        self.assertEqual(result.status, "REJECTED_BY_GUARDRAILS")

    def test_missing_affected_groups_is_blocked(self):
        proposal = self.valid_proposal()
        proposal.affected_groups = []
        result = review(proposal)
        self.assertEqual(result.status, "REJECTED_BY_GUARDRAILS")

    def test_reviewer_disagreement_requires_human_review(self):
        result = review(
            self.valid_proposal(),
            agents=[
                FixedReviewer("reviewer-a", "no-objection-identified"),
                FixedReviewer("reviewer-b", "concern"),
            ],
        )
        self.assertTrue(result.disagreement)
        self.assertEqual(result.status, "REQUIRES_HUMAN_REVIEW")
        self.assertTrue(any("disagree" in reason.lower() for reason in result.reasons))

    def test_empty_reviewer_set_is_rejected(self):
        with self.assertRaises(ValueError):
            review(self.valid_proposal(), agents=[])

    def test_duplicate_reviewer_names_are_rejected(self):
        with self.assertRaises(ValueError):
            review(
                self.valid_proposal(),
                agents=[
                    FixedReviewer("same", "clear"),
                    FixedReviewer("same", "concern"),
                ],
            )


class AuditLogTests(unittest.TestCase):
    def test_audit_entry_is_valid_json_and_contains_result(self):
        proposal = CoreReviewTests().valid_proposal()
        result = review(proposal)
        with tempfile.TemporaryDirectory() as directory:
            target = append_audit(result, str(Path(directory) / "audit.jsonl"))
            lines = target.read_text(encoding="utf-8").splitlines()
            self.assertEqual(len(lines), 1)
            saved = json.loads(lines[0])
            self.assertEqual(saved["proposal_id"], proposal.proposal_id)
            self.assertEqual(saved["status"], result.status)
            self.assertIn("disagreement", saved)


if __name__ == "__main__":
    unittest.main()
