"""Capability 2: the incumbent's dependency graph (specify_cli.core.dependency_graph) in
place of the phase-1b stand-ins: reading a unit's declared dependencies, cycle detection,
and readiness.

Faked for the incumbent: the unit artefact must carry Core's work-package front matter
(`work_package_id`, `title`); the spike's artefacts state only `dependencies`, so a copy with
the two fields added is what the incumbent parses. Readiness ignores the definition's
`satisfied_in`: the incumbent's meaning (approved, done, or cancelled with operator
provenance) is in its code.
"""
from __future__ import annotations

import tempfile
from pathlib import Path
from typing import Any

from specify_cli.core.dependency_graph import dependency_readiness_for_wp, detect_cycles, parse_wp_dependencies


def read_unit(self: Any, path: Path) -> dict[str, Any]:
    text = path.read_text(encoding="utf-8")
    if "work_package_id:" not in text:
        text = text.replace("---\n", f"---\nwork_package_id: {path.stem}\ntitle: {path.stem}\n", 1)
    with tempfile.TemporaryDirectory() as tmp:
        copy = Path(tmp) / path.name
        copy.write_text(text, encoding="utf-8")
        return {"dependencies": parse_wp_dependencies(copy)}


def cycle(graph: dict[str, list[str]]) -> list[str]:
    found = detect_cycles({**{d: [] for deps in graph.values() for d in deps}, **graph})
    return found[0] if found else []


def waiting_on(self: Any, unit: str, view: Any = None) -> list[str]:
    view = view or self.view()
    if not self.definition.dependencies or view.units.get(unit) != self.definition.initial_state:
        return []
    return list(dependency_readiness_for_wp(unit, view.depends_on.get(unit, []), view.units).unsatisfied)


def install() -> None:
    from xb import executor
    from xb.capabilities import Host

    Host.read_unit = read_unit
    executor._cycle = cycle
    executor.Executor.waiting_on = waiting_on
