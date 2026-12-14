"""Read-only local dashboard for audit events; paths are confined to a configured directory."""
import json
import os
from pathlib import Path
from iag_core_v1.audit import verify_ledger

def _audit_directory():
    root = Path(os.environ.get("IAG_AUDIT_DIR", "./data/iag-audit")).expanduser().resolve()
    root.mkdir(parents=True, exist_ok=True)
    return root

def _safe_ledger_path(root, filename):
    if not isinstance(filename, str) or not filename or Path(filename).name != filename or filename in {".", ".."}:
        raise ValueError("select a ledger filename from the configured audit directory")
    original = root / filename
    if original.is_symlink():
        raise ValueError("symbolic links are not allowed in the audit directory")
    candidate = original.resolve()
    if candidate.parent != root:
        raise ValueError("ledger path must remain inside the configured audit directory")
    return candidate

def main():
    try:
        import streamlit as st
    except ImportError as exc:
        raise SystemExit("Install the optional Streamlit dependency to use this dashboard.") from exc

    st.set_page_config(page_title="IAG Core v1 — Audit Viewer", layout="wide")
    st.title("IAG Core v1 — Read-only Audit Viewer")
    st.warning("Research prototype only. This page does not authenticate reviewers, approve proposals, interpret law, or authorize actions.")
    root = _audit_directory()
    ledgers = sorted(p.name for p in root.glob("*.jsonl") if p.is_file() and not p.is_symlink())
    if not ledgers:
        st.info(f"No audit ledgers found in configured directory: {root}")
        return
    filename = st.selectbox("Audit ledger", ledgers)
    try:
        path = _safe_ledger_path(root, filename)
        valid, detail = verify_ledger(path)
        if valid:
            st.success(f"Audit chain verification: {detail}")
        else:
            st.error(f"Audit chain verification failed: {detail}")
            return
        records = [json.loads(line) for line in path.read_text(encoding="utf-8").splitlines()]
    except (OSError, ValueError, json.JSONDecodeError) as exc:
        st.error(f"Cannot safely read audit ledger: {exc}")
        return
    st.metric("Recorded events", len(records))
    st.dataframe(records, use_container_width=True)
    st.info("This is a read-only local audit viewer, not an authenticated human-review queue. Reviewer notes recorded by the prototype are self-declared and unverified.")

if __name__ == "__main__":
    main()
