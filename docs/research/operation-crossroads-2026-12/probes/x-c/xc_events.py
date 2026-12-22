"""X-C (Events side): can released Events record facts for a non-incumbent lifecycle?

Run with a scratch virtualenv's python; writes only under the directory given as argv[1].
Every probe prints ACCEPTED / REFUSED with the raising type, so the log is the record.
"""

from __future__ import annotations

import json
import logging
import sys
import uuid
from datetime import datetime, timedelta, timezone
from pathlib import Path
from typing import Any, Callable

import spec_kitty_events as ske
from spec_kitty_events import diary, lifecycle, persistence, status
from spec_kitty_events.conformance import validate_event
from spec_kitty_events.models import Event
from spec_kitty_events.storage import InMemoryClockStorage, InMemoryEventStore
from spec_kitty_events.clock import LamportClock
from spec_kitty_events.topology import topological_sort
from spec_kitty_events.conflict import is_concurrent
from spec_kitty_events.merge import state_machine_merge
from spec_kitty_events.ordering import canonical_order_key
from ulid import ULID

OUT = Path(sys.argv[1])
OUT.mkdir(parents=True, exist_ok=True)
logging.basicConfig(level=logging.WARNING, format="    LOG %(name)s %(levelname)s %(message)s", stream=sys.stdout)

T0 = datetime(2026, 12, 21, 12, 0, 0, tzinfo=timezone.utc)
PROJECT = uuid.UUID("11111111-1111-4111-8111-111111111111")
MISSION_ID = str(ULID.from_datetime(T0))

# The architectural-research work-unit lifecycle of definitions/architectural-research:
# proposed -> investigating -> challenged -> (investigating | accepted | rejected)
RESEARCH_MOVES = [
    ("proposed", "investigating", "start"),
    ("investigating", "challenged", "submit_for_challenge"),
    ("challenged", "investigating", "more_evidence"),
    ("investigating", "challenged", "submit_for_challenge"),
    ("challenged", "accepted", "sufficient"),
]


def ulid(n: int) -> str:
    return str(ULID.from_datetime(T0 + timedelta(seconds=n)))


def probe(label: str, fn: Callable[[], Any]) -> Any:
    try:
        result = fn()
    except BaseException as exc:  # noqa: BLE001 - the probe records every refusal
        first = str(exc).strip().splitlines()[0][:230] if str(exc).strip() else ""
        print(f"  REFUSED  {label}\n           by {type(exc).__module__}.{type(exc).__qualname__}: {first}")
        return None
    shown = repr(result)
    print(f"  ACCEPTED {label}\n           -> {shown[:260]}")
    return result


def lane_row(n: int, wp: str, frm: str, to: str, **extra: Any) -> dict[str, Any]:
    row = {
        "event_id": ulid(n), "mission_slug": "research-x", "wp_id": wp, "from_lane": frm,
        "to_lane": to, "at": (T0 + timedelta(seconds=n)).strftime("%Y-%m-%dT%H:%M:%SZ"),
        "actor": "xc", "force": False, "execution_mode": "direct_repo", "reason": None,
        "review_ref": None, "evidence": None,
    }
    row.update(extra)
    return row


def envelope(n: int, event_type: str, aggregate: str, payload: dict[str, Any], *, clock: int | None,
             node: str = "node-a", causation: str | None = None, event_id: str | None = None) -> Event:
    return Event(
        event_id=event_id or ulid(n), event_type=event_type, aggregate_id=aggregate, payload=payload,
        timestamp=T0 + timedelta(seconds=n), build_id="xc-build", node_id=node, lamport_clock=clock,
        causation_id=causation, project_uuid=PROJECT, correlation_id=ulid(0),
    )


print(f"spec_kitty_events {ske.__version__}")
print(f"closed lane list (status.Lane): {[l.value for l in status.Lane]}")
print(f"edge table size (status._ALLOWED_TRANSITIONS): {len(status._ALLOWED_TRANSITIONS)}")

# ---------------------------------------------------------------- A. lane-typed path
print("\nA. Lane-typed path (WPStatusChanged / status diary) with research state names")
research_payload = {
    "mission_slug": "research-x", "wp_id": "Q01", "from_lane": "proposed", "to_lane": "investigating",
    "actor": "xc", "execution_mode": "direct_repo",
}
probe("A1 status.StatusTransitionPayload(from=proposed,to=investigating)",
      lambda: status.StatusTransitionPayload(**research_payload))
