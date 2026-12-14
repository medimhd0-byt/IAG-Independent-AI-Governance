"""Conservative IAG constitutional triage; never a legal interpreter."""
from dataclasses import dataclass, asdict
from enum import Enum
import hashlib
import json
import re
from pathlib import Path

RULES_PATH = Path(__file__).with_name("rules.json")


class Status(str, Enum):
    REJECTED_CONFLICT = "REJECTED_CONFLICT"
    ESCALATE_HUMAN_REVIEW = "ESCALATE_HUMAN_REVIEW"
    ELIGIBLE_FOR_REVIEW = "ELIGIBLE_FOR_REVIEW"


@dataclass
class ScreeningResult:
    status: str
    rule_set_version: str
    matched_rule_ids: list
    reasons: list
    proposal_fingerprint: str
    limitations: str = (
        "Textual triage only. This is not approval, a legal finding, constitutional interpretation, "
        "factual verification, or authorization."
    )

    def to_dict(self):
        return asdict(self)


def _rules():
    return json.loads(RULES_PATH.read_text(encoding="utf-8"))


def screen_proposal(text, *, evidence_present=True, independent_human_review=False,
                    conflicting_rights=False, emergency_measure=False,
                    ai_only_approval=False, rights_impact_known=True,
                    affected_groups_identified=True):
    """Classify risk signals and route uncertainty; never grants approval."""
    if not isinstance(text, str) or not text.strip():
        raise ValueError("proposal text must be a non-empty string")

    rules = _rules()
    normalized = re.sub(r"\s+", " ", text.casefold()).strip()
    matched, reasons = [], []

    for rule in rules["signals"]:
        if any(re.search(pattern, normalized) for pattern in rule["patterns"]):
            matched.append(rule["id"])
            reasons.append(rule["reason"])

    fingerprint = hashlib.sha256(normalized.encode("utf-8")).hexdigest()
    hard_conflict = "CORE_RIGHTS_DENIAL" in matched
    escalation = bool(matched) or not evidence_present or conflicting_rights
    escalation = escalation or emergency_measure or ai_only_approval
    escalation = escalation or not rights_impact_known or not affected_groups_identified

    if hard_conflict:
        status = Status.REJECTED_CONFLICT
        reasons.append(
            "Explicit textual conflict signal: block progression pending qualified "
            "independent assessment; this is not a legal judgment."
        )
    elif escalation:
        status = Status.ESCALATE_HUMAN_REVIEW
        if not evidence_present:
            reasons.append("Evidence is absent or not documented.")
        if conflicting_rights:
            reasons.append("Competing rights or interests require independent assessment.")
        if emergency_measure:
            reasons.append("Emergency measures require strict legality, necessity, proportionality, time limits, and independent review.")
        if ai_only_approval:
            reasons.append("AI-only approval cannot establish legitimacy or authorize progression.")
        if not rights_impact_known:
            reasons.append("Rights impact is unknown or incomplete.")
        if not affected_groups_identified:
            reasons.append("Affected groups have not been identified.")
        if not independent_human_review:
            reasons.append("Qualified independent human review has not been recorded.")
    else:
        status = Status.ELIGIBLE_FOR_REVIEW
        reasons.append(
            "No configured signal was detected. This status is not approval, "
            "certification, legality, or constitutional compliance."
        )

    return ScreeningResult(status.value, rules["version"], matched, reasons, fingerprint)
