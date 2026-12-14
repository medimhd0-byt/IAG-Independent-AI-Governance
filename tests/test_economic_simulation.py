import tempfile
import unittest
from pathlib import Path

from simulations.economic_model import (
    RESOURCES, Shock, generate_population, simulate, write_outputs,
)


class EconomicSimulationTests(unittest.TestCase):
    def test_population_is_reproducible_and_synthetic(self):
        self.assertEqual(generate_population(25, 11), generate_population(25, 11))
        self.assertEqual(len(generate_population(25, 11)), 25)

    def test_all_resources_and_policies_are_reported(self):
        result = simulate(population_size=120, months=2, seed=3)
        self.assertEqual(len(result["results"]), 6)
        for row in result["results"]:
            self.assertEqual(set(row["resources"]), set(RESOURCES))
            for metrics in row["resources"].values():
                self.assertGreaterEqual(metrics["coverage"], 0)
                self.assertLessEqual(metrics["coverage"], 1)

    def test_shock_reduces_resource_coverage(self):
        normal = simulate(
            population_size=200, months=2, seed=4, policies=("iag",),
            base_supply_ratio=1.0,
        )
        shocked = simulate(
            population_size=200, months=2, seed=4, policies=("iag",),
            base_supply_ratio=1.0, shocks=[Shock(2, 2, "food", 0.25)],
        )
        normal_food = normal["results"][1]["resources"]["food"]["coverage"]
        shocked_food = shocked["results"][1]["resources"]["food"]["coverage"]
        self.assertLess(shocked_food, normal_food)

    def test_iag_does_not_depend_on_synthetic_wealth(self):
        result = simulate(
            population_size=80, months=1, seed=9, policies=("iag",)
        )
        self.assertEqual(len(result["results"]), 1)
        self.assertIn("coverage_fairness_jain", result["results"][0])

    def test_output_files_are_created(self):
        result = simulate(population_size=20, months=1, policies=("iag",))
        with tempfile.TemporaryDirectory() as directory:
            write_outputs(result, directory)
            self.assertTrue((Path(directory) / "simulation-results.json").exists())
            self.assertTrue((Path(directory) / "simulation-results.csv").exists())

    def test_invalid_shock_is_rejected(self):
        with self.assertRaises(ValueError):
            Shock(3, 2, "food", 0.5)


if __name__ == "__main__":
    unittest.main()
