"""Mutation probes: what does Charter's released pack validator (pack-doctor 0.1.0-rc.7) accept and refuse?

Each probe copies the valid scratch pack, changes one thing, and records the validator's answer.
Usage: probe_contract.py <definitions-dir> <pack-doctor.jar> <work-dir>
"""

from __future__ import annotations

import json
import os
import shutil
import subprocess
import sys
from pathlib import Path
from typing import Any, Callable

import yaml

DEFS, JAR, WORK = Path(sys.argv[1]), Path(sys.argv[2]), Path(sys.argv[3])
SRC = DEFS / "packs" / "crossroads-xdefs"
RESEARCH_MT = "missions/architectural-research/architectural-research.mission-type.yaml"
RESEARCH_LC = "lifecycles/research-inquiry.lifecycle.yaml"
GUARD = "guards/opposed-review-recorded.guard.yaml"


def run(pack: Path) -> tuple[int, list[tuple[str, str]]]:
    env = dict(os.environ, LC_ALL="C.UTF-8")
    proc = subprocess.run(["java", "-jar", str(JAR), "validate", "--pack", str(pack), "--round-trip", "--full"],
                          capture_output=True, text=True, env=env, check=False)
    try:
        report = json.loads(proc.stdout)
    except json.JSONDecodeError:
        return proc.returncode, [("unparsed", proc.stdout[:200] + proc.stderr[-200:])]
    found = []
    for problem in report.get("problems", []):
        for v in problem.get("violations", []) or [{"code": problem.get("code"), "detail": problem.get("detail")}]:
            found.append((str(v.get("code")), str(v.get("detail"))[:210]))
    return proc.returncode, found


def probe(label: str, rel: str, mutate: Callable[[Any], Any]) -> None:
    pack = WORK / "crossroads-xdefs"
    if pack.exists():
        shutil.rmtree(pack)
    shutil.copytree(SRC, pack)
    path = pack / rel
    data = yaml.safe_load(path.read_text())
    mutate(data)
    path.write_text(yaml.safe_dump(data, sort_keys=False))
    code, found = run(pack)
    verdict = "ACCEPTED" if code == 0 else "REFUSED "
    first = f"{found[0][0]}: {found[0][1]}" if found else ""
    print(f"{verdict} {label}\n         {first}")


def step_of(d: Any, sid: str) -> Any:
    return next(s for s in d["steps"] if s["id"] == sid)


def tr(d: Any, frm: str, to: str) -> Any:
    return next(t for t in d["transitions"] if t["from"] == frm and t["to"] == to)


print("baseline:", run(SRC))
print("\n-- mission type: what D8 needs and the closed schema refuses")
probe("P01 mission type names its lifecycle (ADR-0089 d1 work_package_lifecycle)", RESEARCH_MT,
      lambda d: d.update(work_package_lifecycle={"lifecycle": "research-inquiry"}))
probe("P02 step carries transitions (ADR-0050 d8 back-edge)", RESEARCH_MT,
      lambda d: step_of(d, "challenge-findings").update(transitions=[{"to": "investigate", "event": "more_evidence"}]))
probe("P03 step declares work_package_moves (ADR-0089 d4)", RESEARCH_MT,
      lambda d: step_of(d, "investigate").update(work_package_moves=[{"transition": {"from": "proposed", "to": "investigating"}}]))
probe("P04 step declares completes_when (ADR-0089 d5)", RESEARCH_MT,
      lambda d: step_of(d, "investigate").update(completes_when={"work_packages_in": ["challenged"]}))
probe("P05 step declares depends_on (a DAG)", RESEARCH_MT,
      lambda d: step_of(d, "publish-findings").update(depends_on=["challenge-findings"]))
probe("P06 mission type declares a completion condition", RESEARCH_MT,
      lambda d: d.update(completion={"work_units_in": ["accepted", "rejected"]}))
probe("P07 step named 'end' (reserved by ADR-0050 d11)", RESEARCH_MT,
      lambda d: step_of(d, "publish-findings").update(id="end", prompt_path="steps/end.prompt.md"))
print("\n-- lifecycle: what is checked")
probe("P10 state declares its outcome (ADR-0089 d12 favoured direction)", RESEARCH_LC,
      lambda d: d["states"][3].update(outcome="complete"))
probe("P11 state carries on_enter action (ADR-0050 d15)", RESEARCH_LC,
      lambda d: d["states"][1].update(on_enter={"emit": ["InquiryStarted"]}))
probe("P12 transition carries on_transition action", RESEARCH_LC,
      lambda d: tr(d, "challenged", "accepted").update(on_transition={"emit": ["InquiryAccepted"]}))
probe("P13 unreachable state", RESEARCH_LC,
      lambda d: d["states"].append({"id": "parked", "title": "Parked"}))
probe("P14 no terminal state", RESEARCH_LC,
      lambda d: [s.pop("terminal", None) for s in d["states"]])
probe("P15 nondeterminism: two targets for one state and event", RESEARCH_LC,
      lambda d: tr(d, "challenged", "rejected").update(event="sufficient"))
probe("P16 transition out of a terminal state", RESEARCH_LC,
      lambda d: d["transitions"].append({"from": "accepted", "to": "investigating", "event": "reopen"}))
probe("P17 a non-terminal state that can reach no terminal state (liveness)", RESEARCH_LC,
      lambda d: (d["states"].append({"id": "parked", "title": "Parked"}),
                 d["transitions"].append({"from": "investigating", "to": "parked", "event": "park"})))
probe("P18 transition names a guard the pack does not hold", RESEARCH_LC,
      lambda d: tr(d, "investigating", "challenged").update(guard=[{"ref": "no-such-guard"}]))
probe("P19 guard entry config breaks the guard's config_schema (min_opposed: 0)", RESEARCH_LC,
      lambda d: tr(d, "challenged", "accepted")["guard"][0].update(config={"min_opposed": 0}))
probe("P20 cross-pack guard reference foundation::guard:review-ref (pack not in closure)", RESEARCH_LC,
      lambda d: tr(d, "investigating", "challenged").update(guard=[{"ref": "foundation::guard:review-ref"}]))
probe("P21 state id that is not an incumbent lane, with an underscore (already the baseline; here 'in_limbo')", RESEARCH_LC,
      lambda d: (d["states"].insert(1, {"id": "in_limbo", "title": "In limbo"}),
                 d["transitions"].append({"from": "proposed", "to": "in_limbo", "event": "wait"}),
                 d["transitions"].append({"from": "in_limbo", "to": "investigating", "event": "resume"})))
probe("P22 transition with no event (edge without a trigger name)", RESEARCH_LC,
      lambda d: tr(d, "proposed", "investigating").pop("event"))
print("\n-- guard: what is checked")
probe("P30 builtin id outside the closed list (builtin:opposed-review-recorded)", GUARD,
      lambda d: d.update(implemented_by="builtin:opposed-review-recorded"))
probe("P31 implemented_by an asset the pack does not hold", GUARD,
      lambda d: d.update(implemented_by="asset:no-such-asset"))
probe("P32 implemented_by an asset without an executable block", "assets/opposed_review_guard.py.asset.yaml",
      lambda d: d.pop("executable"))
probe("P33 executable runtime outside the allowlist (bash)", "assets/opposed_review_guard.py.asset.yaml",
      lambda d: d["executable"].update(runtime="bash"))
probe("P34 guard declares the facts it needs (inputs)", GUARD,
      lambda d: d.update(inputs=["reviews"]))
