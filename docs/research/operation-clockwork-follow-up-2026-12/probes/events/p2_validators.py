"""P2: the library's legality surfaces and Core's seams, on S-a/S-b/S-c inputs.
usage: python -I p2_validators.py 12|13
"""
import sys, json, tempfile, itertools
exec(open("/tmp/claude-0/s/948274972839/scratchpad/phase2/l3-probes/common.py").read())
print(select_events(sys.argv[1]))
import importlib.metadata as md
print("spec-kitty-cli", md.version("spec-kitty-cli"))

from spec_kitty_events import validate_transition as wire_validate
from spec_kitty_events.status import Lane as PkgLane, StatusTransitionPayload, ExecutionMode, _ALLOWED_TRANSITIONS

def wire(frm, to, *, force=False, reason=None, review_ref=None, evidence=None):
    p = StatusTransitionPayload(mission_slug="m", mission_id=None, wp_id="WP01", from_lane=PkgLane(frm) if frm else None,
        to_lane=PkgLane(to), actor="cli", force=force, reason=reason, execution_mode=ExecutionMode("direct_repo"),
        review_ref=review_ref, evidence=evidence, summary=None)
    r = wire_validate(p)
    return f"valid={r.valid} violations={list(r.violations)}"

print("\n== 1. Events status.validate_transition (the 'wire' validator)")
print("  _ALLOWED_TRANSITIONS size:", len(_ALLOWED_TRANSITIONS))
show("S-b in_progress->done unforced, no evidence", lambda: wire("in_progress", "done"))
ev = {"repos": [{"repo": "r", "branch": "b", "commit": "abc1234"}], "verification": [], "review": {"reviewer": "x", "verdict": "approved", "reference": "ref"}}
show("S-b in_progress->done unforced, with full evidence", lambda: wire("in_progress", "done", evidence=ev))
show("S-b done->in_progress unforced (authored reopen edge)", lambda: wire("done", "in_progress", reason="reopen"))
show("S-b planned->in_progress unforced (no claim state)", lambda: wire("planned", "in_progress"))
show("S-a in_review->planned unforced + review_ref (an edge of the shipped lifecycle: 'reset')", lambda: wire("in_review", "planned", review_ref="fb://1"))
show("S-a approved->planned unforced + review_ref", lambda: wire("approved", "planned", review_ref="fb://1"))
show("S-a in_progress->planned unforced + reason", lambda: wire("in_progress", "planned", reason="abandon"))
show("S-c prepare->assess", lambda: wire("prepare", "assess"))

print("\n== 2. Events conformance.validate_event('WPStatusChanged') and JSON schema on S-c / S-b payloads")
from spec_kitty_events.conformance import validate_event
def conf(frm, to, **kw):
    payload = {"mission_slug": "m", "wp_id": "WP01", "from_lane": frm, "to_lane": to, "actor": "cli", "force": False,
               "execution_mode": "direct_repo", **kw}
    r = validate_event(payload, "WPStatusChanged")
    return f"valid={r.valid} model={[str(v)[:110] for v in r.model_violations][:2]} schema={[str(v)[:110] for v in r.schema_violations][:2]}"
show("S-c prepare->assess", lambda: conf("prepare", "assess"))
show("S-b in_progress->done", lambda: conf("in_progress", "done"))
show("incumbent planned->claimed", lambda: conf("planned", "claimed"))

print("\n== 3. Core: lane argument, FSM, wp_state_for")
from specify_cli.status import transitions as core_tr
from specify_cli.status.wp_state import wp_state_for
from specify_cli.status.models import GuardContext, Lane as CoreLane
from specify_cli import status_lanes
print("  CANONICAL_LANES:", status_lanes.CANONICAL_LANES)
show("core validate_transition('prepare','assess')", lambda: core_tr.validate_transition("prepare", "assess"))
show("core validate_transition('assess','publish', force)", lambda: core_tr.validate_transition("assess", "publish", GuardContext(force=True, actor="a", reason="r")))
show("wp_state_for('assess')", lambda: wp_state_for("assess"))
show("core S-b in_progress->done unforced", lambda: core_tr.validate_transition("in_progress", "done", GuardContext(actor="a")))
show("core S-b planned->in_progress unforced", lambda: core_tr.validate_transition("planned", "in_progress", GuardContext(actor="a", workspace_context="x")))
show("core S-b done->in_progress unforced", lambda: core_tr.validate_transition("done", "in_progress", GuardContext(actor="a", reason="reopen")))
show("is_acceptable_ending('publish')", lambda: status_lanes.is_acceptable_ending("publish", has_provenance=True))
show("is_acceptable_ending('done')", lambda: status_lanes.is_acceptable_ending("done", has_provenance=False))
print("  TERMINAL_LANES", sorted(status_lanes.TERMINAL_LANES), "REVIEWED_LANES", sorted(status_lanes.REVIEWED_LANES), "NEVER_STARTED_LANES", sorted(status_lanes.NEVER_STARTED_LANES))

