"""X-C addendum: mission-step progression through the registered MissionNext types (free-string step ids)."""
import json, sys
from pathlib import Path
import spec_kitty_events as ske
from spec_kitty_events import persistence
from spec_kitty_events.mission_next import reduce_mission_next_events
from spec_kitty_events.models import Event
import xc_events_shared as sh

out = Path(sys.argv[1]); out.mkdir(parents=True, exist_ok=True); ledger = out / "steps.jsonl"
actor = {"actor_id": "xc", "actor_type": "llm"}
run = "run-1"
rows = [("MissionRunStarted", {"run_id": run, "mission_type": "architectural-research", "actor": actor})]
for s in ["frame-question", "investigate", "challenge-findings", "investigate", "challenge-findings", "publish-findings"]:
    rows.append(("NextStepIssued", {"run_id": run, "step_id": s, "agent_id": "xc", "actor": actor}))
rows.append(("MissionRunCompleted", {"run_id": run, "mission_type": "architectural-research", "actor": actor}))
print("spec_kitty_events", ske.__version__)
for i, (t, p) in enumerate(rows, start=1):
    try:
        persistence.append_event(sh.envelope(i, t, run, p, clock=i), ledger); print("  ACCEPTED", t, p.get("step_id", ""))
    except Exception as e:
        print("  REFUSED ", t, type(e).__name__, str(e)[:200])
events = [Event.from_dict(json.loads(l)) for l in ledger.read_text().splitlines()]
r = reduce_mission_next_events(events)
print("  reduce_mission_next_events ->", "status", r.run_status, "current_step", r.current_step_id, "completed_steps", getattr(r, "completed_steps", None), "anomalies", [a.reason for a in r.anomalies])
try:
    persistence.append_event(sh.envelope(20, "MissionRunCompleted", run, {"run_id": run, "mission_type": "architectural-research", "actor": actor, "outcome": "published"}, clock=20), ledger)
    print("  ACCEPTED MissionRunCompleted with an 'outcome' key")
except Exception as e:
    print("  REFUSED  MissionRunCompleted with an 'outcome' key:", type(e).__name__, str(e)[:160])
