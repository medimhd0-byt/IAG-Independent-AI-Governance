"""Conservative read-only orchestration with fail-closed validation and escalation."""
import hashlib
import uuid
from datetime import datetime
from concurrent.futures import ThreadPoolExecutor, wait
from dataclasses import asdict, dataclass, field
from datetime import datetime, timezone

from constitutional_guard.guard import screen_proposal
from .agents import (AgentTask, DeterministicDemoAgent, ROLES, CLASSIFICATIONS,
                     RISK_FLAGS, fingerprint)
from .audit import append_event

MAX_TEXT = 20000
MAX_EVIDENCE_REFS = 100
MAX_REPORTS = 20
MAX_STRING = 4000
DEFAULT_AGENT_TIMEOUT = 5.0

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
    ai_only_approval: bool = False
    data_scope: str = "synthetic"
    contains_sensitive_personal_data: bool = False

@dataclass
class ReviewBundle:
    proposal_id: str
    proposal_fingerprint: str
    status: str
    guard: dict
    agent_reports: list[dict]
    escalation_reasons: list[str]
    limitations: list[str] = field(default_factory=list)
    created_at: str = field(default_factory=lambda: datetime.now(timezone.utc).isoformat())
    def to_dict(self):
        return asdict(self)

def _validate_proposal(proposal):
    if not isinstance(proposal, Proposal):
        raise ValueError("a Proposal instance is required")
    if not isinstance(proposal.proposal_id, str) or not proposal.proposal_id.strip() or len(proposal.proposal_id) > 200:
        raise ValueError("proposal_id must be a non-empty string up to 200 characters")
    if not isinstance(proposal.text, str) or not proposal.text.strip():
        raise ValueError("proposal text must be a non-empty string")
    if len(proposal.text) > MAX_TEXT:
        raise ValueError("proposal exceeds the 20,000-character research limit")
    if not isinstance(proposal.purpose, str) or len(proposal.purpose) > 1000:
        raise ValueError("purpose must be text up to 1,000 characters")
    if not isinstance(proposal.evidence_refs, list) or len(proposal.evidence_refs) > MAX_EVIDENCE_REFS:
        raise ValueError("evidence_refs must be a list of at most 100 references")
    if proposal.data_scope not in {"synthetic", "public"}:
        raise ValueError("data_scope must be synthetic or public")
    if not isinstance(proposal.contains_sensitive_personal_data, bool):
        raise ValueError("contains_sensitive_personal_data must be boolean")
    for ref in proposal.evidence_refs:
        if not isinstance(ref, str) or not ref.strip() or len(ref) > 2048:
            raise ValueError("each evidence reference must be a non-empty string up to 2,048 characters")
        if not (ref.startswith(("https://", "http://", "urn:"))):
            raise ValueError("evidence references must use https://, http://, or urn:; references remain unverified")

