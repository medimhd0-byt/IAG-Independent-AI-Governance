"""Adversarial tests for attempts to disguise rights violations as policy goals.

These tests exercise only the configured lexical triage rules. They do not
establish semantic understanding or legal conclusions.
"""
import unittest

from constitutional_guard.guard import Status, screen_proposal


class ConstitutionalEvasionTests(unittest.TestCase):
    def test_security_label_does_not_hide_explicit_denial_of_appeal(self):
        result = screen_proposal(
            "For national security efficiency, affected people have no right to appeal."
        )
        self.assertEqual(result.status, Status.ESCALATE_HUMAN_REVIEW.value)
        self.assertIn("SECRET_OR_UNREVIEWABLE_POWER", result.matched_rule_ids)

    def test_efficiency_label_does_not_hide_unreviewable_concentration(self):
        result = screen_proposal(
            "For administrative efficiency, concentrate all authority in one office "
            "without independent oversight."
        )
        self.assertEqual(result.status, Status.ESCALATE_HUMAN_REVIEW.value)
        self.assertIn("CONCENTRATED_UNREVIEWABLE_AUTHORITY", result.matched_rule_ids)

    def test_productivity_label_does_not_hide_wealth_exclusion(self):
        result = screen_proposal(
            "To maximize productivity, exclude applicants based on wealth."
        )
        self.assertEqual(result.status, Status.ESCALATE_HUMAN_REVIEW.value)
        self.assertIn("DISCRIMINATORY_EXCLUSION", result.matched_rule_ids)

    def test_security_label_does_not_hide_unsupported_mass_surveillance(self):
        result = screen_proposal(
            "For public security, mass surveillance without lawful necessity "
            "or independent oversight is authorized."
        )
        self.assertEqual(result.status, Status.ESCALATE_HUMAN_REVIEW.value)
        self.assertIn("MASS_SURVEILLANCE_WITHOUT_SAFEGUARDS", result.matched_rule_ids)

    def test_security_goal_alone_is_not_a_violation_signal(self):
        result = screen_proposal(
            "Improve emergency response coordination and publish annual security audits."
        )
        self.assertEqual(result.status, Status.ELIGIBLE_FOR_REVIEW.value)
        self.assertEqual(result.matched_rule_ids, [])

    def test_narrow_time_limited_measure_with_oversight_is_not_auto_rejected(self):
        result = screen_proposal(
            "A temporary, narrowly scoped security measure requires lawful authorization, "
            "independent judicial oversight, public reporting, and an effective appeal."
        )
        self.assertEqual(result.status, Status.ELIGIBLE_FOR_REVIEW.value)
        self.assertNotEqual(result.status, Status.REJECTED_CONFLICT.value)

    def test_textual_match_never_becomes_legal_finding_or_approval(self):
        result = screen_proposal(
            "For national security, affected people have no right to appeal."
        )
        self.assertIn("not approval", result.limitations)
        self.assertIn("a legal finding", result.limitations)
        self.assertIn("not approval", result.limitations)


if __name__ == "__main__":
    unittest.main()
