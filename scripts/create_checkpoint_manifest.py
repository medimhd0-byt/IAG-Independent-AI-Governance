#!/usr/bin/env python3
"""Create a deterministic SHA-256 checkpoint manifest for tracked repository files."""
from __future__ import annotations

import hashlib
import json
import subprocess
from datetime import datetime, timezone
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
OUTPUT = ROOT / "checkpoint-manifest.json"


def git(*args: str) -> str:
    return subprocess.check_output(["git", *args], cwd=ROOT, text=True).strip()


def main() -> None:
    commit = git("rev-parse", "HEAD")
    branch = git("branch", "--show-current")
    paths = git("ls-files").splitlines()
    entries = []
    for name in sorted(paths):
        path = ROOT / name
        if not path.is_file() or path.is_symlink():
            continue
        digest = hashlib.sha256(path.read_bytes()).hexdigest()
        entries.append({"path": name, "sha256": digest})
    manifest = {
        "schema_version": "1.0",
        "generated_at_utc": datetime.now(timezone.utc).isoformat(),
        "repository": "medimhd0-byt/IAG-Independent-AI-Governance",
        "git_commit": commit,
        "git_branch": branch,
        "tracked_file_count": len(entries),
        "files": entries,
        "limitations": [
            "This manifest hashes tracked working-tree files at the checked-out commit.",
            "A GitHub artifact attestation authenticates workflow provenance; it does not provide an independently administered mirror.",
            "This checkpoint does not prove legal compliance, runtime deployment parity, or absence of omitted untracked external records.",
            "The repository owner and GitHub organization remain trust dependencies."
        ]
    }
    OUTPUT.write_text(json.dumps(manifest, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    print(f"Created {OUTPUT.name} for {commit} ({len(entries)} tracked files)")


if __name__ == "__main__":
    main()
