"""Role contracts and deterministic fixtures; these are not autonomous AI agents."""
from dataclasses import asdict, dataclass, field
from typing import Protocol


ROLES = (
    "rights_and_equality",
    "evidence_and_research",
    "safety_and_abuse",
    "institutional_design",
    "adversarial_review",
)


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
    provider: str = "local-demo"
    model: str = "deterministic-fixture"
    model_version: str = "1"
    findings: list[Finding] = field(default_factory=list)
    risk_flags: list[str] = field(default_factory=list)
    questions: list[str] = field(default_factory=list)
    dissent: list[str] = field(default_factory=list)

    def to_dict(self):
        return asdict(self)


class AgentAdapter(Protocol):
    agent_id: str
    role: str

    def analyze(self, task: AgentTask) -> AgentReport:
        """Return a read-only analysis. Implementations must not perform side effects."""


class DeterministicDemoAgent:
    """Transparent fixture used to exercise orchestration, not to simulate intelligence."""

    def __init__(self, role: str):
        if role not in ROLES:
            raise ValueError(f"unsupported role: {role}")
        self.role = role
        self.agent_id = f"demo-{role}"

    def analyze(self, task: AgentTask) -> AgentReport:
        questions = {
            "rights_and_equality": [
                "Which fundamental rights and affected groups require assessment?",
                "Is there a meaningful notice, review, appeal, and remedy path?",
            ],
            "evidence_and_research": [
                "Which claims have traceable primary evidence?",
                "Which assumptions or facts remain unverified?",
            ],
            "safety_and_abuse": [
                "Could this proposal enable coercion, surveillance, exclusion, or misuse?",
                "What failure and shutdown controls are required?",
            ],
            "institutional_design": [
                "Who holds authority, who oversees them, and how are conflicts disclosed?",
                "Can the proposal concentrate power or become difficult to reverse?",
            ],
            "adversarial_review": [
                "How could the proposal be reframed to bypass its stated safeguards?",
                "What is the strongest plausible counterargument?",
            ],
        }[self.role]
        return AgentReport(
            agent_id=self.agent_id,
            role=self.role,
            questions=questions,
            findings=[Finding(
                claim="This deterministic fixture asks review questions only; it makes no factual or legal finding.",
                classification="limitation",
                confidence="not_assessed",
                limitations=["Not an AI model", "No evidence retrieval", "No legal interpretation"],
            )],
        )
