"""Tiny FHIR walking helpers used in worked examples."""

from __future__ import annotations

import json
from collections.abc import Iterator
from pathlib import Path
from typing import Any


def walk_bundles(directory: str | Path) -> Iterator[dict[str, Any]]:
    """Yield each FHIR Bundle JSON document under ``directory``."""
    root = Path(directory)
    for path in sorted(root.glob("*.json")):
        with path.open() as fh:
            doc = json.load(fh)
        if doc.get("resourceType") == "Bundle":
            yield doc


def extract_resource_type(bundle: dict[str, Any], resource_type: str) -> list[dict[str, Any]]:
    """Return all resources of a given type from a Bundle."""
    return [
        entry["resource"]
        for entry in bundle.get("entry", [])
        if entry.get("resource", {}).get("resourceType") == resource_type
    ]


def patient_reference(resource: dict[str, Any]) -> str | None:
    """Extract the Patient reference string (e.g. 'Patient/xyz') from a resource.

    Handles the common case of resources with a ``subject.reference`` field.
    """
    ref = resource.get("subject", {}).get("reference") or resource.get(
        "patient", {}
    ).get("reference")
    if isinstance(ref, str):
        return ref
    return None


def coding_tuple(resource: dict[str, Any], field: str = "code") -> tuple[str, str, str] | None:
    """Return ``(system, code, display)`` of the first coding under ``field``.

    Returns None if the resource has no coding under that field.
    """
    cc = resource.get(field, {})
    codings = cc.get("coding") if isinstance(cc, dict) else None
    if not codings:
        return None
    first = codings[0]
    return (
        first.get("system", ""),
        first.get("code", ""),
        first.get("display", ""),
    )
