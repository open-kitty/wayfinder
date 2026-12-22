"""Scripted, repeatable scenarios. Each prints a transcript and leaves its record on disk
under runs/<scenario>/ (record.jsonl, transcript.txt, work/).

    python3 -m scenarios.run list
    python3 -m scenarios.run all
    python3 -m scenarios.run a-straight:retirement
"""
from __future__ import annotations

import json
import os
import shutil
import subprocess
import sys
from pathlib import Path
from typing import Any, Callable

from xb.executor import DefinitionRefused, Executor
from xb.ledger import TRANSITION, Ledger, LedgerRefusal, seal

from . import own_copies
from .hosts import ACCEPT, DEFINITIONS, HOSTS

HERE = Path(__file__).resolve().parent.parent
RUNS = HERE / "runs"
ALL = ("software-delivery", "architectural-research", "retirement")
ARCHITECT = {"id": "human:architect", "kind": "human", "role": "architect"}
OPERATOR = {"id": "human:operator", "kind": "human"}
STRAIGHT = {"architectural-research": {"no-loop"}, "retirement": {"no-residue"}, "software-delivery": set()}
GUARD_SLIP = {"architectural-research": "forget-source", "retirement": "uncovered-guarantee",
              "software-delivery": "forget-checks"}
CRASH_AT = {"architectural-research": "investigate/L1/investigating", "retirement": "remove/L1/characterised",
            "software-delivery": "implement/WP01/in_progress"}


class Scene:
    def __init__(self, name: str, keep: bool = False) -> None:
        self.dir = RUNS / name.replace(":", "__")
        if not keep:
            shutil.rmtree(self.dir, ignore_errors=True)
        self.work = self.dir / "work"
        self.work.mkdir(parents=True, exist_ok=True)
        self.record = self.dir / "record.jsonl"
        self.lines: list[str] = []
        self.say(f"=== {name}")

    def say(self, text: Any = "") -> None:
        for line in str(text).splitlines() or [""]:
            print(line, flush=True)
            self.lines.append(line)

    def end(self) -> None:
        self.say(f"record: {self.record}")
        with (self.dir / "transcript.txt").open("a", encoding="utf-8") as out:
            out.write("\n".join(self.lines) + "\n")


def document(defn: str) -> dict[str, Any]:
    return json.loads((DEFINITIONS / "resolved" / f"{defn}.definition.json").read_text(encoding="utf-8"))


def host_for(defn: str, scene: Scene, variant: set[str] | None = None, **kw: Any):
    return HOSTS[defn](scene.work, variant=frozenset(variant or ()), **kw)


def establish(scene: Scene, defn: str, variant: set[str] | None = None, doc: dict | None = None, **kw: Any) -> Executor:
    ex = Executor.establish(doc or document(defn), ledger=Ledger(scene.record), host=host_for(defn, scene, variant, **kw),
                            actor=OPERATOR, undertaking_id=f"xb-{defn}", source=f"resolved/{defn}.definition.json",
                            accept_uninterpreted=ACCEPT.get(defn, ()))
    scene.say(f"established {ex.undertaking_id} on definition {ex.definition.ref['id']} "
              f"digest {ex.definition.digest[:12]}; first step {ex.view().cursor!r}")
    return ex


def resume(scene: Scene, defn: str, variant: set[str] | None = None, **kw: Any) -> Executor:
    current = kw.pop("current_document", None)
    return Executor.resume(ledger=Ledger(scene.record), host=host_for(defn, scene, variant, **kw),
                           current_document=current)


def show_run(scene: Scene, result: dict[str, Any]) -> dict[str, Any]:
    for line in result["log"]:
        scene.say("  " + line)
    scene.say(f"stopped: {result['stopped']}" + (f"; outcome: {result['outcome']}" if "outcome" in result else ""))
    for line in result.get("detail", []):
        scene.say("  ! " + line)
    return result


def show_state(scene: Scene, ex: Executor) -> None:
    s = ex.status()
    scene.say(f"state from the record: step={s['step']!r} units={s['units']} outcome={s['outcome']!r}"
              + (f" unit_outcomes={s['unit_outcomes']}" if s["unit_outcomes"] else ""))


