"""Capability 4, layer B: the incumbent's status store and fold (specify_cli.status.store,
.reducer) as a second sink for the executor's unit transitions.

Every unit transition the executor records is also offered to Core's store as a
StatusEvent in `<record>.core-status/status.events.jsonl`. A transition whose states are
not Core's lane names cannot be built and is counted in `refused.txt` beside it.

Faked for the incumbent: a mission slug; an event id (ULID); `execution_mode`; the
unit's creation is written as leaving Core's `genesis` lane; the actor is flattened to a string.
"""
from __future__ import annotations

from pathlib import Path
from typing import Any

from specify_cli.status.models import Lane, StatusEvent
from specify_cli.status.store import append_events_atomic
from ulid import ULID


def feature_dir(record: Path) -> Path:
    return record.with_name(record.stem + ".core-status")


def mirror(record: Path, fact: dict[str, Any]) -> None:
    target = feature_dir(record)
    target.mkdir(parents=True, exist_ok=True)
    try:
        event = StatusEvent(
            event_id=str(ULID()), mission_slug="xb-mission", wp_id=fact["subject"][len("unit:"):],
            from_lane=Lane(fact["from_state"] or "genesis"), to_lane=Lane(fact["to_state"]), at=fact["at"],
            actor=fact["actor"]["id"], force=bool(fact["payload"].get("exceptional")), execution_mode="direct_repo",
            reason="xb override" if fact["payload"].get("exceptional") else None)
        append_events_atomic(target, [event])
    except Exception as refused:  # noqa: BLE001 - every refusal is the finding
        with (target / "refused.txt").open("a", encoding="utf-8") as out:
            out.write(f"{fact['subject']} {fact['from_state']} -> {fact['to_state']}: "
                      f"{type(refused).__name__}: {str(refused).splitlines()[0][:160]}\n")


def install() -> None:
    from xb import ledger

    plain_append = ledger.Ledger.append

    def append(self: Any, **fact: Any) -> Any:
        recorded, written = plain_append(self, **fact)
        if written and recorded["kind"] == ledger.TRANSITION and recorded["subject"].startswith("unit:"):
            mirror(self.path, recorded)
        return recorded, written

    ledger.Ledger.append = append
