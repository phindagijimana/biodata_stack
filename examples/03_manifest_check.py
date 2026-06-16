"""Demonstrate manifest-based freshness checking.

Usage: python examples/03_manifest_check.py outputs/synthea-tiny
"""

from __future__ import annotations

import json
import sys
from pathlib import Path


def main(out_dir: str) -> int:
    manifest = Path(out_dir) / "_manifest.json"
    if not manifest.exists():
        print(f"no manifest at {manifest}; run example 02 first", file=sys.stderr)
        return 1
    blob = json.loads(manifest.read_text())
    print(f"pipeline:        {blob['pipeline']}@{blob['pipeline_version']}")
    print(f"git_sha:         {blob['git_sha']}")
    print(f"ran_at_utc:      {blob['ran_at_utc']}")
    print(f"inputs:          {blob['inputs']}")
    print("outputs:")
    for name, info in blob["outputs"].items():
        print(f"  {name:12} sha={info['sha256'][:16]}... size={info['size_bytes']}")
    return 0


if __name__ == "__main__":
    if len(sys.argv) != 2:
        print("usage: python examples/03_manifest_check.py <output-dir>", file=sys.stderr)
        sys.exit(2)
    sys.exit(main(sys.argv[1]))
