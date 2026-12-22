"""Cost of one append, stand-in against the incumbent-locked adapter (set XB_ADAPTER)."""
import os, tempfile, time
from pathlib import Path
from xb.ledger import Ledger
d = Path(tempfile.mkdtemp()); l = Ledger(d / "r.jsonl")
t = time.perf_counter()
for i in range(50):
    l.append(kind="note", subject="x", actor={"id": "a"}, payload={"i": i})
per = (time.perf_counter() - t) / 50 * 1000
print(f"adapter={os.environ.get('XB_ADAPTER') or 'none (stand-in)'}: {per:.1f} ms per append over 50 appends")
