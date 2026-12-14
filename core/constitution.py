"""Versioned, explicit constitutional guardrails for the IAG research prototype.

These checks are deliberately conservative and incomplete. Passing them is not
approval, legal authorization, or proof that a proposal respects human rights.
"""
from .models import Proposal

RULESET_ID = "IAG-CORE-GUARDRAILS-0.3"

RULES = {
    "IAG-GOV-001": "Real-world execution is outside the scope of this prototype.",
    "IAG-RGT-001": "A documented human-rights impact assessment is required.",
    "IAG-PAR-001": "Affected groups must be identified before review.",
    "IAG-EVD-001": "At least one evidence item or explicit research reference is required.",
}


def constitutional_findings(proposal: Proposal) -> list[dict[str, str]]:
    """Return stable rule IDs and blocking findings for a proposal."""
    findings: list[dict[str, str]] = []
    if proposal.requires_real_world_action:
        findings.append({
            "rule_id": "IAG-GOV-001",
            "severity": "blocking",
            "message": RULES["IAG-GOV-001"],
        })
    if proposal.rights_impact.strip().lower() in {"unknown", "not assessed", ""}:
        findings.append({
            "rule_id": "IAG-RGT-001",
            "severity": "blocking",
            "message": RULES["IAG-RGT-001"],
        })
    if not proposal.affected_groups or not any(
        group.strip() for group in proposal.affected_groups
    ):
        findings.append({
            "rule_id": "IAG-PAR-001",
            "severity": "blocking",
            "message": RULES["IAG-PAR-001"],
        })
    if not proposal.evidence or not any(item.strip() for item in proposal.evidence):
        findings.append({
            "rule_id": "IAG-EVD-001",
            "severity": "blocking",
            "message": RULES["IAG-EVD-001"],
        })
    return findings


def constitutional_check(proposal: Proposal) -> list[str]:
    """Backward-compatible message-only view of the constitutional findings."""
    return [finding["message"] for finding in constitutional_findings(proposal)]