def moves_in(record: Path) -> list[tuple[str, str | None, str, str]]:
    return [(f["subject"], f["from_state"], f["to_state"], f["actor"]["id"])
            for f in Ledger(record).read().facts if f["kind"] == TRANSITION]


def kinds(record: Path) -> dict[str, int]:
    out: dict[str, int] = {}
    for f in Ledger(record).read().facts:
        out[f["kind"]] = out.get(f["kind"], 0) + 1
    return dict(sorted(out.items()))


def until_units_can_move(ex: Executor) -> None:
    for _ in range(30):
        if any(ex.status()["available_moves"].values()):
            return
        ex.run(max_ticks=1)


# ------------------------------------------------------------------------------ scenarios
def a_straight(defn: str) -> None:
    scene = Scene(f"a-straight:{defn}")
    if defn in ACCEPT:
        try:
            Executor.establish(document(defn), ledger=Ledger(scene.record), host=host_for(defn, scene),
                               actor=OPERATOR, undertaking_id="refused")
        except DefinitionRefused as refused:
            scene.say("as written, the definition is REFUSED at establishment:")
            for reason in refused.reasons:
                scene.say("  ! " + reason)
            scene.say(f"the operator accepts those keys explicitly as uninterpreted: {list(ACCEPT[defn])}")
    ex = establish(scene, defn, STRAIGHT[defn])
    scene.say(f"contract content this spike does not read: {ex.definition.contract_not_read}")
    show_run(scene, ex.run())
    show_state(scene, ex)
    scene.say(f"facts by kind: {kinds(scene.record)}")
    scene.end()


def b_loop(defn: str) -> None:
    scene = Scene(f"b-loop:{defn}")
    ex = establish(scene, defn)
    show_run(scene, ex.run())
    show_state(scene, ex)
    steps = [m[2] for m in moves_in(scene.record) if m[0] == "@progression"]
    scene.say(f"steps entered, in order: {steps}")
    scene.end()


def b2_new_unit() -> None:
    defn = "retirement"
    scene = Scene("b2-residue-adds-a-unit:retirement")
    scene.say("the absence check finds residue AND a liability nobody inventoried (L3), as the definition's")
    scene.say("'units_may_be_added_by_steps' allows. As written:")
    ex = establish(scene, defn, {"new-liability"})
    show_run(scene, ex.run())
    show_state(scene, ex)
    scene.end()
    scene = Scene("b2-residue-adds-a-unit:retirement-amended")
    doc = document(defn)
    doc["extension"]["steps"]["qualify-absence"]["completes_when"]["work_units_in"].append("identified")
    (scene.dir / "definition.amended.json").write_text(json.dumps(doc, indent=1), encoding="utf-8")
    scene.say("own copy, one change: 'identified' added to qualify-absence.completes_when.work_units_in")
    ex = establish(scene, defn, {"new-liability"}, doc=doc)
    show_run(scene, ex.run())
    show_state(scene, ex)
    scene.end()


def c_guard(defn: str) -> None:
    scene = Scene(f"c-guard:{defn}")
    ex = establish(scene, defn, STRAIGHT[defn] | {GUARD_SLIP[defn]})
    show_run(scene, ex.run())
    show_state(scene, ex)
    scene.say("guard evaluations in the record that did not pass, and the next evaluation of the same guard:")
    seen = [f for f in Ledger(scene.record).read().facts if f["kind"] == "guard_evaluated"]
    for i, f in enumerate(seen):
        if f["payload"]["verdict"] != "pass":
            later = next((g for g in seen[i + 1:] if g["subject"] == f["subject"]
                          and g["payload"]["guard"] == f["payload"]["guard"]), None)
            scene.say(f"  {f['subject']} {f['payload']['guard']}: {f['payload']['verdict']} "
                      f"({'; '.join(f['payload']['findings'])}) -> then "
                      f"{later['payload']['verdict'] if later else 'never evaluated again'}")
    scene.end()


