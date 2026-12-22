"""Optional probe: can released spec-kitty-events 12.0.0 carry this spike's facts?

Run with the X-C virtualenv (the spike itself imports nothing from Events):

    ../x-c/venv12/bin/python tools/events_bridge.py runs/b-loop__retirement/record.jsonl \
        runs/h-record-breaks__competing-writes-raced/record.jsonl

It wraps each recorded fact in Events' generic envelope and uses only the lifecycle-neutral
primitives (envelope, in-memory store, ordering, dedup, causation sort, concurrency test),
then tries the one durable write path. Continuity is NOT asked of Events: no neutral
entry point offers it (X-C record, 3.2); it is replayed here with this spike's own rule.
"""
from __future__ import annotations

import json
import random
import sys
import tempfile
import uuid
from datetime import datetime, timedelta, timezone
from pathlib import Path

import spec_kitty_events as ske
from spec_kitty_events import persistence, status
from spec_kitty_events.conflict import is_concurrent
from spec_kitty_events.models import Event
from spec_kitty_events.ordering import canonical_order_key
from spec_kitty_events.storage import InMemoryEventStore
from spec_kitty_events.topology import topological_sort
from ulid import ULID

T0 = datetime(2026, 12, 21, 12, 0, 0, tzinfo=timezone.utc)
PROJECT = uuid.UUID("22222222-2222-4222-8222-222222222222")


def envelopes(record: Path) -> list[Event]:
    rows = [json.loads(line) for line in record.read_text(encoding="utf-8").splitlines() if line.strip()]
    ids = {row["digest"]: str(ULID.from_datetime(T0 + timedelta(seconds=n))) for n, row in enumerate(rows)}
    return [Event(event_id=ids[row["digest"]], event_type="xb.fact." + row["kind"], aggregate_id="xb-undertaking",
                  payload=row, timestamp=T0 + timedelta(seconds=n), build_id="xb", node_id=row["actor"]["id"],
                  lamport_clock=row["seq"], causation_id=ids.get(row["prev"]), project_uuid=PROJECT,
                  correlation_id=ids[rows[0]["digest"]])
            for n, row in enumerate(rows)]


def fold(events: list[Event]) -> dict[str, str]:
    states: dict[str, str] = {}
    for e in events:  # this spike's continuity rule, not Events'
        row = e.payload
        if row["kind"] == "transition" and states.get(row["subject"]) == row["from_state"]:
            states[row["subject"]] = row["to_state"]
    return states


def main(argv: list[str]) -> int:
    print(f"spec_kitty_events {ske.__version__}")
    clean, raced = envelopes(Path(argv[0])), envelopes(Path(argv[1]))
    print(f"1 envelope: {len(clean)} of this spike's facts wrapped in models.Event with unregistered types "
          f"{sorted({e.event_type for e in clean})}")
    shuffled = clean + clean[3:9]
    random.Random(7).shuffle(shuffled)
    unique = status.dedup_events(sorted(shuffled, key=canonical_order_key))
    print(f"2 ordering + dedup: {len(shuffled)} shuffled with 6 repeats -> {len(unique)} unique; "
          f"same order as the ledger: {[e.event_id for e in unique] == [e.event_id for e in clean]}")
    by_cause = topological_sort(random.Random(9).sample(clean, len(clean)))
    print(f"3 causation sort over the ledger's prev-chain: same order: "
          f"{[e.event_id for e in by_cause] == [e.event_id for e in clean]}")
    store = InMemoryEventStore()
    for e in shuffled:
        store.save_event(e)
    back = store.load_events("xb-undertaking")
    print(f"4 in-memory store: {len(back)} loaded; folding them with the spike's continuity rule gives the "
          f"ledger's states: {fold(back) == fold(clean)}")
    a, b = [e for e in raced if e.payload["at"] == "raced"]
    print(f"5 the two raced writes ({a.payload['to_state']!r}, {b.payload['to_state']!r}; same clock "
          f"{a.lamport_clock}=={b.lamport_clock}, nodes {a.node_id}/{b.node_id}): is_concurrent = {is_concurrent(a, b)}")
    with tempfile.TemporaryDirectory() as tmp:
        try:
            persistence.append_event(clean[5], Path(tmp) / "x.jsonl")
            print("6 durable append of a spike fact: ACCEPTED")
        except Exception as refused:  # noqa: BLE001 - the probe reports any refusal
            print(f"6 durable append of a spike fact: REFUSED by {type(refused).__name__}: {str(refused).splitlines()[0][:160]}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main(sys.argv[1:]))
