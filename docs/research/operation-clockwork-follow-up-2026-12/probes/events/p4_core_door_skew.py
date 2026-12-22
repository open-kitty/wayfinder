"""P4: through Core's own flat write door (emit_status_transition), a move appended after a
future-stamped predecessor: is it recorded, and does the state change?
usage: python -I p4_core_door_skew.py 12|13
"""
import sys, json, tempfile, hashlib
exec(open("/tmp/claude-0/s/948274972839/scratchpad/phase2/l3-probes/common.py").read())
print(select_events(sys.argv[1]))
from pathlib import Path
from specify_cli.status.emit import emit_status_transition, TransitionError
from specify_cli.status import reducer as core_reducer

def setup(rows):
    root = Path(tempfile.mkdtemp(prefix="l3door-"))
    fd = root / "kitty-specs" / "probe-mission"
    (fd / "tasks").mkdir(parents=True)
    (fd / "meta.json").write_text(json.dumps({"mission_slug": "probe-mission", "mission_id": "01HZZZZZZZZZZZZZZZZZZZM000", "mission_type": "software-dev", "mission_number": None}))
    (fd / "status.events.jsonl").write_text("".join(json.dumps(r) + "\n" for r in rows))
    return root, fd

def sha(fd): return hashlib.sha256((fd / "status.events.jsonl").read_bytes()).hexdigest()[:12]
def lane(fd):
    st = core_reducer.reduce(*(lambda s: (s.transitions, s.annotations))(__import__("specify_cli.status.store", fromlist=["x"]).read_event_stream(fd)))
    return st.work_packages.get("WP01", {}).get("lane")

FUTURE = "2027-06-01T00:00:00+00:00"   # a predecessor stamped by a clock running ahead
def run(label, rows, to_lane, **kw):
    root, fd = setup(rows)
    before = (sha(fd), lane(fd), len((fd / "status.events.jsonl").read_text().splitlines()))
    try:
        with LogCapture() as lc:
            ev = emit_status_transition(fd, wp_id="WP01", to_lane=to_lane, actor="agent-b", mission_slug="probe-mission",
                                        execution_mode="direct_repo", repo_root=root, fan_out=False, refresh_projection=False, **kw)
        res = f"RETURNED event {ev.from_lane}->{ev.to_lane} at={ev.at[:19]} force={ev.force}"
    except Exception as exc:
        res = f"RAISED {type(exc).__name__}: {str(exc)[:160]}"
        lc = None
    after = (sha(fd), lane(fd), len((fd / "status.events.jsonl").read_text().splitlines()))
    sj = fd / "status.json"
    snap = json.loads(sj.read_text())["work_packages"]["WP01"]["lane"] if sj.exists() else "<no status.json>"
    print(f"  {label}\n     before(sha,lane,rows)={before}\n     {res}\n     after (sha,lane,rows)={after} status.json lane={snap} warnings={(lc.text() if lc else '')!r}")

print("\n== A. control: predecessor stamped in the past")
run("planned->claimed@past, then claimed->in_progress now", [row("WP01", "genesis", "planned", T(1)), row("WP01", "planned", "claimed", T(2))], "in_progress")
print("\n== B. predecessor stamped by a clock running ahead (2027-06), then the next move on a correct clock")
run("planned->claimed@FUTURE, then claimed->in_progress now", [row("WP01", "genesis", "planned", T(1)), row("WP01", "planned", "claimed", FUTURE)], "in_progress")
print("\n== C. a refused move: is anything recorded?")
run("planned -> done (illegal, unforced)", [row("WP01", "genesis", "planned", T(1))], "done")
run("planned -> assess (unknown state)", [row("WP01", "genesis", "planned", T(1))], "assess")
run("planned -> assess (unknown state) forced", [row("WP01", "genesis", "planned", T(1))], "assess", force=True, reason="operator override")
print("\n== D. an override and a retry")
run("planned -> in_progress forced with reason (skips claimed)", [row("WP01", "genesis", "planned", T(1))], "in_progress", force=True, reason="operator override")
run("retry of a move already made: claimed -> claimed", [row("WP01", "genesis", "planned", T(1)), row("WP01", "planned", "claimed", T(2))], "claimed")