def c2_pack_code_not_granted(defn: str) -> None:
    scene = Scene(f"c2-pack-code-not-granted:{defn}")
    scene.say("the host does NOT grant execution of pack-supplied guard code")
    ex = establish(scene, defn, STRAIGHT[defn], grant_pack_code=False)
    show_run(scene, ex.run())
    show_state(scene, ex)
    scene.say("the same record, resumed by a host that grants it:")
    ex = resume(scene, defn, STRAIGHT[defn], grant_pack_code=True)
    show_run(scene, ex.run())
    show_state(scene, ex)
    scene.end()


def d_illegal(defn: str) -> None:
    scene = Scene(f"d-illegal:{defn}")
    ex = establish(scene, defn, STRAIGHT[defn])
    until_units_can_move(ex)
    show_state(scene, ex)
    d, s = ex.definition, ex.status()
    unit = sorted(s["units"])[0]
    state = s["units"][unit]
    reachable = {e["to"] for e in d.edges if e["from"] == state}
    here = {m["to"] for m in s["available_moves"][unit]}
    someone = {"id": "agent:someone", "kind": "agent"}
    before = moves_in(scene.record)
    attempts: list[tuple[str, str, str]] = [("a state the lifecycle does not have", unit, "no-such-state"),
                                            ("a unit that is not recorded", "no-such-unit", state)]
    attempts += [("a transition the lifecycle does not have", unit, t) for t in d.states
                 if t not in reachable and t != state][:1]
    attempts += [("a declared transition that this step does not perform", unit, t)
                 for t in sorted(reachable - here)][:1]
    for label, u, to in attempts:
        scene.say(f"request ({label}): {u} {state!r} -> {to!r}: {ex.move(u, to, actor=someone)}")
    scene.say(f"transitions recorded by those requests: {len(moves_in(scene.record)) - len(before)}; "
              f"refusals recorded: {kinds(scene.record).get('refused', 0)}")
    show_run(scene, ex.run())
    show_state(scene, ex)
    scene.end()


def e_override(defn: str) -> None:
    scene = Scene(f"e-override:{defn}")
    ex = establish(scene, defn, STRAIGHT[defn])
    until_units_can_move(ex)
    d, s = ex.definition, ex.status()
    unit = sorted(s["units"])[0]
    state = s["units"][unit]
    reachable = {e["to"] for e in d.edges if e["from"] == state}
    target = next(t for t in sorted(d.terminal) + d.states if t not in reachable and t != state)
    scene.say(f"{unit} is {state!r}; the lifecycle has no transition to {target!r}")
    scene.say(f"plain request: {ex.move(unit, target, actor=ARCHITECT)}")
    nobody = {"id": "agent:someone", "kind": "agent"}
    scene.say(f"override by an actor without authority: "
              f"{ex.override(unit, target, actor=nobody, authority='architect', reason='I want to')}")
    scene.say(f"override without a reason: {ex.override(unit, target, actor=ARCHITECT, authority='architect', reason=' ')}")
    done = ex.override(unit, target, actor=ARCHITECT, authority="architect",
                       reason="superseded by a ruling outside this undertaking")
    scene.say(f"override by the architect, with a reason: {done}")
    facts = Ledger(scene.record).read().facts
    decision = next(f for f in facts if f["kind"] == "decision")
    move = next(f for f in facts if f.get("caused_by") == decision["digest"])
    scene.say("in the record:")
    scene.say(f"  decision by {decision['actor']['id']}: {json.dumps(decision['payload'], sort_keys=True)}")
    scene.say(f"  transition {move['from_state']!r} -> {move['to_state']!r} by {move['actor']['id']}, "
              f"exceptional={move['payload']['exceptional']}, caused_by = that decision: "
              f"{move['caused_by'] == decision['digest']}")
    show_run(scene, ex.run())
    show_state(scene, ex)
    scene.end()


def e2_close() -> None:
    scene = Scene("e2-close-by-decision:architectural-research")
    ex = establish(scene, "architectural-research")
    ex.run(max_ticks=5)
    show_state(scene, ex)
    scene.say(f"close with an outcome the definition does not declare: "
              f"{ex.close('merged', actor=ARCHITECT, authority='architect', reason='x')}")
    scene.say(f"close as 'inconclusive' by the architect: "
              f"{ex.close('inconclusive', actor=ARCHITECT, authority='architect', reason='the question was withdrawn')}")
    unit = sorted(ex.status()["units"])[0]
    scene.say(f"a later move: {ex.move(unit, 'challenged', actor=ARCHITECT)}")
    show_state(scene, ex)
    scene.end()


