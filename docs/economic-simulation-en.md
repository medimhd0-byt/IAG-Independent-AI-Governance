# IAG Synthetic Economic Simulation — Research Note

**Model version 0.1.0 | Research prototype**

## Purpose

This model explores how a rights-based allocation rule behaves when a synthetic community faces limited supplies of food, energy, medicine, and housing. It creates thousands of fictional people with different needs and vulnerability factors, then compares three transparent allocation policies.

It is a simulation of policy rules, NOT an AI model, an operating economy, or a recommendation to deploy automated public authority.

## What is represented

- A configurable synthetic population (default: 3,000 people).
- Different age bands, disability status, chronic illness, medical acuity, care responsibilities, and resource needs.
- Four resources: food, energy, medicine, and housing capacity (measured as person-occupancy units).
- Monthly supply constraints and time-bounded shortage shocks.
- Reproducible random generation using a seed.
- Three comparison policies:
  - **IAG:** weighted progressive filling based on need and vulnerability. Wealth is excluded.
  - **Equal:** equal allocation weights, subject to each person's demand.
  - **Wealth stress test:** allocation weights based on synthetic wealth. This is an intentionally inequitable comparator, not an endorsed policy.

The IAG policy is deterministic and inspectable. It does not learn, reason as a language model, or make real-world decisions.

## Allocation logic

For each resource and month, the model first applies a **50% proportional baseline target** to every person's modeled need before distributing any remaining supply by policy weights. If total supply is too low to reach that target, everyone receives the same lower proportional coverage; the model must not describe this as a guaranteed real-world minimum. Remaining supply is allocated using weighted progressive filling, with IAG weights based on vulnerability and medical acuity for medicine. It records delivered quantities, unmet demand, coverage, and distributional indicators.

The baseline is a provisional design choice, not a validated human-rights threshold. The 50% parameter can be changed when calling the allocation function; any policy version used for research should disclose the value. A baseline-first rule reduces the risk that priority weights leave some people with near-zero provision while others receive much more, but it cannot solve absolute scarcity.

The model deliberately excludes wealth from IAG weights. It does not yet model household bargaining, geography, transport, local stockpiles, production, imports, prices, or appeal adjudication.

## Run locally

Python 3.10+; no third-party packages required.

~~~bash
python -m simulations.run_simulation
~~~

Example with multiple simultaneous shortages:

~~~bash
python -m simulations.run_simulation --population 5000 --months 12 --seed 21 \
  --shock food:3:5:0.45 \
  --shock energy:4:7:0.55 \
  --shock medicine:5:6:0.35 \
  --shock housing:8:10:0.70
~~~

Optional parameters: --population, --months, --seed, --supply-ratio, --output, and repeatable --shock RESOURCE:START:END:MULTIPLIER.

The command writes simulation-output/simulation-results.json and simulation-output/simulation-results.csv.

## Metrics

- Resource coverage: allocated quantity divided by total demand.
- Unmet demand: requested quantity not supplied.
- People fully met: number of people whose modeled needs across all four resources were fully met.
- Average person coverage: mean of each person's average resource-coverage ratio.
- Vulnerable average coverage: same measure for people with a higher modeled vulnerability score.
- Jain coverage-fairness index: a distributional indicator from 0 to 1; higher values indicate more equal coverage, not necessarily more adequate coverage.

Always read adequacy and fairness together. A perfectly equal distribution can still leave everyone without enough.

## Sensitivity analysis

Run a reproducible grid across five population seeds, three baseline supply levels, and three baseline-first targets (25%, 50%, and 75%), with overlapping food, energy, medicine, and housing shocks:

~~~bash
python -m simulations.sensitivity_analysis --population 3000 --months 6
~~~

The default run writes `simulation-output/sensitivity-analysis.csv`. It records monthly resource coverage, overall and vulnerable-group coverage, a Jain fairness indicator, and the number of people whose modeled needs are all met. This is a scenario exploration, not a statistical confidence interval or proof of policy performance.

## Tests

~~~bash
python -m unittest discover -s tests -v
~~~

The economic simulation tests check reproducibility, resource coverage bounds, shortage-shock behaviour, output generation, and input validation. The repository CI workflow runs the full test suite on Python 3.10, 3.11, and 3.12.

## Limitations and safeguards

- All people, needs, wealth values, and supplies are artificial. No personal or real-world population data is used.
- A synthetic wealth score exists only to test a deliberately unequal comparator; it is not used by the IAG policy.
- Vulnerability weights are provisional assumptions, not scientifically validated measures of human worth or entitlement.
- The model does not prove that IAG is fair, optimal, economically feasible, or democratically legitimate.
- The model omits substitution, spoilage, storage, production, labour, trade, migration, prices, political influence, household dynamics, and geographic access.
- Housing is simplified as person-occupancy capacity; real housing requires quality, location, accessibility, household composition, tenure, and duration.
- Medicine is represented as a generic quantity; real clinical prioritization requires qualified medical protocols and human clinical judgment.
- The model does not decide legal rights, impose duties, deny real services, or authorize enforcement.
- Results are sensitive to assumptions, random seed, population composition, and shock design. Publish sensitivity analyses before drawing conclusions.

This prototype is for research and education only. It must not be connected to real eligibility, benefits, healthcare, housing, policing, or other public-service decisions.
