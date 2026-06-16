"""A minimal in-process DAG executor.

For real pipelines, use Snakemake / Nextflow / Dagster / dbt. This module
exists for examples that need to demonstrate the DAG concept without
booting an orchestrator.
"""

from __future__ import annotations

import logging
import time
from collections.abc import Callable
from dataclasses import dataclass, field
from typing import Any


logger = logging.getLogger(__name__)


@dataclass
class Task:
    """A single node in a DAG.

    A task's ``fn`` receives the outputs of the tasks named in ``deps`` as
    keyword arguments and returns a single value used by downstream tasks.
    """

    name: str
    fn: Callable[..., Any]
    deps: list[str] = field(default_factory=list)


class CycleError(RuntimeError):
    """Raised when the DAG has a cycle."""


def _topo_sort(tasks: dict[str, Task]) -> list[str]:
    indegree = {name: 0 for name in tasks}
    for t in tasks.values():
        for d in t.deps:
            if d not in tasks:
                raise KeyError(f"task {t.name!r} depends on unknown task {d!r}")
            indegree[t.name] += 1

    queue = [name for name, n in indegree.items() if n == 0]
    order: list[str] = []
    while queue:
        n = queue.pop(0)
        order.append(n)
        for t in tasks.values():
            if n in t.deps:
                indegree[t.name] -= 1
                if indegree[t.name] == 0:
                    queue.append(t.name)
    if len(order) != len(tasks):
        raise CycleError("DAG contains a cycle")
    return order


def run_dag(tasks: list[Task]) -> dict[str, Any]:
    """Run a DAG sequentially in topological order, returning per-task results."""
    task_map = {t.name: t for t in tasks}
    order = _topo_sort(task_map)

    results: dict[str, Any] = {}
    for name in order:
        t = task_map[name]
        kwargs = {d: results[d] for d in t.deps}
        start = time.perf_counter()
        result = t.fn(**kwargs)
        elapsed_ms = int(1000 * (time.perf_counter() - start))
        logger.info("step=%s status=ok dt_ms=%d", name, elapsed_ms)
        results[name] = result
    return results
