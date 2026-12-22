"""P3: strict reducer on S-b; claim via annotation; the fields Core writes on a row; skew among incumbent edges.
usage: python -I p3_misc.py 12|13
"""
import sys, json
exec(open("/tmp/claude-0/s/948274972839/scratchpad/phase2/l3-probes/common.py").read())
print(select_events(sys.argv[1]))
from datetime import datetime, timezone
from spec_kitty_events import diary
from spec_kitty_events.status import reduce_status_events, WP_STATUS_CHANGED
from spec_kitty_events.models import Event
import inspect

print("\n== 1. status.reduce_status_events (the strict 'reference reducer'; not called by Core) on an S-b history")
def env(i, frm, to, minute, **kw):
    payload = {"mission_slug": "m", "wp_id": "WP01", "from_lane": frm, "to_lane": to, "actor": "cli", "force": False, "execution_mode": "direct_repo", **kw}
    fields = dict(event_id=f"01HZZZZZZZZZZZZZZZZZZZ{i:04d}", event_type=WP_STATUS_CHANGED, aggregate_id="m/WP01", payload=payload,
                  timestamp=datetime(2026, 12, 22, 10, minute, tzinfo=timezone.utc), node_id="n1", lamport_clock=i, correlation_id="01HZZZZZZZZZZZZZZZZZZZC000",
                  project_uuid="00000000-0000-4000-8000-000000000001", build_id="b1")
    sig = inspect.signature(Event)
    return Event(**{k: v for k, v in fields.items() if k in Event.model_fields})
def strict(evs):
    r = reduce_status_events(evs)
    return f"lanes={ {k: str(v.current_lane) for k, v in r.wp_states.items()} } anomalies={[a.reason[:70] for a in r.anomalies]}"
ev = {"repos": [{"repo": "r", "branch": "b", "commit": "abc1234"}], "review": {"reviewer": "x", "verdict": "approved", "reference": "ref"}}
show("S-b planned->claimed->in_progress->done(with evidence)", lambda: strict([env(1, None, "planned", 1), env(2, "planned", "claimed", 2), env(3, "claimed", "in_progress", 3), env(4, "in_progress", "done", 4, evidence=ev)]))
show("incumbent planned->claimed->in_progress->for_review", lambda: strict([env(1, None, "planned", 1), env(2, "planned", "claimed", 2), env(3, "claimed", "in_progress", 3), env(4, "in_progress", "for_review", 4)]))

print("\n== 2. Claim identity without the planned->claimed name rule: an annotation row writes the same slots")
rows = [row("WP01", "genesis", "planned", T(1)), row("WP01", "planned", "in_progress", T(2), policy_metadata={"agent": "claude", "shell_pid": 7}),
        {"kind": "annotation", "event_id": "01HZZZZZZZZZZZZZZZZZZZ8000", "mission_slug": "probe-mission", "wp_id": "WP01", "at": T(2), "actor": "claude",
         "delta": {"agent": "claude", "shell_pid": 7}}]
def ann():
    st = diary.reduce(rows); wp = st.work_packages["WP01"]
    return f"lane={wp['lane']} agent={wp.get('agent')!r} shell_pid={wp.get('shell_pid')!r}"
show("S-b planned->in_progress + annotation{agent,shell_pid}", ann)

print("\n== 3. The keys Core actually writes on a status row at fc3e5231 (build_status_event -> to_dict)")
from specify_cli.status.emit import build_status_event
e = build_status_event(mission_slug="m", wp_id="WP01", from_lane="planned", to_lane="claimed", actor="claude", mission_id="01HZZZZZZZZZZZZZZZZZZZM000",
                       policy_metadata={"agent": "claude"})
print("  row keys:", sorted(e.to_dict().keys()))
from specify_cli.status.models import InnerStateChanged
print("  StatusEvent dataclass fields:", [f for f in e.__dataclass_fields__])
print("  any key naming a definition/lifecycle/revision/digest:", [k for k in e.to_dict() if any(s in k for s in ("defin", "lifecycle", "revision", "digest", "sha", "mission_type"))])

print("\n== 4. Clock skew on incumbent edges other than approved->X (one clone's clock ahead)")
from spec_kitty_events.diary import reduce
def lanes(rows_):
    with LogCapture() as lc:
        st = reduce(rows_)
    return f"{ {k: v['lane'] for k, v in st.work_packages.items()} } warnings={lc.text()!r}"
base = [row("WP01", "genesis", "planned", T(1)), row("WP01", "planned", "claimed", T(2)), row("WP01", "claimed", "in_progress", T(3)), row("WP01", "in_progress", "for_review", T(4))]
show("reviewer claims for_review->in_review@20 (clock ahead); approval in_review->approved written later on a correct clock @10", lambda: lanes(base + [row("WP01", "for_review", "in_review", T(20)), row("WP01", "in_review", "approved", T(10))]))
show("same but the approval is FORCED", lambda: lanes(base + [row("WP01", "for_review", "in_review", T(20)), row("WP01", "in_review", "approved", T(10), force=True, reason="x")]))
show("claim planned->claimed@20 (clock ahead), start claimed->in_progress@10", lambda: lanes([row("WP01", "genesis", "planned", T(1)), row("WP01", "planned", "claimed", T(20)), row("WP01", "claimed", "in_progress", T(10))]))
show("control: approval@20 then approved->done@10 (the one protected shape)", lambda: lanes(base + [row("WP01", "for_review", "in_review", T(5)), row("WP01", "in_review", "approved", T(20)), row("WP01", "approved", "done", T(10))]))
from specify_cli.status import validate as core_validate
show("core status validate timestamp finding for the dropped approval", lambda: [f[:140] for f in core_validate.validate_timestamp_continuity(base + [row("WP01", "for_review", "in_review", T(20)), row("WP01", "in_review", "approved", T(10))])])
