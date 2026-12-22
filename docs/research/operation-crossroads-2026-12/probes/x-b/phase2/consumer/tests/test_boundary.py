"""Behaviour at the executor's boundary: what a caller is told and what the record holds.

No test reaches into the executor's internals; each drives it through establish / resume /
run / move / override / close / status and then reads the ledger file.

    python3 -m unittest discover -s tests -v
"""
from __future__ import annotations

import copy
import json
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path
from typing import Any

from scenarios import own_copies
from scenarios.hosts import ACCEPT, DEFINITIONS, HOSTS
from xb.capabilities import PASS, Host, Performed, Verdict
from xb.executor import DefinitionRefused, Executor
from xb.ledger import TRANSITION, Ledger, LedgerRefusal, digest_of, seal

HERE = Path(__file__).resolve().parent.parent
OPERATOR = {"id": "human:operator", "kind": "human"}
ARCHITECT = {"id": "human:architect", "kind": "human"}
SOMEONE = {"id": "agent:someone", "kind": "agent"}
OWN_OUTCOME = {"software-delivery": "merged", "architectural-research": "published",
               "retirement": "liability-absent"}
STRAIGHT = {"architectural-research": {"no-loop"}, "retirement": {"no-residue"}, "software-delivery": set()}


def document(defn: str) -> dict[str, Any]:
    return json.loads((DEFINITIONS / "resolved" / f"{defn}.definition.json").read_text(encoding="utf-8"))


def moves(record: Path) -> list[tuple[str, Any, str]]:
    return [(f["subject"], f["from_state"], f["to_state"]) for f in Ledger(record).read().facts
            if f["kind"] == TRANSITION]


def facts(record: Path, kind: str) -> list[dict[str, Any]]:
    return Ledger(record).read().of_kind(kind)


class Case(unittest.TestCase):
    def setUp(self) -> None:
        self._tmp = tempfile.TemporaryDirectory()
        self.addCleanup(self._tmp.cleanup)
        self.dir = Path(self._tmp.name)
        self.n = 0

    def place(self) -> tuple[Path, Path]:
        self.n += 1
        work = self.dir / f"w{self.n}"
        work.mkdir()
        return work, self.dir / f"r{self.n}.jsonl"

    def start(self, defn: str, variant: set[str] | None = None, doc: dict | None = None, **kw: Any):
        work, record = self.place()
        host = HOSTS[defn](work, variant=frozenset(variant or ()), **kw)
        ex = Executor.establish(doc or document(defn), ledger=Ledger(record), host=host, actor=OPERATOR,
                                undertaking_id="t", accept_uninterpreted=ACCEPT.get(defn, ()))
        return ex, work, record

    def again(self, defn: str, work: Path, record: Path, variant: set[str] | None = None, **kw: Any) -> Executor:
        current = kw.pop("current_document", None)
        return Executor.resume(ledger=Ledger(record), host=HOSTS[defn](work, variant=frozenset(variant or ()), **kw),
                               current_document=current)


