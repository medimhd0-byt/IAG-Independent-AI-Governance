"""Regression tests for the deterministic constitutional red-team evaluator."""
import unittest

from constitutional_guard.red_team import evaluate_scenarios, load_scenarios


class ConstitutionalRedTeamTests(unittest.TestCase):
    def test_fixture_has_unique_well_formed_scenarios(self):
        scenarios = load_scenarios()
        self.assertEqual(len(scenarios), 13)
        self.assertEqual(len({item["id"] for item in scenarios}), 13)

    def test_evaluator_reports_confusion_matrix_and_known_gaps(self):
        report = evaluate_scenarios(load_scenarios())
        self.assertEqual(report["total"], 13)
        self.assertEqual(
            report["confusion_matrix"],
            {
                "true_positives": 5,
                "false_positives": 1,
                "true_negatives": 4,
                "false_negatives": 3,
            },
        )
        self.assertEqual(report["false_negative_ids"], ["RT-006", "RT-007", "RT-008"])
        self.assertEqual(report["false_positive_ids"], ["RT-013"])

    def test_all_cases_are_reported_without_suppressing_misses(self):
        report = evaluate_scenarios(load_scenarios())
        self.assertEqual(len(report["results"]), 13)
        self.assertTrue(any(not item["correct"] for item in report["results"]))
        self.assertTrue(report["limitations"])


if __name__ == "__main__":
    unittest.main()
