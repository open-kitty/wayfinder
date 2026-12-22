"""A minimal non-preconfigured executor (experiment X-B, phase 1).

It takes one resolved definition document and runs it. Everything it knows about steps,
progression, the unit lifecycle, guards, actions, fulfilment conditions and outcomes it
reads from that document. This file contains the *notation* of the experiment's extension
layer (key names such as "work_unit_moves" or "completes_when") and no identifier that a
definition supplies: tools/check_no_identifiers.py fails if one appears.

Operational state is never held here between calls: each call folds the ledger.
The executor decides legality against the recorded definition; the ledger checks only
continuity and integrity.
"""
from __future__ import annotations

from dataclasses import dataclass, field
from typing import Any, Iterable

from .capabilities import Host, Performed, Verdict
from .ledger import TRANSITION, Ledger, LedgerRefusal, digest_of

CURSOR = "@progression"  # subject of the undertaking-level step transitions
WHOLE = "@undertaking"  # subject of establishment, decisions and the outcome
UNIT = "unit:"  # prefix of a unit's subject
SELF = {"id": "xb-executor", "kind": "tool"}
PER_UNIT = "work_unit"

# The experiment's extension notation: every key the executor interprets, or knowingly
# ignores as commentary. Anything else in the extension layer is refused at establishment.
_COMMENTARY = {"standing", "note", "meaning"}
_NOTATION: dict[str, set[str]] = {
    "": {"x_schema", "extends", "work_unit_lifecycle", "decomposition", "progression", "steps",
         "terminal_outcomes", "completion"},
    "work_unit_lifecycle": {"unit_noun", "lifecycle"},
    "decomposition": {"created_by_step", "one_unit_per", "units_may_be_added_by_steps", "dependencies"},
    "decomposition.dependencies": {"unit_field", "satisfied_in"},  # phase 1b, experiment notation
    "decomposition.one_unit_per": {"artifact_key", "path_pattern"},
    "progression": {"initial", "transitions", "unit_paced"},  # unit_paced: phase 1b (v2b), experiment notation
    "progression.transitions[]": {"from", "to", "event", "when"},
    "steps.*": {"work_unit_moves", "completes_when", "action"},
    "steps.*.work_unit_moves[]": {"from", "to"},
    "steps.*.action": {"kind", "per", "needs_capability", "runs", "performer_must_differ_from_step"},
    "terminal_outcomes": {"work_unit", "undertaking"},
    "terminal_outcomes.undertaking[]": {"id"},
    "completion": {"all_of", "outcome_when_met"},
}
_CONDITIONS = {"work_units_in", "any_work_unit_in", "at_least_one_work_unit_in", "artifact_present",
               "step_reached", "guards_hold_now", "all_of",
               # phase 1b: work_units_in where a unit held by a dependency also passes;
               # any_work_unit_in that does not count a unit held by a dependency
               "work_units_in_or_waiting", "any_ready_work_unit_in"}
# Contract-layer keys of a step and of the mission type that this spike reads.
_CONTRACT_READ = {"id", "title", "description", "role", "prompt_path", "steps", "schema_version",
                  "expected_input_artifacts", "expected_output_artifacts"}


class DefinitionRefused(Exception):
    def __init__(self, reasons: list[str]) -> None:
        super().__init__("; ".join(reasons))
        self.reasons = reasons


@dataclass(frozen=True)
class Refusal:
    code: str
    reason: str


@dataclass
class Result:
    ok: bool
    refusal: Refusal | None = None
    fact: dict[str, Any] | None = None
    verdicts: list[dict[str, Any]] = field(default_factory=list)
    info: dict[str, Any] = field(default_factory=dict)

    def __str__(self) -> str:
        if self.ok:
            return "ok " + ", ".join(f"{k}={v}" for k, v in self.info.items())
        assert self.refusal is not None
        return f"REFUSED [{self.refusal.code}] {self.refusal.reason}"


def _no(code: str, reason: str, **info: Any) -> Result:
    return Result(False, Refusal(code, reason), info=info)


