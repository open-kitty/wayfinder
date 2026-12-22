"""Capability 4, layer A: the incumbent's locked, torn-tail-refusing, fsync'd append
(kernel.event_log_append) under the phase-1 ledger. The stand-in's read-check-write is
moved inside the incumbent's lock, and its file primitive is replaced by the incumbent's.

Faked for the incumbent: nothing. (Outside a git repository it locks `<log>.event-log.lock`
beside the log; inside one it would place the lock under the git common directory.)
"""
from __future__ import annotations

from typing import Any

from kernel.event_log_append import EventLogAppendError, append_event_log_lines, event_log_lock


def install() -> None:
    from xb import ledger

    plain_append = ledger.Ledger.append

    def append(self: Any, **fact: Any) -> Any:
        self.path.parent.mkdir(parents=True, exist_ok=True)
        with event_log_lock(self.path):  # re-entrant: the write below reuses it
            return plain_append(self, **fact)

    def write_raw(self: Any, fact: dict[str, Any]) -> None:
        try:
            append_event_log_lines(self.path, [ledger.canonical(fact)], create_parents=True)
        except EventLogAppendError as refused:
            raise ledger.LedgerRefusal("incumbent_append_refused", str(refused)) from refused

    ledger.Ledger.append = append
    ledger.Ledger.write_raw = write_raw