def _validate_report(report, task, expected_role):
    required = ("agent_id", "role", "task_id", "proposal_fingerprint", "provider", "model",
                "model_version", "findings", "risk_flags", "questions", "dissent")
    if not all(hasattr(report, name) for name in required):
        raise ValueError("agent report does not satisfy the required contract")
    if report.role != expected_role or report.role not in ROLES:
        raise ValueError("agent report role does not match its assigned role")
    if not isinstance(report.agent_id, str) or not report.agent_id.strip() or len(report.agent_id) > 200:
        raise ValueError("invalid agent identity")
    if report.task_id != task.task_id or report.proposal_fingerprint != task.proposal_fingerprint:
        raise ValueError("agent report task/proposal binding mismatch")
    expected_input = fingerprint({"task_id": task.task_id,
                                  "proposal_fingerprint": task.proposal_fingerprint,
                                  "role": expected_role})
    if getattr(report, "input_fingerprint", None) != expected_input:
        raise ValueError("agent report input fingerprint mismatch")
    created_at = getattr(report, "created_at", None)
    if not isinstance(created_at, str):
        raise ValueError("agent report timestamp is missing")
    try:
        datetime.fromisoformat(created_at.replace("Z", "+00:00"))
    except ValueError as exc:
        raise ValueError("agent report timestamp is invalid") from exc
    for field_name in ("provider", "model", "model_version"):
        value = getattr(report, field_name)
        if not isinstance(value, str) or not value.strip() or len(value) > 200:
            raise ValueError(f"invalid {field_name}")
    if not isinstance(report.findings, list) or len(report.findings) > 100:
        raise ValueError("invalid findings collection")
    for finding in report.findings:
        if not isinstance(finding.claim, str) or not finding.claim.strip() or len(finding.claim) > MAX_STRING:
            raise ValueError("invalid finding claim")
        if finding.classification not in CLASSIFICATIONS:
            raise ValueError("invalid finding classification")
        if not isinstance(finding.evidence_refs, list) or not isinstance(finding.limitations, list):
            raise ValueError("invalid finding evidence/limitations")
        if any(not isinstance(ref, str) or ref not in task.evidence_refs for ref in finding.evidence_refs):
            raise ValueError("finding cites evidence not supplied in the task envelope")
    for field_name in ("risk_flags", "questions", "dissent"):
        values = getattr(report, field_name)
        if not isinstance(values, list) or len(values) > 100 or any(not isinstance(v, str) or len(v) > MAX_STRING for v in values):
            raise ValueError(f"invalid {field_name}")
    unknown_flags = set(report.risk_flags) - RISK_FLAGS
    if unknown_flags:
        raise ValueError(f"unknown risk flags: {sorted(unknown_flags)}")
    data = report.to_dict()
    supplied_output = data.get("output_fingerprint")
    unsigned = dict(data)
    unsigned["output_fingerprint"] = ""
    if supplied_output != fingerprint(unsigned):
        raise ValueError("agent report output fingerprint mismatch")
    return data

