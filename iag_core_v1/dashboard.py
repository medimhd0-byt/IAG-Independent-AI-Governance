"""Optional read-only Streamlit view for local IAG Core v1 JSONL audit events."""
import json
from pathlib import Path


def main():
    try:
        import streamlit as st
    except ImportError as exc:
        raise SystemExit("Install the optional Streamlit dependency to use this dashboard.") from exc

    st.set_page_config(page_title="IAG Core v1 — Review Console", layout="wide")
    st.title("IAG Core v1 — Human Review Console")
    st.warning(
        "Research prototype only. This console does not approve proposals, interpret law, "
        "or authorize real-world actions."
    )
    audit_path = st.text_input("Local audit JSONL path", "iag-core-v1-events.jsonl")
    path = Path(audit_path)
    if not path.exists():
        st.info("No audit file found. Run python -m examples.iag_core_v1_demo first.")
        return
    records = []
    try:
        for line in path.read_text(encoding="utf-8").splitlines():
            records.append(json.loads(line))
    except (OSError, json.JSONDecodeError) as exc:
        st.error(f"Cannot read audit data: {exc}")
        return
    st.metric("Recorded events", len(records))
    st.caption("Records are displayed as stored. This view does not independently verify their hashes.")
    st.dataframe(records, use_container_width=True)
    st.info(
        "Human reviewers must use a separately governed process to assess competence, conflicts, "
        "evidence, dissent, and appeal rights. No approval action is available here."
    )


if __name__ == "__main__":
    main()
