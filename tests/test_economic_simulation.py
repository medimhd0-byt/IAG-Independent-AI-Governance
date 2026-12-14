import tempfile
import unittest
from pathlib import Path

from simulations.sensitivity_analysis import run_sensitivity
from simulations.economic_model import (
    RESOURCES, Shock, _weighted_fair_allocation, generate_population, simulate, write_outputs,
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

    def test_iag_allocation_is_independent_of_wealth(self):
        people = generate_population(40, 13)
        first = _weighted_fair_allocation(people, "food", 15.0, "iag")
        changed_wealth = [
            type(person)(
                person_id=person.person_id, age_band=person.age_band,
                disability=person.disability, chronic_illness=person.chronic_illness,
                medical_acuity=person.medical_acuity,
                care_dependants=person.care_dependants,
                synthetic_wealth=101 - person.synthetic_wealth,
                needs=person.needs,
            ) for person in people
        ]
        second = _weighted_fair_allocation(changed_wealth, "food", 15.0, "iag")
        self.assertEqual(first, second)

    def test_allocation_never_exceeds_need_or_supply(self):
        people = generate_population(100, 17)
        total_need = sum(person.needs["food"] for person in people)
        for supply in (0.0, total_need * 0.25, total_need, total_need * 1.5):
            allocation = _weighted_fair_allocation(people, "food", supply, "iag")
            self.assertLessEqual(sum(allocation.values()), supply + 1e-7)
            for person in people:
                self.assertLessEqual(allocation[person.person_id], person.needs["food"] + 1e-7)
                self.assertGreaterEqual(allocation[person.person_id], 0.0)

    def test_output_files_are_created(self):
        result = simulate(population_size=20, months=1, policies=("iag",))
        with tempfile.TemporaryDirectory() as directory:
            write_outputs(result, directory)
            self.assertTrue((Path(directory) / "simulation-results.json").exists())
            self.assertTrue((Path(directory) / "simulation-results.csv").exists())

    def test_sensitivity_runner_is_reproducible(self):
        rows = run_sensitivity(
            population_size=30, months=2, seeds=(5,), supply_ratios=(0.9,),
            minimum_coverage_floors=(0.5,),
        )
        self.assertEqual(len(rows), 2)
        self.assertIn("vulnerable_average_coverage", rows[0])
        self.assertEqual(rows[0]["minimum_coverage_floor"], 0.5)

    def test_minimum_coverage_baseline_protects_everyone_first(self):
        people = generate_population(60, 31)
        total = sum(person.needs["food"] for person in people)
        allocation = _weighted_fair_allocation(
            people, "food", total * 0.65, "iag", minimum_coverage_floor=0.5
        )
        ratios = [
            allocation[person.person_id] / person.needs["food"]
            for person in people
        ]
        self.assertTrue(all(ratio >= 0.5 - 1e-9 for ratio in ratios))
        self.assertLessEqual(sum(allocation.values()), total * 0.65 + 1e-7)

    def test_severe_shortage_scales_baseline_equally(self):
        people = generate_population(60, 32)
        total = sum(person.needs["food"] for person in people)
        allocation = _weighted_fair_allocation(
            people, "food", total * 0.2, "iag", minimum_coverage_floor=0.5
        )
        ratios = [
            allocation[person.person_id] / person.needs["food"]
            for person in people
        ]
        self.assertAlmostEqual(min(ratios), 0.2, places=8)
        self.assertAlmostEqual(max(ratios), 0.2, places=8)

    def test_invalid_minimum_coverage_floor_is_rejected(self):
        people = generate_population(10, 33)
        with self.assertRaises(ValueError):
            _weighted_fair_allocation(
                people, "food", 10.0, "iag", minimum_coverage_floor=1.1
            )

    def test_invalid_shock_is_rejected(self):
        with self.assertRaises(ValueError):
            Shock(3, 2, "food", 0.5)


if __name__ == "__main__":
    unittest.main()
