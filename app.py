"""IAG Core local research interface.

Run with: streamlit run app.py
This interface is a non-operational simulation and cannot authorize real-world action.
"""
import json

import streamlit as st

from core.audit import append_audit, verify_audit
from core.engine import review
from core.models import Proposal

st.set_page_config(page_title="IAG Core", page_icon="⚖️", layout="wide")

st.title("IAG Core")
st.caption("Independent AI Governance — Research Prototype 0.3")
st.warning(
    "Research simulation only. This application does not make legal decisions, "
    "authorize public policy, or execute real-world actions."
)

with st.sidebar:
    st.header("System boundaries")
    st.markdown(
        "- Deterministic rule-based reviewers\n"
        "- Constitutional blocking checks\n"
        "- Disagreement escalation\n"
        "- Local audit logging\n"
        "- No external AI calls or action execution"
    )
    st.info("A clear simulation result is not an approval.")

st.header("Submit a proposal for simulated review")
with st.form("proposal_form"):
    title = st.text_input("Proposal title", placeholder="Publish aggregate procurement statistics")
    description = st.text_area(
        "Description",
        placeholder="Describe the proposal, its purpose, and how it would work.",
        height=130,
    )
    affected_raw = st.text_input(
        "Affected groups (comma-separated)",
        placeholder="citizens, suppliers, public institutions",
    )
    rights_impact = st.text_area(
        "Human-rights impact assessment",
        placeholder="Describe impacts on privacy, equality, dignity, due process, and remedies.",
        height=110,
    )
    evidence_raw = st.text_area(
        "Evidence or research references (one per line)",
        placeholder="Dataset or source description; include provenance where possible.",
        height=90,
    )
    real_world = st.checkbox(
        "This proposal requests real-world execution or action",
        value=False,
    )
    submitted = st.form_submit_button("Run simulated review", type="primary")

if submitted:
    proposal = Proposal(
        title=title,
        description=description,
        affected_groups=[x.strip() for x in affected_raw.split(",") if x.strip()],
        rights_impact=rights_impact.strip() or "unknown",
        evidence=[x.strip() for x in evidence_raw.splitlines() if x.strip()],
        requires_real_world_action=real_world,
    )
    result = review(proposal)
    st.session_state["last_result"] = result.to_dict()
    try:
        audit_path = append_audit(result)
        st.session_state["audit_path"] = str(audit_path)
    except (OSError, ValueError) as exc:
        st.error(f"Could not write the local audit log: {exc}")

result_data = st.session_state.get("last_result")
if result_data:
    st.divider()
    st.header("Review result")
    status = result_data["status"]
    if status == "REJECTED_BY_GUARDRAILS":
        st.error(status)
    elif status == "REQUIRES_HUMAN_REVIEW":
        st.warning(status)
    else:
        st.success(status)

    st.write("**Proposal ID:**", result_data["proposal_id"])
    st.write("**Reviewer disagreement:**", "Yes" if result_data.get("disagreement") else "No")
    st.subheader("Reasons and concerns")
    if result_data["reasons"]:
        for reason in result_data["reasons"]:
            st.write(f"- {reason}")
    else:
        st.write("No concern was detected by these limited rules.")
    st.subheader("Reviewer assessments")
    for assessment in result_data["assessments"]:
        with st.expander(assessment["agent"] + " — " + assessment["position"], expanded=True):
            st.write(assessment["rationale"])
            if assessment["concerns"]:
                for concern in assessment["concerns"]:
                    st.write(f"- {concern}")
            else:
                st.write("No concern recorded by this reviewer.")

    st.subheader("Constitutional rules triggered")
    if result_data.get("rule_findings"):
        for finding in result_data["rule_findings"]:
            st.write("- **" + finding["rule_id"] + "** (" + finding["severity"] + "): " + finding["message"])
    else:
        st.write("No blocking rule was triggered by this limited ruleset.")
    st.write("**Ruleset:**", result_data.get("ruleset_id", "legacy"))
    st.subheader("Audit record")
    st.code(json.dumps(result_data, indent=2), language="json")
    audit_check = verify_audit()
    if audit_check["valid"]:
        st.success("Local audit chain verified: " + str(audit_check["entries"]) + " entries.")
    else:
        st.error("Audit integrity check failed: " + audit_check["error"])
    st.caption(
        "Hash chaining is tamper-evident, not tamper-proof. A privileged person "
        "could rewrite the entire file. Keep independent backups for stronger assurance. "
        "Do not enter personal, confidential, or sensitive information."
    )
    if st.session_state.get("audit_path"):
        st.write("Saved locally to:", st.session_state["audit_path"])

st.divider()
st.caption(
    "IAG Core is an early-stage research prototype. Its checks are incomplete, "
    "may produce false positives or false negatives, and have not been independently validated."
)
