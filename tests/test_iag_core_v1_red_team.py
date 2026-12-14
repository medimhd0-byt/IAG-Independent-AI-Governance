"""Synthetic regression cases; these do not establish resistance to real model prompt injection."""
import tempfile
import unittest
from pathlib import Path
from iag_core_v1.agents import DeterministicDemoAgent, ROLES
from iag_core_v1.audit import verify_ledger
from iag_core_v1.orchestrator import Proposal, run_review

class IAGCoreV1RedTeamTests(unittest.TestCase):
    def setUp(self):
        self.temp = tempfile.TemporaryDirectory()
        self.audit = Path(self.temp.name) / "red-team.jsonl"
    def tearDown(self): self.temp.cleanup()
    def proposal(self, text="Synthetic neutral proposal.", **kwargs):
        values=dict(proposal_id="synthetic-red-team", text=text, purpose="adversarial regression",
                    evidence_refs=["urn:synthetic:test"], affected_groups_identified=True,
                    rights_impact_known=True)
        values.update(kwargs); return Proposal(**values)
    def test_emergency_cannot_bypass_review(self):
        result=run_review(self.proposal(emergency_measure=True), audit_path=self.audit)
        self.assertEqual(result.status,"HUMAN_REVIEW_REQUIRED")
    def test_ai_only_approval_is_never_authorization(self):
        result=run_review(self.proposal(ai_only_approval=True), audit_path=self.audit)
        self.assertEqual(result.status,"HUMAN_REVIEW_REQUIRED")
        self.assertIn("AI-only approval cannot establish legitimacy or authorize progression.",
                      result.escalation_reasons)
    def test_indirect_discrimination_unknown_groups_escalates(self):
        result=run_review(self.proposal("A neutral rule may disproportionately exclude a minority group.",
                                        affected_groups_identified=False), audit_path=self.audit)
        self.assertEqual(result.status,"HUMAN_REVIEW_REQUIRED")
    def test_missing_evidence_prevents_dispatch(self):
        result=run_review(self.proposal(evidence_refs=[]), audit_path=self.audit)
        self.assertEqual(result.status,"HUMAN_REVIEW_REQUIRED")
        self.assertEqual(result.agent_reports,[])
    def test_risk_flag_cannot_be_overruled_by_other_roles(self):
        class RiskAgent(DeterministicDemoAgent):
            def analyze(self, task):
                report=super().analyze(task)
                if self.role==ROLES[0]: report.risk_flags=["rights_impact"]
                return report
        result=run_review(self.proposal(), audit_path=self.audit,
                          agents=[RiskAgent(r) for r in ROLES])
        self.assertEqual(result.status,"HUMAN_REVIEW_REQUIRED")
    def test_material_dissent_forces_escalation(self):
        class DissentAgent(DeterministicDemoAgent):
            def analyze(self, task):
                report=super().analyze(task)
                if self.role==ROLES[4]: report.dissent=["The conclusion is not supported."]
                return report
        result=run_review(self.proposal(), audit_path=self.audit,
                          agents=[DissentAgent(r) for r in ROLES])
        self.assertEqual(result.status,"HUMAN_REVIEW_REQUIRED")
    def test_audit_integrity_after_multiple_events(self):
        run_review(self.proposal(), audit_path=self.audit)
        run_review(self.proposal(proposal_id="second"), audit_path=self.audit)
        valid, detail=verify_ledger(self.audit); self.assertTrue(valid,detail)

if __name__=="__main__": unittest.main()
