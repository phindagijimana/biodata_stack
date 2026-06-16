"""Pipeline-run manifest emission and freshness checks."""

from __future__ import annotations

import hashlib
import json
import subprocess
from datetime import datetime, timezone
from pathlib import Path
from typing import Any


def compute_file_sha256(path: str | Path, chunk_size: int = 1 << 20) -> str:
    """SHA-256 hex digest of a file, streamed."""
    h = hashlib.sha256()
    with Path(path).open("rb") as fh:
        for chunk in iter(lambda: fh.read(chunk_size), b""):
            h.update(chunk)
    return h.hexdigest()


def _git_sha() -> str:
    try:
        out = subprocess.check_output(
            ["git", "rev-parse", "HEAD"], stderr=subprocess.DEVNULL
        )
        return out.decode().strip()
    except (subprocess.CalledProcessError, FileNotFoundError):
        return "unknown"


def emit_manifest(
    pipeline: str,
    pipeline_version: str,
    inputs: dict[str, Any],
    outputs: dict[str, str | Path],
    out_path: str | Path,
) -> dict[str, Any]:
    """Write a JSON manifest tying inputs to outputs."""
    manifest = {
        "pipeline": pipeline,
        "pipeline_version": pipeline_version,
        "git_sha": _git_sha(),
        "ran_at_utc": datetime.now(timezone.utc).isoformat(timespec="seconds"),
        "inputs": inputs,
        "outputs": {
            name: {
                "path": str(path),
                "sha256": compute_file_sha256(path),
                "size_bytes": Path(path).stat().st_size,
            }
            for name, path in outputs.items()
        },
    }
    out_path = Path(out_path)
    out_path.parent.mkdir(parents=True, exist_ok=True)
    out_path.write_text(json.dumps(manifest, indent=2) + "\n")
    return manifest


def is_fresh(manifest_path: str | Path, current_inputs: dict[str, Any]) -> bool:
    """Return True if the manifest's recorded inputs match ``current_inputs``.

    Useful as the first idempotency check in a pipeline entrypoint.
    """
    path = Path(manifest_path)
    if not path.exists():
        return False
    recorded = json.loads(path.read_text())
    return recorded.get("inputs") == current_inputs
