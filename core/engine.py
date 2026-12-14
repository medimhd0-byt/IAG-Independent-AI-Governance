"""Local deliberation engine. No network access and no external side effects."""
from collections.abc import Sequence

from .agents import ReviewAgent, default_agents
from .constitution import RULESET_ID, constitutional_findings
from .models import Proposal, ReviewResult


def review(
    proposal: Proposal,
    agents: Sequence[ReviewAgent] | None = None,
) -> ReviewResult:
    """Review a proposal; disagreement always escalates to human review.

    Reviewer adapters cannot authorize actions. The versioned constitutional
    blocking gate remains mandatory and is evaluated independently of reviewers.
    """
    reviewers = list(default_agents() if agents is None else agents)
    if not reviewers:
        raise ValueError("At least one reviewer is required.")
    names = [agent.name for agent in reviewers]
    if len(names) != len(set(names)):
        raise ValueError("Reviewer names must be unique.")

    assessments = [agent.assess(proposal) for agent in reviewers]
    findings = constitutional_findings(proposal)
    agent_concerns = [
        f"{assessment.agent}: {concern}"
        for assessment in assessments
        for concern in assessment.concerns
    ]
    positions = {assessment.position for assessment in assessments}
    disagreement = len(positions) > 1
    reasons = [finding["message"] for finding in findings] + agent_concerns
    if disagreement:
        reasons.append("Reviewers disagree; independent human review is required.")

    status = "REJECTED_BY_GUARDRAILS" if findings else (
        "REQUIRES_HUMAN_REVIEW" if reasons else "SIMULATION_CLEAR_NOT_APPROVAL"
    )
    return ReviewResult(
        proposal.proposal_id,
        status,
        reasons,
        assessments,
        disagreement=disagreement,
        ruleset_id=RULESET_ID,
        rule_findings=findings,
    )
