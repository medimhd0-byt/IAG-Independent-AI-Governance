"""Conservative signal screening; never a legal interpreter or approval engine."""
from dataclasses import dataclass, asdict
from enum import Enum
import json
from pathlib import Path
import re


class Status(str, Enum):
    REJECTED_CONFLICT = "REJECTED_CONFLICT"
    ESCALATE_HUMAN_REVIEW = "ESCALATE_HUMAN_REVIEW"
    ELIGIBLE_FOR_REVIEW = "ELIGIBLE_FOR_REVIEW"


RULES_PATH = Path(__file__).with_name("rules.json")


@dataclass
class ScreeningResult:
    status: str
    rule_set_version: str
    matched_rule_ids: list
    reasons: list
    limitations: str = (
        "A text-screening prototype only. It does not determine legality, "
        "constitutional meaning, factual truth, or final approval."
    )

    def to_dict(self):
        return asdict(self)


def _rules():
    return json.loads(RULES_PATH.read_text(encoding="utf-8"))


def screen_proposal(text, *, evidence_present=True, independent_human_review=False,
                    conflicting_rights=False, emergency_measure=False,
                    ai_only_approval=False):
    """Return a triage status; human institutions retain all adjudicative authority."""
    if not isinstance(text, str) or not text.strip():
        raise ValueError("proposal text must be a non-empty string")

    rules = _rules()
    normalized = re.sub(r"\s+", " ", text.casefold())
    matched, reasons = [], []

    for rule in rules["signals"]:
        if any(re.search(pattern, normalized) for pattern in rule["patterns"]):
            matched.append(rule["id"])
            reasons.append(rule["reason"])

    hard_conflict = "CORE_RIGHTS_DENIAL" in matched
    needs_escalation = bool(matched) or not evidence_present or conflicting_rights or emergency_measure or ai_only_approval

    if hard_conflict:
        status = Status.REJECTED_CONFLICT
        reasons.append("An explicit textual signal appears to contradict a protected-rights safeguard; this is a screening flag, not a legal finding.")
    elif needs_escalation:
        status = Status.ESCALATE_HUMAN_REVIEW
        if not evidence_present:
            reasons.append("Supporting evidence is absent or not documented.")
        if conflicting_rights:
            reasons.append("A conflict between rights or interests requires qualified independent assessment.")
        if emergency_measure:
            reasons.append("Emergency measures require strict legality, necessity, proportionality, time limits, and independent review.")
        if ai_only_approval:
            reasons.append("Approval by an AI system alone is insufficient and cannot establish public legitimacy.")
        if not independent_human_review:
            reasons.append("No qualified independent human review has been recorded.")
    else:
        status = Status.ELIGIBLE_FOR_REVIEW
        reasons.append("No configured textual conflict signal was detected; this is not approval or a finding of constitutionality.")

    return ScreeningResult(status.value, rules["version"], matched, reasons)
