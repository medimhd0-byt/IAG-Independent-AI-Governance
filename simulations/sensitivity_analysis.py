"""Reproducible multi-seed sensitivity analysis for synthetic IAG scenarios."""
import argparse
import csv
from pathlib import Path

from simulations.economic_model import Shock, simulate


def run_sensitivity(
    population_size=3000,
    months=6,
    seeds=(3, 7, 11, 19, 23),
    supply_ratios=(0.75, 0.92, 1.0),
    minimum_coverage_floors=(0.25, 0.5, 0.75),
):
    rows = []
    for seed in seeds:
        for ratio in supply_ratios:
            for floor in minimum_coverage_floors:
                shocks = [
                    Shock(2, 3, "food", 0.45),
                    Shock(3, 4, "energy", 0.55),
                    Shock(4, 4, "medicine", 0.35),
                    Shock(5, 6, "housing", 0.70),
                ]
                result = simulate(
                    population_size=population_size,
                    months=months,
                    seed=seed,
                    base_supply_ratio=ratio,
                    shocks=shocks,
                    policies=("iag", "equal", "wealth"),
                    minimum_coverage_floor=floor,
                )
                for entry in result["results"]:
                    if entry["policy"] != "iag":
                        continue
                    rows.append({
                        "seed": seed,
                        "base_supply_ratio": ratio,
                        "minimum_coverage_floor": floor,
                        "month": entry["month"],
                        "food_coverage": entry["resources"]["food"]["coverage"],
                        "energy_coverage": entry["resources"]["energy"]["coverage"],
                        "medicine_coverage": entry["resources"]["medicine"]["coverage"],
                        "housing_coverage": entry["resources"]["housing"]["coverage"],
                        "average_person_coverage": entry["average_person_coverage"],
                        "vulnerable_average_coverage": entry["vulnerable_average_coverage"],
                        "jain_coverage_fairness": entry["coverage_fairness_jain"],
                        "people_fully_met": entry["people_fully_met_all_needs"],
                    })
    return rows


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--population", type=int, default=3000)
    parser.add_argument("--months", type=int, default=6)
    parser.add_argument("--output", default="simulation-output/sensitivity-analysis.csv")
    args = parser.parse_args()
    rows = run_sensitivity(population_size=args.population, months=args.months)
    path = Path(args.output)
    path.parent.mkdir(parents=True, exist_ok=True)
    with path.open("w", newline="", encoding="utf-8") as handle:
        writer = csv.DictWriter(handle, fieldnames=list(rows[0]))
        writer.writeheader()
        writer.writerows(rows)
    print(f"Wrote {len(rows)} IAG sensitivity observations to {path}")


if __name__ == "__main__":
    main()