def f_interrupt(defn: str) -> None:
    name = f"f-interrupt:{defn}"
    scene = Scene(name)
    reference = Scene(f"f-interrupt:{defn}-reference")
    reference.lines.clear()
    establish(reference, defn).run()
    reference.end()
    scene.say(f"reference run (never interrupted) recorded {len(moves_in(reference.record))} transitions")
    env = {**os.environ, "XB_CRASH_AT": CRASH_AT[defn]}
    first = subprocess.run([sys.executable, "-m", "scenarios.run", "_child", name, defn], cwd=HERE, env=env,
                           capture_output=True, text=True)
    scene.say(first.stdout.rstrip())
    scene.say(f"process 1 exit code: {first.returncode} (17 = killed inside the performer); nothing survives it "
              f"but the record ({len(moves_in(scene.record))} transitions) and the work directory")
    env.pop("XB_CRASH_AT")
    second = subprocess.run([sys.executable, "-m", "scenarios.run", "_child", name, defn], cwd=HERE, env=env,
                            capture_output=True, text=True)
    scene.say(second.stdout.rstrip())
    scene.say(f"process 2 exit code: {second.returncode}")
    got, want = moves_in(scene.record), moves_in(reference.record)
    scene.say(f"interrupted+resumed transitions == reference transitions, in order: {got == want} "
              f"({len(got)} vs {len(want)})")
    before = scene.record.read_bytes()
    third = subprocess.run([sys.executable, "-m", "scenarios.run", "_child", name, defn], cwd=HERE, env=env,
                           capture_output=True, text=True)
    scene.say(third.stdout.rstrip())
    scene.say(f"running a third process on the closed record changed the record: {scene.record.read_bytes() != before}")
    scene.end()


def _child(name: str, defn: str) -> None:
    scene = Scene(name, keep=True)
    scene.lines.clear()
    if scene.record.exists():
        ex = resume(scene, defn)
        scene.say(f"a new process resumed from the record alone: step={ex.view().cursor!r} units={ex.view().units}")
    else:
        ex = establish(scene, defn)
    show_run(scene, ex.run())
    show_state(scene, ex)


def g_drift(defn: str) -> None:
    scene = Scene(f"g-definition-continuity:{defn}")
    source = scene.dir / "definition.json"
    shutil.copy(DEFINITIONS / "resolved" / f"{defn}.definition.json", source)
    ex = establish(scene, defn, STRAIGHT[defn], doc=json.loads(source.read_text(encoding="utf-8")))
    show_run(scene, ex.run(max_ticks=5))
    changed = json.loads(source.read_text(encoding="utf-8"))
    lifecycle = next(iter(changed["contract"]["lifecycles"].values()))
    dropped = lifecycle["transitions"].pop()
    lifecycle["states"][-1]["id"] += "-renamed"
    changed["extension"]["completion"]["outcome_when_met"] = "something-else"
    source.write_text(json.dumps(changed, indent=1), encoding="utf-8")
    scene.say(f"the definition's source file is now edited: the transition to {dropped['to']!r} is dropped, "
              "a state is renamed, the outcome is changed")
    ex = resume(scene, defn, STRAIGHT[defn], current_document=json.loads(source.read_text(encoding="utf-8")))
    drift = ex.status()["definition_drift"]
    scene.say(f"resume reports: recorded digest {drift['recorded_digest'][:12]}, source digest now "
              f"{drift['current_digest'][:12]}; {len(drift['differences'])} difference(s):")
    for line in drift["differences"][:6]:
        scene.say("  ~ " + line[:170])
    scene.say("the run continues on the recorded definition:")
    show_run(scene, ex.run())
    show_state(scene, ex)
    refs = {f["definition_ref"]["digest"][:12] for f in Ledger(scene.record).read().facts}
    scene.say(f"definition digests referenced by the facts of this record: {sorted(refs)}")
    scene.end()


