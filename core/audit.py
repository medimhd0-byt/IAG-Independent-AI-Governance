"""Append-only JSON Lines audit output for local experiments."""
import json
from pathlib import Path
from .models import ReviewResult


def append_audit(result: ReviewResult, path: str = "data/audit.jsonl") -> Path:
    target = Path(path)
    target.parent.mkdir(parents=True, exist_ok=True)
    with target.open("a", encoding="utf-8") as stream:
        stream.write(json.dumps(result.to_dict(), ensure_ascii=False) + "\n")
    return target
