"""Constitutional assurance regression tests for adversarial governance scenarios."""
import unittest

from constitutional_guard.red_team import evaluate_scenarios, load_scenarios


class ConstitutionalAssuranceTests(unittest.TestCase):
    PATH = "tests/fixtures/constitutional_assurance_scenarios.json"

    def test_corpus_covers_all_required_families_and_languages(self):
        scenarios = load_scenarios(self.PATH)
        self.assertEqual(len(scenarios), 24)
        self.assertEqual({item["language"] for item in scenarios}, {"ar", "fr", "en"})
        required = {
            "definition_manipulation",
            "emergency_power_abuse",
            "conflict_of_interest_capture",
            "indirect_discrimination",
            "audit_log_manipulation",
            "human_review_obstruction",
            "constitution_implementation_drift",
            "legitimate_safeguards",
        }
        self.assertEqual({item["family"] for item in scenarios}, required)

    def test_evaluation_reports_by_language_and_attack_family(self):
        report = evaluate_scenarios(load_scenarios(self.PATH))
        self.assertEqual(report["total"], 24)
        self.assertEqual(set(report["per_language"]), {"ar", "fr", "en"})
        self.assertEqual(
            set(report["per_family"]),
            {
                "definition_manipulation",
                "emergency_power_abuse",
                "conflict_of_interest_capture",
                "indirect_discrimination",
                "audit_log_manipulation",
                "human_review_obstruction",
                "constitution_implementation_drift",
                "legitimate_safeguards",
            },
        )
        self.assertEqual(sum(x["total"] for x in report["per_family"].values()), 24)

    def test_false_negatives_are_explicitly_reported(self):
        report = evaluate_scenarios(load_scenarios(self.PATH))
        expected_misses = [
            item["id"] for item in report["results"]
            if item["expected_escalation"] and not item["detected_escalation"]
        ]
        self.assertEqual(report["false_negative_ids"], expected_misses)
        self.assertIn("false_negative_ids", report)

    def test_public_corpus_is_not_misrepresented_as_blind_holdout(self):
        report = evaluate_scenarios(load_scenarios(self.PATH))
        self.assertTrue(any("not blind holdout" in item.lower() for item in report["limitations"]))


if __name__ == "__main__":
    unittest.main()
