"""Local deliberation engine. No network access and no external side effects."""
from .agents import default_agents
from .constitution import constitutional_check
from .models import Proposal, ReviewResult


def review(proposal: Proposal) -> ReviewResult:
    assessments = [agent.assess(proposal) for agent in default_agents()]
    blocking = constitutional_check(proposal)
    agent_concerns = [
        f"{assessment.agent}: {concern}"
        for assessment in assessments
        for concern in assessment.concerns
    ]
    reasons = blocking + agent_concerns
    status = "REJECTED_BY_GUARDRAILS" if blocking else (
        "REQUIRES_HUMAN_REVIEW" if reasons else "SIMULATION_CLEAR_NOT_APPROVAL"
    )
    return ReviewResult(proposal.proposal_id, status, reasons, assessments)
