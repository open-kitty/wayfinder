"""Build the Operation Crossroads experiment inputs under ../definitions.

Three undertaking definitions, each in two layers:

* the contract-valid layer: files of one scratch Charter pack (``packs/crossroads-xdefs``), in the pack
  format Charter publishes at contract-packs 0.1.0-rc.4 (mission type, lifecycle, guard, asset);
* the extension layer: ``extensions/<id>.d8-extension.yaml``, everything Keystone D8 needs a definition to
  say that the pack format cannot carry today.

``resolved/<id>.definition.json`` joins both layers into the one document an executor experiment reads.

Experiment inputs only. Not proposed artefacts. Reads the Open Packs checkout, writes only under the
definitions directory given as argv[1].
"""

from __future__ import annotations

import json
import sys
from pathlib import Path
from typing import Any

import yaml

OUT = Path(sys.argv[1]).resolve()
OPEN_PACKS = Path("/home/user/open-kitty/open-packs")
OPEN_PACKS_REV = "d62f6a7"
PACK = OUT / "packs" / "crossroads-xdefs"
EXT = OUT / "extensions"
RESOLVED = OUT / "resolved"


def dump(path: Path, data: Any) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(yaml.safe_dump(data, sort_keys=False, allow_unicode=True, width=110), encoding="utf-8")


def text(path: Path, body: str) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(body, encoding="utf-8")


def step(sid: str, title: str, description: str, role: str | None = None, *, inputs: list[tuple[str, str]] = (),
         outputs: list[tuple[str, str, str]] = ()) -> dict[str, Any]:
    s: dict[str, Any] = {"id": sid, "title": title, "description": description}
    if role:
        s["role"] = role
    s["prompt_path"] = f"steps/{sid}.prompt.md"
    if inputs:
        s["expected_input_artifacts"] = [
            {"artifact_key": k, "path_pattern": p, "blocking": True} for k, p in inputs]
    if outputs:
        s["expected_output_artifacts"] = [
            {"artifact_key": k, "artifact_class": c, "path_pattern": p, "blocking": True} for k, c, p in outputs]
    return s


def write_mission_type(mt: dict[str, Any]) -> None:
    base = PACK / "missions" / mt["id"]
    dump(base / f"{mt['id']}.mission-type.yaml", mt)
    for s in mt["steps"] + mt.get("on_demand_steps", []):
        if "prompt_path" in s:
            text(base / s["prompt_path"],
                 f"# {s['title']}\n\n{s.get('description', s['title'])}\n\n"
                 "Experiment stub (Operation Crossroads). The executor experiments do not read this prompt.\n")


# ---------------------------------------------------------------------------------------------------- pack
dump(PACK / "pack.yaml", {
    "schema_version": "1.0",
    "pack_id": "01MAC0CR0SSR0ADSXDEFS00001",
    "pack_version": "0.0.1",
    "name": "crossroads-xdefs",
    "pack_level": "project",
})
text(PACK / "README.md",
     "# crossroads-xdefs\n\nScratch pack holding the Operation Crossroads experiment definitions. "
     "Not for publication.\n")

# ------------------------------------------------------------------------- 1. software-delivery (control)
shipped = yaml.safe_load((OPEN_PACKS / "packs/foundation/missions/software-dev/software-dev.mission-type.yaml").read_text())


def trim_step(s: dict[str, Any]) -> dict[str, Any]:
    """The shipped step without what would need the foundation pack in this pack's closure."""
    out = {k: v for k, v in s.items() if k not in ("guidelines_path", "substeps")}
    subs = []
    for sub in s.get("substeps", []):
        subs.append({k: v for k, v in sub.items() if k != "delegates_to"})  # candidates live in foundation
    if subs:
        out["substeps"] = subs
    for key in ("expected_output_artifacts",):
        if key in out:
            out[key] = [{k: v for k, v in a.items() if k != "template_path"} for a in out[key]]
    return out


