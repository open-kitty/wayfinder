"""Capability 1 run: scenario (g) with the incumbent's definition record in place.

For each of the three definitions: establish (incumbent reads and freezes the authored
mission-type directory), run part-way, then change the SOURCE directory two ways the
phase-1 stand-in cannot see (a prompt file's text) and can see (the yaml), resume, and show
what each of the two records reports. Then alter the frozen copy and resume again.
"""
from __future__ import annotations

import json
import os
import shutil
import sys
from pathlib import Path

from runtime.next.mission_definition import MissionDefinitionError, load_mission_definition
from scenarios import run as scenarios
from xb.executor import DefinitionRefused

out = Path(sys.argv[1])
shutil.rmtree(out, ignore_errors=True)
pack = out / "mission-types"
shutil.copytree(scenarios.DEFINITIONS / "packs" / "crossroads-xdefs" / "missions", pack)
os.environ["XB_MISSION_TYPES"] = str(pack)
scenarios.RUNS = out / "runs"

for defn in scenarios.ALL:
    scene = scenarios.Scene(f"g2-incumbent-definition-record:{defn}")
    ex = scenarios.establish(scene, defn, scenarios.STRAIGHT[defn])
    founding = next(json.loads(line) for line in scene.record.read_text().splitlines())
    scene.say(f"establishment fact, source: {founding['payload']['source']}")
    frozen_dir = scene.record.with_name("record.mission") / "mission-type"
    scene.say(f"incumbent froze: {sorted(p.relative_to(frozen_dir).as_posix() for p in frozen_dir.rglob('*') if p.is_file())}")
    ex.run(max_ticks=5)
    prompt = sorted((pack / defn / "steps").glob("*.prompt.md"))[0]
    prompt.write_text(prompt.read_text() + "\nA sentence added after establishment.\n")
    again = scenarios.resume(scene, defn, scenarios.STRAIGHT[defn], current_document=scenarios.document(defn))
    scene.say(f"a step PROMPT edited in the source ({prompt.name}): stand-in reports drift: {again.drift is not None}; "
              f"incumbent record reports source_changed: {again.incumbent_record['source_changed']}")
    result = again.run()
    scene.say(f"the run continues on what was recorded: stopped={result['stopped']} outcome={result.get('outcome')!r}")
    (frozen_dir / prompt.relative_to(pack / defn)).write_text("tampered\n")
    try:
        scenarios.resume(scene, defn, scenarios.STRAIGHT[defn])
        scene.say("frozen copy altered: resume ACCEPTED it")
    except DefinitionRefused as refused:
        scene.say(f"frozen copy altered: resume refused by the ADAPTER's check: {refused.reasons[0]}")
    scene.end()

print("\n=== what the incumbent's reader does with definition content beyond the mission type")
extended = out / "extended" / "architectural-research"
shutil.copytree(scenarios.DEFINITIONS / "packs" / "crossroads-xdefs" / "missions" / "architectural-research", extended)
target = extended / "architectural-research.mission-type.yaml"
for key, value in (("work_package_lifecycle", "research-inquiry"), ("progression", "{initial: frame-question}"),
                   ("completion", "{outcome_when_met: published}")):
    target.write_text(target.read_text() + f"\n{key}: {value}\n")
    try:
        load_mission_definition(extended)
        print(f"  + {key}: ACCEPTED")
    except MissionDefinitionError as refused:
        print(f"  + {key}: REFUSED {type(refused).__name__}: {str(refused)[:150]}")
    shutil.copy(scenarios.DEFINITIONS / "packs" / "crossroads-xdefs" / "missions" / "architectural-research" / target.name, target)
