"""Local hash-chained event ledger. Tamper-evident, not tamper-proof."""
import hashlib
import json
from datetime import datetime, timezone
from pathlib import Path

GENESIS = "0" * 64


def canonical_json(value):
    return json.dumps(value, sort_keys=True, separators=(",", ":"), ensure_ascii=False)


def append_event(path, event_type, payload):
    target = Path(path)
    previous = GENESIS
    if target.exists() and target.stat().st_size:
        valid, detail = verify_ledger(target)
        if not valid:
            raise ValueError(f"refusing to append to invalid ledger: {detail}")
        previous = json.loads(target.read_text(encoding="utf-8").splitlines()[-1])["event_hash"]
    record = {
        "timestamp_utc": datetime.now(timezone.utc).isoformat(),
        "event_type": event_type,
        "payload": payload,
        "previous_hash": previous,
    }
    record["event_hash"] = hashlib.sha256(canonical_json(record).encode("utf-8")).hexdigest()
    target.parent.mkdir(parents=True, exist_ok=True)
    with target.open("a", encoding="utf-8") as stream:
        stream.write(canonical_json(record) + "\n")
    return record


def verify_ledger(path):
    target = Path(path)
    if not target.exists():
        return False, "ledger does not exist"
    previous = GENESIS
    try:
        lines = target.read_text(encoding="utf-8").splitlines()
        if not lines:
            return False, "ledger is empty"
        for number, line in enumerate(lines, 1):
            record = json.loads(line)
            supplied = record.pop("event_hash")
            if record.get("previous_hash") != previous:
                return False, f"broken previous-hash link at line {number}"
            expected = hashlib.sha256(canonical_json(record).encode("utf-8")).hexdigest()
            if supplied != expected:
                return False, f"event hash mismatch at line {number}"
            previous = supplied
        return True, f"verified {len(lines)} event(s)"
    except (OSError, ValueError, KeyError, json.JSONDecodeError) as exc:
        return False, f"invalid ledger: {exc}"
