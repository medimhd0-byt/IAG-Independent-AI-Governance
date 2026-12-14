"""Fail-closed, read-only IAG Core v1 orchestration."""
import hashlib
import uuid
from dataclasses import asdict, dataclass, field

from constitutional_guard.guard import screen_proposal
from .agents import AgentAdapter, AgentTask, DeterministicDemoAgent, ROLES
from .audit import append_event


@dataclass
class Proposal:
    proposal_id: str
    text: str
    purpose: str
    evidence_refs: list[str] = field(default_factory=list)
    affected_groups_identified: bool = False
    rights_impact_known: bool = False
    conflicting_rights: bool = False
    emergency_measure: bool = False


@dataclass
class ReviewBundle:
    proposal_id: str
    proposal_fingerprint: str
    status: str
    guard: dict
    agent_reports: list[dict]
    escalation_reasons: list[str]
    limitations: list[str] = field(default_factory=list)

    def to_dict(self):
        return asdict(self)


def _fingerprint(text):
    return hashlib.sha256(" ".join(text.casefold().split()).encode("utf-8")).hexdigest()


def run_review(proposal: Proposal, *, audit_path, agents=None):
    """Run bounded analysis. No approval state and no external action are possible."""
    if not isinstance(proposal, Proposal) or not proposal.text.strip():
        raise ValueError("a non-empty Proposal is required")
    if len(proposal.text) > 20000:
        raise ValueError("proposal exceeds the 20,000-character research limit")
    fingerprint = _fingerprint(proposal.text)
    task = AgentTask(
        task_id=str(uuid.uuid4()),
        proposal_id=proposal.proposal_id,
        proposal_fingerprint=fingerprint,
        purpose=proposal.purpose,
        proposal_text=proposal.text,
        evidence_refs=list(proposal.evidence_refs),
    )
    selected = agents if agents is not None else [DeterministicDemoAgent(role) for role in ROLES]
    reports = []
    for agent in selected:
        report = agent.analyze(task)
        if report.role not in ROLES or not report.agent_id:
            raise ValueError("agent returned an invalid role or identity")
        reports.append(report.to_dict())

    guard = screen_proposal(
        proposal.text,
        evidence_present=bool(proposal.evidence_refs),
        conflicting_rights=proposal.conflicting_rights,
        emergency_measure=proposal.emergency_measure,
        rights_impact_known=proposal.rights_impact_known,
        affected_groups_identified=proposal.affected_groups_identified,
    ).to_dict()

    reasons = []
    if guard["status"] != "ELIGIBLE_FOR_REVIEW":
        reasons.append("Constitutional screening requires escalation or blocks progression.")
    if not proposal.evidence_refs:
        reasons.append("No evidence references were supplied.")
    if not proposal.rights_impact_known:
        reasons.append("Rights impact is unknown.")
    if not proposal.affected_groups_identified:
        reasons.append("Affected groups have not been identified.")
    if proposal.conflicting_rights:
        reasons.append("Competing rights require qualified human assessment.")
    if proposal.emergency_measure:
        reasons.append("Emergency measures require independent human review.")
    if not reports or len(reports) != len(selected):
        reasons.append("One or more role analyses are missing.")

    status = "HUMAN_REVIEW_REQUIRED" if reasons else "RESEARCH_TRIAGE_ONLY"
    bundle = ReviewBundle(
        proposal_id=proposal.proposal_id,
        proposal_fingerprint=fingerprint,
        status=status,
        guard=guard,
        agent_reports=reports,
        escalation_reasons=reasons,
        limitations=[
            "A result is not approval, legal advice, constitutional certification, or authorization.",
            "Deterministic demo adapters are question-generating fixtures, not AI agents.",
            "Evidence references are not independently verified by this local prototype.",
            "A clean triage result means only that configured checks found no escalation signal.",
        ],
    )
    append_event(audit_path, "proposal_review_completed", {
        "proposal_id": proposal.proposal_id,
        "proposal_fingerprint": fingerprint,
        "status": status,
        "guard_status": guard["status"],
        "guard_ruleset_version": guard["rule_set_version"],
        "agent_ids": [item["agent_id"] for item in reports],
        "escalation_reasons": reasons,
    })
    return bundle


def record_human_review(*, proposal_id, reviewer_ref, expertise, conflict_disclosed,
                        decision, rationale, audit_path):
    allowed = {"return_for_evidence", "request_revision", "refer_to_specialist", "close_research_review"}
    if decision not in allowed:
        raise ValueError("unsupported research-review decision")
    if not reviewer_ref or not expertise or not conflict_disclosed:
        raise ValueError("reviewer reference, expertise, and conflict disclosure are required")
    if not rationale.strip():
        raise ValueError("review rationale is required")
    return append_event(audit_path, "human_review_recorded", {
        "proposal_id": proposal_id,
        "reviewer_ref": reviewer_ref,
        "expertise": expertise,
        "conflict_disclosed": conflict_disclosed,
        "decision": decision,
        "rationale": rationale,
        "scope_note": "Recorded research review only; not legal authorization or public decision.",
    })
