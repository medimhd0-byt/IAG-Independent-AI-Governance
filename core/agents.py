"""Deterministic role-based agents for simulation.

These are transparent rule-based reviewers, not autonomous AI models.
They do not call external services or make real-world decisions.
"""
from .models import Assessment, Proposal


class ReviewAgent:
    name = "generic-reviewer"

    def assess(self, proposal: Proposal) -> Assessment:
        raise NotImplementedError


class RightsAgent(ReviewAgent):
    name = "rights-reviewer"

    def assess(self, proposal: Proposal) -> Assessment:
        concerns = []
        text = f"{proposal.title} {proposal.description} {proposal.rights_impact}".lower()
        if any(term in text for term in ("surveillance", "without appeal", "automatic penalty")):
            concerns.append("Potential threat to privacy, due process, or contestability.")
        if proposal.rights_impact.strip().lower() in {"unknown", "not assessed", ""}:
            concerns.append("Human-rights impact has not been adequately assessed.")
        position = "concern" if concerns else "no-objection-identified"
        return Assessment(self.name, position,
                          "Reviewed the proposal for rights, dignity, equality, and remedies.",
                          concerns)


class SafetyAgent(ReviewAgent):
    name = "safety-reviewer"

    def assess(self, proposal: Proposal) -> Assessment:
        concerns = []
        if proposal.requires_real_world_action:
            concerns.append("The proposal requests real-world action; this prototype cannot authorize or execute it.")
        if not proposal.evidence:
            concerns.append("No supporting evidence was supplied.")
        position = "concern" if concerns else "no-objection-identified"
        return Assessment(self.name, position,
                          "Reviewed operational risk, evidence, and safe scope.", concerns)


class TransparencyAgent(ReviewAgent):
    name = "transparency-reviewer"

    def assess(self, proposal: Proposal) -> Assessment:
        concerns = []
        if not proposal.title.strip() or not proposal.description.strip():
            concerns.append("A clear title and description are required.")
        if not proposal.affected_groups:
            concerns.append("Affected groups have not been identified.")
        position = "concern" if concerns else "no-objection-identified"
        return Assessment(self.name, position,
                          "Reviewed clarity, affected parties, and explainability.", concerns)


def default_agents() -> list[ReviewAgent]:
    return [RightsAgent(), SafetyAgent(), TransparencyAgent()]