control = {
    "schema_version": "1.0",
    "id": "software-delivery",
    "title": "Software delivery (control)",
    "description": "The shipped software-dev shape, as the control of the Crossroads executor experiments.",
    "requires_substantive_spec": True,
    "path_conventions": shipped["path_conventions"],
    "expected_output_artifacts": [{k: v for k, v in a.items() if k != "template_path"}
                                  for a in shipped["expected_output_artifacts"]],
    "steps": [trim_step(s) for s in shipped["steps"]],
    "on_demand_steps": [trim_step(s) for s in shipped["on_demand_steps"]],
}
write_mission_type(control)
for src in sorted((OPEN_PACKS / "packs/foundation/guards").glob("*.guard.yaml")):
    text(PACK / "guards" / src.name, src.read_text())
text(PACK / "lifecycles" / "work-package.lifecycle.yaml",
     (OPEN_PACKS / "packs/foundation/lifecycles/work-package.lifecycle.yaml").read_text())

control_ext = {
    "x_schema": "crossroads-d8-extension/0",
    "extends": "mission_type:software-delivery",
    "note": "Everything below is OUTSIDE Charter's published contract at contract-packs 0.1.0-rc.4.",
    "work_unit_lifecycle": {
        "standing": "ADR-0089 decision 1 (accepted, not built): work_package_lifecycle",
        "unit_noun": "work package",
        "lifecycle": "work-package",
    },
    "decomposition": {
        "standing": "no Charter decision",
        "created_by_step": "tasks",
        "one_unit_per": {"artifact_key": "output.tasks.per_wp", "path_pattern": "tasks/WP*.md"},
        "dependencies_from": "unit front matter key 'dependencies' (a list of unit ids)",
        "initial_state_recorded_by": "tasks-finalize",
    },
    "progression": {
        "standing": "ADR-0050 decisions 8-11 (accepted, not built); list order alone is contract-valid",
        "initial": "discovery",
        "transitions": [
            {"from": "discovery", "to": "specify"},
            {"from": "specify", "to": "plan"},
            {"from": "plan", "to": "tasks"},
            {"from": "tasks", "to": "analyze"},
            {"from": "analyze", "to": "implement"},
            {"from": "implement", "to": "review"},
            {"from": "review", "to": "accept"},
            {"from": "accept", "to": "end", "event": "accepted"},
        ],
    },
    "steps": {
        "implement": {
            "standing": "ADR-0089 decisions 4 and 5 (accepted, not built)",
            "work_unit_moves": [
                {"from": "planned", "to": "claimed"}, {"from": "claimed", "to": "in_progress"},
                {"from": "blocked", "to": "in_progress"}, {"from": "in_progress", "to": "for_review"},
            ],
            "completes_when": {"work_units_in": ["for_review", "in_review", "approved", "done", "canceled"]},
            "action": {"standing": "no Charter decision", "kind": "agent-prompt", "per": "work_unit",
                       "needs_capability": ["isolated-workspace"]},
        },
        "review": {
            "standing": "ADR-0089 decisions 4 and 5 (accepted, not built)",
            "work_unit_moves": [
                {"from": "for_review", "to": "in_review"}, {"from": "in_review", "to": "approved"},
                {"from": "in_review", "to": "in_progress"}, {"from": "in_review", "to": "planned"},
            ],
            "completes_when": {"work_units_in": ["approved", "done", "canceled"]},
            "action": {"standing": "no Charter decision", "kind": "agent-prompt", "per": "work_unit"},
        },
        "accept": {
            "work_unit_moves": [{"from": "approved", "to": "done"}],
            "completes_when": {"work_units_in": ["done", "canceled"]},
            "action": {"standing": "no Charter decision", "kind": "agent-prompt", "per": "mission",
                       "needs_capability": ["consolidation"]},
        },
    },
    "terminal_outcomes": {
        "standing": "ADR-0089 decision 12, favoured direction; field and vocabulary await a ruling",
        "work_unit": {"done": "complete", "canceled": "abandoned"},
        "undertaking": [
            {"id": "merged", "meaning": "the accepted contribution is consolidated into the target line"},
            {"id": "cancelled", "meaning": "abandoned before acceptance"},
        ],
    },
    "completion": {
        "standing": "no Charter decision beyond blocking expected outputs (ADR-0050 decision 13)",
        "all_of": [
            {"work_units_in": ["done", "canceled"]},
            {"at_least_one_work_unit_in": ["done"]},
            {"step_reached": "end"},
        ],
        "outcome_when_met": "merged",
    },
}