res = validate_event(research_payload, "WPStatusChanged", strict=True)
print(f"  A2 conformance.validate_event('WPStatusChanged', strict=True): valid={res.valid} "
      f"model_violations={[ (v.field, v.message[:90]) for v in res.model_violations][:2]} "
      f"schema_violations={[ (v.json_path, v.message[:90]) for v in res.schema_violations][:2]}")
probe("A3 persistence.append_event(flat WPStatusChanged, research lanes)",
      lambda: persistence.append_event({"event_type": "WPStatusChanged", **research_payload}, OUT / "a3.jsonl"))
print(f"     ledger file created by A3: {(OUT / 'a3.jsonl').exists()}")
probe("A4 diary.reduce([row proposed->investigating])",
      lambda: diary.reduce([lane_row(1, "Q01", "proposed", "investigating")]))
env = envelope(1, "WPStatusChanged", "Q01", research_payload, clock=1)
red = probe("A5 status.reduce_status_events([envelope WPStatusChanged research lanes])",
            lambda: status.reduce_status_events([env]))
if red is not None:
    print(f"     wp_states={dict(red.wp_states)} anomalies={[a.reason[:120] for a in red.anomalies]}")

# Control: the same calls with incumbent lanes, and an incumbent-illegal edge
print("\n   control (incumbent lanes)")
ok_payload = dict(research_payload, wp_id="WP01", from_lane="planned", to_lane="claimed")
probe("A6 StatusTransitionPayload(planned->claimed)", lambda: status.StatusTransitionPayload(**ok_payload).to_lane)
bad_edge = status.StatusTransitionPayload(**dict(ok_payload, from_lane="planned", to_lane="in_review"))
print(f"  A7 status.validate_transition(planned->in_review, unforced): {status.validate_transition(bad_edge)}")
forced = status.StatusTransitionPayload(**dict(ok_payload, from_lane="planned", to_lane="in_review", force=True, reason="xc"))
print(f"  A8 status.validate_transition(planned->in_review, force=True): {status.validate_transition(forced)}")
st = probe("A9 diary.reduce: planned->claimed then claimed->done (continuous, but NOT an edge of the table)",
           lambda: diary.reduce([lane_row(1, "WP01", "planned", "claimed"),
                                 lane_row(2, "WP01", "claimed", "done")]).work_packages["WP01"]["lane"])
probe("A10 persistence.append_event(flat WPStatusChanged planned->in_review, unforced, not an edge)",
      lambda: persistence.append_event({"event_type": "WPStatusChanged", **dict(ok_payload, to_lane="in_review")}, OUT / "a10.jsonl"))

# ---------------------------------------------------------------- B. generic envelope path
print("\nB. Lifecycle-neutral paths")
facts: list[Event] = []
clock = LamportClock("node-a", InMemoryClockStorage())
prev: str | None = None
for i, (frm, to, ev) in enumerate(RESEARCH_MOVES, start=1):
    e = envelope(i, "WorkUnitStateChanged", "Q01",
                 {"unit_id": "Q01", "from_state": frm, "to_state": to, "event": ev,
                  "definition": "architectural-research@0.0.1/lifecycle:research-question", "actor": "xc"},
                 clock=clock.tick(), causation=prev)
    facts.append(e)
    prev = e.event_id
print(f"  B1 models.Event envelope with unregistered event_type 'WorkUnitStateChanged': constructed {len(facts)} facts")
store = InMemoryEventStore()
for e in facts:
    store.save_event(e)
store.save_event(facts[2])  # duplicate
back = store.load_events("Q01")
print(f"  B2 InMemoryEventStore save x{len(facts)}+1 duplicate -> load_events returns {len(back)}; "
      f"round-trip equal={[b.to_dict() for b in back] == [f.to_dict() for f in sorted(facts, key=canonical_order_key)]}")
print(f"     folded by a 3-line fold over load order: {[ (b.payload['from_state'], b.payload['to_state']) for b in back]} "
      f"-> current={back[-1].payload['to_state']}")
probe("B3 persistence.append_event(Event with unregistered type) -- the released durable write path",
      lambda: persistence.append_event(facts[0], OUT / "b3.jsonl"))