def h_record() -> None:
    defn = "architectural-research"
    base = Scene("h-record-breaks:base")
    ex = establish(base, defn)
    ex.run(max_ticks=5)
    show_state(base, ex)
    base.end()
    lines = base.record.read_text(encoding="utf-8").splitlines(keepends=True)
    facts = [json.loads(line) for line in lines]

    def variant(name: str, text: str | None = None) -> tuple[Scene, Ledger]:
        scene = Scene(f"h-record-breaks:{name}")
        shutil.copytree(base.work, scene.work, dirs_exist_ok=True)
        scene.record.write_text("".join(lines) if text is None else text, encoding="utf-8")
        return scene, Ledger(scene.record)

    def report(scene: Scene, ledger: Ledger) -> None:
        fold = ledger.read()
        for a in fold.anomalies:
            scene.say(f"  ledger reports line {a.line}: {a.code}: {a.detail}")
        if not fold.anomalies:
            scene.say("  ledger reports nothing")
        scene.say(f"  states the ledger holds in force: { {k: v for k, v in fold.states.items() if k != '@progression'} }")

    def try_append(scene: Scene, ledger: Ledger) -> None:
        try:
            ledger.append(kind="observation", subject="@undertaking", actor=OPERATOR, payload={"note": "hello"})
            scene.say("  a further append: accepted")
        except LedgerRefusal as refused:
            scene.say(f"  a further append: REFUSED by the ledger [{refused.code}] {refused.detail}")

    # 1. a missing predecessor: remove the first transition of a unit that moved again later
    victim = next(i for i, f in enumerate(facts) if f["kind"] == TRANSITION and f["subject"].startswith("unit:")
                  and f["from_state"] is not None)
    scene, ledger = variant("missing-predecessor", "".join(lines[:victim] + lines[victim + 1:]))
    scene.say(f"line {victim + 1} ({facts[victim]['subject']} {facts[victim]['from_state']!r} -> "
              f"{facts[victim]['to_state']!r}) is removed from the record")
    report(scene, ledger)
    try_append(scene, ledger)
    show_run(scene, resume(scene, defn).run())
    scene.end()

    # 2. a torn tail
    scene, ledger = variant("torn-tail", "".join(lines)[:-40])
    scene.say("the last line is cut short, as after a crash in mid-write")
    report(scene, ledger)
    try_append(scene, ledger)
    scene.end()

    # 3. competing writes
    scene, ledger = variant("competing-writes")
    subject, state = next((k, v) for k, v in ledger.read().states.items() if k.startswith("unit:"))
    scene.say(f"two writers both saw {subject} in {state!r}. Sequentially, through the ledger's append "
              "(the states written are nonsense on purpose: the ledger does not ask whether a move is legal):")
    writer = {"id": "writer:one", "kind": "tool"}
    ledger.append(kind=TRANSITION, subject=subject, actor=writer, from_state=state, to_state="anything-at-all")
    scene.say(f"  writer one: {state!r} -> 'anything-at-all': accepted")
    try:
        ledger.append(kind=TRANSITION, subject=subject, actor={"id": "writer:two", "kind": "tool"},
                      from_state=state, to_state="something-else")
    except LedgerRefusal as refused:
        scene.say(f"  writer two: {state!r} -> 'something-else': REFUSED by the ledger [{refused.code}] {refused.detail}")
    scene.end()
    scene, ledger = variant("competing-writes-raced")
    fold = ledger.read()
    scene.say("the same two writes racing past the check (no lock exists; forged here with the file primitive):")
    for who, to in (("writer:one", "left"), ("writer:two", "right")):
        ledger.write_raw(seal({"kind": TRANSITION, "subject": subject, "actor": {"id": who, "kind": "tool"},
                               "at": "raced", "from_state": state, "to_state": to, "definition_ref": None,
                               "caused_by": None, "key": None, "payload": {}, "seq": len(fold.facts) + 1,
                               "prev": fold.head}))
    report(scene, ledger)
    try_append(scene, ledger)
    show_run(scene, resume(scene, defn).run())
    scene.end()

    # 4. a duplicate
    scene, ledger = variant("duplicate", "".join(lines + [lines[-1], lines[victim]]))
    scene.say(f"the last line and line {victim + 1} are appended again (a replayed delivery)")
    report(scene, ledger)
    try_append(scene, ledger)
    scene.say(f"  transitions applied: {len(moves_in(scene.record))} (base: {len(moves_in(base.record))})")
    result = resume(scene, defn).run()
    scene.say(f"  the executor carries on: stopped={result['stopped']}, outcome={result.get('outcome')!r}")
    scene.end()