# ------------------------------------------------------------------------------ 2. architectural-research
research = {
    "schema_version": "1.0",
    "id": "architectural-research",
    "title": "Architectural research",
    "description": "Frame a question, investigate it, challenge the findings and publish them once they hold.",
    "path_conventions": {"workspace": "research/", "deliverables": "research/findings/"},
    "expected_output_artifacts": [
        {"artifact_key": "output.findings.published", "artifact_class": "output",
         "path_pattern": "research/findings/README.md", "blocking": True},
    ],
    "steps": [
        step("frame-question", "Frame the question",
             "State the question, what would answer it, and the lines of inquiry to open.", "researcher",
             outputs=[("input.question.framed", "input", "research/question.md"),
                      ("output.inquiries.per_line", "output", "research/inquiries/*.md")]),
        step("investigate", "Investigate",
             "Gather evidence for each open line of inquiry and record what it shows, with sources.", "researcher",
             inputs=[("input.question.framed", "research/question.md")],
             outputs=[("evidence.inquiry.notes", "evidence", "research/evidence/*.md")]),
        step("challenge-findings", "Challenge the findings",
             "An opposed reviewer attacks each finding; each line is sent back, accepted or rejected.", "reviewer",
             inputs=[("evidence.inquiry.notes", "research/evidence/*.md")],
             outputs=[("evidence.challenge.reviews", "evidence", "research/challenges/*/*.review.md")]),
        step("publish-findings", "Publish the findings",
             "Write up what held and what did not, with the uncertainty that remains.", "researcher",
             inputs=[("evidence.challenge.reviews", "research/challenges/*/*.review.md")],
             outputs=[("output.findings.published", "output", "research/findings/README.md")]),
    ],
}
write_mission_type(research)
dump(PACK / "lifecycles" / "research-inquiry.lifecycle.yaml", {
    "schema_version": "1.0",
    "id": "research-inquiry",
    "title": "Research line of inquiry",
    "description": "The states a line of inquiry moves through: it is investigated, challenged, and sent back "
                   "for more evidence until it is accepted or rejected.",
    "initial": "proposed",
    "states": [
        {"id": "proposed", "title": "Proposed"},
        {"id": "investigating", "title": "Investigating", "description": "Evidence is being gathered."},
        {"id": "challenged", "title": "Challenged", "description": "An opposed reviewer is attacking the finding."},
        {"id": "accepted", "title": "Accepted", "description": "The finding survived challenge.", "terminal": True},
        {"id": "rejected", "title": "Rejected", "description": "Refuted, or out of scope.", "terminal": True},
    ],
    "transitions": [
        {"from": "proposed", "to": "investigating", "event": "start"},
        {"from": "proposed", "to": "rejected", "event": "out_of_scope"},
        {"from": "investigating", "to": "challenged", "event": "submit",
         "guard": [{"ref": "evidence-cited"}]},
        {"from": "challenged", "to": "investigating", "event": "more_evidence"},
        {"from": "challenged", "to": "accepted", "event": "sufficient",
         "guard": [{"ref": "opposed-review-recorded", "config": {"min_opposed": 1}}]},
        {"from": "challenged", "to": "rejected", "event": "refuted",
         "guard": [{"ref": "opposed-review-recorded", "config": {"min_opposed": 1}}]},
    ],
})
dump(PACK / "guards" / "opposed-review-recorded.guard.yaml", {
    "schema_version": "1.0",
    "id": "opposed-review-recorded",
    "title": "At least one opposed review is recorded",
    "description": "A line of inquiry leaves challenge only when a reviewer who argued against the finding has "
                   "recorded a review of it.",
    "interface": "guard/1",
    "implemented_by": "asset:opposed-review-guard",
    "config_schema": {
        "type": "object", "additionalProperties": False,
        "properties": {"min_opposed": {"type": "integer", "minimum": 1}},
    },
    "limits": {"timeout_seconds": 30},
})
dump(PACK / "guards" / "evidence-cited.guard.yaml", {
    "schema_version": "1.0",
    "id": "evidence-cited",
    "title": "The evidence cites its sources",
    "description": "A line of inquiry goes to challenge only when its evidence note names at least one source.",
    "interface": "guard/1",
    "implemented_by": "asset:evidence-cited-guard",
    "limits": {"timeout_seconds": 30},
})