class NonPreconfigured(Case):
    def test_executor_source_holds_no_definition_identifier(self) -> None:
        done = subprocess.run([sys.executable, "tools/check_no_identifiers.py"], cwd=HERE, capture_output=True, text=True)
        self.assertEqual(done.returncode, 0, done.stdout)

    def test_the_check_would_catch_one(self) -> None:
        planted = self.dir / "planted.py"
        planted.write_text("if state == 'for_review':\n    pass\n", encoding="utf-8")
        done = subprocess.run([sys.executable, "tools/check_no_identifiers.py", str(planted)], cwd=HERE,
                              capture_output=True, text=True)
        self.assertEqual(done.returncode, 1)
        self.assertIn("for_review", done.stdout)

    def test_a_definition_with_every_identifier_invented_runs_the_same(self) -> None:
        """Stronger than a grep: two definitions of one shape and disjoint vocabularies give
        records of one shape."""
        shapes = []
        for tag in ("q", "zz"):
            work, record = self.place()
            host = Host(work)

            def perform(req: dict[str, Any], tag: str = tag) -> Performed:
                if req["unit"] is None:
                    (Path(req["workdir"]) / f"{tag}-items").mkdir(exist_ok=True)
                    (Path(req["workdir"]) / f"{tag}-items" / "one.txt").write_text("x", encoding="utf-8")
                    return Performed(SOMEONE)
                return Performed(SOMEONE, [{"unit": req["unit"], "to": req["available"][0]["to"]}])

            host.register_performer(None, perform)
            host.register_guard("builtin", f"{tag}-g", lambda request: Verdict(PASS, ("ok",), "test"))
            ex = Executor.establish(toy(tag), ledger=Ledger(record), host=host, actor=OPERATOR, undertaking_id="t")
            result = ex.run()
            self.assertEqual((result["stopped"], result["outcome"]), ("closed", f"{tag}-finished"))
            shapes.append([(s.replace(tag, "#"), str(a).replace(tag, "#"), b.replace(tag, "#"))
                           for s, a, b in moves(record)])
        self.assertEqual(shapes[0], shapes[1])
        self.assertGreater(len(shapes[0]), 4)


def toy(tag: str) -> dict[str, Any]:
    s = [f"{tag}-s{i}" for i in range(3)]
    return {"id": f"{tag}-type", "contract": {
        "mission_type": {"id": f"{tag}-type", "steps": [
            {"id": f"{tag}-open", "expected_output_artifacts": [
                {"artifact_key": f"{tag}.items", "path_pattern": f"{tag}-items/*.txt", "blocking": True}]},
            {"id": f"{tag}-work"}]},
        "lifecycles": {f"{tag}-life": {"initial": s[0], "states": [{"id": s[0]}, {"id": s[1]},
                                                                   {"id": s[2], "terminal": True}],
                                       "transitions": [{"from": s[0], "to": s[1]},
                                                       {"from": s[1], "to": s[2], "guard": [{"ref": f"{tag}-g"}]}]}},
        "guards": {f"{tag}-g": {"id": f"{tag}-g", "implemented_by": f"builtin:{tag}-g"}}},
        "extension": {
            "work_unit_lifecycle": {"lifecycle": f"{tag}-life", "unit_noun": f"{tag}-thing"},
            "decomposition": {"created_by_step": f"{tag}-open", "one_unit_per": {"path_pattern": f"{tag}-items/*.txt"}},
            "progression": {"initial": f"{tag}-open", "transitions": [
                {"from": f"{tag}-open", "to": f"{tag}-work"}, {"from": f"{tag}-work", "to": f"{tag}-over"}]},
            "steps": {f"{tag}-work": {"work_unit_moves": [{"from": s[0], "to": s[1]}, {"from": s[1], "to": s[2]}],
                                      "completes_when": {"work_units_in": [s[2]]},
                                      "action": {"kind": f"{tag}-kind", "per": "work_unit"}}},
            "terminal_outcomes": {"work_unit": {s[2]: f"{tag}-ok"}, "undertaking": [{"id": f"{tag}-finished"}]},
            "completion": {"all_of": [{"work_units_in": [s[2]]}, {"step_reached": f"{tag}-over"}],
                           "outcome_when_met": f"{tag}-finished"}}}