probe("B4 persistence.append_event(flat mapping, unregistered type)",
      lambda: persistence.append_event({"event_type": "WorkUnitStateChanged", "unit_id": "Q01"}, OUT / "b4.jsonl"))
res = validate_event(facts[0].model_dump(mode="json"), "Event", strict=True)
print(f"  B5 conformance.validate_event(envelope, 'Event', strict=True): valid={res.valid} "
      f"{[ (v.field, v.message[:80]) for v in res.model_violations][:2]} {[ (v.json_path, v.message[:80]) for v in res.schema_violations][:2]}")
probe("B6 conformance.validate_event(payload, 'WorkUnitStateChanged')",
      lambda: validate_event(facts[0].payload, "WorkUnitStateChanged", strict=True))

# Registered, phase-shaped types with free-text names
print("\n   registered types whose state name is a free string")
ledger = OUT / "phase.jsonl"
started = envelope(0, "MissionStarted", MISSION_ID,
                   {"mission_id": MISSION_ID, "mission_type": "architectural-research", "initial_phase": "frame-question",
                    "actor": "xc", "mission_slug": "research-x"}, clock=1)
ph = [started] + [
    envelope(i, "PhaseEntered", MISSION_ID,
             {"mission_id": MISSION_ID, "phase_name": to, "previous_phase": frm, "actor": "xc"}, clock=i + 1)
    for i, (frm, to) in enumerate([("frame-question", "investigate"), ("investigate", "challenge-findings"),
                                   ("challenge-findings", "investigate"), ("investigate", "challenge-findings"),
                                   ("challenge-findings", "publish-findings")], start=1)
]
okc = 0
for e in ph:
    if probe(f"B7 append_event({e.event_type} {e.payload.get('previous_phase')}->{e.payload.get('phase_name') or e.payload.get('initial_phase')})",
             lambda e=e: (persistence.append_event(e, ledger), "written")[1]):
        okc += 1
rows = [json.loads(line) for line in ledger.read_text().splitlines()] if ledger.exists() else []
print(f"  B8 read back {len(rows)} rows; byte-stable re-serialisation="
      f"{all(persistence.serialize_record(r) == (json.dumps(r, sort_keys=True, ensure_ascii=True) + chr(10)).encode() for r in rows)}")
if rows:
    reduced = lifecycle.reduce_lifecycle_events([Event.from_dict(r) for r in rows])
    print(f"  B9 lifecycle.reduce_lifecycle_events -> status={reduced.mission_status} current_phase={reduced.current_phase} "
          f"phases_entered={reduced.phases_entered} anomalies={[a.reason for a in reduced.anomalies]}")
    # an 'illegal' move by the research definition: publish -> frame-question; and a missing predecessor
    odd = envelope(9, "PhaseEntered", MISSION_ID,
                   {"mission_id": MISSION_ID, "phase_name": "frame-question", "previous_phase": "never-entered", "actor": "xc"}, clock=9)
    reduced2 = lifecycle.reduce_lifecycle_events([Event.from_dict(r) for r in rows] + [odd])
    print(f"  B10 PhaseEntered whose previous_phase was never entered -> current_phase={reduced2.current_phase} "
          f"anomalies={[a.reason for a in reduced2.anomalies]}  (no continuity check on phases)")
    dup = [Event.from_dict(r) for r in rows] + [Event.from_dict(rows[2])]
    reduced3 = lifecycle.reduce_lifecycle_events(dup)
    print(f"  B11 duplicate PhaseEntered row -> event_count={reduced3.event_count} phases_entered={reduced3.phases_entered}")
probe("B12 work unit (not mission) state via PhaseEntered is impossible: payload has no unit id; extra key refused",
      lambda: lifecycle.PhaseEnteredPayload(mission_id=MISSION_ID, phase_name="challenged", previous_phase="investigating",
                                            actor="xc", unit_id="Q01"))

# ---------------------------------------------------------------- C. record-level primitives on generic facts
print("\nC. Record-level primitives applied to the generic research facts")
shuffled = [facts[3], facts[0], facts[4], facts[2], facts[1], facts[2]]
dedup = status.dedup_events(sorted(shuffled, key=status.status_event_sort_key))
print(f"  C1 status.status_event_sort_key + status.dedup_events on 6 shuffled (1 dup): {len(dedup)} unique, "
      f"order ok={[d.event_id for d in dedup] == [f.event_id for f in facts]}")