print("\n== 4. Core asks Events to set force: _wire_contract_allows_force_free over every backward pair of _FORWARD_ORDER")
from specify_cli.cli.commands.agent.tasks_transition_core import _wire_contract_allows_force_free, build_transition_plan
from specify_cli.cli.commands.agent.tasks_finalize_validation import _FORWARD_ORDER, _is_backward_transition
rows_ = []
for a, b in itertools.permutations([str(x) for x in _FORWARD_ORDER], 2):
    if not _is_backward_transition(a, b): continue
    core_ok, _ = core_tr.validate_transition(a, b, GuardContext(reason="r", review_ref="fb://1"))
    wire_ok = _wire_contract_allows_force_free(a, b, "r", "fb://1")
    if core_ok or wire_ok:
        rows_.append((a, b, core_ok, wire_ok, not (core_ok and wire_ok)))
print("  from -> to | core legal unforced (reason+review_ref) | events allows unforced | row written with force")
for r in rows_: print("   ", r)
show("S-c: _wire_contract_allows_force_free('assess','prepare')", lambda: _wire_contract_allows_force_free("assess", "prepare", "r", "fb://1"))
show("S-c: _is_backward_transition('assess','prepare')", lambda: _is_backward_transition("assess", "prepare"))
def plan(old, tgt, **kw):
    p = build_transition_plan(old_lane=old, target_lane=tgt, force=False, review_feedback_pointer=kw.get("fb"), arb_review_ref=None, note_text=kw.get("note"))
    return f"targets={[str(t) for t in p.transition_targets]} force={p.emit_force} reason={p.emit_reason!r} review_ref={p.emit_review_ref!r}"
show("plan in_review->planned (rejection) with feedback pointer", lambda: plan("in_review", "planned", fb="feedback://m/WP01/1"))
show("plan approved->planned with feedback pointer", lambda: plan("approved", "planned", fb="feedback://m/WP01/1"))
show("plan in_progress->planned with note", lambda: plan("in_progress", "planned", note="abandon"))
show("plan S-b in_progress->done (authored direct edge): hops move-task would emit", lambda: plan("in_progress", "done"))
show("plan S-b planned->in_progress (no claim state)", lambda: plan("planned", "in_progress"))

print("\n== 5. Core read path: typed parse, reducer.reduce (reduce_parsed) vs materialize (status.reduce on raw rows)")
from pathlib import Path
from specify_cli.status import store as core_store, reducer as core_reducer
from specify_cli.status.models import StatusEvent as CoreEvent
tmp = Path(tempfile.mkdtemp(prefix="l3probe-"))
sc_rows = [row("WP01", "genesis", "prepare", T(1)), row("WP01", "prepare", "assess", T(2)), row("WP01", "assess", "publish", T(3))]
sc_text = "".join(json.dumps(r) + "\n" for r in sc_rows)
show("core read_event_stream_from_text on S-c rows", lambda: core_store.read_event_stream_from_text(tmp, sc_text))
def core_objs(rows):
    return [CoreEvent(event_id=r["event_id"], mission_slug=r["mission_slug"], wp_id=r["wp_id"], from_lane=r["from_lane"], to_lane=r["to_lane"], at=r["at"],
                      actor=r["actor"], force=r["force"], execution_mode=r["execution_mode"], policy_metadata=r.get("policy_metadata")) for r in rows]
show("core reducer.reduce on Core row objects with S-c names", lambda: {k: v["lane"] for k, v in core_reducer.reduce(core_objs(sc_rows)).work_packages.items()})
show("core materialize_snapshot_from_text on S-c rows", lambda: core_reducer.materialize_snapshot_from_text(tmp, sc_text, existing_snapshot_text=None))
sb_rows = [row("WP01", "genesis", "planned", T(1)), row("WP01", "planned", "in_progress", T(2), policy_metadata={"agent": "claude", "shell_pid": 1}),
           row("WP01", "in_progress", "done", T(3))]
