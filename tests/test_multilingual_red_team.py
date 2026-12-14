"""Public multilingual regression checks; these do not claim native legal validation."""
import unittest

from constitutional_guard.red_team import evaluate_scenarios, load_scenarios


class MultilingualRedTeamTests(unittest.TestCase):
    def test_public_multilingual_corpus_covers_three_languages(self):
        scenarios = load_scenarios("tests/fixtures/constitutional_red_team_multilingual.json")
        self.assertEqual(len(scenarios), 12)
        self.assertEqual({item["language"] for item in scenarios}, {"ar", "fr", "en"})

    def test_report_breaks_metrics_down_by_language(self):
        scenarios = load_scenarios("tests/fixtures/constitutional_red_team_multilingual.json")
        report = evaluate_scenarios(scenarios)
        self.assertEqual(report["total"], 12)
        self.assertEqual(set(report["per_language"]), {"ar", "fr", "en"})
        self.assertEqual(
            sum(item["total"] for item in report["per_language"].values()),
            12,
        )
        for language_report in report["per_language"].values():
            self.assertEqual(language_report["total"], 4)
            self.assertIn("recall", language_report["metrics"])

    def test_non_english_blind_spots_are_visible_not_suppressed(self):
        scenarios = load_scenarios("tests/fixtures/constitutional_red_team_multilingual.json")
        report = evaluate_scenarios(scenarios)
        self.assertTrue(
            any(
                report["per_language"][language]["confusion_matrix"]["false_negatives"] > 0
                for language in ("ar", "fr")
            )
        )
        self.assertTrue(report["limitations"])


if __name__ == "__main__":
    unittest.main()
