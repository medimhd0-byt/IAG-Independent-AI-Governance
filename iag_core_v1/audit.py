"""Local JSONL hash-chained ledger with exclusive cross-process writer lock.

This is tamper-evident, not tamper-proof, and is not a production multi-host store.
"""
import hashlib
import json
import os
import time
from datetime import datetime, timezone
from pathlib import Path

GENESIS = "0" * 64

def canonical_json(value):
    return json.dumps(value, sort_keys=True, separators=(",", ":"), ensure_ascii=False)

class LedgerLockTimeout(TimeoutError):
    pass

def _exclusive_lock(lock_path, timeout=5.0):
    deadline = time.monotonic() + timeout
    fd = None
    while fd is None:
        try:
            fd = os.open(str(lock_path), os.O_CREAT | os.O_EXCL | os.O_WRONLY, 0o600)
            os.write(fd, str(os.getpid()).encode("ascii"))
        except FileExistsError:
            if time.monotonic() >= deadline:
                raise LedgerLockTimeout("timed out waiting for audit ledger writer lock")
            time.sleep(0.025)
    return fd

def append_event(path, event_type, payload, *, lock_timeout=5.0):
    target = Path(path)
    target.parent.mkdir(parents=True, exist_ok=True)
    lock_path = target.with_name(target.name + ".lock")
    fd = _exclusive_lock(lock_path, lock_timeout)
    try:
        previous = GENESIS
        if target.exists() and target.stat().st_size:
            valid, detail = verify_ledger(target)
            if not valid:
                raise ValueError(f"refusing to append to invalid ledger: {detail}")
            previous = json.loads(target.read_text(encoding="utf-8").splitlines()[-1])["event_hash"]
        record = {"timestamp_utc": datetime.now(timezone.utc).isoformat(),
                  "event_type": event_type, "payload": payload, "previous_hash": previous}
        record["event_hash"] = hashlib.sha256(canonical_json(record).encode("utf-8")).hexdigest()
        with target.open("a", encoding="utf-8") as stream:
            stream.write(canonical_json(record) + "\n")
            stream.flush()
            os.fsync(stream.fileno())
        return record
    finally:
        os.close(fd)
        try:
            lock_path.unlink()
        except FileNotFoundError:
            pass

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
    except (OSError, ValueError, KeyError, TypeError, json.JSONDecodeError) as exc:
        return False, f"invalid ledger: {exc}"
