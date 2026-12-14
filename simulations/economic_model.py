"""Synthetic IAG resource-allocation simulation.

This is a transparent deterministic policy model, not an AI model or a deployment
system. All people and quantities are synthetic. Python standard library only.
"""
from __future__ import annotations

from dataclasses import dataclass
import csv
import json
import random
from pathlib import Path
from typing import Dict, Iterable, List, Mapping, Sequence

RESOURCES = ("food", "energy", "medicine", "housing")


@dataclass(frozen=True)
class Person:
    person_id: int
    age_band: str
    disability: bool
    chronic_illness: bool
    medical_acuity: int
    care_dependants: int
    synthetic_wealth: int
    needs: Mapping[str, float]

    @property
    def vulnerability(self) -> float:
        return (
            (1.5 if self.age_band in ("child", "older") else 0.0)
            + (2.0 if self.disability else 0.0)
            + (1.5 if self.chronic_illness else 0.0)
            + self.medical_acuity * 1.5
            + self.care_dependants * 0.25
        )


@dataclass(frozen=True)
class Shock:
    start_month: int
    end_month: int
    resource: str
    multiplier: float

    def __post_init__(self) -> None:
        if self.resource not in RESOURCES:
            raise ValueError(f"Unknown resource: {self.resource}")
        if self.start_month < 1 or self.end_month < self.start_month:
            raise ValueError("Shock months must be positive and ordered")
        if not 0 <= self.multiplier <= 2:
            raise ValueError("Shock multiplier must be between 0 and 2")


def generate_population(size: int, seed: int = 7) -> List[Person]:
    if size < 1:
        raise ValueError("Population size must be positive")
    rng = random.Random(seed)
    people = []
    for i in range(size):
        age_band = rng.choices(
            ("child", "adult", "older"), weights=(0.22, 0.66, 0.12), k=1
        )[0]
        disability = rng.random() < 0.08
        chronic = rng.random() < 0.14
        acuity = rng.choices((0, 1, 2, 3), weights=(0.70, 0.18, 0.09, 0.03), k=1)[0]
        dependants = rng.choices((0, 1, 2, 3), weights=(0.55, 0.25, 0.15, 0.05), k=1)[0]
        food = rng.uniform(0.85, 1.25) * (1.08 if age_band == "child" else 1.0)
        energy = rng.uniform(0.75, 1.35) * (1.15 if disability else 1.0)
        medicine = rng.uniform(0.4, 1.3) + acuity * 0.9 + (0.8 if chronic else 0.0)
        housing = 1.0 + (0.15 if disability else 0.0)
        people.append(Person(
            person_id=i + 1, age_band=age_band, disability=disability,
            chronic_illness=chronic, medical_acuity=acuity,
            care_dependants=dependants, synthetic_wealth=rng.randrange(1, 101),
            needs={"food": food, "energy": energy, "medicine": medicine, "housing": housing},
        ))
    return people


def _weighted_fair_allocation(
    people: Sequence[Person], resource: str, supply: float, policy: str,
    minimum_coverage_floor: float = 0.5,
) -> Dict[int, float]:
    """Allocate a single resource with a deterministic weighted water-fill.

    IAG weights use need/vulnerability only. Wealth is deliberately excluded.
    The pro-rata comparator uses equal weights; the wealth comparator is an
    intentionally inequitable stress-test baseline, not an endorsed policy.
    """
    if not 0.0 <= minimum_coverage_floor <= 1.0:
        raise ValueError("minimum_coverage_floor must be between 0 and 1")
    demand = {p.person_id: float(p.needs[resource]) for p in people}
    total = sum(demand.values())
    if total <= 0 or supply <= 0:
        return {p.person_id: 0.0 for p in people}

    # Stage 1: give everyone the same proportional baseline before any
    # vulnerability-weighted surplus is distributed. If supply cannot fund
    # the requested floor, everyone receives the same lower coverage ratio.
    baseline_target = total * minimum_coverage_floor
    baseline_supply = min(float(supply), baseline_target)
    baseline_ratio = baseline_supply / total
    allocation = {pid: need * baseline_ratio for pid, need in demand.items()}
    remaining = max(0.0, float(supply) - baseline_supply)
    residual_demand = {
        pid: max(0.0, need - allocation[pid]) for pid, need in demand.items()
    }
    if remaining <= 1e-10:
        return allocation

    if policy == "equal":
        weights = {p.person_id: 1.0 for p in people}
    elif policy == "wealth":
        weights = {p.person_id: float(p.synthetic_wealth) for p in people}
    elif policy == "iag":
        weights = {
            p.person_id: 1.0 + p.vulnerability
            + (2.0 * p.medical_acuity if resource == "medicine" else 0.0)
            for p in people
        }
    else:
        raise ValueError(f"Unknown policy: {policy}")

    active = {pid for pid, need in residual_demand.items() if need > 1e-12}
    # Progressive weighted filling prevents any claimant receiving more than need.
    while active and remaining > 1e-10:
        weight_sum = sum(weights[pid] for pid in active)
        if weight_sum <= 0:
            break
        level = remaining / weight_sum
        saturated = [
            pid for pid in active
            if residual_demand[pid] <= level * weights[pid] + 1e-12
        ]
        if not saturated:
            for pid in active:
                allocation[pid] += min(residual_demand[pid], level * weights[pid])
            remaining = 0.0
            break
        for pid in saturated:
            amount = residual_demand[pid]
            allocation[pid] += amount
            remaining -= amount
            active.remove(pid)
    return allocation


