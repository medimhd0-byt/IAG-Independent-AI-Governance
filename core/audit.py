"""Hash-chained JSONL audit log for local research.

The chain is tamper-evident, not tamper-proof. A person able to rewrite the
entire file can recompute it; export checkpoints to independently controlled
storage for stronger assurance. This simple implementation is intended for
single-process local experiments, not concurrent production writes.
"""
import hashlib
import json
from pathlib import Path
from typing import Any

from .models import ReviewResult

GENESIS_HASH = "0" * 64


def _canonical_json(value: dict[str, Any]) -> str:
    return json.dumps(value, ensure_ascii=False, sort_keys=True, separators=(",", ":"))


def _record_hash(record: dict[str, Any]) -> str:
    payload = {key: value for key, value in record.items() if key != "record_hash"}
    return hashlib.sha256(_canonical_json(payload).encode("utf-8")).hexdigest()


def verify_audit(path: str = "data/audit.jsonl") -> dict[str, Any]:
    """Verify sequence links and record hashes; report the first invalid line."""
    target = Path(path)
    if not target.exists():
        return {"valid": True, "entries": 0, "error": None}
    previous_hash = GENESIS_HASH
    entries = 0
    with target.open("r", encoding="utf-8") as stream:
        for line_number, line in enumerate(stream, start=1):
            try:
                record = json.loads(line)
            except json.JSONDecodeError:
                return {"valid": False, "entries": entries, "error": f"Invalid JSON on line {line_number}."}
            if not isinstance(record, dict):
                return {"valid": False, "entries": entries, "error": f"Audit record on line {line_number} is not a JSON object."}
            if record.get("previous_hash") != previous_hash:
                return {"valid": False, "entries": entries, "error": f"Broken chain link on line {line_number}."}
            expected = _record_hash(record)
            if record.get("record_hash") != expected:
                return {"valid": False, "entries": entries, "error": f"Hash mismatch on line {line_number}."}
            previous_hash = expected
            entries += 1
    return {"valid": True, "entries": entries, "error": None, "head_hash": previous_hash}


def append_audit(result: ReviewResult, path: str = "data/audit.jsonl") -> Path:
    """Append one hash-linked result after verifying the existing local chain."""
    target = Path(path)
    target.parent.mkdir(parents=True, exist_ok=True)
    verification = verify_audit(str(target))
    if not verification["valid"]:
        raise ValueError(f"Refusing to append to an invalid audit chain: {verification['error']}")
    previous_hash = verification.get("head_hash", GENESIS_HASH)
    record = result.to_dict()
    record["previous_hash"] = previous_hash
    record["record_hash"] = _record_hash(record)
    with target.open("a", encoding="utf-8") as stream:
        stream.write(_canonical_json(record) + "\n")
    return target