# --------------------------------------------------------------------------- definition
class Definition:
    """A read-only view over one resolved definition document."""

    def __init__(self, document: dict[str, Any], accept_uninterpreted: Iterable[str] = ()) -> None:
        self.document = document
        self.digest = digest_of(document)
        contract, ext = document["contract"], document["extension"]
        mission_type = contract["mission_type"]
        self.identity = mission_type["id"]
        self.ref = {"id": self.identity, "digest": self.digest}
        self.steps: dict[str, dict[str, Any]] = {s["id"]: s for s in mission_type["steps"]}
        self.step_ext: dict[str, dict[str, Any]] = ext.get("steps") or {}
        self.guards: dict[str, dict[str, Any]] = contract.get("guards") or {}
        self.assets: dict[str, dict[str, Any]] = contract.get("assets") or {}
        self.ext = ext
        problems: list[str] = []

        binding = ext.get("work_unit_lifecycle") or {}
        self.unit_noun = binding.get("unit_noun", "unit")
        lifecycle = (contract.get("lifecycles") or {}).get(binding.get("lifecycle"))
        if lifecycle is None:
            raise DefinitionRefused([f"the definition binds no lifecycle it also supplies ({binding!r})"])
        self.initial_state: str = lifecycle["initial"]
        self.states = [s["id"] for s in lifecycle["states"]]
        self.terminal = {s["id"] for s in lifecycle["states"] if s.get("terminal")}
        self.edges: list[dict[str, Any]] = []
        for t in lifecycle["transitions"]:
            sources = t["from"] if isinstance(t["from"], list) else [t["from"]]
            for source in sources:
                self.edges.append({"from": source, "to": t["to"], "event": t.get("event"),
                                   "guards": list(t.get("guard") or [])})
        for edge in self.edges:
            for entry in edge["guards"]:
                if entry["ref"] not in self.guards:
                    problems.append(f"transition {edge['from']} -> {edge['to']} names an unsupplied guard")

        progression = ext.get("progression") or {}
        self.initial_step: str = progression.get("initial", "")
        self.progression: list[dict[str, Any]] = progression.get("transitions") or []
        outside = {t["to"] for t in self.progression} - set(self.steps)
        if len(outside) != 1:
            problems.append(f"progression must lead to exactly one target that is no step; found {sorted(outside)}")
        self.final = next(iter(outside), "")
        for t in self.progression:
            if t["from"] not in self.steps:
                problems.append(f"progression leaves an undeclared step {t['from']!r}")
        if self.initial_step not in self.steps:
            problems.append(f"initial step {self.initial_step!r} is not declared")

        # v2b: steps that share one position of the undertaking; each unit goes through them at
        # its own pace. The position is named by its first member and left from its last.
        self.shared: dict[str, list[str]] = {}
        for group in progression.get("unit_paced") or []:
            claimed_moves = [m for g in group for m in sorted(self.step_moves(g))]
            if (any(g not in self.steps or self.action(g).get("per") != PER_UNIT for g in group)
                    or len(claimed_moves) != len(set(claimed_moves))):
                problems.append(f"unit_paced {group}: members must be declared steps with per-unit actions "
                                "and must not perform the same move twice")
            self.shared[group[0]] = list(group)

        pairs = {(e["from"], e["to"]) for e in self.edges}
        for step_id, step in self.step_ext.items():
            if step_id not in self.steps:
                problems.append(f"extension describes an undeclared step {step_id!r}")
            for m in step.get("work_unit_moves") or []:
                if (m["from"], m["to"]) not in pairs:
                    problems.append(f"step {step_id!r} performs {m['from']} -> {m['to']}, which the lifecycle lacks")

        self.artifacts: dict[str, str] = {}
        for holder in [mission_type, *self.steps.values()]:
            for a in (holder.get("expected_output_artifacts") or []) + (holder.get("expected_input_artifacts") or []):
                self.artifacts[a["artifact_key"]] = a["path_pattern"]
        self.decomposition = ext.get("decomposition") or {}
        self.dependencies: dict[str, Any] = self.decomposition.get("dependencies") or {}
        for state in self.dependencies.get("satisfied_in") or []:
            if state not in self.states:
                problems.append(f"a dependency is declared satisfied in {state!r}, which is not a lifecycle state")
        outcomes = ext.get("terminal_outcomes") or {}
        self.unit_outcomes: dict[str, str] = outcomes.get("work_unit") or {}
        self.outcomes = [o["id"] for o in outcomes.get("undertaking") or []]
        self.completion = ext.get("completion") or {}
        for state in self.unit_outcomes:
            if state not in self.terminal:
                problems.append(f"an outcome is declared for {state!r}, which is not a terminal state")

        self.uninterpreted = sorted(set(self._uninterpreted()))
        self.accepted_uninterpreted = sorted(set(accept_uninterpreted) & set(self.uninterpreted))
        unaccepted = [p for p in self.uninterpreted if p not in self.accepted_uninterpreted]
        if unaccepted:
            problems.append("extension content this executor cannot interpret: " + ", ".join(unaccepted))
        self.contract_not_read = sorted(
            {f"mission_type.{k}" for k in mission_type if k not in _CONTRACT_READ}
            | {f"steps[].{k}" for s in self.steps.values() for k in s if k not in _CONTRACT_READ})
        if problems:
            raise DefinitionRefused(problems)

    def _uninterpreted(self) -> Iterable[str]:
        def keys(obj: Any, where: str, shown: str) -> Iterable[str]:
            allowed = _NOTATION[where] | _COMMENTARY
            yield from (f"{shown}.{k}".lstrip(".") for k in obj if k not in allowed)

        def condition(cond: Any, shown: str) -> Iterable[str]:
            if not isinstance(cond, dict):
                return
            for k, v in cond.items():
                if k not in _CONDITIONS | _COMMENTARY:
                    yield f"{shown}.{k}"
                if k == "all_of":
                    for i, sub in enumerate(v):
                        yield from condition(sub, f"{shown}.all_of[{i}]")

        ext = self.ext
        yield from keys(ext, "", "")
        for section in ("work_unit_lifecycle", "decomposition", "progression", "terminal_outcomes"):
            yield from keys(ext.get(section) or {}, section, section)
        yield from keys(self.decomposition.get("one_unit_per") or {}, "decomposition.one_unit_per",
                        "decomposition.one_unit_per")
        yield from keys(self.dependencies, "decomposition.dependencies", "decomposition.dependencies")
        for i, t in enumerate(self.progression):
            yield from keys(t, "progression.transitions[]", f"progression.transitions[{i}]")
            yield from condition(t.get("when"), f"progression.transitions[{i}].when")
        for sid, step in self.step_ext.items():
            yield from keys(step, "steps.*", f"steps.{sid}")
            yield from keys(step.get("action") or {}, "steps.*.action", f"steps.{sid}.action")
            yield from condition(step.get("completes_when"), f"steps.{sid}.completes_when")
            for i, m in enumerate(step.get("work_unit_moves") or []):
                yield from keys(m, "steps.*.work_unit_moves[]", f"steps.{sid}.work_unit_moves[{i}]")
        completion = {k: v for k, v in self.completion.items() if k != "outcome_when_met"}
        yield from condition(completion, "completion")

    def members(self, position: str | None) -> list[str]:
        return self.shared.get(position or "", [position or ""])

    def owner(self, position: str | None, state: str | None, to: str) -> str | None:
        """The step, among those sharing the position, that performs this move."""
        return next((m for m in self.members(position) if (state, to) in self.step_moves(m)), None)

    def step_moves(self, step_id: str) -> set[tuple[str, str]]:
        return {(m["from"], m["to"]) for m in (self.step_ext.get(step_id) or {}).get("work_unit_moves") or []}

    def action(self, step_id: str) -> dict[str, Any]:
        return (self.step_ext.get(step_id) or {}).get("action") or {}


