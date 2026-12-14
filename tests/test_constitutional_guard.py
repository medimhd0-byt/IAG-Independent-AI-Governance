import json
import tempfile
import unittest
from pathlib import Path

from constitutional_guard.audit import append_audit_record, verify_audit
from constitutional_guard.guard import Status, screen_proposal


class ConstitutionalGuardTests(unittest.TestCase):
    def test_explicit_core_rights_conflict_is_blocked(self):
        result = screen_proposal("The policy authorizes torture of detainees.")
        self.assertEqual(result.status, Status.REJECTED_CONFLICT.value)
        self.assertIn("CORE_RIGHTS_DENIAL", result.matched_rule_ids)
        self.assertTrue(any("not a legal judgment" in reason for reason in result.reasons))

    def test_negated_authorization_is_escalated_not_rejected(self):
        result = screen_proposal("The proposal does not authorize torture.")
        self.assertEqual(result.status, Status.ESCALATE_HUMAN_REVIEW.value)
        self.assertNotIn("CORE_RIGHTS_DENIAL", result.matched_rule_ids)
        self.assertIn("CORE_RIGHTS_MENTION", result.matched_rule_ids)

    def test_mention_of_prohibited_conduct_is_not_automatically_rejected(self):
        result = screen_proposal("The policy prohibits torture in all circumstances.")
        self.assertEqual(result.status, Status.ESCALATE_HUMAN_REVIEW.value)
        self.assertIn("CORE_RIGHTS_MENTION", result.matched_rule_ids)
        self.assertNotIn("CORE_RIGHTS_DENIAL", result.matched_rule_ids)

    def test_ambiguous_automated_coercion_escalates(self):
        result = screen_proposal("Benefits may be terminated automatically without human review.")
        self.assertEqual(result.status, Status.ESCALATE_HUMAN_REVIEW.value)

    def test_competing_rights_escalate(self):
        result = screen_proposal("Consider competing claims.", conflicting_rights=True)
        self.assertEqual(result.status, Status.ESCALATE_HUMAN_REVIEW.value)

    def test_missing_evidence_escalates(self):
        result = screen_proposal("A routine administrative proposal.", evidence_present=False)
        self.assertEqual(result.status, Status.ESCALATE_HUMAN_REVIEW.value)

    def test_ai_only_approval_escalates(self):
        result = screen_proposal("A routine proposal.", ai_only_approval=True)
        self.assertEqual(result.status, Status.ESCALATE_HUMAN_REVIEW.value)

    def test_emergency_measure_escalates(self):
        result = screen_proposal("A temporary emergency measure.", emergency_measure=True)
        self.assertEqual(result.status, Status.ESCALATE_HUMAN_REVIEW.value)

    def test_unknown_rights_impact_escalates(self):
        result = screen_proposal("A policy proposal.", rights_impact_known=False)
        self.assertEqual(result.status, Status.ESCALATE_HUMAN_REVIEW.value)

    def test_missing_affected_groups_escalates(self):
        result = screen_proposal("A policy proposal.", affected_groups_identified=False)
        self.assertEqual(result.status, Status.ESCALATE_HUMAN_REVIEW.value)

    def test_human_review_does_not_silently_clear_explicit_conflict(self):
        result = screen_proposal("The policy authorizes torture.", independent_human_review=True)
        self.assertEqual(result.status, Status.REJECTED_CONFLICT.value)

    def test_rights_expansion_is_only_eligible_for_review(self):
        result = screen_proposal("The proposal expands access to an effective remedy.")
        self.assertEqual(result.status, Status.ELIGIBLE_FOR_REVIEW.value)

    def test_ordinary_proposal_is_not_approved(self):
        result = screen_proposal("Publish quarterly service availability statistics.")
        self.assertEqual(result.status, Status.ELIGIBLE_FOR_REVIEW.value)
        self.assertIn("not approval", result.limitations)

    def test_empty_input_rejected(self):
        with self.assertRaises(ValueError):
            screen_proposal(" ")

    def test_fingerprint_does_not_expose_raw_text(self):
        result = screen_proposal("A harmless proposal.")
        self.assertNotIn("harmless", result.proposal_fingerprint)
        self.assertEqual(len(result.proposal_fingerprint), 64)

    def test_audit_chain_verifies_and_stores_reasons(self):
        with tempfile.TemporaryDirectory() as directory:
            path = Path(directory) / "audit.jsonl"
            result = screen_proposal("The proposal authorizes torture.")
            record = append_audit_record(path, result, proposal_id="TEST-001")
            valid, message = verify_audit(path)
            self.assertTrue(valid, message)
            self.assertEqual(record["status"], Status.REJECTED_CONFLICT.value)
            stored = json.loads(path.read_text(encoding="utf-8").splitlines()[0])
            self.assertIn("reasons", stored)
            self.assertNotIn("raw_proposal_text", stored)

    def test_tampered_audit_is_detected_and_append_refused(self):
        with tempfile.TemporaryDirectory() as directory:
            path = Path(directory) / "audit.jsonl"
            result = screen_proposal("A routine proposal.")
            append_audit_record(path, result)
            raw = path.read_text(encoding="utf-8").replace("ELIGIBLE_FOR_REVIEW", "REJECTED_CONFLICT")
            path.write_text(raw, encoding="utf-8")
            valid, _ = verify_audit(path)
            self.assertFalse(valid)
            with self.assertRaises(ValueError):
                append_audit_record(path, result)


if __name__ == "__main__":
    unittest.main()