def i_dependencies() -> None:
    defn = "software-delivery"
    scene = Scene("i-dependencies:software-delivery-as-written")
    scene.say("WP02's front matter says dependencies: [WP01]. The definition states this only in prose")
    scene.say("('dependencies_from') and through a `builtin:` guard with no supplied implementation.")
    scene.say("Host reading 1: a dependency is ready when it is 'done'.")
    ex = establish(scene, defn, {"dependent"})
    show_run(scene, ex.run())
    show_state(scene, ex)
    scene.say(f"asking anyway: {ex.move('WP02', 'claimed', actor={'id': 'agent:ivy', 'kind': 'agent'})}")
    scene.end()
    scene = Scene("i-dependencies:software-delivery-host-reading-2")
    scene.say("Host reading 2: a dependency is ready once it has been handed to review or later.")
    ready = frozenset({"for_review", "in_review", "approved", "done"})
    ex = establish(scene, defn, {"dependent"}, ready_states=ready)
    show_run(scene, ex.run())
    show_state(scene, ex)
    order = [f"{m[0][5:]}:{m[2]}" for m in moves_in(scene.record) if m[2] in ("claimed", "for_review")]
    scene.say(f"order of claims and hand-offs: {order}")
    scene.end()


def j_rework_control() -> None:
    scene = Scene("j-rework:software-delivery-as-written")
    scene.say("the reviewer requests changes once on each work package (a declared move of the review step)")
    ex = establish(scene, "software-delivery", {"reject-once"})
    show_run(scene, ex.run())
    show_state(scene, ex)
    scene.end()


def k_capability_missing() -> None:
    scene = Scene("k-capability-missing:retirement")
    scene.say("the host offers no isolated place to work, which one step's action declares it needs")
    ex = establish(scene, "retirement", STRAIGHT["retirement"], isolated=False)
    show_run(scene, ex.run())
    show_state(scene, ex)
    scene.end()


# ------------------------------------------------------------------ phase 1b (own copies)
def _steps(scene: Scene) -> None:
    scene.say(f"steps entered, in order: {[m[2] for m in moves_in(scene.record) if m[0] == '@progression']}")


def l_rework_v2a() -> None:
    scene = Scene("l-rework-v2a:software-delivery-own-copy")
    doc, changes = own_copies.control_v2a()
    scene.say("own copy of the control, one step position kept; changes:")
    for c in changes:
        scene.say("  * " + c)
    ex = establish(scene, "software-delivery", {"reject-once"}, doc=doc)
    show_run(scene, ex.run())
    show_state(scene, ex)
    _steps(scene)
    scene.end()


def m_declared_dependencies() -> None:
    for label, satisfied, variant in (("approved", ["approved", "done"], {"dependent"}),
                                      ("done", ["done"], {"dependent"}),
                                      ("approved-with-rework", ["approved", "done"], {"dependent", "reject-once"})):
        scene = Scene(f"m-declared-dependencies:software-delivery-own-copy-{label}")
        doc, changes = own_copies.control_v2a_dependencies(satisfied)
        scene.say(f"own copy: v2a plus a declared dependency statement, satisfied in {satisfied}; further changes:")
        for c in changes[3:]:
            scene.say("  * " + c)
        ex = establish(scene, "software-delivery", variant, doc=doc, ready_states=frozenset(satisfied))
        while ex.status()["step"] != "implement":
            ex.run(max_ticks=1)
        s = ex.status()
        scene.say(f"on entering 'implement', before anyone asks for anything: waiting_on={s['waiting_on']} "
                  f"available_moves={ {u: [m['to'] for m in ms] for u, ms in s['available_moves'].items()} }")
        show_run(scene, ex.run())
        show_state(scene, ex)
        _steps(scene)
        order = [f"{m[0][5:]}:{m[2]}" for m in moves_in(scene.record) if m[2] in ("claimed", "approved", "done")]
        scene.say(f"order of claims, approvals and completions: {order}")
        scene.say(f"refusals recorded in the whole run: {kinds(scene.record).get('refused', 0)}")
        scene.end()
    scene = Scene("m-declared-dependencies:software-delivery-own-copy-cycle")
    doc, _ = own_copies.control_v2a_dependencies(["done"])
    scene.say("WP01 says it depends on WP02 and WP02 on WP01")
    ex = establish(scene, "software-delivery", {"cyclic"}, doc=doc)
    show_run(scene, ex.run())
    show_state(scene, ex)
    scene.end()


