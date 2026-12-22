"""Stand-in ledger for experiment X-B (phase 1).

An append-only JSON-lines record of attributed facts. It offers the "smallest surface"
the X-C record describes and nothing else:

* one lifecycle-neutral transition fact: subject S went from state A to state B, states
  being free strings, with a reference to the definition in force;
* integrity: every line carries the digest of its own content and the digest of the line
  its writer saw last; a torn tail, an altered line and a line whose predecessor is not in
  the record are all detected on read;
* idempotence: a fact repeated (same digest, or same caller-supplied key) is applied once;
* continuity: a transition applies only if its from_state is the state in force for its
  subject; otherwise it is dropped and reported. Of two transitions written against the
  same view, the first in the record holds and the other is reported as competing.

It decides NO legality: it never asks whether A -> B is permitted, knows no state names,
no definition and no guard. All guarantees here are this file's own; nothing is taken
from the spec-kitty-events package (see RECORD.md for why).
"""
from __future__ import annotations

import hashlib
import json
import os
from dataclasses import dataclass, field
from pathlib import Path
from typing import Any, Callable

TRANSITION = "transition"


def canonical(obj: Any) -> str:
    return json.dumps(obj, sort_keys=True, ensure_ascii=True, separators=(",", ":"))


def digest_of(obj: Any) -> str:
    return hashlib.sha256(canonical(obj).encode("ascii")).hexdigest()


class LedgerRefusal(Exception):
    """The ledger declined to write. Nothing touched the file."""

    def __init__(self, code: str, detail: str) -> None:
        super().__init__(f"{code}: {detail}")
        self.code = code
        self.detail = detail


@dataclass(frozen=True)
class Anomaly:
    code: str  # torn_tail | unreadable | altered | duplicate | duplicate_key |
    #            missing_predecessor | fork | discontinuous | competing
    line: int
    detail: str
    digest: str | None = None

    @property
    def breaks_integrity(self) -> bool:
        return self.code in {"torn_tail", "unreadable", "altered", "missing_predecessor"}


@dataclass
class Fold:
    """Everything a reader may know: the facts that apply, in order, and what was set aside."""

    facts: list[dict[str, Any]] = field(default_factory=list)
    states: dict[str, str] = field(default_factory=dict)
    anomalies: list[Anomaly] = field(default_factory=list)
    head: str | None = None
    keys: dict[str, dict[str, Any]] = field(default_factory=dict)

    def of_kind(self, kind: str) -> list[dict[str, Any]]:
        return [f for f in self.facts if f["kind"] == kind]


def seal(body: dict[str, Any]) -> dict[str, Any]:
    """Return the fact with its content digest. Exposed so a test can forge a competing writer."""
    content = {k: v for k, v in body.items() if k != "digest"}
    return {**content, "digest": digest_of(content)}