GUARD_HEADER = '''"""guard/1 implementation (Charter ADR-0054 decision 4): one JSON object on stdin; exit 0 pass,
1 fail, 2 could not evaluate; {verdict, findings} on stdout.

The stdin key names are this experiment's reading of the ADR's prose list; the published contract
does not name them (a contract gap, see ../../../../README.md).
"""
import json
import sys
from pathlib import Path


def finish(code: int, message: str) -> None:
    verdict = {0: "pass", 1: "fail", 2: "indeterminate"}[code]
    print(json.dumps({"verdict": verdict, "findings": [{"message": message}]}))
    raise SystemExit(code)


try:
    request = json.load(sys.stdin)
    root = Path(request["repository_root"])
    unit = request["work_unit_id"]
    config = request.get("config") or {}
except Exception as error:  # noqa: BLE001 - any unreadable request is "could not evaluate"
    finish(2, f"unreadable guard/1 request: {error}")
'''
text(PACK / "assets" / "opposed_review_guard.py", GUARD_HEADER + '''
reviews = sorted((root / "research" / "challenges" / unit).glob("*.review.md"))
opposed = [p for p in reviews if "stance: opposed" in p.read_text(encoding="utf-8")]
needed = int(config.get("min_opposed", 1))
if len(opposed) >= needed:
    finish(0, f"{len(opposed)} opposed review(s) recorded for {unit}")
finish(1, f"{len(opposed)} opposed review(s) recorded for {unit}; {needed} needed")
''')
dump(PACK / "assets" / "opposed_review_guard.py.asset.yaml", {
    "id": "opposed-review-guard", "mime": "text/x-python", "path": "opposed_review_guard.py",
    "title": "Opposed review recorded (guard/1)",
    "executable": {"runtime": "python", "min_version": "3.11", "entry": "opposed_review_guard.py"},
})
text(PACK / "assets" / "evidence_cited_guard.py", GUARD_HEADER + '''
note = root / "research" / "evidence" / f"{unit}.md"
if not note.is_file():
    finish(1, f"no evidence note for {unit}")
if "source:" in note.read_text(encoding="utf-8"):
    finish(0, f"evidence note for {unit} cites a source")
finish(1, f"evidence note for {unit} cites no source")
''')
dump(PACK / "assets" / "evidence_cited_guard.py.asset.yaml", {
    "id": "evidence-cited-guard", "mime": "text/x-python", "path": "evidence_cited_guard.py",
    "title": "Evidence cites a source (guard/1)",
    "executable": {"runtime": "python", "min_version": "3.11", "entry": "evidence_cited_guard.py"},
})

