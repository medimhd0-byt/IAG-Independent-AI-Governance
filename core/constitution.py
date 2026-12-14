"""A deliberately small, explicit policy gate for the research prototype."""
from .models import Proposal


def constitutional_check(proposal: Proposal) -> list[str]:
    """Return blocking reasons; an empty list means only that this basic gate passed."""
    reasons = []
    if proposal.requires_real_world_action:
        reasons.append("Real-world execution is outside the scope of IAG Core.")
    if proposal.rights_impact.strip().lower() in {"unknown", "not assessed", ""}:
        reasons.append("A documented human-rights impact assessment is required.")
    if not proposal.affected_groups:
        reasons.append("Affected groups must be identified before review.")
    if not proposal.evidence:
        reasons.append("At least one evidence item or an explicit research reference is required.")
    return reasons