class Ledger:
    def __init__(self, path: Path, clock: Callable[[], str] | None = None) -> None:
        self.path = Path(path)
        self._clock = clock or _utc_now

    # ---------------------------------------------------------------- read
    def read(self) -> Fold:
        fold = Fold()
        if not self.path.exists():
            return fold
        raw = self.path.read_bytes()
        lines = raw.split(b"\n")
        torn = lines[-1] != b""
        seen: dict[str, int] = {}
        forked: set[int] = set()
        last: str | None = None
        for number, chunk in enumerate(lines, 1):
            if chunk == b"":
                continue
            try:
                fact = json.loads(chunk.decode("utf-8"))
            except (ValueError, UnicodeDecodeError):
                tail = torn and number == len(lines)
                fold.anomalies.append(Anomaly("torn_tail" if tail else "unreadable", number,
                                              "the last write did not finish" if tail else "not a fact"))
                continue
            stated = fact.get("digest")
            if stated != digest_of({k: v for k, v in fact.items() if k != "digest"}):
                fold.anomalies.append(Anomaly("altered", number, "content does not match its digest", stated))
                continue
            if stated in seen:
                fold.anomalies.append(Anomaly("duplicate", number,
                                              f"same fact as line {seen[stated]}; applied once", stated))
                continue
            key = fact.get("key")
            if key is not None and key in fold.keys:
                fold.anomalies.append(Anomaly("duplicate_key", number,
                                              f"key {key!r} already recorded; applied once", stated))
                continue
            prev = fact.get("prev")
            if prev != last:
                if prev is None or prev in seen:
                    forked.add(number)
                    fold.anomalies.append(Anomaly("fork", number,
                                                  "written against an earlier view of the record "
                                                  f"(saw line {seen.get(prev or '', 0)}, not line {seen.get(last or '', 0)})",
                                                  stated))
                else:
                    fold.anomalies.append(Anomaly("missing_predecessor", number,
                                                  f"the fact it follows ({prev[:12]}) is not in the record",
                                                  stated))
            seen[stated] = number
            last = stated
            if fact["kind"] == TRANSITION:
                in_force = fold.states.get(fact["subject"])
                if fact.get("from_state") != in_force:
                    code = "competing" if number in forked else "discontinuous"
                    fold.anomalies.append(Anomaly(
                        code, number,
                        f"{fact['subject']}: fact says {fact.get('from_state')!r} -> {fact.get('to_state')!r} "
                        f"but the state in force is {in_force!r}; dropped", stated))
                    continue
                fold.states[fact["subject"]] = fact["to_state"]
            if key is not None:
                fold.keys[key] = fact
            fold.facts.append(fact)
        fold.head = last
        return fold

    # -------------------------------------------------------------- append
    def append(self, *, kind: str, subject: str, actor: dict[str, Any],
               from_state: str | None = None, to_state: str | None = None,
               definition_ref: dict[str, Any] | None = None, caused_by: str | None = None,
               key: str | None = None, payload: dict[str, Any] | None = None) -> tuple[dict[str, Any], bool]:
        """Append one fact. Returns (fact, written). written is False when the key was already
        recorded (the earlier fact is returned and the file is not touched)."""
        if not isinstance(actor, dict) or not actor.get("id"):
            raise LedgerRefusal("unattributed", "a fact needs an actor with an id")
        fold = self.read()
        broken = [a for a in fold.anomalies if a.breaks_integrity]
        if broken:
            raise LedgerRefusal("record_damaged", f"line {broken[0].line}: {broken[0].code}: {broken[0].detail}")
        if key is not None and key in fold.keys:
            return fold.keys[key], False
        if kind == TRANSITION:
            in_force = fold.states.get(subject)
            if from_state != in_force:
                raise LedgerRefusal("discontinuous",
                                    f"{subject}: the state in force is {in_force!r}, not {from_state!r}")
            if not isinstance(to_state, str) or not to_state:
                raise LedgerRefusal("malformed", "a transition needs a to_state")
        fact = seal({
            "kind": kind, "subject": subject, "actor": actor, "at": self._clock(),
            "from_state": from_state, "to_state": to_state, "definition_ref": definition_ref,
            "caused_by": caused_by, "key": key, "payload": payload or {},
            "seq": len(fold.facts) + 1, "prev": fold.head,
        })
        self.write_raw(fact)
        return fact, True

    def write_raw(self, fact: dict[str, Any]) -> None:
        """One O_APPEND write of one whole line. No check: this is the file primitive."""
        self.path.parent.mkdir(parents=True, exist_ok=True)
        data = (canonical(fact) + "\n").encode("ascii")
        fd = os.open(self.path, os.O_WRONLY | os.O_CREAT | os.O_APPEND, 0o644)
        try:
            os.write(fd, data)
            os.fsync(fd)
        finally:
            os.close(fd)


def _utc_now() -> str:
    import datetime
    return datetime.datetime.now(datetime.timezone.utc).isoformat(timespec="milliseconds")