research_ext = {
    "x_schema": "crossroads-d8-extension/0",
    "extends": "mission_type:architectural-research",
    "note": "Everything below is OUTSIDE Charter's published contract at contract-packs 0.1.0-rc.4.",
    "work_unit_lifecycle": {
        "standing": "ADR-0089 decision 1 (accepted, not built): work_package_lifecycle",
        "unit_noun": "line of inquiry",
        "lifecycle": "research-inquiry",
    },
    "decomposition": {
        "standing": "no Charter decision",
        "created_by_step": "frame-question",
        "one_unit_per": {"artifact_key": "output.inquiries.per_line", "path_pattern": "research/inquiries/*.md"},
        "units_may_be_added_by_steps": ["challenge-findings"],
    },
    "progression": {
        "standing": "ADR-0050 decisions 8-11 (accepted, not built); the back-edge and the branch cannot be "
                    "written in the pack format, whose only order is the list order",
        "initial": "frame-question",
        "transitions": [
            {"from": "frame-question", "to": "investigate"},
            {"from": "investigate", "to": "challenge-findings"},
            {"from": "challenge-findings", "to": "investigate", "event": "more_evidence",
             "when": {"any_work_unit_in": ["proposed", "investigating"]}},
            {"from": "challenge-findings", "to": "publish-findings", "event": "sufficient",
             "when": {"work_units_in": ["accepted", "rejected"]}},
            {"from": "publish-findings", "to": "end", "event": "published"},
        ],
    },
    "steps": {
        "investigate": {
            "standing": "ADR-0089 decisions 4 and 5 (accepted, not built)",
            "work_unit_moves": [{"from": "proposed", "to": "investigating"},
                                {"from": "proposed", "to": "rejected"},
                                {"from": "investigating", "to": "challenged"}],
            "completes_when": {"work_units_in": ["challenged", "accepted", "rejected"]},
            "action": {"standing": "no Charter decision", "kind": "agent-prompt", "per": "work_unit"},
        },
        "challenge-findings": {
            "standing": "ADR-0089 decisions 4 and 5 (accepted, not built)",
            "work_unit_moves": [{"from": "challenged", "to": "investigating"},
                                {"from": "challenged", "to": "accepted"},
                                {"from": "challenged", "to": "rejected"}],
            "completes_when": {"work_units_in": ["investigating", "accepted", "rejected"]},
            "action": {"standing": "no Charter decision", "kind": "agent-prompt", "per": "work_unit",
                       "performer_must_differ_from_step": "investigate"},
        },
        "publish-findings": {
            "action": {"standing": "no Charter decision", "kind": "agent-prompt", "per": "mission"},
        },
    },
    "terminal_outcomes": {
        "standing": "ADR-0089 decision 12, favoured direction; field and vocabulary await a ruling",
        "work_unit": {"accepted": "complete", "rejected": "complete-negative"},
        "undertaking": [
            {"id": "published", "meaning": "the findings, held and refuted, are published"},
            {"id": "inconclusive", "meaning": "closed without an answer; what was learnt is recorded"},
        ],
    },
    "completion": {
        "standing": "no Charter decision beyond blocking expected outputs (ADR-0050 decision 13)",
        "all_of": [
            {"work_units_in": ["accepted", "rejected"]},
            {"artifact_present": "output.findings.published"},
            {"step_reached": "end"},
        ],
        "outcome_when_met": "published",
        "note": "A research undertaking whose every line is rejected still completes as published: a refuted "
                "hypothesis is a finding. No work unit is required to be accepted.",
    },
}