probe("C2 topology.topological_sort(all 5, causation chain)", lambda: [e.payload["to_state"] for e in topological_sort(shuffled[:5])])
probe("C3 topology.topological_sort(predecessor missing: facts[1] removed)",
      lambda: [e.payload["to_state"] for e in topological_sort([facts[0], facts[2], facts[3], facts[4]])])
# competing writes: two nodes leave 'challenged' with the same clock
a = envelope(20, "WorkUnitStateChanged", "Q01", {"unit_id": "Q01", "from_state": "challenged", "to_state": "accepted", "state": "accepted"}, clock=7, node="node-a")
b = envelope(21, "WorkUnitStateChanged", "Q01", {"unit_id": "Q01", "from_state": "challenged", "to_state": "rejected", "state": "rejected"}, clock=7, node="node-b")
print(f"  C4 conflict.is_concurrent(two exits from 'challenged', same clock, two nodes): {is_concurrent(a, b)}")
m = probe("C5 merge.state_machine_merge(priority_map supplied by the caller: rejected>accepted)",
          lambda: state_machine_merge([a, b], {"accepted": 1, "rejected": 2}))
if m is not None:
    print(f"     winner={m.merged_event.payload['to_state']} requires_manual_review={m.requires_manual_review} note={m.resolution_note[:100]}")
probe("C6 merge.state_machine_merge(priority_map lacks the research states)", lambda: state_machine_merge([a, b], {"done": 1}))
print(f"  C7 Event is frozen (integrity of a recorded fact in memory): ", end="")
try:
    facts[0].payload = {}  # type: ignore[misc]
    print("mutable")
except Exception as exc:  # noqa: BLE001
    print(f"refused by {type(exc).__qualname__}")
facts[0].payload["to_state"] = "tampered"
print(f"     ...but the payload dict inside it is mutable: to_state now {facts[0].payload['to_state']!r}")

# ---------------------------------------------------------------- D. what the lane-typed fold guarantees (incumbent lanes)
print("\nD. Record-level behaviour of the status diary fold, incumbent lane names (the guarantees a neutral fold would need)")
base = [lane_row(1, "WP01", "planned", "claimed"), lane_row(2, "WP01", "claimed", "in_progress")]
def lanes(rows):
    s = diary.reduce(rows)
    wp = s.work_packages.get("WP01", {})
    return wp.get("lane"), s.event_count
print(f"  D1 duplicate row (same event_id twice): {lanes(base + [dict(base[1])])}")
print(f"  D2 missing predecessor (planned->claimed, then for_review->in_review; nothing took it to for_review): {lanes([base[0], lane_row(5, 'WP01', 'for_review', 'in_review')])}")
print(f"  D3 competing writes (two exits from in_progress at different at): "
      f"{lanes(base + [lane_row(3, 'WP01', 'in_progress', 'for_review'), lane_row(4, 'WP01', 'in_progress', 'blocked')])}")
print(f"  D4 same, arrival order reversed in the file: "
      f"{lanes(base + [lane_row(4, 'WP01', 'in_progress', 'blocked'), lane_row(3, 'WP01', 'in_progress', 'for_review')])}")
print(f"  D5 forced row that breaks continuity (planned->claimed, then force done->planned): "
      f"{lanes([base[0], lane_row(6, 'WP01', 'done', 'planned', force=True, reason='xc')])}")
print(f"  D6 a non-edge that continues the lane (claimed->approved): {lanes([base[0], lane_row(7, 'WP01', 'claimed', 'approved')])}")
print(f"  D7 leaving a terminal lane unforced (.. ->canceled, then canceled->planned): "
      f"{lanes([base[0], lane_row(8, 'WP01', 'claimed', 'canceled'), lane_row(9, 'WP01', 'canceled', 'planned')])}")
probe("D8 a row with an unknown top-level key is kept or refused?",
      lambda: lanes([dict(base[0], definition_ref='architectural-research@0.0.1')]))
probe("D9 non-status row sharing the file (has event_type) is ignored in place",
      lambda: lanes(base + [{"event_type": "WorkUnitStateChanged", "event_id": ulid(30), "unit_id": "Q01", "from_state": "proposed", "to_state": "investigating"}]))
