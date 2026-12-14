"""Tamper-evident local JSONL audit chain for screening outcomes."""
import hashlib
import json
from datetime import datetime, timezone
from pathlib import Path

GENESIS = "0" * 64


def _canonical(payload):
    return json.dumps(payload, sort_keys=True, separators=(",", ":"), ensure_ascii=False)


def append_audit_record(path, result, *, proposal_id=None):
    """Append metadata only; raw proposal text is intentionally not stored."""
    target = Path(path)
    previous_hash = GENESIS
    if target.exists() and target.stat().st_size:
        verified, error = verify_audit(target)
        if not verified:
            raise ValueError(f"refusing to append to invalid audit chain: {error}")
        previous_hash = json.loads(target.read_text(encoding="utf-8").splitlines()[-1])["record_hash"]

    payload = {
        "timestamp_utc": datetime.now(timezone.utc).isoformat(),
        "proposal_id": proposal_id,
        "proposal_fingerprint": result.proposal_fingerprint,
        "status": result.status,
        "rule_set_version": result.rule_set_version,
        "matched_rule_ids": result.matched_rule_ids,
        "reasons": result.reasons,
        "previous_hash": previous_hash,
    }
    payload["record_hash"] = hashlib.sha256(_canonical(payload).encode("utf-8")).hexdigest()
    target.parent.mkdir(parents=True, exist_ok=True)
    with target.open("a", encoding="utf-8") as stream:
        stream.write(_canonical(payload) + "\n")
    return payload


def verify_audit(path):
    """Return (valid, message); detects edits, deletion/reordering, and broken links."""
    target = Path(path)
    if not target.exists():
        return False, "audit file does not exist"
    previous_hash = GENESIS
    try:
        lines = target.read_text(encoding="utf-8").splitlines()
        if not lines:
            return False, "audit file is empty"
        for number, line in enumerate(lines, start=1):
            record = json.loads(line)
            supplied_hash = record.pop("record_hash")
            if record.get("previous_hash") != previous_hash:
                return False, f"broken previous-hash link at line {number}"
            expected_hash = hashlib.sha256(_canonical(record).encode("utf-8")).hexdigest()
            if supplied_hash != expected_hash:
                return False, f"record hash mismatch at line {number}"
            previous_hash = supplied_hash
        return True, f"verified {len(lines)} record(s)"
    except (OSError, ValueError, KeyError, json.JSONDecodeError) as exc:
        return False, f"invalid audit data: {exc}"