# ---------------------------------------------------------------------------------------- 3. retirement
retirement = {
    "schema_version": "1.0",
    "id": "retirement",
    "title": "Retirement of a liability",
    "description": "Inventory a liability-producing mechanism, characterise the guarantees it carries, remove "
                   "it and qualify that it is gone.",
    "path_conventions": {"workspace": "retirement/", "tests": "tests/"},
    "expected_output_artifacts": [
        {"artifact_key": "evidence.absence.report", "artifact_class": "evidence",
         "path_pattern": "retirement/absence-report.md", "blocking": True},
    ],
    "steps": [
        step("inventory", "Inventory the liability",
             "List every place the mechanism lives and every party that relies on it.", "researcher",
             outputs=[("output.liabilities.per_item", "output", "retirement/liabilities/*.md")]),
        step("characterise-guarantees", "Characterise the guarantees",
             "For each liability, state the guarantees it carries and which of them must outlive it.", "architect",
             inputs=[("output.liabilities.per_item", "retirement/liabilities/*.md")],
             outputs=[("evidence.guarantees.register", "evidence", "retirement/guarantees.md")]),
        step("remove", "Remove",
             "Remove each liability, keeping the guarantees that must outlive it.", "implementer",
             inputs=[("evidence.guarantees.register", "retirement/guarantees.md")]),
        step("qualify-absence", "Qualify the absence",
             "Demonstrate that each liability is gone and that the kept guarantees still hold.", "reviewer",
             inputs=[("evidence.guarantees.register", "retirement/guarantees.md")],
             outputs=[("evidence.absence.report", "evidence", "retirement/absence-report.md")]),
    ],
}
write_mission_type(retirement)
dump(PACK / "lifecycles" / "liability.lifecycle.yaml", {
    "schema_version": "1.0",
    "id": "liability",
    "title": "Liability under retirement",
    "description": "A liability is identified, its guarantees are characterised, and it is then removed and its "
                   "absence verified, or deliberately retained with a recorded reason.",
    "initial": "identified",
    "states": [
        {"id": "identified", "title": "Identified"},
        {"id": "characterised", "title": "Characterised",
         "description": "Its guarantees are stated, each kept or dropped."},
        {"id": "removed", "title": "Removed", "description": "Removed; its absence is not yet demonstrated."},
        {"id": "absent", "title": "Absent", "description": "Its absence is demonstrated.", "terminal": True},
        {"id": "retained", "title": "Retained", "description": "Kept on purpose, with a reason.", "terminal": True},
    ],
    "transitions": [
        {"from": "identified", "to": "characterised", "event": "characterise"},
        {"from": "characterised", "to": "removed", "event": "remove",
         "guard": [{"ref": "kept-guarantees-covered"}]},
        {"from": "characterised", "to": "retained", "event": "retain"},
        {"from": "removed", "to": "absent", "event": "verify_absent",
         "guard": [{"ref": "absence-demonstrated"}]},
        {"from": "removed", "to": "characterised", "event": "residue_found"},
    ],
})
dump(PACK / "guards" / "absence-demonstrated.guard.yaml", {
    "schema_version": "1.0",
    "id": "absence-demonstrated",
    "title": "The liability's absence is demonstrated",
    "description": "The liability's recorded probe finds nothing: every pattern its file names matches no file "
                   "under the roots it names.",
    "interface": "guard/1",
    "implemented_by": "asset:absence-probe-guard",
    "limits": {"timeout_seconds": 120},
})
dump(PACK / "guards" / "kept-guarantees-covered.guard.yaml", {
    "schema_version": "1.0",
    "id": "kept-guarantees-covered",
    "title": "Every kept guarantee names its check",
    "description": "A liability is removed only when each guarantee marked keep in its file names the check that "
                   "will hold it once the liability is gone.",
    "interface": "guard/1",
    "implemented_by": "asset:kept-guarantees-guard",
    "limits": {"timeout_seconds": 30},
})
text(PACK / "assets" / "absence_probe_guard.py", GUARD_HEADER + '''
item = root / "retirement" / "liabilities" / f"{unit}.md"
if not item.is_file():
    finish(2, f"no liability file for {unit}")
patterns = [line.split(":", 1)[1].strip() for line in item.read_text(encoding="utf-8").splitlines()
            if line.startswith("absent-pattern:")]
if not patterns:
    finish(2, f"{unit} names no absent-pattern, so absence cannot be demonstrated")
found = []
for path in sorted(root.rglob("*")):
    if path.is_file() and "retirement" not in path.relative_to(root).parts:
        body = path.read_text(encoding="utf-8", errors="replace")
        found += [f"{path.relative_to(root)}: {p}" for p in patterns if p in body]
if found:
    finish(1, f"{unit} is still present: {found[:5]}")
finish(0, f"{unit}: none of {len(patterns)} pattern(s) found")
''')
dump(PACK / "assets" / "absence_probe_guard.py.asset.yaml", {
    "id": "absence-probe-guard", "mime": "text/x-python", "path": "absence_probe_guard.py",
    "title": "Absence probe (guard/1)",
    "executable": {"runtime": "python", "min_version": "3.11", "entry": "absence_probe_guard.py"},
})
text(PACK / "assets" / "kept_guarantees_guard.py", GUARD_HEADER + '''
item = root / "retirement" / "liabilities" / f"{unit}.md"
if not item.is_file():
    finish(2, f"no liability file for {unit}")
lines = [line for line in item.read_text(encoding="utf-8").splitlines() if line.startswith("guarantee:")]
uncovered = [line for line in lines if "keep" in line and "check=" not in line]
if uncovered:
    finish(1, f"{unit}: kept guarantee(s) without a check: {uncovered[:3]}")
finish(0, f"{unit}: {len(lines)} guarantee(s) characterised")
''')
dump(PACK / "assets" / "kept_guarantees_guard.py.asset.yaml", {
    "id": "kept-guarantees-guard", "mime": "text/x-python", "path": "kept_guarantees_guard.py",
    "title": "Kept guarantees name their check (guard/1)",
    "executable": {"runtime": "python", "min_version": "3.11", "entry": "kept_guarantees_guard.py"},
})