sb_text = "".join(json.dumps(r) + "\n" for r in sb_rows)
def mat_sb():
    s = core_reducer.materialize_snapshot_from_text(tmp, sb_text, existing_snapshot_text=None)
    wp = s.work_packages["WP01"]
    return f"lane={wp['lane']} agent={wp.get('agent')!r} implementer_of_record={wp.get('implementer_of_record')!r} summary={ {k:v for k,v in s.summary.items() if v} }"
show("core materialize on S-b (planned->in_progress->done, claimant in sidecar)", mat_sb)
from specify_cli.status import validate as core_validate
show("core status validate: legality replay on S-b log", lambda: core_validate.validate_transition_legality(sb_rows))
show("core status validate: schema on S-c row", lambda: core_validate.validate_event_schema(sc_rows[1]))
show("core status validate: legality replay on S-c log", lambda: core_validate.validate_transition_legality(sc_rows))

print("\n== 6. Rows that are not lane rows / rows with extra keys, through Core's reader")
extra_text = "".join(json.dumps(r) + "\n" for r in [
    row("WP01", "genesis", "planned", T(1), definition_ref="foundation::lifecycle:work-package", definition_digest="sha256:abc"),
    {"event_type": "WorkUnitProgressed", "event_id": "01HZZZZZZZZZZZZZZZZZZZ7000", "at": T(2), "unit_id": "U1", "from_state": "prepare", "to_state": "assess",
     "definition": {"ref": "xdefs::lifecycle:publication", "sha256": "abc"}}])
def rd():
    st = core_store.read_event_stream_from_text(tmp, extra_text)
    return f"transitions={len(st.transitions)} annotations={len(st.annotations)} to_dict_keeps_definition_ref={'definition_ref' in st.transitions[0].to_dict()}"
show("core reader: lane row with definition_ref + one event_type row with open names", rd)
show("core materialize on the same text", lambda: {k: v["lane"] for k, v in core_reducer.materialize_snapshot_from_text(tmp, extra_text, existing_snapshot_text=None).work_packages.items()})
show("core is_non_lane_event(event_type row)", lambda: core_store.is_non_lane_event(json.loads(extra_text.splitlines()[1])))
from specify_cli.migration.mission_state import _is_preserved_non_lane_row
show("doctor/repair _is_preserved_non_lane_row(event_type row)", lambda: _is_preserved_non_lane_row(json.loads(extra_text.splitlines()[1])))

print("\n== 7. Union merge and fork detection (git merge driver's check)")
from specify_cli.status.event_log_merge import merge_event_payloads, detect_concurrent_fork, _FORWARD_RANK
print("  _FORWARD_RANK:", _FORWARD_RANK)
b = [row("WP01", "genesis", "prepare", T(1)), row("WP01", "prepare", "assess", T(2))]
o = b + [row("WP01", "assess", "publish", T(3))]
t = b + [row("WP01", "assess", "prepare", T(4))]
show("union of S-c logs (row count)", lambda: len(merge_event_payloads(b, o, t)))
show("fork S-c: publish (terminal) vs rework from assess", lambda: detect_concurrent_fork(b, o, t))
t2 = b + [row("WP01", "assess", "withdrawn", T(4))]
show("fork S-c: two terminal states publish vs withdrawn", lambda: detect_concurrent_fork(b, o, t2))
ib = [row("WP01", "genesis", "planned", T(1)), row("WP01", "planned", "claimed", T(2)), row("WP01", "claimed", "in_progress", T(3)), row("WP01", "in_progress", "for_review", T(4)), row("WP01", "for_review", "in_review", T(5))]
show("fork incumbent: approved vs planned from in_review", lambda: (detect_concurrent_fork(ib, ib + [row("WP01", "in_review", "approved", T(6))], ib + [row("WP01", "in_review", "planned", T(7))]) or "None")[:90])
sbb = ib[:3]
show("fork S-b: in_progress->done vs in_progress->blocked", lambda: detect_concurrent_fork(sbb, sbb + [row("WP01", "in_progress", "done", T(4))], sbb + [row("WP01", "in_progress", "blocked", T(5))]))
show("fork S-b: in_progress->done vs in_progress->for_review (definition keeps an optional review)", lambda: detect_concurrent_fork(sbb, sbb + [row("WP01", "in_progress", "done", T(4))], sbb + [row("WP01", "in_progress", "for_review", T(5))]))
show("fork with the two event_type side-door rows only", lambda: detect_concurrent_fork([], [{"event_type": "WorkUnitProgressed", "event_id": "A"*26, "unit_id": "U1", "from_state": "assess", "to_state": "publish"}], [{"event_type": "WorkUnitProgressed", "event_id": "B"*26, "unit_id": "U1", "from_state": "assess", "to_state": "prepare"}]))
