import unittest

from constitutional_guard.risk_assessment import DIMENSIONS, RED_LINE_FLAGS, assess_risk


def complete_ratings(value=0):
    return {dimension: value for dimension in DIMENSIONS}


class ConstitutionalRiskAssessmentTests(unittest.TestCase):
    def assess(self, ratings=None, **kwargs):
        defaults = dict(
            evidence_documented=True,
            affected_groups_identified=True,
            independent_review_recorded=True,
        )
        defaults.update(kwargs)
        return assess_risk(ratings if ratings is not None else complete_ratings(), **defaults)

    def test_low_indicator_is_not_approval(self):
        result = self.assess()
        self.assertEqual(result.status, "ROUTINE_REVIEW_ONLY")
        self.assertIn("not approval", result.limitations)
        self.assertIsNotNone(result.score)

    def test_high_dimension_escalates_even_if_average_is_low(self):
        ratings = complete_ratings()
        ratings["rights_and_equality"] = 4
        result = self.assess(ratings)
        self.assertEqual(result.status, "ESCALATE_HUMAN_REVIEW")
        self.assertEqual(result.band, "HIGH_OR_UNCERTAIN")

    def test_unknown_rating_withholds_score_and_escalates(self):
        ratings = complete_ratings()
        ratings["privacy_and_surveillance"] = None
        result = self.assess(ratings)
        self.assertIsNone(result.score)
        self.assertEqual(result.status, "ESCALATE_HUMAN_REVIEW")

    def test_red_line_is_non_compensatory(self):
        result = self.assess(red_line_flags=["proposed_core_rights_denial"])
        self.assertEqual(result.status, "STOP_AND_ESCALATE")
        self.assertEqual(result.band, "RED_LINE_CONCERN")

    def test_missing_evidence_escalates(self):
        result = self.assess(evidence_documented=False)
        self.assertEqual(result.status, "ESCALATE_HUMAN_REVIEW")

    def test_unidentified_affected_groups_escalates(self):
        result = self.assess(affected_groups_identified=False)
        self.assertEqual(result.status, "ESCALATE_HUMAN_REVIEW")

    def test_absent_independent_review_escalates(self):
        result = self.assess(independent_review_recorded=False)
        self.assertEqual(result.status, "ESCALATE_HUMAN_REVIEW")

    def test_material_disagreement_escalates(self):
        result = self.assess(material_disagreement=True)
        self.assertEqual(result.status, "ESCALATE_HUMAN_REVIEW")

    def test_invalid_rating_rejected(self):
        ratings = complete_ratings()
        ratings["rights_and_equality"] = 5
        with self.assertRaises(ValueError):
            self.assess(ratings)

    def test_unknown_dimension_rejected(self):
        ratings = complete_ratings()
        ratings["popularity"] = 1
        with self.assertRaises(ValueError):
            self.assess(ratings)

    def test_missing_dimension_rejected(self):
        ratings = complete_ratings()
        ratings.pop("privacy_and_surveillance")
        with self.assertRaises(ValueError):
            self.assess(ratings)

    def test_unknown_red_line_rejected(self):
        with self.assertRaises(ValueError):
            self.assess(red_line_flags=["anything"])

    def test_boolean_is_not_a_rating(self):
        ratings = complete_ratings()
        ratings["rights_and_equality"] = True
        with self.assertRaises(ValueError):
            self.assess(ratings)


if __name__ == "__main__":
    unittest.main()