retirement_ext = {
    "x_schema": "crossroads-d8-extension/0",
    "extends": "mission_type:retirement",
    "note": "Everything below is OUTSIDE Charter's published contract at contract-packs 0.1.0-rc.4.",
    "work_unit_lifecycle": {
        "standing": "ADR-0089 decision 1 (accepted, not built): work_package_lifecycle",
        "unit_noun": "liability",
        "lifecycle": "liability",
    },
    "decomposition": {
        "standing": "no Charter decision",
        "created_by_step": "inventory",
        "one_unit_per": {"artifact_key": "output.liabilities.per_item", "path_pattern": "retirement/liabilities/*.md"},
        "units_may_be_added_by_steps": ["characterise-guarantees", "qualify-absence"],
    },
    "progression": {
        "standing": "ADR-0050 decisions 8-11 (accepted, not built)",
        "initial": "inventory",
        "transitions": [
            {"from": "inventory", "to": "characterise-guarantees"},
            {"from": "characterise-guarantees", "to": "remove"},
            {"from": "remove", "to": "qualify-absence"},
            {"from": "qualify-absence", "to": "characterise-guarantees", "event": "residue_found",
             "when": {"any_work_unit_in": ["identified", "characterised"]}},
            {"from": "qualify-absence", "to": "end", "event": "absence_qualified",
             "when": {"work_units_in": ["absent", "retained"]}},
        ],
    },
    "steps": {
        "characterise-guarantees": {
            "standing": "ADR-0089 decisions 4 and 5 (accepted, not built)",
            "work_unit_moves": [{"from": "identified", "to": "characterised"},
                                {"from": "characterised", "to": "retained"}],
            "completes_when": {"work_units_in": ["characterised", "retained", "removed", "absent"]},
            "action": {"standing": "no Charter decision", "kind": "agent-prompt", "per": "work_unit"},
        },
        "remove": {
            "standing": "ADR-0089 decisions 4 and 5 (accepted, not built)",
            "work_unit_moves": [{"from": "characterised", "to": "removed"}],
            "completes_when": {"work_units_in": ["removed", "retained", "absent"]},
            "action": {"standing": "no Charter decision", "kind": "agent-prompt", "per": "work_unit",
                       "needs_capability": ["isolated-workspace"]},
        },
        "qualify-absence": {
            "standing": "ADR-0089 decisions 4 and 5 (accepted, not built)",
            "work_unit_moves": [{"from": "removed", "to": "absent"},
                                {"from": "removed", "to": "characterised"}],
            "completes_when": {"work_units_in": ["absent", "retained", "characterised"]},
            "action": {"standing": "no Charter decision", "kind": "deterministic", "per": "work_unit",
                       "runs": "guard:absence-demonstrated"},
        },
    },
    "terminal_outcomes": {
        "standing": "ADR-0089 decision 12, favoured direction; field and vocabulary await a ruling",
        "work_unit": {"absent": "complete", "retained": "abandoned-with-reason"},
        "undertaking": [
            {"id": "liability-absent", "meaning": "every inventoried liability is demonstrably gone"},
            {"id": "partly-retained", "meaning": "the rest is gone; some liabilities are kept, each with a reason"},
            {"id": "abandoned", "meaning": "closed before the absence was qualified"},
        ],
    },
    "completion": {
        "standing": "no Charter decision beyond blocking expected outputs (ADR-0050 decision 13)",
        "all_of": [
            {"work_units_in": ["absent", "retained"]},
            {"artifact_present": "evidence.absence.report"},
            {"guards_hold_now": [{"ref": "absence-demonstrated", "for_work_units_in": ["absent"]}]},
            {"step_reached": "end"},
        ],
        "outcome_when_met": {"if_any_work_unit_in": {"retained": "partly-retained"}, "otherwise": "liability-absent"},
        "note": "Fulfilment is the absence of something, re-checked at completion, not the presence of a "
                "contribution. Nothing is merged by this definition; where the removal is a change to a "
                "repository, landing it is the arrangement's business, not a state of this lifecycle.",
    },
}

