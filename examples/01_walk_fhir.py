"""Walk a directory of FHIR bundles and print a summary.

Usage: python examples/01_walk_fhir.py fixtures/synthea-tiny
"""

from __future__ import annotations

import sys
from collections import Counter

from biodata_handbook.fhir import extract_resource_type, walk_bundles


def main(directory: str) -> int:
    type_counts: Counter[str] = Counter()
    bundle_count = 0
    for bundle in walk_bundles(directory):
        bundle_count += 1
        for entry in bundle.get("entry", []):
            rt = entry.get("resource", {}).get("resourceType")
            if rt:
                type_counts[rt] += 1

    print(f"bundles: {bundle_count}")
    for rt, n in sorted(type_counts.items()):
        print(f"  {rt}: {n}")

    # Show one Patient from the first bundle, if any
    for bundle in walk_bundles(directory):
        patients = extract_resource_type(bundle, "Patient")
        if patients:
            p = patients[0]
            print(f"\nFirst Patient: id={p.get('id')}, gender={p.get('gender')}, "
                  f"birthDate={p.get('birthDate')}")
            break
    return 0


if __name__ == "__main__":
    if len(sys.argv) != 2:
        print("usage: python examples/01_walk_fhir.py <directory>", file=sys.stderr)
        sys.exit(2)
    sys.exit(main(sys.argv[1]))