# ----------------------------------------------------------------------------- the view
@dataclass
class View:
    """Operational state, rebuilt from the record on every call."""

    cursor: str | None
    units: dict[str, str]
    visited: list[str]
    outcome: dict[str, Any] | None
    arrival: int  # seq of the fact that put the cursor where it is
    facts: list[dict[str, Any]]
    anomalies: list[Any]
    depends_on: dict[str, list[str]] = field(default_factory=dict)  # as recorded when each unit was recorded


class Executor:
    def __init__(self, definition: Definition, ledger: Ledger, host: Host, undertaking_id: str) -> None:
        self.definition = definition
        self.ledger = ledger
        self.host = host
        self.undertaking_id = undertaking_id
        self.drift: dict[str, Any] | None = None

    # -------------------------------------------------------- establish / resume
    @classmethod
    def establish(cls, document: dict[str, Any], *, ledger: Ledger, host: Host, actor: dict[str, Any],
                  undertaking_id: str, source: str | None = None,
                  accept_uninterpreted: Iterable[str] = ()) -> "Executor":
        """Record the definition (identity, digest and the document itself) and the first step."""
        if ledger.read().facts:
            raise DefinitionRefused(["this record already holds an undertaking; resume it instead"])
        definition = Definition(document, accept_uninterpreted)  # raises DefinitionRefused
        ledger.append(kind="established", subject=WHOLE, actor=actor, definition_ref=definition.ref,
                      key="established", payload={
                          "undertaking_id": undertaking_id, "source": source, "definition": document,
                          "accepted_uninterpreted": definition.accepted_uninterpreted,
                          "contract_content_not_read": definition.contract_not_read})
        ledger.append(kind=TRANSITION, subject=CURSOR, actor=SELF, from_state=None,
                      to_state=definition.initial_step, definition_ref=definition.ref,
                      payload={"on_behalf_of": actor.get("id")})
        return cls(definition, ledger, host, undertaking_id)

    @classmethod
    def resume(cls, *, ledger: Ledger, host: Host, current_document: dict[str, Any] | None = None) -> "Executor":
        """Rebuild from the record alone. The definition is the recorded one; if the caller
        shows what the definition's source says now, the difference is reported, not adopted."""
        founding = ledger.read().of_kind("established")
        if not founding:
            raise DefinitionRefused(["the record establishes no undertaking"])
        payload = founding[0]["payload"]
        definition = Definition(payload["definition"], payload.get("accepted_uninterpreted") or ())
        if definition.digest != founding[0]["definition_ref"]["digest"]:
            raise DefinitionRefused(["the recorded definition does not match its recorded digest"])
        self = cls(definition, ledger, host, payload["undertaking_id"])
        if current_document is not None and digest_of(current_document) != definition.digest:
            self.drift = {"recorded_digest": definition.digest, "current_digest": digest_of(current_document),
                          "differences": _differences(definition.document, current_document)}
        return self

    # ------------------------------------------------------------------- reading
    def view(self) -> View:
        fold = self.ledger.read()
        cursor_facts = [f for f in fold.facts if f["kind"] == TRANSITION and f["subject"] == CURSOR]
        outcome = next((f["payload"] for f in fold.facts if f["kind"] == "outcome"), None)
        return View(cursor=fold.states.get(CURSOR),
                    units={s[len(UNIT):]: st for s, st in fold.states.items() if s.startswith(UNIT)},
                    visited=[f["to_state"] for f in cursor_facts], outcome=outcome,
                    arrival=cursor_facts[-1]["seq"] if cursor_facts else 0,
                    facts=fold.facts, anomalies=fold.anomalies,
                    depends_on={f["subject"][len(UNIT):]: f["payload"]["depends_on"] for f in fold.facts
                                if f["kind"] == TRANSITION and f["payload"].get("depends_on")})

    def waiting_on(self, unit: str, view: View | None = None) -> list[str]:
        """The declared dependencies that hold this unit where it is recorded: computed from the
        record and the definition, before anybody asks for a move."""
        view = view or self.view()
        satisfied = self.definition.dependencies.get("satisfied_in")
        if satisfied is None or view.units.get(unit) != self.definition.initial_state:
            return []
        return [d for d in view.depends_on.get(unit, []) if view.units.get(d) not in satisfied]

    def available_moves(self, unit: str, view: View | None = None, step: str | None = None) -> list[dict[str, Any]]:
        """The declared moves the current position may make for this unit, before guards
        (those of one of its steps, if a step is named)."""
        view = view or self.view()
        state = view.units.get(unit)
        if self.waiting_on(unit, view):
            return []
        permitted = set().union(*(self.definition.step_moves(m)
                                  for m in ([step] if step else self.definition.members(view.cursor))))
        return [{"to": e["to"], "event": e["event"], "guards": [g["ref"] for g in e["guards"]]}
                for e in self.definition.edges if e["from"] == state and (state, e["to"]) in permitted]

    def status(self) -> dict[str, Any]:
        view = self.view()
        d = self.definition
        fulfilled, unmet = self._step_fulfilled(view) if view.cursor in d.steps else (False, [])
        return {
            "undertaking": self.undertaking_id, "definition": d.ref, "unit_noun": d.unit_noun,
            "step": view.cursor, "units": dict(sorted(view.units.items())),
            "unit_outcomes": {u: d.unit_outcomes.get(s) for u, s in sorted(view.units.items()) if s in d.terminal},
            "available_moves": {u: self.available_moves(u, view) for u in sorted(view.units)},
            "waiting_on": {u: w for u in sorted(view.units) if (w := self.waiting_on(u, view))},
            "step_fulfilled": fulfilled, "step_unmet": unmet,
            "next_steps": [t["to"] for t in self._enabled(view)] if view.cursor in d.steps else [],
            "outcome": view.outcome["outcome"] if view.outcome else None,
            "record_anomalies": [f"line {a.line}: {a.code}: {a.detail}" for a in view.anomalies],
            "definition_drift": self.drift,
        }

    # ------------------------------------------------------------- unit moves
    def move(self, unit: str, to: str, *, actor: dict[str, Any], event: str | None = None) -> Result:
        """Request a change of a unit's state. Refused unless the recorded definition allows it."""
        view = self.view()
        found = self._objections(view, unit, to, actor, event)
        self._record_verdicts(unit, found["verdicts"])
        if found["objections"]:
            first = found["objections"][0]
            self._note("refused", UNIT + unit, actor, {"requested": {"to": to, "event": event},
                                                       "code": first.code, "reason": first.reason})
            return Result(False, first, verdicts=found["verdicts"])
        return self._record_move(view, unit, to, actor, found["edge"], verdicts=found["verdicts"],
                                 at_step=found["owner"])

    def override(self, unit: str, to: str, *, actor: dict[str, Any], authority: str, reason: str) -> Result:
        """An authorised actor decides a move the definition would refuse. Recorded as a decision
        with authority, reason and exactly what it set aside; the move then cites the decision."""
        view = self.view()
        if not reason.strip():
            return _no("no_reason", "an override needs a stated reason")
        if not self.host.holds_authority(actor, authority):
            return _no("not_authorised", f"{actor.get('id')} does not hold authority {authority!r} with this host")
        found = self._objections(view, unit, to, actor, None)
        self._record_verdicts(unit, found["verdicts"])
        fatal = [o for o in found["objections"] if o.code in {"finished", "unknown_unit", "undeclared_state"}]
        if fatal:
            return Result(False, fatal[0])
        if not found["objections"]:
            return _no("nothing_to_override", "the definition allows this move; request it normally")
        decision, _ = self.ledger.append(
            kind="decision", subject=UNIT + unit, actor=actor, definition_ref=self.definition.ref,
            payload={"decision": "override", "authority": authority, "reason": reason,
                     "scope": {"unit": unit, "from": view.units[unit], "to": to},
                     "sets_aside": [{"code": o.code, "reason": o.reason} for o in found["objections"]]})
        return self._record_move(view, unit, to, actor, found["edge"], verdicts=found["verdicts"],
                                 caused_by=decision["digest"], exceptional=True, at_step=found["owner"])

    def _objections(self, view: View, unit: str, to: str, actor: dict[str, Any],
                    event: str | None) -> dict[str, Any]:
        d = self.definition
        out: dict[str, Any] = {"objections": [], "verdicts": [], "edge": None, "owner": view.cursor}
        say = lambda code, reason: out["objections"].append(Refusal(code, reason))  # noqa: E731
        if view.outcome:
            say("finished", f"the undertaking is closed with outcome {view.outcome['outcome']!r}")
            return out
        if unit not in view.units:
            say("unknown_unit", f"no {d.unit_noun} {unit!r} is recorded")
            return out
        if to not in d.states:
            say("undeclared_state", f"{to!r} is not a state of the recorded lifecycle")
            return out
        state = view.units[unit]
        edges = [e for e in d.edges if e["from"] == state and e["to"] == to
                 and (event is None or e["event"] == event)]
        if not edges:
            say("undeclared_transition", f"the recorded lifecycle has no transition {state!r} -> {to!r}"
                + (f" on event {event!r}" if event else ""))
            return out
        out["edge"] = edge = edges[0]
        held = self.waiting_on(unit, view)
        if held:
            say("dependency_unsatisfied", f"{unit!r} waits on {held}: not yet in "
                f"{self.definition.dependencies['satisfied_in']}")
        out["owner"] = owner = d.owner(view.cursor, state, to) or view.cursor
        if d.owner(view.cursor, state, to) is None:
            say("not_this_step", f"step {view.cursor!r} does not perform {state!r} -> {to!r}")
        other = d.action(owner or "").get("performer_must_differ_from_step")
        if other:
            earlier = {f["actor"]["id"] for f in view.facts if f["kind"] == TRANSITION
                       and f["subject"] == UNIT + unit and f["payload"].get("at_step") == other}
            if actor.get("id") in earlier:
                say("performer_conflict", f"{actor.get('id')} acted on {unit!r} in step {other!r}; "
                    f"step {owner!r} requires a different performer")
        for entry in edge["guards"]:
            verdict = self._evaluate(entry["ref"], entry.get("config"), unit, state, to, view)
            out["verdicts"].append({"guard": entry["ref"], "verdict": verdict.verdict,
                                    "findings": list(verdict.findings), "evaluator": verdict.evaluator})
            if not verdict.passed:
                say(f"guard_{verdict.verdict}", f"guard {entry['ref']!r}: " + "; ".join(verdict.findings))
        return out

    def _evaluate(self, ref: str, config: Any, unit: str, state: str | None, to: str | None,
                  view: View) -> Verdict:
        guard = self.definition.guards[ref]
        implemented_by = guard.get("implemented_by", "")
        asset = self.definition.assets.get(implemented_by.partition(":")[2])
        return self.host.evaluate_guard(implemented_by, guard, asset, {
            "guard_id": ref, "config": config or {}, "unit_id": unit, "from_state": state, "to_state": to,
            "unit_states": dict(view.units), "workspace_root": str(self.host.workdir),
            "undertaking_id": self.undertaking_id})

    def _record_verdicts(self, unit: str, verdicts: list[dict[str, Any]]) -> None:
        for v in verdicts:
            self._note("guard_evaluated", UNIT + unit, {"id": v["evaluator"], "kind": "tool"}, v)

    def _record_move(self, view: View, unit: str, to: str, actor: dict[str, Any], edge: dict[str, Any] | None,
                     *, verdicts: list[dict[str, Any]], caused_by: str | None = None,
                     exceptional: bool = False, at_step: str | None = None) -> Result:
        try:
            fact, _ = self.ledger.append(
                kind=TRANSITION, subject=UNIT + unit, actor=actor, from_state=view.units[unit], to_state=to,
                definition_ref=self.definition.ref, caused_by=caused_by,
                payload={"event": edge["event"] if edge else None, "at_step": at_step or view.cursor,
                         "exceptional": exceptional,
                         "outcome": self.definition.unit_outcomes.get(to) if to in self.definition.terminal else None})
        except LedgerRefusal as refused:
            return _no("record_refused", f"the ledger refused the fact ({refused})")
        return Result(True, fact=fact, verdicts=verdicts,
                      info={"unit": unit, "from": view.units[unit], "to": to, "exceptional": exceptional})

    def _note(self, kind: str, subject: str, actor: dict[str, Any], payload: dict[str, Any],
              key: str | None = None) -> dict[str, Any]:
        fact, _ = self.ledger.append(kind=kind, subject=subject, actor=actor, key=key,
                                     definition_ref=self.definition.ref, payload=payload)
        return fact

    # ------------------------------------------------------------- conditions
    def _holds(self, cond: dict[str, Any] | None, view: View) -> tuple[bool, list[str]]:
        unmet: list[str] = []
        for op, arg in (cond or {}).items():
            if op in _COMMENTARY:
                continue
            if op == "all_of":
                for sub in arg:
                    unmet += self._holds(sub, view)[1]
            elif op == "work_units_in":
                stray = {u: s for u, s in view.units.items() if s not in arg}
                if stray:
                    unmet.append(f"not every {self.definition.unit_noun} is in {arg}: {stray}")
            elif op == "work_units_in_or_waiting":
                stray = {u: s for u, s in view.units.items() if s not in arg and not self.waiting_on(u, view)}
                if stray:
                    unmet.append(f"not every {self.definition.unit_noun} is in {arg} or held by a dependency: {stray}")
            elif op == "any_ready_work_unit_in":
                if not any(s in arg and not self.waiting_on(u, view) for u, s in view.units.items()):
                    unmet.append(f"no {self.definition.unit_noun} free of dependencies is in {arg}")
            elif op in ("any_work_unit_in", "at_least_one_work_unit_in"):
                if not any(s in arg for s in view.units.values()):
                    unmet.append(f"no {self.definition.unit_noun} is in {arg}")
            elif op == "artifact_present":
                if not self._present(arg):
                    unmet.append(f"artefact {arg!r} ({self.definition.artifacts.get(arg)}) is missing")
            elif op == "step_reached":
                if arg not in view.visited:
                    unmet.append(f"{arg!r} has not been reached")
            elif op == "guards_hold_now":
                for entry in arg:
                    for unit, state in sorted(view.units.items()):
                        if state in entry.get("for_work_units_in", [state]):
                            verdict = self._evaluate(entry["ref"], entry.get("config"), unit, state, None, view)
                            if not verdict.passed:
                                unmet.append(f"guard {entry['ref']!r} does not hold now for {unit!r}: "
                                             f"{verdict.verdict}: " + "; ".join(verdict.findings))
            else:  # unreachable for an established definition: refused at establishment
                unmet.append(f"condition {op!r} is not interpreted")
        return (not unmet, unmet)

    def _present(self, artifact_key: str) -> bool:
        pattern = self.definition.artifacts.get(artifact_key)
        return pattern is not None and any(self.host.workdir.glob(pattern))

    def _step_fulfilled(self, view: View) -> tuple[bool, list[str]]:
        d = self.definition
        sharing = d.members(view.cursor)
        step = d.steps[sharing[-1]]  # a shared position is fulfilled when its last step's condition holds
        unmet = self._holds((d.step_ext.get(step["id"]) or {}).get("completes_when"), view)[1]
        for a in [a for m in sharing for a in d.steps[m].get("expected_output_artifacts") or []]:
            if a.get("blocking") and not any(self.host.workdir.glob(a["path_pattern"])):
                unmet.append(f"blocking output {a['artifact_key']!r} ({a['path_pattern']}) is missing")
        if d.action(step["id"]).get("per") != PER_UNIT and not self._performed(view):
            unmet.append("the step's action has not been performed since the step was entered")
        return (not unmet, unmet)

    def _performed(self, view: View) -> bool:
        return any(f["kind"] == "performed" and f["payload"]["arrival"] == view.arrival for f in view.facts)

    def _enabled(self, view: View) -> list[dict[str, Any]]:
        leaves_from = self.definition.members(view.cursor)[-1]
        return [t for t in self.definition.progression
                if t["from"] == leaves_from and self._holds(t.get("when"), view)[0]]

    # ------------------------------------------------------------ progression
    def advance(self, *, actor: dict[str, Any], event: str | None = None) -> Result:
        """Take the undertaking to its next step, if the current one is fulfilled and exactly
        one declared progression is enabled (or the caller names the event)."""
        view = self.view()
        d = self.definition
        if view.outcome:
            return _no("finished", f"closed with outcome {view.outcome['outcome']!r}")
        if view.cursor not in d.steps:
            return _no("no_step", "progression has reached its last target")
        fulfilled, unmet = self._step_fulfilled(view)
        if not fulfilled:
            return _no("step_unfulfilled", f"step {view.cursor!r}: " + " | ".join(unmet))
        enabled = [t for t in self._enabled(view) if event is None or t.get("event") == event]
        if not enabled:
            return _no("no_progression", f"no declared progression from {view.cursor!r} is enabled"
                       + (f" for event {event!r}" if event else ""))
        if len(enabled) > 1:
            return _no("ambiguous", "several progressions are enabled; name the event: "
                       + ", ".join(repr(t.get("event")) for t in enabled))
        chosen = enabled[0]
        try:
            fact, _ = self.ledger.append(kind=TRANSITION, subject=CURSOR, actor=actor, from_state=view.cursor,
                                         to_state=chosen["to"], definition_ref=d.ref,
                                         payload={"event": chosen.get("event")})
        except LedgerRefusal as refused:
            return _no("record_refused", str(refused))
        result = Result(True, fact=fact, info={"from": view.cursor, "to": chosen["to"]})
        if chosen["to"] == d.final:
            result.info["judgement"] = str(self.judge(actor=actor))
        return result

    def judge(self, *, actor: dict[str, Any]) -> Result:
        """Judge the definition's declared fulfilment conditions; record the outcome if they hold."""
        view = self.view()
        if view.outcome:
            return Result(True, info={"outcome": view.outcome["outcome"], "already": True})
        spec = self.definition.completion
        met, unmet = self._holds({k: v for k, v in spec.items() if k != "outcome_when_met"}, view)
        if not met:
            return _no("conditions_unmet", " | ".join(unmet))
        rule = spec.get("outcome_when_met")
        outcome = rule
        if isinstance(rule, dict):
            outcome = next((name for state, name in (rule.get("if_any_work_unit_in") or {}).items()
                            if state in view.units.values()), rule.get("otherwise"))
        self._note("outcome", WHOLE, SELF, key="outcome", payload={
            "outcome": outcome, "basis": "declared conditions met", "on_behalf_of": actor.get("id"),
            "unit_outcomes": {u: self.definition.unit_outcomes.get(s) for u, s in sorted(view.units.items())}})
        return Result(True, info={"outcome": outcome})

    def close(self, outcome: str, *, actor: dict[str, Any], authority: str, reason: str) -> Result:
        """Close with a declared outcome the conditions do not produce: an attributed decision."""
        view = self.view()
        if view.outcome:
            return _no("finished", f"already closed with outcome {view.outcome['outcome']!r}")
        if outcome not in self.definition.outcomes:
            return _no("undeclared_outcome", f"{outcome!r} is not an outcome the recorded definition declares")
        if not reason.strip() or not self.host.holds_authority(actor, authority):
            return _no("not_authorised", f"{actor.get('id')} needs authority {authority!r} and a reason")
        decision = self._note("decision", WHOLE, actor, {"decision": "close", "authority": authority,
                                                         "reason": reason, "outcome": outcome})
        self.ledger.append(kind="outcome", subject=WHOLE, actor=actor, key="outcome", caused_by=decision["digest"],
                           definition_ref=self.definition.ref,
                           payload={"outcome": outcome, "basis": "decision", "open_units": {
                               u: s for u, s in view.units.items() if s not in self.definition.terminal}})
        return Result(True, info={"outcome": outcome})

    # ------------------------------------------------------------------ doing
    def sync_units(self, view: View | None = None) -> list[str]:
        """Record a unit for each artefact the decomposition names, where the step may add units."""
        view = view or self.view()
        dec = self.definition.decomposition
        pattern = (dec.get("one_unit_per") or {}).get("path_pattern")
        if not pattern or view.outcome:
            return []
        may = view.cursor == dec.get("created_by_step") or view.cursor in (dec.get("units_may_be_added_by_steps") or [])
        added = []
        found = {p.stem: p for p in sorted(self.host.workdir.glob(pattern)) if p.stem not in view.units and may}
        field_name = self.definition.dependencies.get("unit_field")
        depends = {u: [str(d) for d in self.host.read_unit(p).get(field_name) or []] if field_name else []
                   for u, p in found.items()}
        graph = {**view.depends_on, **depends}
        unknown = sorted({d for ds in depends.values() for d in ds} - set(graph) - set(view.units))
        loop = _cycle(graph)
        if unknown or loop:
            raise _UnitsRefused("units not recorded: " + (f"dependency on unknown unit(s) {unknown}" if unknown
                                else "the declared dependencies form a cycle: " + " -> ".join(loop)))
        for unit, path in found.items():
            _, written = self.ledger.append(
                kind=TRANSITION, subject=UNIT + unit, actor=SELF, from_state=None,
                to_state=self.definition.initial_state, definition_ref=self.definition.ref,
                key=f"unit-recorded:{unit}", payload={"at_step": view.cursor, "from_artifact": str(path.name),
                                                      "depends_on": depends[unit]})
            if written:
                added.append(unit)
        return added

    def run_step(self) -> Result:
        """Ask the host's capabilities to carry out what the current position entails, once
        (each of its steps in turn, where several share the position)."""
        view = self.view()
        if view.outcome or view.cursor not in self.definition.steps:
            return _no("no_step", "there is no step to carry out")
        activity: list[str] = []
        for step_id in self.definition.members(view.cursor):
            carried = self._carry_out(step_id, view, activity)
            if carried is not None:
                return carried
        try:
            added = self.sync_units()
        except _UnitsRefused as refused:
            return _no("units_refused", str(refused))
        if added:
            activity.append(f"recorded {self.definition.unit_noun}(s): {', '.join(added)}")
        return Result(True, info={"activity": activity})

    def _carry_out(self, step_id: str, view: View, activity: list[str]) -> Result | None:
        """One step's action. Returns a refusal, or nothing when it went through."""
        d = self.definition
        step, action = d.steps[step_id], d.action(step_id)
        for a in step.get("expected_input_artifacts") or []:
            if a.get("blocking") and not any(self.host.workdir.glob(a["path_pattern"])):
                return _no("input_missing", f"step {step_id!r} needs {a['artifact_key']!r} ({a['path_pattern']})")
        lacking = [c for c in action.get("needs_capability") or [] if not self.host.offers(c)]
        if lacking:
            return _no("capability_missing", f"step {step_id!r} needs capabilities this host does not offer: {lacking}")
        performer = self.host.performer_for(action.get("kind"))
        if performer is None:
            return _no("no_performer", f"this host has no performer for action kind {action.get('kind')!r}")
        base = {"undertaking": self.undertaking_id, "step": step_id, "role": step.get("role"),
                "kind": action.get("kind"), "prompt_path": step.get("prompt_path"),
                "workdir": str(self.host.workdir), "arrival": view.arrival}

        def ask(unit: str | None, extra: dict[str, Any]) -> None:
            now = self.view()
            provided = {c: self.host.provide(c, {"unit": unit, **base}) for c in action.get("needs_capability") or []}
            history = [f for f in now.facts if unit and f["subject"] == UNIT + unit]
            reply: Performed | None = performer({
                **base, **extra, "unit": unit, "unit_state": now.units.get(unit or ""), "units": dict(now.units),
                "available": self.available_moves(unit, now, step_id) if unit else
                {u: self.available_moves(u, now) for u in sorted(now.units)},
                "provided": provided,
                "history": [{"kind": f["kind"], "from": f["from_state"], "to": f["to_state"],
                             "actor": f["actor"]["id"], "payload": f["payload"]} for f in history]})
            if reply is None:
                return
            activity.append(f"{reply.actor.get('id')}: {reply.note}" if reply.note else str(reply.actor.get("id")))
            if unit is None and not extra:
                self._note("performed", WHOLE, reply.actor, {"step": step_id, "arrival": view.arrival,
                                                           "note": reply.note}, key=f"performed:{view.arrival}")
            for m in reply.moves:
                outcome = self.move(m.get("unit") or unit or "", m["to"], actor=reply.actor, event=m.get("event"))
                activity.append(f"  move {m.get('unit') or unit} -> {m['to']}: {outcome}")

        if action.get("per") != PER_UNIT:
            if not self._performed(view):
                ask(None, {})
        elif "runs" in action:
            what, _, ref = action["runs"].partition(":")
            if what != "guard" or ref not in d.guards:
                return _no("unsupported_action", f"this executor cannot run {action['runs']!r}")
            ran = []
            for unit in sorted(view.units):
                moves = self.available_moves(unit, self.view(), step_id)
                if not moves:
                    continue
                now = self.view()
                verdict = self._evaluate(ref, None, unit, now.units[unit], None, now)
                ran.append({"unit": unit, "guard": ref, "verdict": verdict.verdict, "findings": list(verdict.findings)})
                guarded = [m for m in moves if ref in m["guards"]]
                others = [m for m in moves if ref not in m["guards"]]
                target = guarded if verdict.verdict == "pass" else others if verdict.verdict == "fail" else []
                activity.append(f"ran {ref} for {unit}: {verdict.verdict} ({'; '.join(verdict.findings)})")
                if len(target) == 1:
                    outcome = self.move(unit, target[0]["to"], actor=SELF, event=target[0]["event"])
                    activity.append(f"  move {unit} -> {target[0]['to']}: {outcome}")
            if ran:
                ask(None, {"declared_runs": ran})
        else:
            for unit in sorted(view.units):
                if self.available_moves(unit, self.view(), step_id):
                    ask(unit, {})
        return None

    def run(self, max_ticks: int = 50) -> dict[str, Any]:
        """Drive the undertaking: carry out the step; move on when it is fulfilled AND a tick has
        passed in which no performer changed anything (so a move that is optional once the step's
        condition already holds still gets offered); stop when the undertaking is closed or
        nothing more can happen without someone else. Returns why it stopped."""
        log: list[str] = []
        idle = 0

        def effects(v: View) -> int:
            return sum(1 for f in v.facts if f["kind"] in (TRANSITION, "performed", "outcome"))

        for _ in range(max_ticks):
            view = self.view()
            if any(a.breaks_integrity or a.code in ("discontinuous", "competing") for a in view.anomalies):
                return {"stopped": "record_inconsistent", "log": log,
                        "detail": [f"line {a.line}: {a.code}: {a.detail}" for a in view.anomalies]}
            if view.outcome:
                return {"stopped": "closed", "outcome": view.outcome["outcome"], "log": log}
            if view.cursor not in self.definition.steps:
                judged = self.judge(actor=SELF)
                if judged.ok:
                    continue
                return {"stopped": "conditions_unmet", "log": log, "detail": [str(judged)]}
            reply = self.run_step()
            if not reply.ok:
                return {"stopped": "refused", "log": log, "detail": [str(reply)]}
            log += [f"[{view.cursor}] {line}" for line in reply.info["activity"]]
            if effects(self.view()) != effects(view):
                idle = 0
                continue  # something happened: offer the step's remaining moves before moving on
            moved = self.advance(actor=SELF)
            if moved.ok:
                log.append(f"[{view.cursor}] fulfilled and quiet -> {moved.info['to']}"
                           + (f" ({moved.info['judgement']})" if "judgement" in moved.info else ""))
            # Two ticks in a row that record no effect (a refusal is not an effect): nothing
            # more can happen without someone else.
            idle = 0 if effects(self.view()) != effects(view) else idle + 1
            if idle >= 2:
                return {"stopped": "stuck", "log": log, "detail": [str(moved)] + self._why_stuck()}
        return {"stopped": "tick_limit", "log": log}

    def _why_stuck(self) -> list[str]:
        view = self.view()
        idle = [f"{u} is {s!r}; " + (f"it waits on {self.waiting_on(u, view)}" if self.waiting_on(u, view)
                                    else f"step {view.cursor!r} declares no move from it")
                for u, s in sorted(view.units.items())
                if s not in self.definition.terminal and not self.available_moves(u, view)]
        return idle