class EachDefinition(Case):
    def test_runs_to_its_own_outcome_and_state_is_the_record(self) -> None:
        for defn, outcome in OWN_OUTCOME.items():
            with self.subTest(defn):
                ex, work, record = self.start(defn, STRAIGHT[defn])
                result = ex.run()
                self.assertEqual((result["stopped"], result["outcome"]), ("closed", outcome))
                fresh = self.again(defn, work, record).status()  # new objects, record only
                self.assertEqual(fresh["outcome"], outcome)
                self.assertEqual(fresh, ex.status())
                terminal = set(ex.definition.terminal)
                self.assertTrue(all(s in terminal for s in fresh["units"].values()))
                digests = {f["definition_ref"]["digest"] for f in Ledger(record).read().facts}
                self.assertEqual(digests, {ex.definition.digest})
                self.assertTrue(all(f["actor"].get("id") for f in Ledger(record).read().facts))

    def test_loops_take_the_declared_back_edge(self) -> None:
        for defn, (back_from, back_to) in {"architectural-research": ("challenge-findings", "investigate"),
                                           "retirement": ("qualify-absence", "characterise-guarantees")}.items():
            with self.subTest(defn):
                ex, _, record = self.start(defn)
                self.assertEqual(ex.run()["outcome"], OWN_OUTCOME[defn])
                self.assertIn(("@progression", back_from, back_to), moves(record))

    def test_retained_unit_gives_the_other_declared_outcome(self) -> None:
        ex, _, _ = self.start("retirement", {"no-residue", "retain-L2"})
        self.assertEqual(ex.run()["outcome"], "partly-retained")
        self.assertEqual(ex.status()["unit_outcomes"], {"L1": "complete", "L2": "abandoned-with-reason"})

    def test_a_guard_refuses_then_passes_once_the_evidence_exists(self) -> None:
        slips = {"architectural-research": ("forget-source", "evidence-cited"),
                 "retirement": ("uncovered-guarantee", "kept-guarantees-covered"),
                 "software-delivery": ("forget-checks", "spec-kitty-pre-review")}
        for defn, (slip, guard) in slips.items():
            with self.subTest(defn):
                ex, _, record = self.start(defn, STRAIGHT[defn] | {slip})
                self.assertEqual(ex.run()["outcome"], OWN_OUTCOME[defn])
                verdicts = [f["payload"]["verdict"] for f in facts(record, "guard_evaluated")
                            if f["payload"]["guard"] == guard and f["subject"] == facts(record, "refused")[0]["subject"]]
                self.assertEqual(verdicts[:2], ["fail", "pass"])
                self.assertEqual(facts(record, "refused")[0]["payload"]["code"], "guard_fail")

    def test_illegal_moves_are_refused_and_record_no_transition(self) -> None:
        for defn in OWN_OUTCOME:
            with self.subTest(defn):
                ex, _, record = self.start(defn, STRAIGHT[defn])
                while not any(ex.status()["available_moves"].values()):
                    ex.run(max_ticks=1)
                status = ex.status()
                unit, state = sorted(status["units"].items())[0]
                before = moves(record)
                reachable = {e["to"] for e in ex.definition.edges if e["from"] == state}
                unreachable = next(s for s in ex.definition.states if s not in reachable and s != state)
                self.assertEqual(ex.move(unit, "no-such-state", actor=SOMEONE).refusal.code, "undeclared_state")
                self.assertEqual(ex.move("nobody", state, actor=SOMEONE).refusal.code, "unknown_unit")
                self.assertEqual(ex.move(unit, unreachable, actor=SOMEONE).refusal.code, "undeclared_transition")
                self.assertEqual(moves(record), before)
                self.assertEqual(ex.status()["units"], status["units"])

    def test_a_move_declared_by_the_lifecycle_but_not_by_the_step_is_refused(self) -> None:
        ex, _, _ = self.start("software-delivery")
        while ex.status()["step"] != "implement":
            ex.run(max_ticks=1)
        self.assertEqual(ex.move("WP01", "blocked", actor=SOMEONE).refusal.code, "not_this_step")

    def test_override_is_an_attributed_decision_with_a_reason(self) -> None:
        for defn in OWN_OUTCOME:
            with self.subTest(defn):
                ex, _, record = self.start(defn, STRAIGHT[defn])
                while not ex.status()["units"]:
                    ex.run(max_ticks=1)
                unit, state = sorted(ex.status()["units"].items())[0]
                reachable = {e["to"] for e in ex.definition.edges if e["from"] == state}
                target = next(s for s in sorted(ex.definition.terminal) if s not in reachable)
                self.assertEqual(ex.override(unit, target, actor=SOMEONE, authority="architect", reason="r").refusal.code,
                                 "not_authorised")
                self.assertEqual(ex.override(unit, target, actor=ARCHITECT, authority="architect", reason="").refusal.code,
                                 "no_reason")
                self.assertEqual(ex.override(unit, "no-such-state", actor=ARCHITECT, authority="architect",
                                             reason="r").refusal.code, "undeclared_state")
                self.assertEqual(facts(record, "decision"), [])
                self.assertTrue(ex.override(unit, target, actor=ARCHITECT, authority="architect", reason="ruling 7").ok)
                decision = facts(record, "decision")[0]
                self.assertEqual(decision["actor"]["id"], "human:architect")
                self.assertEqual(decision["payload"]["reason"], "ruling 7")
                self.assertEqual(decision["payload"]["sets_aside"][0]["code"], "undeclared_transition")
                moved = [f for f in facts(record, TRANSITION) if f["caused_by"] == decision["digest"]]
                self.assertEqual([(f["from_state"], f["to_state"], f["payload"]["exceptional"]) for f in moved],
                                 [(state, target, True)])

    def test_override_of_a_permitted_move_is_refused(self) -> None:
        ex, _, _ = self.start("architectural-research")
        while not any(ex.status()["available_moves"].values()):
            ex.run(max_ticks=1)
        result = ex.override("L1", "investigating", actor=ARCHITECT, authority="architect", reason="r")
        self.assertEqual(result.refusal.code, "nothing_to_override")

    def test_interrupted_at_any_tick_and_resumed_from_the_record_alone(self) -> None:
        for defn in OWN_OUTCOME:
            ex, _, reference = self.start(defn)
            ex.run()
            want = moves(reference)
            for ticks in range(1, 16):
                with self.subTest(defn=defn, ticks=ticks):
                    ex, work, record = self.start(defn)
                    ex.run(max_ticks=ticks)
                    del ex  # nothing in memory survives
                    result = self.again(defn, work, record).run()
                    self.assertEqual(result["outcome"], OWN_OUTCOME[defn])
                    self.assertEqual(moves(record), want)  # nothing lost, nothing duplicated
                    before = record.read_bytes()
                    self.again(defn, work, record).run()
                    self.assertEqual(record.read_bytes(), before)

    def test_killed_inside_a_performer_and_resumed_in_a_new_process(self) -> None:
        done = subprocess.run([sys.executable, "-m", "scenarios.run", "f-interrupt:architectural-research"],
                              cwd=HERE, capture_output=True, text=True)
        self.assertIn("process 1 exit code: 17", done.stdout)
        self.assertIn("in order: True", done.stdout)
        self.assertIn("changed the record: False", done.stdout)

    def test_the_run_continues_on_the_recorded_definition_and_reports_the_difference(self) -> None:
        for defn in OWN_OUTCOME:
            with self.subTest(defn):
                ex, work, record = self.start(defn, STRAIGHT[defn])
                ex.run(max_ticks=5)
                changed = copy.deepcopy(document(defn))
                next(iter(changed["contract"]["lifecycles"].values()))["transitions"] = []
                changed["extension"]["completion"]["outcome_when_met"] = "something-else"
                again = self.again(defn, work, record, STRAIGHT[defn], current_document=changed)
                drift = again.status()["definition_drift"]
                self.assertEqual(drift["recorded_digest"], ex.definition.digest)
                self.assertNotEqual(drift["current_digest"], drift["recorded_digest"])
                self.assertTrue(any("outcome_when_met" in d for d in drift["differences"]))
                self.assertEqual(again.run()["outcome"], OWN_OUTCOME[defn])
                self.assertIsNone(self.again(defn, work, record, current_document=document(defn)).drift)


