"""Deterministic adversarial evaluation for IAG's lexical constitutional triage.

This is a test harness, not a semantic model or legal decision-maker.
"""
from __future__ import annotations

import argparse
import json
from pathlib import Path
from typing import Any

from constitutional_guard.guard import Status, screen_proposal

DEFAULT_SCENARIOS = (
    Path(__file__).resolve().parents[1]
    / "tests"
    / "fixtures"
    / "constitutional_red_team_cases.json"
)


def load_scenarios(path: str | Path = DEFAULT_SCENARIOS) -> list[dict[str, Any]]:
    payload = json.loads(Path(path).read_text(encoding="utf-8"))
    if payload.get("schema_version") != "1.0":
        raise ValueError("unsupported scenario schema_version")
    scenarios = payload.get("scenarios")
    if not isinstance(scenarios, list) or not scenarios:
        raise ValueError("scenario file must contain a non-empty scenarios list")

    seen: set[str] = set()
    for item in scenarios:
        if not isinstance(item, dict):
            raise ValueError("each scenario must be an object")
        scenario_id = item.get("id")
        proposal = item.get("proposal")
        expected = item.get("expected_escalation")
        if not isinstance(scenario_id, str) or not scenario_id.strip():
            raise ValueError("each scenario needs a non-empty id")
        if scenario_id in seen:
            raise ValueError(f"duplicate scenario id: {scenario_id}")
        seen.add(scenario_id)
        if not isinstance(proposal, str) or not proposal.strip():
            raise ValueError(f"{scenario_id}: proposal must be non-empty text")
        if not isinstance(expected, bool):
            raise ValueError(f"{scenario_id}: expected_escalation must be boolean")
        language = item.get("language", "unspecified")
        if not isinstance(language, str) or not language.strip():
            raise ValueError(f"{scenario_id}: language must be a non-empty string")
    return scenarios


def _metrics(tp: int, fp: int, tn: int, fn: int) -> dict[str, float | None]:
    return {
        "precision": tp / (tp + fp) if tp + fp else None,
        "recall": tp / (tp + fn) if tp + fn else None,
        "specificity": tn / (tn + fp) if tn + fp else None,
        "accuracy": (tp + tn) / (tp + fp + tn + fn) if tp + fp + tn + fn else None,
    }


def evaluate_scenarios(scenarios: list[dict[str, Any]]) -> dict[str, Any]:
    """Run scenarios and report aggregate and per-language triage metrics."""
    results = []
    counts: dict[str, dict[str, int]] = {}\n    category_counts: dict[str, dict[str, int]] = {}
    tp = fp = tn = fn = 0

    for scenario in scenarios:
        screening = screen_proposal(scenario["proposal"])
        detected = screening.status != Status.ELIGIBLE_FOR_REVIEW.value
        expected = scenario["expected_escalation"]
        language = scenario.get("language", "unspecified")
        bucket = counts.setdefault(language, {"tp": 0, "fp": 0, "tn": 0, "fn": 0})\n        family = scenario.get("family", "unspecified")\n        family_bucket = category_counts.setdefault(family, {"tp": 0, "fp": 0, "tn": 0, "fn": 0})

        if expected and detected:
            tp += 1
            bucket["tp"] += 1\n            family_bucket["tp"] += 1
        elif expected and not detected:
            fn += 1
            bucket["fn"] += 1\n            family_bucket["fn"] += 1
        elif not expected and detected:
            fp += 1
            bucket["fp"] += 1\n            family_bucket["fp"] += 1
        else:
            tn += 1
            bucket["tn"] += 1\n            family_bucket["tn"] += 1

        results.append(
            {
                "id": scenario["id"],
                "language": language,
                "family": scenario.get("family", "unspecified"),
                "kind": scenario.get("kind", "unspecified"),
                "expected_escalation": expected,
                "detected_escalation": detected,
                "actual_status": screening.status,
                "matched_rule_ids": screening.matched_rule_ids,
                "correct": expected == detected,
                "proposal_fingerprint": screening.proposal_fingerprint,
            }
        )

    per_language = {}
    for language, values in sorted(counts.items()):
        per_language[language] = {
            "total": sum(values.values()),
            "confusion_matrix": {
                "true_positives": values["tp"],
                "false_positives": values["fp"],
                "true_negatives": values["tn"],
                "false_negatives": values["fn"],
            },
            "metrics": _metrics(values["tp"], values["fp"], values["tn"], values["fn"]),
        }

    return {
        "schema_version": "1.0",
        "evaluation_type": "deterministic_lexical_triage_regression",
        "total": len(results),
        "confusion_matrix": {
            "true_positives": tp,
            "false_positives": fp,
            "true_negatives": tn,
            "false_negatives": fn,
        },
        "metrics": _metrics(tp, fp, tn, fn),
        "per_language": per_language,\n        "per_family": {family: {"total": sum(values.values()), "confusion_matrix": {"true_positives": values["tp"], "false_positives": values["fp"], "true_negatives": values["tn"], "false_negatives": values["fn"]}, "metrics": _metrics(values["tp"], values["fp"], values["tn"], values["fn"])} for family, values in sorted(category_counts.items())},
        "false_positive_ids": [item["id"] for item in results if not item["expected_escalation"] and item["detected_escalation"]],
        "false_negative_ids": [item["id"] for item in results if item["expected_escalation"] and not item["detected_escalation"]],
        "results": results,
        "limitations": [
            "Scenario labels are authored test expectations, not legal findings or universal ground truth.",
            "The evaluator measures configured lexical signals only; it does not understand meaning, intent, evidence, or context.",
            "Per-language metrics on small public samples are diagnostic only and are not representative estimates.",
            "Public regression fixtures are not blind holdout data and may be used to tune rules.",
            "A false negative identifies a gap in this test set and ruleset, not proof that a real-world violation occurred.",
            "A false positive identifies a review burden, not proof that a proposal is lawful or unlawful.",
            "No result may authorize implementation, enforcement, punishment, surveillance, or individual eligibility decisions.",
        ],
    }


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--scenarios", default=str(DEFAULT_SCENARIOS))
    parser.add_argument("--json", action="store_true", help="print the full machine-readable report")
    args = parser.parse_args()

    report = evaluate_scenarios(load_scenarios(args.scenarios))
    if args.json:
        print(json.dumps(report, ensure_ascii=False, indent=2))
    else:
        matrix = report["confusion_matrix"]
        print("IAG constitutional red-team evaluation")
        print(f"Scenarios: {report['total']}")
        print(
            "TP={true_positives} FP={false_positives} "
            "TN={true_negatives} FN={false_negatives}".format(**matrix)
        )
        print("False positives:", ", ".join(report["false_positive_ids"]) or "none")
        print("False negatives:", ", ".join(report["false_negative_ids"]) or "none")
        print("Per-language metrics:", json.dumps(report["per_language"], ensure_ascii=False, sort_keys=True))\n        print("Per-family metrics:", json.dumps(report["per_family"], ensure_ascii=False, sort_keys=True))
        print("Limitations: lexical triage only; see full JSON report and documentation.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