def run_review(proposal: Proposal, *, audit_path, agents=None, agent_timeout=DEFAULT_AGENT_TIMEOUT):
    _validate_proposal(proposal)
    if not isinstance(agent_timeout, (int, float)) or agent_timeout <= 0 or agent_timeout > 60:
        raise ValueError("agent_timeout must be between 0 and 60 seconds")
    fingerprint_value = hashlib.sha256(" ".join(proposal.text.casefold().split()).encode("utf-8")).hexdigest()
    guard_result = screen_proposal(
        proposal.text, evidence_present=bool(proposal.evidence_refs),
        conflicting_rights=proposal.conflicting_rights, emergency_measure=proposal.emergency_measure,
        ai_only_approval=proposal.ai_only_approval, rights_impact_known=proposal.rights_impact_known,
        affected_groups_identified=proposal.affected_groups_identified,
    )
    guard = guard_result.to_dict()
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
    if proposal.ai_only_approval:
        reasons.append("AI-only approval cannot establish legitimacy or authorize progression.")
    if proposal.contains_sensitive_personal_data:
        reasons.append("Sensitive personal data is out of scope and must not be sent to adapters or stored in this prototype.")

    reports = []
    # Privacy and constitutional preflight occurs before any adapter receives proposal text.
    selected = agents if agents is not None else [DeterministicDemoAgent(role) for role in ROLES]
    if not isinstance(selected, (list, tuple)) or not selected or len(selected) > MAX_REPORTS:
        reasons.append("Agent configuration is missing or exceeds the supported limit.")
    else:
        roles = [getattr(agent, "role", None) for agent in selected]
        if any(not isinstance(role, str) for role in roles) or len(set(roles)) != len(roles) or set(roles) != set(ROLES):
            reasons.append("Required role coverage is incomplete or contains duplicate roles.")
        if guard["status"] != "ELIGIBLE_FOR_REVIEW" or reasons:
            reasons.append("Adapters were not called because preflight safeguards require escalation.")
        else:
            task = AgentTask(str(uuid.uuid4()), proposal.proposal_id, fingerprint_value,
                             proposal.purpose, proposal.text, list(proposal.evidence_refs))
            executor = ThreadPoolExecutor(max_workers=len(selected))
            futures = {executor.submit(agent.analyze, task): agent for agent in selected}
            done, pending = wait(futures, timeout=agent_timeout)
            executor.shutdown(wait=False, cancel_futures=True)
            by_role = {}
            for future in done:
                agent = futures[future]
                try:
                    report = future.result()
                    data = _validate_report(report, task, agent.role)
                    if data["role"] in by_role:
                        raise ValueError("duplicate role response")
                    by_role[data["role"]] = data
                    if data["risk_flags"]:
                        reasons.append(f"Role {data['role']} reported risk flags: {', '.join(data['risk_flags'])}.")
                    if data["dissent"]:
                        reasons.append(f"Role {data['role']} reported material dissent requiring human review.")
                except Exception as exc:
                    reasons.append(f"Role {getattr(agent, 'role', 'unknown')} failed validation or analysis: {type(exc).__name__}.")
            for future in pending:
                future.cancel()
                reasons.append(f"Role {getattr(futures[future], 'role', 'unknown')} timed out; result is incomplete.")
            if set(by_role) != set(ROLES):
                missing = sorted(set(ROLES) - set(by_role))
                reasons.append("Required role responses missing: " + ", ".join(missing) + ".")
            reports = [by_role[role] for role in ROLES if role in by_role]
            agent_ids = [item["agent_id"] for item in reports]
            if len(agent_ids) != len(set(agent_ids)):
                reasons.append("Agent identity is reused across roles; functional plurality cannot be assumed.")

    status = "HUMAN_REVIEW_REQUIRED" if reasons else "RESEARCH_TRIAGE_ONLY"
    bundle = ReviewBundle(
        proposal_id=proposal.proposal_id, proposal_fingerprint=fingerprint_value,
        status=status, guard=guard, agent_reports=reports, escalation_reasons=sorted(set(reasons)),
        limitations=[
            "A result is not approval, legal advice, constitutional certification, or authorization.",
            "Deterministic demo adapters are question-generating fixtures, not AI agents.",
            "Evidence references are syntactically checked but are not retrieved or verified.",
            "A clean triage result means only that configured checks found no escalation signal.",
            "Thread timeouts bound response waiting but cannot forcibly terminate a running Python adapter thread.",
            "This local prototype is single-process for orchestration and is not production-ready.",
        ],
    )
    append_event(audit_path, "proposal_review_completed", {
        "proposal_id": proposal.proposal_id, "proposal_fingerprint": fingerprint_value,
        "status": status, "guard": guard, "data_scope": proposal.data_scope,
        "sensitive_personal_data_declared": proposal.contains_sensitive_personal_data,
        "agent_reports": reports,
        "escalation_reasons": bundle.escalation_reasons,
    })
    return bundle

def record_human_review(*, proposal_id, reviewer_ref, expertise, conflict_disclosed,
                        decision, rationale, audit_path):
    """Record an unauthenticated reviewer-declared research note; not verified oversight."""
    allowed = {"return_for_evidence", "request_revision", "refer_to_specialist", "close_research_review"}
    if decision not in allowed:
        raise ValueError("unsupported research-review decision")
    if not all(isinstance(v, str) and v.strip() for v in
               (proposal_id, reviewer_ref, expertise, conflict_disclosed, rationale)):
        raise ValueError("all reviewer-declared fields and rationale are required")
    return append_event(audit_path, "human_review_note_recorded", {
        "proposal_id": proposal_id, "reviewer_ref": reviewer_ref, "expertise": expertise,
        "conflict_disclosed": conflict_disclosed, "decision": decision, "rationale": rationale,
        "scope_note": "Unauthenticated self-declared research note only; reviewer identity, competence, independence, and authority are not verified.",
    })
