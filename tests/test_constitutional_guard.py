import unittest

from constitutional_guard.guard import Status, screen_proposal


class ConstitutionalGuardTests(unittest.TestCase):
    def test_explicit_core_rights_conflict_is_flagged(self):
        result = screen_proposal("The policy authorizes torture of detainees.")
        self.assertEqual(result.status, Status.REJECTED_CONFLICT.value)
        self.assertIn("CORE_RIGHTS_DENIAL", result.matched_rule_ids)

    def test_ambiguous_automated_decision_escalates(self):
        result = screen_proposal("Benefits may be terminated automatically without human review.")
        self.assertEqual(result.status, Status.ESCALATE_HUMAN_REVIEW.value)

    def test_rights_conflict_escalates_even_without_keyword(self):
        result = screen_proposal("Balance competing claims.", conflicting_rights=True)
        self.assertEqual(result.status, Status.ESCALATE_HUMAN_REVIEW.value)

    def test_missing_evidence_escalates(self):
        result = screen_proposal("A routine administrative proposal.", evidence_present=False)
        self.assertEqual(result.status, Status.ESCALATE_HUMAN_REVIEW.value)

    def test_ai_only_approval_is_not_enough(self):
        result = screen_proposal("A routine proposal.", ai_only_approval=True)
        self.assertEqual(result.status, Status.ESCALATE_HUMAN_REVIEW.value)

    def test_emergency_measure_escalates(self):
        result = screen_proposal("Temporary emergency measure.", emergency_measure=True)
        self.assertEqual(result.status, Status.ESCALATE_HUMAN_REVIEW.value)

    def test_independent_human_review_does_not_auto_approve_conflict(self):
        result = screen_proposal("The policy authorizes torture.", independent_human_review=True)
        self.assertEqual(result.status, Status.REJECTED_CONFLICT.value)

    def test_rights_expansion_can_be_eligible_for_review(self):
        result = screen_proposal("The proposal expands access to an effective remedy.")
        self.assertEqual(result.status, Status.ELIGIBLE_FOR_REVIEW.value)

    def test_ordinary_proposal_is_only_eligible_for_review(self):
        result = screen_proposal("Publish quarterly service availability statistics.")
        self.assertEqual(result.status, Status.ELIGIBLE_FOR_REVIEW.value)

    def test_empty_input_rejected(self):
        with self.assertRaises(ValueError):
            screen_proposal("  ")


if __name__ == "__main__":
    unittest.main()