# The graph documents the pack format requires: every step is an action node its mission type `requires`.
_types = (control, research, retirement)
dump(PACK / "mission_type.graph.yaml", {
    "schema_version": "1.0", "generated_at": "STATIC", "generated_by": "crossroads-build",
    "nodes": [{"urn": f"mission_type:{m['id']}", "kind": "mission_type", "label": m["title"]} for m in _types],
    "edges": [{"source": f"mission_type:{m['id']}", "target": f"action:{m['id']}/{s['id']}", "relation": "requires"}
              for m in _types for s in m["steps"] + m.get("on_demand_steps", [])],
})
dump(PACK / "action.graph.yaml", {
    "schema_version": "1.0", "generated_at": "STATIC", "generated_by": "crossroads-build",
    "nodes": [{"urn": f"action:{m['id']}/{s['id']}", "kind": "action", "label": s["id"]}
              for m in _types for s in m["steps"] + m.get("on_demand_steps", [])],
    "edges": [],
})

for name, ext in (("software-delivery", control_ext), ("architectural-research", research_ext),
                  ("retirement", retirement_ext)):
    dump(EXT / f"{name}.d8-extension.yaml", ext)

# ----------------------------------------------------------------------------- resolved, one per definition
for name, ext in (("software-delivery", control_ext), ("architectural-research", research_ext),
                  ("retirement", retirement_ext)):
    mission_type = yaml.safe_load((PACK / "missions" / name / f"{name}.mission-type.yaml").read_text())
    lifecycle_id = ext["work_unit_lifecycle"]["lifecycle"]
    lifecycle = yaml.safe_load((PACK / "lifecycles" / f"{lifecycle_id}.lifecycle.yaml").read_text())
    refs = sorted({g["ref"] for t in lifecycle["transitions"] for g in t.get("guard", [])})
    guards = {r: yaml.safe_load((PACK / "guards" / f"{r}.guard.yaml").read_text()) for r in refs}
    assets = {}
    for guard in guards.values():
        impl = guard["implemented_by"]
        if impl.startswith("asset:"):
            for sidecar in (PACK / "assets").glob("*.asset.yaml"):
                data = yaml.safe_load(sidecar.read_text())
                if data["id"] == impl.split(":", 1)[1]:
                    assets[data["id"]] = dict(data, payload_path=str((PACK / "assets" / data["path"]).relative_to(OUT)))
    RESOLVED.mkdir(parents=True, exist_ok=True)
    (RESOLVED / f"{name}.definition.json").write_text(json.dumps({
        "x_schema": "crossroads-resolved-definition/0",
        "id": name,
        "provenance": {
            "contract": "Charter contract-packs 0.1.0-rc.4 pack format; validated with pack-doctor 0.1.0-rc.7",
            "open_packs_source_revision": OPEN_PACKS_REV if name == "software-delivery" else None,
        },
        "contract": {"mission_type": mission_type, "lifecycles": {lifecycle_id: lifecycle}, "guards": guards,
                     "assets": assets},
        "extension": ext,
    }, indent=2) + "\n", encoding="utf-8")

print("built", OUT)