def n_per_unit_position() -> None:
    satisfied = ["approved", "done"]
    for label, variant in (("rework", {"reject-once"}), ("rework-and-dependency", {"reject-once", "dependent"})):
        scene = Scene(f"n-per-unit-position-v2b:software-delivery-own-copy-{label}")
        doc, changes = own_copies.control_v2b(satisfied)
        scene.say("own copy of the control; two steps share one position and each unit keeps its own pace; changes:")
        for c in changes:
            scene.say("  * " + c)
        ex = establish(scene, "software-delivery", variant, doc=doc, ready_states=frozenset(satisfied))
        show_run(scene, ex.run())
        show_state(scene, ex)
        _steps(scene)
        trail = [f"{f['subject'][5:]}:{f['to_state']}@{f['payload']['at_step']}" for f in Ledger(scene.record).read().facts
                 if f["kind"] == TRANSITION and f["subject"].startswith("unit:") and f["from_state"]]
        scene.say(f"unit moves, each with the step that performed it: {trail}")
        scene.say(f"refusals recorded in the whole run: {kinds(scene.record).get('refused', 0)}")
        scene.end()


SCENARIOS: dict[str, Callable[[], None]] = {}
for _d in ALL:
    SCENARIOS[f"a-straight:{_d}"] = lambda d=_d: a_straight(d)
for _d in ALL[1:]:
    SCENARIOS[f"b-loop:{_d}"] = lambda d=_d: b_loop(d)
SCENARIOS["b2-residue-adds-a-unit:retirement"] = b2_new_unit
for _d in ALL:
    SCENARIOS[f"c-guard:{_d}"] = lambda d=_d: c_guard(d)
for _d in ALL[1:]:
    SCENARIOS[f"c2-pack-code-not-granted:{_d}"] = lambda d=_d: c2_pack_code_not_granted(d)
for _d in ALL:
    SCENARIOS[f"d-illegal:{_d}"] = lambda d=_d: d_illegal(d)
for _d in ALL:
    SCENARIOS[f"e-override:{_d}"] = lambda d=_d: e_override(d)
SCENARIOS["e2-close-by-decision:architectural-research"] = e2_close
for _d in ALL:
    SCENARIOS[f"f-interrupt:{_d}"] = lambda d=_d: f_interrupt(d)
for _d in ALL:
    SCENARIOS[f"g-definition-continuity:{_d}"] = lambda d=_d: g_drift(d)
SCENARIOS["h-record-breaks"] = h_record
SCENARIOS["i-dependencies:software-delivery"] = i_dependencies
SCENARIOS["j-rework:software-delivery"] = j_rework_control
SCENARIOS["k-capability-missing:retirement"] = k_capability_missing
SCENARIOS["l-rework-v2a:software-delivery"] = l_rework_v2a
SCENARIOS["m-declared-dependencies:software-delivery"] = m_declared_dependencies
SCENARIOS["n-per-unit-position-v2b:software-delivery"] = n_per_unit_position


def main(argv: list[str]) -> int:
    if argv[:1] == ["_child"]:
        _child(argv[1], argv[2])
        return 0
    if not argv or argv == ["list"]:
        print("\n".join(SCENARIOS))
        return 0
    names = list(SCENARIOS) if argv == ["all"] else argv
    for name in names:
        matches = [n for n in SCENARIOS if n == name or n.startswith(name)]
        if not matches:
            print(f"no scenario {name!r}; try: list")
            return 2
        for match in matches:
            SCENARIOS[match]()
            print()
    return 0


if __name__ == "__main__":
    raise SystemExit(main(sys.argv[1:]))
