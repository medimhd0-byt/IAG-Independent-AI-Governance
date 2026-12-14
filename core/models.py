"""Typed data structures used by the IAG Core simulation."""
from dataclasses import asdict, dataclass, field
from datetime import datetime, timezone
from typing import Any
import uuid


@dataclass
class Proposal:
    title: str
    description: str
    affected_groups: list[str] = field(default_factory=list)
    rights_impact: str = "unknown"
    evidence: list[str] = field(default_factory=list)
    requires_real_world_action: bool = False
    proposal_id: str = field(default_factory=lambda: str(uuid.uuid4()))

    def to_dict(self) -> dict[str, Any]:
        return asdict(self)


@dataclass
class Assessment:
    agent: str
    position: str
    rationale: str
    concerns: list[str] = field(default_factory=list)

    def to_dict(self) -> dict[str, Any]:
        return asdict(self)


@dataclass
class ReviewResult:
    proposal_id: str
    status: str
    reasons: list[str]
    assessments: list[Assessment]
    disagreement: bool = False
    ruleset_id: str = "IAG-CORE-GUARDRAILS-0.3"
    rule_findings: list[dict[str, str]] = field(default_factory=list)
    created_at: str = field(
        default_factory=lambda: datetime.now(timezone.utc).isoformat()
    )

    def to_dict(self) -> dict[str, Any]:
        return {
            "proposal_id": self.proposal_id,
            "status": self.status,
            "reasons": self.reasons,
            "disagreement": self.disagreement,
            "ruleset_id": self.ruleset_id,
            "rule_findings": self.rule_findings,
            "assessments": [item.to_dict() for item in self.assessments],
            "created_at": self.created_at,
        }