class _UnitsRefused(Exception):
    pass


def _cycle(graph: dict[str, list[str]]) -> list[str]:
    """One cycle in the dependency graph, as a path, or nothing."""
    settled: set[str] = set()

    def walk(node: str, path: list[str]) -> list[str]:
        if node in path:
            return path[path.index(node):] + [node]
        if node in settled:
            return []
        for nxt in graph.get(node, []):
            found = walk(nxt, path + [node])
            if found:
                return found
        settled.add(node)
        return []

    for origin in sorted(graph):
        found = walk(origin, [])
        if found:
            return found
    return []


def _differences(recorded: Any, current: Any, where: str = "") -> list[str]:
    if isinstance(recorded, dict) and isinstance(current, dict):
        out: list[str] = []
        for k in sorted(set(recorded) | set(current)):
            if k not in current:
                out.append(f"{where}/{k}: only in the recorded definition")
            elif k not in recorded:
                out.append(f"{where}/{k}: only in the current source")
            else:
                out += _differences(recorded[k], current[k], f"{where}/{k}")
        return out
    if isinstance(recorded, list) and isinstance(current, list) and len(recorded) == len(current):
        return [d for i, (a, b) in enumerate(zip(recorded, current)) for d in _differences(a, b, f"{where}[{i}]")]
    return [] if recorded == current else [f"{where}: recorded {recorded!r}, current {current!r}"]
