"""Typed role contracts and deterministic fixtures; not autonomous AI agents."""
from dataclasses import asdict, dataclass, field
from datetime import datetime, timezone
from typing import Protocol
import hashlib
import json

ROLES = ("rights_and_equality", "evidence_and_research", "safety_and_abuse",
         "institutional_design", "adversarial_review")
CLASSIFICATIONS = {"fact", "inference", "assumption", "recommendation", "question", "limitation"}
RISK_FLAGS = {"rights_impact", "coercion", "surveillance", "discrimination",
              "missing_evidence", "uncertainty", "conflicting_rights", "emergency",
              "privacy", "security", "power_concentration"}

def fingerprint(value):
    raw = json.dumps(value, sort_keys=True, separators=(",", ":"), ensure_ascii=False)
    return hashlib.sha256(raw.encode("utf-8")).hexdigest()

@dataclass
class AgentTask:
    task_id: str
    proposal_id: str
    proposal_fingerprint: str
    purpose: str
    proposal_text: str
    evidence_refs: list[str] = field(default_factory=list)

@dataclass
class Finding:
    claim: str
    classification: str = "question"
    evidence_refs: list[str] = field(default_factory=list)
    confidence: str = "not_assessed"
    limitations: list[str] = field(default_factory=list)

@dataclass
class AgentReport:
    agent_id: str
    role: str
    task_id: str
    proposal_fingerprint: str
    provider: str = "local-demo"
    model: str = "deterministic-fixture"
    model_version: str = "1"
    created_at: str = field(default_factory=lambda: datetime.now(timezone.utc).isoformat())
    findings: list[Finding] = field(default_factory=list)
    risk_flags: list[str] = field(default_factory=list)
    questions: list[str] = field(default_factory=list)
    dissent: list[str] = field(default_factory=list)
    input_fingerprint: str = ""
    output_fingerprint: str = ""

    def to_dict(self):
        data = asdict(self)
        data["output_fingerprint"] = ""
        data["output_fingerprint"] = fingerprint(data)
        return data

class AgentAdapter(Protocol):
    agent_id: str
    role: str
    def analyze(self, task: AgentTask) -> AgentReport: ...

class DeterministicDemoAgent:
    """Transparent fixture used to exercise contracts, not to simulate intelligence."""
    def __init__(self, role: str):
        if role not in ROLES:
            raise ValueError(f"unsupported role: {role}")
        self.role = role
        self.agent_id = f"demo-{role}"

    def analyze(self, task: AgentTask) -> AgentReport:
        questions = {
            "rights_and_equality": ["Which fundamental rights and affected groups require assessment?",
                                    "Is there a meaningful notice, review, appeal, and remedy path?"],
            "evidence_and_research": ["Which claims have traceable primary evidence?",
                                      "Which assumptions or facts remain unverified?"],
            "safety_and_abuse": ["Could this proposal enable coercion, surveillance, exclusion, or misuse?",
                                 "What failure and shutdown controls are required?"],
            "institutional_design": ["Who holds authority, who oversees them, and how are conflicts disclosed?",
                                     "Can the proposal concentrate power or become difficult to reverse?"],
            "adversarial_review": ["How could the proposal be reframed to bypass its stated safeguards?",
                                   "What is the strongest plausible counterargument?"],
        }[self.role]
        report = AgentReport(
            agent_id=self.agent_id, role=self.role, task_id=task.task_id,
            proposal_fingerprint=task.proposal_fingerprint, questions=questions,
            findings=[Finding(
                claim="This deterministic fixture asks review questions only; it makes no factual or legal finding.",
                classification="limitation", confidence="not_assessed",
                limitations=["Not an AI model", "No evidence retrieval", "No legal interpretation"],
            )],
            input_fingerprint=fingerprint({"task_id": task.task_id,
                                           "proposal_fingerprint": task.proposal_fingerprint,
                                           "role": self.role}),
        )
        report.output_fingerprint = report.to_dict()["output_fingerprint"]
        return report
