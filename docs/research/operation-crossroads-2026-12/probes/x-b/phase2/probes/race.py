"""Eight processes each try, in every round, to move the same subject out of the state they
all just read. With a correct store exactly one write per round is accepted and the record
shows no fork. Prints what the record holds afterwards.

    python probes/race.py <record> <rounds>        (parent)
"""
from __future__ import annotations

import multiprocessing
import sys
import time
from pathlib import Path

from xb.ledger import TRANSITION, Ledger, LedgerRefusal

WRITERS = 8


def writer(path: str, who: int, rounds: int, barrier) -> None:  # noqa: ANN001
    ledger = Ledger(Path(path))
    for n in range(rounds):
        barrier.wait()
        try:
            ledger.append(kind=TRANSITION, subject="unit:x", actor={"id": f"writer:{who}"},
                          from_state=f"s{n}", to_state=f"s{n + 1}")
        except LedgerRefusal:
            pass


def main() -> int:
    path, rounds = sys.argv[1], int(sys.argv[2])
    Path(path).unlink(missing_ok=True)
    Ledger(Path(path)).append(kind=TRANSITION, subject="unit:x", actor={"id": "seed"}, from_state=None, to_state="s0")
    barrier = multiprocessing.Barrier(WRITERS)
    started = time.perf_counter()
    procs = [multiprocessing.Process(target=writer, args=(path, i, rounds, barrier)) for i in range(WRITERS)]
    for p in procs:
        p.start()
    for p in procs:
        p.join()
    fold = Ledger(Path(path)).read()
    codes: dict[str, int] = {}
    for a in fold.anomalies:
        codes[a.code] = codes.get(a.code, 0) + 1
    lines = len(Path(path).read_text().splitlines())
    print(f"{WRITERS} writers x {rounds} rounds in {time.perf_counter() - started:.2f}s: lines written={lines} "
          f"(expected {rounds + 1}), state in force={fold.states.get('unit:x')!r} (expected 's{rounds}'), "
          f"anomalies={codes or 'none'}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
