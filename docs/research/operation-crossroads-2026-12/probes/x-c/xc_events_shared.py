import uuid
from datetime import datetime, timedelta, timezone
from spec_kitty_events.models import Event
from ulid import ULID
T0 = datetime(2026, 12, 21, 12, 0, 0, tzinfo=timezone.utc)
def envelope(n, event_type, aggregate, payload, *, clock):
    return Event(event_id=str(ULID.from_datetime(T0 + timedelta(seconds=n))), event_type=event_type, aggregate_id=aggregate, payload=payload,
                 timestamp=T0 + timedelta(seconds=n), build_id="xc-build", node_id="node-a", lamport_clock=clock,
                 project_uuid=uuid.UUID("11111111-1111-4111-8111-111111111111"), correlation_id=str(ULID.from_datetime(T0)))