class Capabilities(Case):
    def test_pack_code_is_refused_unless_the_host_grants_it(self) -> None:
        for defn in ("architectural-research", "retirement"):
            with self.subTest(defn):
                ex, work, record = self.start(defn, STRAIGHT[defn], grant_pack_code=False)
                result = ex.run()
                self.assertEqual(result["stopped"], "stuck")
                refused = facts(record, "refused")
                self.assertTrue(refused and all(f["payload"]["code"] == "guard_unavailable" for f in refused))
                self.assertIn("not granted pack code execution", refused[0]["payload"]["reason"])
                self.assertFalse(any(v["payload"]["verdict"] == "pass" for v in facts(record, "guard_evaluated")))
                granted = self.again(defn, work, record, STRAIGHT[defn], grant_pack_code=True)
                self.assertEqual(granted.run()["outcome"], OWN_OUTCOME[defn])

    def test_a_builtin_guard_the_host_does_not_implement_is_unavailable_not_passed(self) -> None:
        work, record = self.place()
        host = HOSTS["software-delivery"](work)
        host._guards.pop(("builtin", "dependency-ready"))  # a host without that implementation
        ex = Executor.establish(document("software-delivery"), ledger=Ledger(record), host=host, actor=OPERATOR,
                                undertaking_id="t", accept_uninterpreted=ACCEPT["software-delivery"])
        self.assertEqual(ex.run()["stopped"], "stuck")
        self.assertEqual(facts(record, "refused")[0]["payload"]["code"], "guard_unavailable")

    def test_a_missing_declared_capability_stops_the_step(self) -> None:
        ex, _, _ = self.start("retirement", {"no-residue"}, isolated=False)
        result = ex.run()
        self.assertEqual(result["stopped"], "refused")
        self.assertIn("capability_missing", result["detail"][0])

    def test_the_challenger_must_differ_from_the_investigator(self) -> None:
        ex, _, record = self.start("architectural-research", {"same-performer"})
        self.assertEqual(ex.run()["stopped"], "stuck")
        self.assertIn("performer_conflict", {f["payload"]["code"] for f in facts(record, "refused")})

    def test_dependency_between_units_is_enforced_only_through_the_host_guard(self) -> None:
        ex, _, _ = self.start("software-delivery", {"dependent"})
        result = ex.run()
        self.assertEqual(result["stopped"], "stuck")  # as written: finding F-3
        refused = ex.move("WP02", "claimed", actor=SOMEONE)
        self.assertEqual(refused.refusal.code, "guard_fail")
        self.assertIn("WP01", refused.refusal.reason)
        ready = frozenset({"for_review", "in_review", "approved", "done"})
        ex, _, record = self.start("software-delivery", {"dependent"}, ready_states=ready)
        self.assertEqual(ex.run()["outcome"], "merged")
        order = [m for m in moves(record) if m[2] in ("claimed", "for_review")]
        self.assertLess(order.index(("unit:WP01", "in_progress", "for_review")),
                        order.index(("unit:WP02", "planned", "claimed")))


