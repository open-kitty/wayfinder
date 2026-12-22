"""After scenarios ran with XB_ADAPTER=status_store: for each record, fold the incumbent's
mirror with the incumbent's own reader and reducer and compare with the executor's fold."""
from __future__ import annotations

import sys
from pathlib import Path

from specify_cli.status.reducer import reduce
from specify_cli.status.store import read_events
from xb.ledger import Ledger

from adapters.status_store import feature_dir

for record in sorted(Path(sys.argv[1]).glob("*/record.jsonl")):
    mine = {k[5:]: v for k, v in Ledger(record).read().states.items() if k.startswith("unit:")}
    target = feature_dir(record)
    refused = (target / "refused.txt").read_text().splitlines() if (target / "refused.txt").exists() else []
    try:
        snapshot = reduce(read_events(target))
        theirs = {wp: state.get("lane") for wp, state in snapshot.work_packages.items()}
        theirs = {k: (v.value if hasattr(v, "value") else v) for k, v in theirs.items()}
        verdict = "SAME STATES" if theirs == mine else f"DIFFERENT: executor {mine} / incumbent fold {theirs}"
    except Exception as error:  # noqa: BLE001
        verdict = f"incumbent read/fold failed: {type(error).__name__}: {str(error).splitlines()[0][:140]}"
    print(f"{record.parent.name}: {len(refused)} transition(s) the incumbent store could not take; {verdict}"
          + (f"\n    first refusal: {refused[0]}" if refused else ""))
