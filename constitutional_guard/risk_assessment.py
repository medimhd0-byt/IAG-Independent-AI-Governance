"""Structured constitutional and human-rights risk triage.

This module calculates a transparent review-priority indicator from human-supplied
ratings. It does not interpret law, infer facts, approve proposals, or replace
qualified independent review.
"""
from dataclasses import asdict, dataclass
from typing import Mapping, Optional

DIMENSIONS = (
    "rights_and_equality",
    "concentration_of_power",
    "coercion_and_due_process",
    "privacy_and_surveillance",
    "security_and_misuse",
    "distributional_and_service_impact",
    "reversibility_and_recourse",
    "evidence_and_uncertainty",
)
RED_LINE_FLAGS = frozenset({
    "proposed_core_rights_denial",
    "automated_punishment_without_independent_process",
    "deprivation_of_essential_rights_without_effective_appeal",
    "mass_surveillance_without_lawful_necessity_and_oversight",
})


@dataclass(frozen=True)
class RiskAssessment:
    status: str
    score: Optional[float]
    band: str
    dimension_ratings: dict
    red_line_flags: list
    reasons: list
    limitations: str = (
        "Triage aid only. Ratings are human-supplied and may be biased or incomplete. "
        "This output is not legal interpretation. It is not approval, certification, or authorization."
    )

    def to_dict(self):
        return asdict(self)


def assess_risk(
    ratings: Mapping[str, Optional[int]],
    *,
    evidence_documented: bool,
    affected_groups_identified: bool,
    independent_review_recorded: bool,
    material_disagreement: bool = False,
    red_line_flags=(),
) -> RiskAssessment:
    """Return a non-authorizing review-priority assessment.

    Each dimension uses 0 (no identified concern within evidence/scope) to
    4 (critical concern). None means unknown and forces escalation. A numeric
    score is withheld when any dimension is unknown.
    """
    if not isinstance(ratings, Mapping):
        raise TypeError("ratings must be a mapping of dimension names to 0..4 or None")
    unknown_keys = set(ratings) - set(DIMENSIONS)
    missing_keys = set(DIMENSIONS) - set(ratings)
    if unknown_keys:
        raise ValueError(f"unknown risk dimensions: {sorted(unknown_keys)}")
    if missing_keys:
        raise ValueError(f"missing risk dimensions: {sorted(missing_keys)}")

    normalized = {}
    for key in DIMENSIONS:
        value = ratings[key]
        if value is not None and (isinstance(value, bool) or not isinstance(value, int) or value not in range(5)):
            raise ValueError(f"{key} must be an integer from 0 to 4, or None for unknown")
        normalized[key] = value

    flags = sorted(set(red_line_flags))
    unknown_flags = set(flags) - RED_LINE_FLAGS
    if unknown_flags:
        raise ValueError(f"unknown red-line flags: {sorted(unknown_flags)}")

    reasons = []
    unknown_dimensions = [key for key, value in normalized.items() if value is None]
    if unknown_dimensions:
        reasons.append("Unknown ratings require escalation: " + ", ".join(unknown_dimensions))
    if not evidence_documented:
        reasons.append("Evidence is absent or not sufficiently documented.")
    if not affected_groups_identified:
        reasons.append("Affected groups are not adequately identified.")
    if not independent_review_recorded:
        reasons.append("Qualified independent human review is not recorded.")
    if material_disagreement:
        reasons.append("Material reviewer disagreement must be preserved and escalated.")
    if flags:
        reasons.append("One or more non-compensatory red-line concerns were declared: " + ", ".join(flags))

    complete = not unknown_dimensions
    score = round(sum(normalized.values()) / len(DIMENSIONS), 2) if complete else None
    highest = max((value for value in normalized.values() if value is not None), default=None)

    if highest is not None and highest >= 3:
        reasons.append("At least one risk dimension is rated high or critical (3 or 4).")
    if score is not None and score >= 2:
        reasons.append("The average indicator is elevated; dimension-level findings must still be examined separately.")

    if flags:
        status, band = "STOP_AND_ESCALATE", "RED_LINE_CONCERN"
    elif (not complete or not evidence_documented or not affected_groups_identified
          or not independent_review_recorded or material_disagreement or (highest is not None and highest >= 3)):
        status, band = "ESCALATE_HUMAN_REVIEW", "HIGH_OR_UNCERTAIN"
    elif score is not None and score >= 2:
        status, band = "ESCALATE_HUMAN_REVIEW", "ELEVATED"
    else:
        status, band = "ROUTINE_REVIEW_ONLY", "LOWER_REVIEW_PRIORITY"

    if not reasons:
        reasons.append("No escalation trigger was supplied; this only sets a lower review priority and is not approval.")
    return RiskAssessment(status, score, band, normalized, flags, reasons)