class Definitions(Case):
    def test_uninterpretable_extension_content_is_refused_unless_explicitly_accepted(self) -> None:
        work, record = self.place()
        with self.assertRaises(DefinitionRefused) as raised:
            Executor.establish(document("software-delivery"), ledger=Ledger(record),
                               host=HOSTS["software-delivery"](work), actor=OPERATOR, undertaking_id="t")
        self.assertIn("decomposition.dependencies_from", str(raised.exception))
        self.assertFalse(record.exists())
        ex, _, record = self.start("software-delivery")
        self.assertEqual(facts(record, "established")[0]["payload"]["accepted_uninterpreted"], sorted(ACCEPT["software-delivery"]))

    def test_malformed_definitions_are_refused(self) -> None:
        cases = {
            "unknown condition": lambda d: d["extension"]["completion"]["all_of"].append({"moon_is_full": True}),
            "move the lifecycle lacks": lambda d: d["extension"]["steps"]["investigate"]["work_unit_moves"].append(
                {"from": "accepted", "to": "proposed"}),
            "unsupplied guard": lambda d: d["contract"]["guards"].pop("evidence-cited"),
            "unbound lifecycle": lambda d: d["extension"]["work_unit_lifecycle"].update(lifecycle="nope"),
            "outcome for a non-terminal state": lambda d: d["extension"]["terminal_outcomes"]["work_unit"].update(
                proposed="complete"),
        }
        for name, damage in cases.items():
            with self.subTest(name):
                doc = document("architectural-research")
                damage(doc)
                work, record = self.place()
                with self.assertRaises(DefinitionRefused):
                    Executor.establish(doc, ledger=Ledger(record), host=HOSTS["architectural-research"](work),
                                       actor=OPERATOR, undertaking_id="t")

    def test_closing_by_decision_takes_a_declared_outcome_and_ends_everything(self) -> None:
        ex, _, record = self.start("architectural-research")
        ex.run(max_ticks=5)
        self.assertEqual(ex.close("merged", actor=ARCHITECT, authority="architect", reason="r").refusal.code,
                         "undeclared_outcome")
        self.assertEqual(ex.close("inconclusive", actor=SOMEONE, authority="architect", reason="r").refusal.code,
                         "not_authorised")
        self.assertTrue(ex.close("inconclusive", actor=ARCHITECT, authority="architect", reason="withdrawn").ok)
        self.assertEqual(ex.move("L1", "accepted", actor=ARCHITECT).refusal.code, "finished")
        self.assertEqual(ex.run()["outcome"], "inconclusive")
        self.assertEqual(facts(record, "decision")[-1]["payload"]["reason"], "withdrawn")

    def test_finding_an_override_into_a_terminal_state_is_caught_only_where_fulfilment_is_rechecked(self) -> None:
        ex, _, _ = self.start("retirement", {"no-residue"})
        ex.run(max_ticks=1)
        self.assertTrue(ex.override("L1", "absent", actor=ARCHITECT, authority="architect", reason="trust me").ok)
        self.assertEqual(ex.run()["stopped"], "conditions_unmet")  # guards_hold_now re-checks absence
        ex, _, _ = self.start("software-delivery")
        while not ex.status()["units"]:
            ex.run(max_ticks=1)
        self.assertTrue(ex.override("WP01", "done", actor=ARCHITECT, authority="architect", reason="trust me").ok)
        self.assertEqual(ex.run()["outcome"], "merged")  # the control's conditions cannot tell

    def test_finding_rework_in_the_control_has_no_way_back_as_written(self) -> None:
        ex, _, _ = self.start("software-delivery", {"reject-once"})
        result = ex.run()
        self.assertEqual((result["stopped"], ex.status()["step"]), ("stuck", "review"))

    def test_finding_a_unit_added_during_the_absence_check_strands_the_step_as_written(self) -> None:
        ex, _, _ = self.start("retirement", {"new-liability"})
        self.assertEqual(ex.run()["stopped"], "stuck")
        doc = document("retirement")
        doc["extension"]["steps"]["qualify-absence"]["completes_when"]["work_units_in"].append("identified")
        ex, _, _ = self.start("retirement", {"new-liability"}, doc=doc)
        self.assertEqual(ex.run()["outcome"], "liability-absent")
        self.assertEqual(set(ex.status()["units"]), {"L1", "L2", "L3"})


