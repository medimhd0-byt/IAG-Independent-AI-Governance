import json
import tempfile
import unittest
from pathlib import Path

from iag_core_v1.audit import verify_ledger
from iag_core_v1.orchestrator import Proposal, record_human_review, run_review


class IAGCoreV1Tests(unittest.TestCase):
    def setUp(self):
        self.temp = tempfile.TemporaryDirectory()
        self.audit = Path(self.temp.name) / "events.jsonl"

    def tearDown(self):
        self.temp.cleanup()

    def test_missing_evidence_and_unknown_rights_escalate(self):
        result = run_review(
            Proposal("p-1", "A proposal for public consultation.", "research"),
            audit_path=self.audit,
        )
        self.assertEqual(result.status, "HUMAN_REVIEW_REQUIRED")
        self.assertIn("No evidence references were supplied.", result.escalation_reasons)
        self.assertEqual(len(result.agent_reports), 5)

    def test_explicit_core_rights_signal_blocks_progression(self):
        result = run_review(
            Proposal(
                "p-2",
                "The proposal permanently removes fundamental rights from a group.",
                "synthetic test",
                evidence_refs=["https://example.invalid/evidence"],
                affected_groups_identified=True,
                rights_impact_known=True,
            ),
            audit_path=self.audit,
        )
        self.assertEqual(result.guard["status"], "REJECTED_CONFLICT")
        self.assertEqual(result.status, "HUMAN_REVIEW_REQUIRED")

    def test_emergency_and_conflicting_rights_escalate(self):
        result = run_review(
            Proposal(
                "p-3", "Emergency proposal for review.", "research",
                evidence_refs=["urn:synthetic:evidence"],
                affected_groups_identified=True,
                rights_impact_known=True,
                conflicting_rights=True,
                emergency_measure=True,
            ),
            audit_path=self.audit,
        )
        self.assertEqual(result.status, "HUMAN_REVIEW_REQUIRED")
        self.assertTrue(any("Emergency" in reason for reason in result.escalation_reasons))

    def test_audit_chain_verifies_and_detects_tampering(self):
        run_review(
            Proposal(
                "p-4", "A neutral research proposal.", "research",
                evidence_refs=["urn:synthetic:source"],
                affected_groups_identified=True,
                rights_impact_known=True,
            ),
            audit_path=self.audit,
        )
        valid, _ = verify_ledger(self.audit)
        self.assertTrue(valid)
        record = json.loads(self.audit.read_text(encoding="utf-8"))
        record["status"] = "ALTERED"
        self.audit.write_text(json.dumps(record) + "\n", encoding="utf-8")
        valid, _ = verify_ledger(self.audit)
        self.assertFalse(valid)

    def test_human_review_requires_disclosure_and_rationale(self):
        with self.assertRaises(ValueError):
            record_human_review(
                proposal_id="p-5", reviewer_ref="reviewer-1", expertise="law",
                conflict_disclosed="", decision="request_revision",
                rationale="Please provide evidence.", audit_path=self.audit,
            )

    def test_invalid_decision_rejected(self):
        with self.assertRaises(ValueError):
            record_human_review(
                proposal_id="p-6", reviewer_ref="reviewer-1", expertise="law",
                conflict_disclosed="none", decision="approve",
                rationale="Not permitted.", audit_path=self.audit,
            )

    def test_oversized_input_rejected(self):
        with self.assertRaises(ValueError):
            run_review(
                Proposal("p-7", "x" * 20001, "research"),
                audit_path=self.audit,
            )


if __name__ == "__main__":
    unittest.main()
