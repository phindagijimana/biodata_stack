"""FHIR → simplified OMOP row builders used in worked examples.

These do *not* perform vocabulary mapping; ``concept_id`` columns are left
as 0, mirroring an early OMOP ETL stage before vocabulary join. Real
OMOP ETLs map source codes to OHDSI concept IDs via the ``concept`` and
``concept_relationship`` tables.
"""

from __future__ import annotations

import hashlib
from collections.abc import Iterable
from typing import Any

from biodata_handbook.fhir import coding_tuple, extract_resource_type, patient_reference


_GENDER_TO_CONCEPT = {
    "female": 8532,
    "male": 8507,
}


def _person_id(source_id: str) -> str:
    """Deterministic 16-char hash for ``person_id``.

    Using a content-addressed surrogate makes re-runs idempotent.
    """
    return hashlib.md5(f"synthea|{source_id}".encode()).hexdigest()[:16]


def fhir_to_omop_person(bundle: dict[str, Any]) -> list[dict[str, Any]]:
    """Build OMOP-shaped ``person`` rows from a FHIR Bundle."""
    rows = []
    for patient in extract_resource_type(bundle, "Patient"):
        gender = (patient.get("gender") or "").lower()
        birth_date = patient.get("birthDate", "")
        year = int(birth_date[:4]) if birth_date[:4].isdigit() else None
        rows.append(
            {
                "person_id": _person_id(patient.get("id", "")),
                "gender_concept_id": _GENDER_TO_CONCEPT.get(gender, 0),
                "year_of_birth": year,
                "birth_date": birth_date,
                "person_source_value": patient.get("id"),
            }
        )
    return rows


def fhir_to_omop_condition(bundle: dict[str, Any]) -> list[dict[str, Any]]:
    """Build OMOP-shaped ``condition_occurrence`` rows from a FHIR Bundle."""
    rows = []
    for condition in extract_resource_type(bundle, "Condition"):
        ref = patient_reference(condition) or ""
        source_pid = ref.split("/")[-1] if "/" in ref else ref
        coding = coding_tuple(condition)
        if coding is None:
            continue
        system, code, display = coding
        rows.append(
            {
                "person_id": _person_id(source_pid),
                "condition_concept_id": 0,  # to be mapped in a real ETL
                "code_system": system,
                "code": code,
                "code_display": display,
                "onset_date": (condition.get("onsetDateTime") or "")[:10],
            }
        )
    return rows


def aggregate_bundles(bundles: Iterable[dict[str, Any]]) -> dict[str, list[dict[str, Any]]]:
    """Aggregate OMOP rows across many bundles."""
    person, condition = [], []
    for bundle in bundles:
        person.extend(fhir_to_omop_person(bundle))
        condition.extend(fhir_to_omop_condition(bundle))
    return {"person": person, "condition": condition}
