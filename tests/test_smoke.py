"""Smoke tests for the biodata_handbook package."""

from __future__ import annotations

import json
from pathlib import Path

import pytest

import biodata_handbook as bh
from biodata_handbook.dag import CycleError, Task, run_dag
from biodata_handbook.fhir import (
    coding_tuple,
    extract_resource_type,
    patient_reference,
    walk_bundles,
)
from biodata_handbook.manifest import compute_file_sha256, emit_manifest, is_fresh
from biodata_handbook.omop import aggregate_bundles, fhir_to_omop_condition, fhir_to_omop_person
from biodata_handbook.qc import expect_columns, expect_no_phi_keys, expect_unique


FIXTURE_DIR = Path(__file__).resolve().parents[1] / "fixtures" / "synthea-tiny"


def test_version_string() -> None:
    assert isinstance(bh.__version__, str) and bh.__version__


def test_walk_bundles_finds_fixtures() -> None:
    bundles = list(walk_bundles(FIXTURE_DIR))
    assert len(bundles) >= 2
    assert all(b["resourceType"] == "Bundle" for b in bundles)


def test_extract_resource_type() -> None:
    bundles = list(walk_bundles(FIXTURE_DIR))
    patients = extract_resource_type(bundles[0], "Patient")
    assert len(patients) == 1
    assert patients[0]["resourceType"] == "Patient"


def test_patient_reference_and_coding() -> None:
    bundles = list(walk_bundles(FIXTURE_DIR))
    conditions = extract_resource_type(bundles[0], "Condition")
    assert conditions, "fixture must have at least one Condition"
    ref = patient_reference(conditions[0])
    assert ref and ref.startswith("Patient/")
    coding = coding_tuple(conditions[0])
    assert coding is not None
    assert coding[0] == "http://snomed.info/sct"


def test_omop_person_rows_are_deterministic() -> None:
    bundles = list(walk_bundles(FIXTURE_DIR))
    a = fhir_to_omop_person(bundles[0])
    b = fhir_to_omop_person(bundles[0])
    assert a == b
    assert all("person_id" in r for r in a)
    assert all(len(r["person_id"]) == 16 for r in a)


def test_omop_condition_rows() -> None:
    bundles = list(walk_bundles(FIXTURE_DIR))
    rows = fhir_to_omop_condition(bundles[0])
    assert rows
    for r in rows:
        assert r["code_system"] == "http://snomed.info/sct"
        assert r["condition_concept_id"] == 0  # not yet vocabulary-mapped


def test_aggregate_bundles() -> None:
    bundles = list(walk_bundles(FIXTURE_DIR))
    agg = aggregate_bundles(bundles)
    assert "person" in agg
    assert "condition" in agg
    assert len(agg["person"]) == len(bundles)


def test_dag_topo_order() -> None:
    order: list[str] = []

    def make(name: str):
        def fn(**kwargs) -> str:
            order.append(name)
            return name

        return fn

    tasks = [
        Task("a", make("a")),
        Task("b", make("b"), deps=["a"]),
        Task("c", make("c"), deps=["a"]),
        Task("d", make("d"), deps=["b", "c"]),
    ]
    run_dag(tasks)
    assert order.index("a") < order.index("b")
    assert order.index("a") < order.index("c")
    assert order.index("b") < order.index("d")
    assert order.index("c") < order.index("d")


def test_dag_cycle_detected() -> None:
    tasks = [
        Task("a", lambda **kw: None, deps=["b"]),
        Task("b", lambda **kw: None, deps=["a"]),
    ]
    with pytest.raises(CycleError):
        run_dag(tasks)


def test_manifest_round_trip(tmp_path: Path) -> None:
    f = tmp_path / "out.txt"
    f.write_text("hello\n")
    manifest_path = tmp_path / "_manifest.json"

    inputs = {"sample": "tiny"}
    emit_manifest(
        pipeline="test",
        pipeline_version="0.0.1",
        inputs=inputs,
        outputs={"hello": f},
        out_path=manifest_path,
    )
    assert manifest_path.exists()
    blob = json.loads(manifest_path.read_text())
    assert blob["pipeline"] == "test"
    assert blob["outputs"]["hello"]["sha256"] == compute_file_sha256(f)
    assert is_fresh(manifest_path, inputs)
    assert not is_fresh(manifest_path, {"sample": "other"})


def test_qc_detects_missing_columns() -> None:
    failures = expect_columns([{"a": 1, "b": 2}, {"a": 3}], ["a", "b"])
    assert len(failures) == 1
    assert "b" in failures[0].detail


def test_qc_detects_phi_columns() -> None:
    failures = expect_no_phi_keys([{"person_id": "x", "ssn": "y"}], ["ssn"])
    assert len(failures) == 1


def test_qc_detects_duplicate_keys() -> None:
    failures = expect_unique([{"k": 1}, {"k": 2}, {"k": 1}], "k")
    assert len(failures) == 1
