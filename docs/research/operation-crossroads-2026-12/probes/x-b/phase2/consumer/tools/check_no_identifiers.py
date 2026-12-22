"""Fail if the executor's source contains any identifier a definition supplies.

Harvested from every resolved definition document: Mission Type ids; step, substep and
on-demand step ids; roles; lifecycle ids; state names; transition events; guard and asset
ids; artefact keys; unit nouns; progression targets and events; unit and undertaking
outcome ids and meanings; action kinds; capability names.

Matching is on whole tokens, case-insensitively, in code, strings and comments alike. A
token is a maximal run of letters, digits, '_' and '-' (so "append" does not match a
harvested "end", and "completes_when" does not match "complete"). Identifiers containing a
space or a dot are searched as phrases. Substring matching was not used: it would flag
ordinary English inside longer words and say nothing about behaviour.

Usage: python3 tools/check_no_identifiers.py [--definitions DIR] [FILE ...]
Exit 0 when clean, 1 when an identifier is found.
"""
from __future__ import annotations

import json
import re
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent.parent
DEFAULT_DEFINITIONS = HERE.parent / "definitions" / "resolved"
STRICT = [HERE / "xb" / "executor.py"]  # the requirement
ALSO = [HERE / "xb" / "ledger.py", HERE / "xb" / "capabilities.py"]  # reported the same way


def harvest(document: dict) -> dict[str, set[str]]:
    found: dict[str, set[str]] = {}
    add = lambda group, value: found.setdefault(group, set()).add(str(value)) if value else None  # noqa: E731
    contract, ext = document["contract"], document["extension"]
    mt = contract["mission_type"]
    add("mission type id", mt["id"])
    add("mission type id", document.get("id"))
    holders = [mt]
    for group, steps in (("step id", mt.get("steps") or []), ("on-demand step id", mt.get("on_demand_steps") or [])):
        for step in steps:
            add(group, step["id"])
            add("role", step.get("role"))
            holders.append(step)
            for sub in step.get("substeps") or []:
                add("substep id", sub.get("id"))
    for holder in holders:
        for a in (holder.get("expected_output_artifacts") or []) + (holder.get("expected_input_artifacts") or []):
            add("artefact key", a["artifact_key"])
    for lid, lifecycle in (contract.get("lifecycles") or {}).items():
        add("lifecycle id", lid)
        for state in lifecycle["states"]:
            add("state name", state["id"])
        for t in lifecycle["transitions"]:
            add("transition event", t.get("event"))
    for gid in contract.get("guards") or {}:
        add("guard id", gid)
    for g in (contract.get("guards") or {}).values():
        add("guard implementation", g.get("implemented_by", "").partition(":")[2])
    for aid in contract.get("assets") or {}:
        add("asset id", aid)
    add("unit noun", (ext.get("work_unit_lifecycle") or {}).get("unit_noun"))
    for t in (ext.get("progression") or {}).get("transitions") or []:
        add("progression target", t["to"])
        add("progression event", t.get("event"))
    outcomes = ext.get("terminal_outcomes") or {}
    for meaning in (outcomes.get("work_unit") or {}).values():
        add("unit outcome", meaning)
    for o in outcomes.get("undertaking") or []:
        add("undertaking outcome", o["id"])
    for step in (ext.get("steps") or {}).values():
        action = step.get("action") or {}
        add("action kind", action.get("kind"))
        for cap in action.get("needs_capability") or []:
            add("capability name", cap)
    return found


def scan(source: str, identifiers: dict[str, set[str]]) -> list[tuple[int, str, str]]:
    hits = []
    lines = source.splitlines()
    for group, values in sorted(identifiers.items()):
        for value in sorted(values):
            pattern = re.compile(r"(?<![A-Za-z0-9_-])" + re.escape(value) + r"(?![A-Za-z0-9_-])", re.IGNORECASE)
            for number, line in enumerate(lines, start=1):
                if pattern.search(line):
                    hits.append((number, group, value))
    return sorted(hits)


def main(argv: list[str]) -> int:
    definitions = DEFAULT_DEFINITIONS
    if argv[:1] == ["--definitions"]:
        definitions, argv = Path(argv[1]), argv[2:]
    identifiers: dict[str, set[str]] = {}
    for path in sorted(definitions.glob("*.definition.json")):
        for group, values in harvest(json.loads(path.read_text(encoding="utf-8"))).items():
            identifiers.setdefault(group, set()).update(values)
    total = sum(len(v) for v in identifiers.values())
    files = [Path(a) for a in argv] or STRICT + ALSO
    failed = False
    for path in files:
        hits = scan(path.read_text(encoding="utf-8"), identifiers)
        print(f"{path.name}: {len(hits)} hit(s) against {total} harvested identifiers")
        for number, group, value in hits:
            print(f"  line {number}: {group} {value!r}")
        failed = failed or bool(hits)
    return 1 if failed else 0


if __name__ == "__main__":
    raise SystemExit(main(sys.argv[1:]))