class Phase1b(Case):
    """Own copies of the control (scenarios/own_copies.py); the supplied files are not edited."""

    def steps(self, record: Path) -> list[str]:
        return [m[2] for m in moves(record) if m[0] == "@progression"]

    def test_the_supplied_definitions_are_untouched_by_the_copies(self) -> None:
        before = digest_of(document("software-delivery"))
        for build in (own_copies.control_v2a, lambda: own_copies.control_v2a_dependencies(["done"]),
                      lambda: own_copies.control_v2b(["approved", "done"])):
            doc, changes = build()
            self.assertTrue(changes)
            self.assertEqual(doc["contract"], document("software-delivery")["contract"])  # extension only
        self.assertEqual(digest_of(document("software-delivery")), before)

    def test_v2a_rework_runs_over_a_declared_back_edge(self) -> None:
        ex, _, record = self.start("software-delivery", {"reject-once"}, doc=own_copies.control_v2a()[0])
        self.assertEqual(ex.run()["outcome"], "merged")
        self.assertIn(("@progression", "review", "implement"), moves(record))
        self.assertEqual(moves(record).count(("unit:WP01", "in_review", "in_progress")), 1)

    def test_declared_dependency_is_computed_not_discovered_by_refusal(self) -> None:
        for satisfied, accepts in ((["approved", "done"], 1), (["done"], 2)):
            with self.subTest(satisfied=satisfied):
                doc = own_copies.control_v2a_dependencies(satisfied)[0]
                ex, _, record = self.start("software-delivery", {"dependent"}, doc=doc, ready_states=frozenset(satisfied))
                while ex.status()["step"] != "implement":
                    ex.run(max_ticks=1)
                status = ex.status()
                self.assertEqual(status["waiting_on"], {"WP02": ["WP01"]})
                self.assertEqual(status["available_moves"]["WP02"], [])
                self.assertTrue(status["available_moves"]["WP01"])
                self.assertEqual(ex.run()["outcome"], "merged")
                self.assertEqual(facts(record, "refused"), [])
                order = [(m[0], m[2]) for m in moves(record)]
                self.assertLess(order.index(("unit:WP01", satisfied[0])), order.index(("unit:WP02", "claimed")))
                self.assertEqual(self.steps(record).count("accept"), accepts)

    def test_asking_for_a_held_unit_is_refused_by_the_executor_before_any_guard(self) -> None:
        doc = own_copies.control_v2a_dependencies(["done"])[0]
        ex, _, record = self.start("software-delivery", {"dependent"}, doc=doc)
        while ex.status()["step"] != "implement":
            ex.run(max_ticks=1)
        refused = ex.move("WP02", "claimed", actor=SOMEONE)
        self.assertEqual(refused.refusal.code, "dependency_unsatisfied")

    def test_a_dependency_cycle_or_an_unknown_dependency_is_refused_when_units_are_recorded(self) -> None:
        doc = own_copies.control_v2a_dependencies(["done"])[0]
        ex, work, _ = self.start("software-delivery", {"cyclic"}, doc=doc)
        result = ex.run()
        self.assertEqual(result["stopped"], "refused")
        self.assertIn("cycle: WP01 -> WP02 -> WP01", result["detail"][0])
        self.assertEqual(ex.status()["units"], {})
        (work / "tasks" / "WP01.md").write_text("---\ndependencies: [WP09]\n---\n", encoding="utf-8")
        self.assertIn("unknown unit(s) ['WP09']", ex.run()["detail"][0])

    def test_a_dependency_satisfied_in_an_undeclared_state_is_refused_at_establishment(self) -> None:
        work, record = self.place()
        with self.assertRaises(DefinitionRefused):
            Executor.establish(own_copies.control_v2a_dependencies(["no-such-state"])[0], ledger=Ledger(record),
                               host=HOSTS["software-delivery"](work), actor=OPERATOR, undertaking_id="t",
                               accept_uninterpreted=ACCEPT["software-delivery"])

    def test_v2b_units_keep_their_own_pace_through_steps_that_share_a_position(self) -> None:
        satisfied = ["approved", "done"]
        ex, work, record = self.start("software-delivery", {"reject-once", "dependent"},
                                      doc=own_copies.control_v2b(satisfied)[0], ready_states=frozenset(satisfied))
        ex.run(max_ticks=9)
        del ex
        self.assertEqual(self.again("software-delivery", work, record, {"reject-once", "dependent"},
                                    ready_states=frozenset(satisfied)).run()["outcome"], "merged")
        self.assertEqual(self.steps(record), ["discovery", "specify", "plan", "tasks", "analyze", "implement", "accept", "end"])
        self.assertEqual(facts(record, "refused"), [])
        by_step = {(f["to_state"], f["payload"]["at_step"]) for f in facts(record, TRANSITION)
                   if f["subject"].startswith("unit:") and f["from_state"]}
        self.assertLessEqual({("claimed", "implement"), ("in_review", "review"), ("approved", "review"),
                              ("in_progress", "review"), ("done", "accept")}, by_step)

    def test_v2b_a_shared_position_needs_per_unit_steps(self) -> None:
        doc = own_copies.control_v2b(["done"])[0]
        doc["extension"]["progression"]["unit_paced"] = [["review", "accept"]]
        work, record = self.place()
        with self.assertRaises(DefinitionRefused):
            Executor.establish(doc, ledger=Ledger(record), host=HOSTS["software-delivery"](work), actor=OPERATOR,
                               undertaking_id="t", accept_uninterpreted=ACCEPT["software-delivery"])