def _jain_index(values: Iterable[float]) -> float:
    vals = list(values)
    if not vals:
        return 1.0
    squares = sum(v * v for v in vals)
    if squares <= 1e-12:
        return 1.0
    return (sum(vals) ** 2) / (len(vals) * squares)


def _supplies(people: Sequence[Person], base_ratio: float) -> Dict[str, float]:
    if not 0 <= base_ratio <= 2:
        raise ValueError("base_ratio must be between 0 and 2")
    return {
        resource: sum(p.needs[resource] for p in people) * base_ratio
        for resource in RESOURCES
    }


def simulate(
    population_size: int = 3000,
    months: int = 12,
    seed: int = 7,
    base_supply_ratio: float = 0.92,
    shocks: Sequence[Shock] = (),
    policies: Sequence[str] = ("iag", "equal", "wealth"),
    minimum_coverage_floor: float = 0.5,
) -> Dict[str, object]:
    if months < 1:
        raise ValueError("Months must be positive")
    if not policies or any(p not in ("iag", "equal", "wealth") for p in policies):
        raise ValueError("Policies must be a non-empty selection of iag/equal/wealth")
    people = generate_population(population_size, seed)
    base = _supplies(people, base_supply_ratio)
    monthly = []
    for month in range(1, months + 1):
        supply = dict(base)
        active_shocks = []
        for shock in shocks:
            if shock.start_month <= month <= shock.end_month:
                supply[shock.resource] *= shock.multiplier
                active_shocks.append(shock.resource)
        for policy in policies:
            resource_rows = {}
            person_coverages = {p.person_id: [] for p in people}
            for resource in RESOURCES:
                allocation = _weighted_fair_allocation(
                    people, resource, supply[resource], policy,
                    minimum_coverage_floor=minimum_coverage_floor,
                )
                demand = sum(p.needs[resource] for p in people)
                delivered = sum(allocation.values())
                coverage = delivered / demand if demand else 1.0
                for p in people:
                    need = p.needs[resource]
                    person_coverages[p.person_id].append(
                        allocation[p.person_id] / need if need else 1.0
                    )
                resource_rows[resource] = {
                    "demand": round(demand, 4),
                    "supply": round(supply[resource], 4),
                    "allocated": round(delivered, 4),
                    "coverage": round(coverage, 6),
                    "unmet": round(max(0.0, demand - delivered), 4),
                }
            person_scores = [
                sum(values) / len(values) for values in person_coverages.values()
            ]
            full = sum(1 for values in person_coverages.values() if all(v >= 0.999999 for v in values))
            vulnerable_ids = [p.person_id for p in people if p.vulnerability >= 3.0]
            vulnerable_scores = [
                sum(person_coverages[pid]) / len(person_coverages[pid])
                for pid in vulnerable_ids
            ]
            monthly.append({
                "month": month, "policy": policy, "active_shocks": sorted(set(active_shocks)),
                "resources": resource_rows,
                "people_fully_met_all_needs": full,
                "population": population_size,
                "average_person_coverage": round(sum(person_scores) / population_size, 6),
                "vulnerable_average_coverage": round(
                    sum(vulnerable_scores) / len(vulnerable_scores), 6
                ) if vulnerable_scores else 1.0,
                "coverage_fairness_jain": round(_jain_index(person_scores), 6),
            })
    return {
        "model": "IAG Synthetic Resource Allocation Simulation",
        "model_version": "0.1.0",
        "seed": seed,
        "population_size": population_size,
        "months": months,
        "base_supply_ratio": base_supply_ratio,
        "minimum_coverage_floor": minimum_coverage_floor,
        "policies": list(policies),
        "shocks": [
            {"start_month": s.start_month, "end_month": s.end_month,
             "resource": s.resource, "multiplier": s.multiplier}
            for s in shocks
        ],
        "results": monthly,
        "limitations": [
            "All agents, needs, wealth values, and supplies are synthetic.",
            "The IAG policy is a deterministic rule-based allocation heuristic, not an AI model.",
            "The model omits prices, production, trade, geography, household bargaining, politics, and behavioural adaptation.",
            "Outputs are exploratory indicators, not proof of fairness or a policy recommendation.",
        ],
    }


def write_outputs(result: Mapping[str, object], output_dir: str | Path) -> None:
    target = Path(output_dir)
    target.mkdir(parents=True, exist_ok=True)
    (target / "simulation-results.json").write_text(
        json.dumps(result, indent=2), encoding="utf-8"
    )
    rows = result["results"]
    with (target / "simulation-results.csv").open("w", newline="", encoding="utf-8") as handle:
        writer = csv.DictWriter(handle, fieldnames=[
            "month", "policy", "resource", "demand", "supply", "allocated",
            "coverage", "unmet", "people_fully_met_all_needs",
            "average_person_coverage", "vulnerable_average_coverage",
            "coverage_fairness_jain", "active_shocks",
        ])
        writer.writeheader()
        for row in rows:
            for resource, metrics in row["resources"].items():
                writer.writerow({
                    "month": row["month"], "policy": row["policy"],
                    "resource": resource, **metrics,
                    "people_fully_met_all_needs": row["people_fully_met_all_needs"],
                    "average_person_coverage": row["average_person_coverage"],
                    "vulnerable_average_coverage": row["vulnerable_average_coverage"],
                    "coverage_fairness_jain": row["coverage_fairness_jain"],
                    "active_shocks": ";".join(row["active_shocks"]),
                })
