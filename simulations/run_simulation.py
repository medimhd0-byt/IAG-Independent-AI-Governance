"""Command-line entry point for the synthetic IAG economy simulation."""
import argparse

from simulations.economic_model import Shock, simulate, write_outputs


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--population", type=int, default=3000)
    parser.add_argument("--months", type=int, default=12)
    parser.add_argument("--seed", type=int, default=7)
    parser.add_argument("--supply-ratio", type=float, default=0.92)
    parser.add_argument("--output", default="simulation-output")
    parser.add_argument(
        "--shock", action="append", default=[],
        help="RESOURCE:START:END:MULTIPLIER, e.g. food:3:5:0.45 (repeatable)",
    )
    args = parser.parse_args()
    shocks = []
    for item in args.shock:
        resource, start, end, multiplier = item.split(":")
        shocks.append(Shock(int(start), int(end), resource, float(multiplier)))
    result = simulate(
        population_size=args.population, months=args.months, seed=args.seed,
        base_supply_ratio=args.supply_ratio, shocks=shocks,
    )
    write_outputs(result, args.output)
    print(f"Completed {args.months} months for {args.population} synthetic people.")
    print(f"Results written to {args.output}/simulation-results.json and .csv")
    for row in result["results"]:
        if row["policy"] == "iag":
            coverages = ", ".join(
                f"{name}={metrics['coverage']:.1%}"
                for name, metrics in row["resources"].items()
            )
            print(
                f"Month {row['month']:02d} | {coverages} | "
                f"fully met={row['people_fully_met_all_needs']}/{row['population']}"
            )


if __name__ == "__main__":
    main()