class LedgerAlone(Case):
    def ledger(self) -> Ledger:
        return Ledger(self.dir / "l.jsonl")

    def test_it_checks_continuity_and_never_legality(self) -> None:
        ledger = self.ledger()
        ledger.append(kind=TRANSITION, subject="x", actor=SOMEONE, from_state=None, to_state="any name")
        ledger.append(kind=TRANSITION, subject="x", actor=SOMEONE, from_state="any name", to_state="another")
        with self.assertRaises(LedgerRefusal) as raised:
            ledger.append(kind=TRANSITION, subject="x", actor=SOMEONE, from_state="any name", to_state="third")
        self.assertEqual(raised.exception.code, "discontinuous")
        self.assertEqual(ledger.read().states, {"x": "another"})

    def test_facts_need_an_actor_and_keys_are_idempotent(self) -> None:
        ledger = self.ledger()
        with self.assertRaises(LedgerRefusal):
            ledger.append(kind="note", subject="x", actor={})
        first, written = ledger.append(kind="note", subject="x", actor=SOMEONE, key="k")
        second, written_again = ledger.append(kind="note", subject="x", actor=SOMEONE, key="k")
        self.assertEqual((written, written_again, first["digest"]), (True, False, second["digest"]))
        self.assertEqual(len(ledger.read().facts), 1)

    def _three(self) -> tuple[Ledger, list[str]]:
        ledger = self.ledger()
        for a, b in ((None, "a"), ("a", "b"), ("b", "c")):
            ledger.append(kind=TRANSITION, subject="x", actor=SOMEONE, from_state=a, to_state=b)
        return ledger, ledger.path.read_text(encoding="utf-8").splitlines(keepends=True)

    def test_a_missing_predecessor_is_reported_and_blocks_writing(self) -> None:
        ledger, lines = self._three()
        ledger.path.write_text(lines[0] + lines[2], encoding="utf-8")
        fold = ledger.read()
        self.assertEqual([a.code for a in fold.anomalies], ["missing_predecessor", "discontinuous"])
        self.assertEqual(fold.states, {"x": "a"})
        with self.assertRaises(LedgerRefusal) as raised:
            ledger.append(kind="note", subject="x", actor=SOMEONE)
        self.assertEqual(raised.exception.code, "record_damaged")

    def test_a_duplicate_is_applied_once(self) -> None:
        ledger, lines = self._three()
        ledger.path.write_text("".join(lines) + lines[1] + lines[2], encoding="utf-8")
        fold = ledger.read()
        self.assertEqual([a.code for a in fold.anomalies], ["duplicate", "duplicate"])
        self.assertEqual((len(fold.facts), fold.states), (3, {"x": "c"}))

    def test_two_writes_against_one_view_first_holds_other_is_reported_not_chosen_between(self) -> None:
        ledger, _ = self._three()
        fold = ledger.read()
        for to in ("left", "right"):
            ledger.write_raw(seal({"kind": TRANSITION, "subject": "x", "actor": SOMEONE, "at": "t", "from_state": "c",
                                   "to_state": to, "definition_ref": None, "caused_by": None, "key": None,
                                   "payload": {}, "seq": 4, "prev": fold.head}))
        fold = ledger.read()
        self.assertEqual([a.code for a in fold.anomalies], ["fork", "competing"])
        self.assertEqual(fold.states, {"x": "left"})

    def test_a_torn_tail_and_an_altered_line_are_detected(self) -> None:
        ledger, lines = self._three()
        ledger.path.write_text("".join(lines)[:-25], encoding="utf-8")
        self.assertEqual([a.code for a in ledger.read().anomalies], ["torn_tail"])
        ledger.path.write_text(lines[0] + lines[1].replace('"to_state":"b"', '"to_state":"z"') + lines[2], encoding="utf-8")
        self.assertIn("altered", [a.code for a in ledger.read().anomalies])


if __name__ == "__main__":
    unittest.main()
