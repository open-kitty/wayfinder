"""Phase 1b: this spike's OWN COPIES of the control definition. The supplied files under
../definitions are never edited; each function loads the supplied document, changes the
copy in memory, and returns it with the exact list of changes. Experiment notation, not a
proposal."""
from __future__ import annotations

import json
from pathlib import Path
from typing import Any

from .hosts import DEFINITIONS

OWN = Path(__file__).resolve().parent.parent / "own-definitions"
MOVABLE = ["planned", "claimed", "in_progress", "blocked"]  # states the implement step has a move from


def _control() -> dict[str, Any]:
    return json.loads((DEFINITIONS / "resolved" / "software-delivery.definition.json").read_text(encoding="utf-8"))


def _edge(doc: dict[str, Any], source: str, target: str) -> dict[str, Any]:
    return next(t for t in doc["extension"]["progression"]["transitions"] if t["from"] == source and t["to"] == target)


def control_v2a() -> tuple[dict[str, Any], list[str]]:
    """One step position for the undertaking, plus what the research definition already has:
    a declared back-edge with a `when` over unit states."""
    doc = _control()
    ext = doc["extension"]
    ext["progression"]["transitions"].append({"from": "review", "to": "implement", "event": "changes_requested",
                                              "when": {"any_work_unit_in": MOVABLE}})
    _edge(doc, "review", "accept")["when"] = {"work_units_in": ["approved", "done", "canceled"]}
    ext["steps"]["review"]["completes_when"]["work_units_in"] += ["in_progress", "planned"]
    return doc, [
        "progression.transitions: ADDED {from: review, to: implement, event: changes_requested, "
        f"when: {{any_work_unit_in: {MOVABLE}}}}}",
        "progression.transitions[review -> accept]: ADDED when: {work_units_in: [approved, done, canceled]}",
        "steps.review.completes_when.work_units_in: ADDED in_progress, planned",
    ]


def control_v2a_dependencies(satisfied_in: list[str]) -> tuple[dict[str, Any], list[str]]:
    """v2a plus a declared, executable dependency statement."""
    doc, changes = control_v2a()
    ext = doc["extension"]
    del ext["decomposition"]["dependencies_from"]
    ext["decomposition"]["dependencies"] = {"unit_field": "dependencies", "satisfied_in": satisfied_in}
    for step in ("implement",):
        when = ext["steps"][step]["completes_when"]
        when["work_units_in_or_waiting"] = when.pop("work_units_in")
    ext["steps"]["accept"]["completes_when"]["work_units_in"] += ["planned"]
    _edge(doc, "review", "implement")["when"] = {"any_ready_work_unit_in": MOVABLE}
    _edge(doc, "review", "accept")["when"] = {"work_units_in_or_waiting": ["approved", "done", "canceled"]}
    _edge(doc, "accept", "end")["when"] = {"work_units_in": ["done", "canceled"]}
    ext["progression"]["transitions"].append({"from": "accept", "to": "implement", "event": "next_wave",
                                              "when": {"any_work_unit_in": ["planned"]}})
    return doc, changes + [
        "decomposition.dependencies_from (prose): REMOVED",
        f"decomposition.dependencies: ADDED {{unit_field: dependencies, satisfied_in: {satisfied_in}}}",
        "steps.implement.completes_when: work_units_in RENAMED work_units_in_or_waiting (same states)",
        "steps.accept.completes_when.work_units_in: ADDED planned",
        "progression.transitions[review -> implement].when: any_work_unit_in RENAMED any_ready_work_unit_in",
        "progression.transitions[review -> accept].when: work_units_in RENAMED work_units_in_or_waiting",
        "progression.transitions[accept -> end]: ADDED when: {work_units_in: [done, canceled]}",
        "progression.transitions: ADDED {from: accept, to: implement, event: next_wave, "
        "when: {any_work_unit_in: [planned]}}",
    ]


def control_v2b(satisfied_in: list[str]) -> tuple[dict[str, Any], list[str]]:
    """A per-unit position: two steps share one position of the undertaking and each unit goes
    through them at its own pace. No back-edge, no change to any condition."""
    doc = _control()
    ext = doc["extension"]
    ext["progression"]["unit_paced"] = [["implement", "review"]]
    del ext["decomposition"]["dependencies_from"]
    ext["decomposition"]["dependencies"] = {"unit_field": "dependencies", "satisfied_in": satisfied_in}
    return doc, [
        "progression.unit_paced: ADDED [[implement, review]]",
        "decomposition.dependencies_from (prose): REMOVED",
        f"decomposition.dependencies: ADDED {{unit_field: dependencies, satisfied_in: {satisfied_in}}}",
    ]


def write_all() -> None:
    OWN.mkdir(exist_ok=True)
    for name, (doc, changes) in {
        "software-delivery.v2a": control_v2a(),
        "software-delivery.v2a-dependencies-done": control_v2a_dependencies(["done"]),
        "software-delivery.v2a-dependencies-approved": control_v2a_dependencies(["approved", "done"]),
        "software-delivery.v2b-dependencies-approved": control_v2b(["approved", "done"]),
    }.items():
        (OWN / f"{name}.definition.json").write_text(json.dumps(doc, indent=1) + "\n", encoding="utf-8")
        (OWN / f"{name}.CHANGES.txt").write_text(
            "Own copy of ../definitions/resolved/software-delivery.definition.json. Changes, all in the "
            "extension layer:\n" + "\n".join(f"- {c}" for c in changes) + "\n", encoding="utf-8")
