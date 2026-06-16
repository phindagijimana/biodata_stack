"""Synthea FHIR bundles → simplified OMOP-shaped Parquet, with DAG, manifest, idempotency.

Usage:
    python examples/02_synthea_to_omop.py --input fixtures/synthea-tiny --output outputs/synthea-tiny
"""

from __future__ import annotations

import argparse
import csv
import logging
import sys
from pathlib import Path

from biodata_handbook.dag import Task, run_dag
from biodata_handbook.fhir import walk_bundles
from biodata_handbook.manifest import compute_file_sha256, emit_manifest, is_fresh
from biodata_handbook.omop import aggregate_bundles
from biodata_handbook.qc import expect_columns, expect_no_phi_keys, expect_unique


logging.basicConfig(
    level=logging.INFO,
    format="%(levelname)s %(message)s",
)
logger = logging.getLogger("synthea_to_omop")


PERSON_COLS = ["person_id", "gender_concept_id", "year_of_birth", "birth_date",
               "person_source_value"]
CONDITION_COLS = ["person_id", "condition_concept_id", "code_system", "code",
                  "code_display", "onset_date"]
PHI_FORBIDDEN = ["first_name", "last_name", "ssn", "mrn", "email", "phone", "address_line1"]


def write_csv(rows: list[dict], cols: list[str], path: Path) -> None:
    """Write rows to a deterministic CSV at ``path``.

    We use CSV rather than Parquet so the example runs without pyarrow
    installed; the production path would use Parquet.
    """
    path.parent.mkdir(parents=True, exist_ok=True)
    tmp = path.with_suffix(path.suffix + ".tmp")
    with tmp.open("w", newline="") as fh:
        writer = csv.DictWriter(fh, fieldnames=cols)
        writer.writeheader()
        # deterministic ordering so re-runs hash identically
        sorted_rows = sorted(rows, key=lambda r: tuple(str(r.get(c, "")) for c in cols))
        for r in sorted_rows:
            writer.writerow({c: r.get(c, "") for c in cols})
    tmp.replace(path)


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--input", required=True, help="Directory of Synthea FHIR bundles")
    parser.add_argument("--output", required=True, help="Output directory")
    args = parser.parse_args()

    in_dir = Path(args.input)
    out_dir = Path(args.output)
    manifest_path = out_dir / "_manifest.json"

    bundle_files = sorted(in_dir.glob("*.json"))
    bundle_count = len(bundle_files)
    inputs = {"fixture_dir": str(in_dir), "bundle_count": bundle_count}

    if is_fresh(manifest_path, inputs):
        logger.info("step=all status=SKIPPED reason=manifest_matches")
        return 0

    def walk():
        return list(walk_bundles(in_dir))

    def to_omop(walk):
        return aggregate_bundles(walk)

    def validate_person(to_omop):
        rows = to_omop["person"]
        failures = (
            expect_columns(rows, PERSON_COLS)
            + expect_no_phi_keys(rows, PHI_FORBIDDEN)
            + expect_unique(rows, "person_id")
        )
        if failures:
            for f in failures:
                logger.error("dq_fail rule=%s detail=%s", f.rule, f.detail)
            raise SystemExit(1)
        return rows

    def validate_condition(to_omop):
        rows = to_omop["condition"]
        failures = (
            expect_columns(rows, CONDITION_COLS)
            + expect_no_phi_keys(rows, PHI_FORBIDDEN)
        )
        if failures:
            for f in failures:
                logger.error("dq_fail rule=%s detail=%s", f.rule, f.detail)
            raise SystemExit(1)
        return rows

    def write_person(validate_person):
        path = out_dir / "person.csv"
        write_csv(validate_person, PERSON_COLS, path)
        logger.info("step=write rows=%d path=%s", len(validate_person), path)
        return path

    def write_condition(validate_condition):
        path = out_dir / "condition.csv"
        write_csv(validate_condition, CONDITION_COLS, path)
        logger.info("step=write rows=%d path=%s", len(validate_condition), path)
        return path

    def write_manifest(write_person, write_condition):
        manifest = emit_manifest(
            pipeline="synthea_to_omop",
            pipeline_version="0.1.0",
            inputs=inputs,
            outputs={"person": write_person, "condition": write_condition},
            out_path=manifest_path,
        )
        logger.info("step=manifest path=%s sha_person=%s", manifest_path,
                    manifest["outputs"]["person"]["sha256"][:8])
        return manifest

    tasks = [
        Task("walk", walk),
        Task("to_omop", to_omop, deps=["walk"]),
        Task("validate_person", validate_person, deps=["to_omop"]),
        Task("validate_condition", validate_condition, deps=["to_omop"]),
        Task("write_person", write_person, deps=["validate_person"]),
        Task("write_condition", write_condition, deps=["validate_condition"]),
        Task("write_manifest", write_manifest,
             deps=["write_person", "write_condition"]),
    ]
    run_dag(tasks)
    return 0


if __name__ == "__main__":
    sys.exit(main())
