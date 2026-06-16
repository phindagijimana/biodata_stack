"""Minimal data-quality checks used in worked examples.

These are deliberately tiny. For real biomedical DQ use Great Expectations,
Soda Core, pandera, or the OHDSI DataQualityDashboard.
"""

from __future__ import annotations

from collections.abc import Iterable
from dataclasses import dataclass
from typing import Any


@dataclass
class Failure:
    """A single failed expectation."""

    rule: str
    detail: str


def expect_columns(rows: list[dict[str, Any]], required: Iterable[str]) -> list[Failure]:
    """Every row has every column in ``required``."""
    failures: list[Failure] = []
    for i, row in enumerate(rows):
        missing = sorted(set(required) - set(row))
        if missing:
            failures.append(Failure("expect_columns", f"row {i}: missing {missing}"))
    return failures


def expect_no_phi_keys(rows: list[dict[str, Any]], forbidden: Iterable[str]) -> list[Failure]:
    """No row contains any column in ``forbidden`` (PHI allow-list check)."""
    failures: list[Failure] = []
    for i, row in enumerate(rows):
        present = sorted(set(forbidden) & set(row))
        if present:
            failures.append(
                Failure("expect_no_phi_keys", f"row {i}: contains PHI columns {present}")
            )
    return failures


def expect_unique(rows: list[dict[str, Any]], key: str) -> list[Failure]:
    """``key`` is unique across all rows."""
    seen: dict[Any, int] = {}
    failures: list[Failure] = []
    for i, row in enumerate(rows):
        v = row.get(key)
        if v in seen:
            failures.append(
                Failure("expect_unique", f"duplicate key {key}={v!r} at rows {seen[v]} and {i}")
            )
        else:
            seen[v] = i
    return failures
