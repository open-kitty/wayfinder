"""P1: what the Events status fold does with S-b and S-c histories.
usage: python -I p1_fold.py 12|13
"""
import sys
exec(open("/tmp/claude-0/s/948274972839/scratchpad/phase2/l3-probes/common.py").read())
print(select_events(sys.argv[1]))
from spec_kitty_events import diary
from spec_kitty_events.diary import StatusEvent, reduce, reduce_parsed, DiaryError

def parsed(rows):
    """Build diary.StatusEvent objects WITHOUT Lane() coercion (the open-name path X-C found)."""
    out = []
    for r in rows:
        out.append(StatusEvent(event_id=r["event_id"], mission_slug=r["mission_slug"], wp_id=r["wp_id"],
            from_lane=r["from_lane"], to_lane=r["to_lane"], at=r["at"], actor=r["actor"], force=r["force"],
            execution_mode=r["execution_mode"], reason=r.get("reason"), review_ref=r.get("review_ref"),
            evidence=None,
            review_result=(diary.ReviewResult.from_dict(r["review_result"]) if r.get("review_result") else None),
            policy_metadata=r.get("policy_metadata")))
    return out

def lanes(state):
    return {wp: s["lane"] for wp, s in sorted(state.work_packages.items())}

def fold_raw(rows):
    with LogCapture() as lc:
        st = reduce(rows)
    return f"lanes={lanes(st)} summary_nonzero={ {k:v for k,v in st.summary.items() if v} } warnings={lc.text()!r}"

def fold_parsed(rows, extra=None):
    with LogCapture() as lc:
        st = reduce_parsed(parsed(rows), [])
    s = f"lanes={lanes(st)} summary_nonzero={ {k:v for k,v in st.summary.items() if v} } summary_keys={len(st.summary)}"
    if extra:
        s += " " + extra(st)
    return s + f" warnings={lc.text()!r}"

print("\n== A. S-c names through the RAW entry point (diary.reduce / status.reduce; what materialize uses)")
sc = [row("WP01", "genesis", "prepare", T(1)), row("WP01", "prepare", "assess", T(2)), row("WP01", "assess", "publish", T(3))]
show("raw S-c normal", lambda: fold_raw(sc))

print("\n== B. S-c names through reduce_parsed (inner fold), no enum coercion")
show("parsed S-c normal prepare->assess->publish", lambda: fold_parsed(sc))
rework = [row("WP01", "genesis", "prepare", T(1)), row("WP01", "prepare", "assess", T(2)), row("WP01", "assess", "prepare", T(3)),
          row("WP01", "prepare", "assess", T(4)), row("WP01", "assess", "publish", T(5))]
show("parsed S-c rework loop then publish", lambda: fold_parsed(rework))
show("parsed S-c rework loop, rows reversed in file order", lambda: fold_parsed(list(reversed(rework))))

print("\n== C. S-b same names, different edges: in_progress -> done unforced (no review step)")
sb = [row("WP01", "genesis", "planned", T(1)), row("WP01", "planned", "claimed", T(2)), row("WP01", "claimed", "in_progress", T(3)),
      row("WP01", "in_progress", "done", T(4))]
show("raw S-b in_progress->done unforced", lambda: fold_raw(sb))
sb2 = [row("WP01", "genesis", "planned", T(1)), row("WP01", "planned", "in_progress", T(2)), row("WP01", "in_progress", "done", T(3)),
       row("WP01", "done", "in_progress", T(4)), row("WP01", "in_progress", "done", T(5))]
show("raw S-b planned->in_progress (no claim), done->in_progress reopen unforced, done again", lambda: fold_raw(sb2))

print("\n== D. Two competing moves from one state (two clones), later-at loses unless a name rule intervenes")
# incumbent names: approval folded first (T5), rejection later (T6), both from in_review, both unforced
base = [row("WP01", "genesis", "planned", T(1)), row("WP01", "planned", "claimed", T(2)), row("WP01", "claimed", "in_progress", T(3)),
        row("WP01", "in_progress", "for_review", T(4)), row("WP01", "for_review", "in_review", T(5))]
inc = base + [row("WP01", "in_review", "approved", T(6)), row("WP01", "in_review", "planned", T(7), review_ref="fb://1")]
show("incumbent: approve@6 vs unforced reject@7 from in_review", lambda: fold_raw(inc))
inc_f = base + [row("WP01", "in_review", "approved", T(6)), row("WP01", "in_review", "planned", T(7), review_ref="fb://1", force=True, reason="backward rewind")]
show("incumbent: approve@6 vs FORCED reject@7 (what move-task writes)", lambda: fold_raw(inc_f))
# S-c analogue: publish (terminal, outcome publication-achieved) vs rework edge, from assess
scb = [row("WP01", "genesis", "prepare", T(1)), row("WP01", "prepare", "assess", T(2))]
show("S-c: assess->publish@3 vs assess->prepare(rework)@4", lambda: fold_parsed(scb + [row("WP01", "assess", "publish", T(3)), row("WP01", "assess", "prepare", T(4))]))
show("S-c: assess->prepare(rework)@3 vs assess->publish@4", lambda: fold_parsed(scb + [row("WP01", "assess", "prepare", T(3)), row("WP01", "assess", "publish", T(4))]))
show("S-c: two competing TERMINAL states assess->publish@3 vs assess->withdrawn@4", lambda: fold_parsed(scb + [row("WP01", "assess", "publish", T(3)), row("WP01", "assess", "withdrawn", T(4))]))
show("S-c: same, withdrawn@3 vs publish@4", lambda: fold_parsed(scb + [row("WP01", "assess", "withdrawn", T(3)), row("WP01", "assess", "publish", T(4))]))
show("S-c: same instant (equal at) publish vs withdrawn; tie broken by event_id", lambda: fold_parsed(scb + [row("WP01", "assess", "withdrawn", T(3), eid="01HZZZZZZZZZZZZZZZZZZZ9999"), row("WP01", "assess", "publish", T(3), eid="01HZZZZZZZZZZZZZZZZZZZ9000")]))
show("S-b: in_progress->done@4 vs in_progress->planned(abandon)@5 unforced", lambda: fold_raw(sb[:3] + [row("WP01", "in_progress", "done", T(4)), row("WP01", "in_progress", "planned", T(5), reason="abandon")]))

print("\n== E. Stale 'rejection-shaped' row after a terminal state (name rule at 12: rollback exempt from continuity)")
late = base + [row("WP01", "in_review", "done", T(6)), row("WP01", "in_review", "planned", T(7), review_ref="fb://1")]
show("incumbent names: in_review->done@6 then stale unforced in_review->planned@7", lambda: fold_raw(late))
late_sc = scb + [row("WP01", "assess", "publish", T(3)), row("WP01", "assess", "prepare", T(4))]
show("S-c: terminal publish@3 then stale assess->prepare@4", lambda: fold_parsed(late_sc))

print("\n== F. Clock skew: the arrival carries a LATER at than the departure that causally followed it")
skew_inc = base + [row("WP01", "in_review", "approved", T(20)), row("WP01", "approved", "done", T(10))]
show("incumbent: in_review->approved@20 (clock ahead), approved->done@10", lambda: fold_raw(skew_inc))
skew_sb = base[:4] + [row("WP01", "for_review", "in_review", T(20)), row("WP01", "in_review", "done", T(10))]
show("S-b/incumbent edge w/o 'approved': for_review->in_review@20, in_review->done@10", lambda: fold_raw(skew_sb))
skew_sc = [row("WP01", "genesis", "prepare", T(1)), row("WP01", "prepare", "assess", T(20)), row("WP01", "assess", "publish", T(10))]
show("S-c: prepare->assess@20 (clock ahead), assess->publish@10", lambda: fold_parsed(skew_sc))
skew_sc_named = [row("WP01", "genesis", "prepare", T(1)), row("WP01", "prepare", "approved", T(20)), row("WP01", "approved", "publish", T(10))]
show("S-c reusing the NAME 'approved' with another meaning: prepare->approved@20, approved->publish@10", lambda: fold_parsed(skew_sc_named))

print("\n== G. Slots written by name: claim triple (planned->claimed) and review_result (exit from in_review)")
pm = {"agent": "claude", "shell_pid": 4242}
show("incumbent claim planned->claimed with sidecar", lambda: fold_parsed([row("WP01", "genesis", "planned", T(1)), row("WP01", "planned", "claimed", T(2), policy_metadata=pm)],
     extra=lambda st: f"agent={st.work_packages['WP01'].get('agent')!r} shell_pid={st.work_packages['WP01'].get('shell_pid')!r}"))
show("S-b no claimed state: planned->in_progress with the same sidecar", lambda: fold_parsed([row("WP01", "genesis", "planned", T(1)), row("WP01", "planned", "in_progress", T(2), policy_metadata=pm)],
     extra=lambda st: f"agent={st.work_packages['WP01'].get('agent')!r} shell_pid={st.work_packages['WP01'].get('shell_pid')!r}"))
show("S-c prepare->assess with the same sidecar", lambda: fold_parsed([row("WP01", "genesis", "prepare", T(1)), row("WP01", "prepare", "assess", T(2), policy_metadata=pm)],
     extra=lambda st: f"agent={st.work_packages['WP01'].get('agent')!r} shell_pid={st.work_packages['WP01'].get('shell_pid')!r}"))
rr = {"reviewer": "renata", "verdict": "changes_requested", "reference": "fb://1"}
def rr_of(st): return f"review_result={st.work_packages['WP01'].get('review_result', '<ABSENT>')!r}"
show("incumbent: reject with verdict, rework, then forced verdict-less exit from in_review", lambda: fold_parsed(
    base + [row("WP01", "in_review", "in_progress", T(6), review_result=rr, review_ref="fb://1"), row("WP01", "in_progress", "for_review", T(7)),
            row("WP01", "for_review", "in_review", T(8)), row("WP01", "in_review", "done", T(9), force=True, reason="operator")], extra=rr_of))
show("S-c: same shape under assess (verdict on rework, then verdict-less exit)", lambda: fold_parsed(
    scb + [row("WP01", "assess", "prepare", T(3), review_result=rr), row("WP01", "prepare", "assess", T(4)), row("WP01", "assess", "publish", T(5), force=True, reason="operator")], extra=rr_of))

print("\n== H. Unknown extra keys on a lane row (e.g. a definition reference) through the RAW parser")
show("raw incumbent row + definition_ref/definition_digest keys", lambda: fold_raw([row("WP01", "genesis", "planned", T(1), definition_ref="foundation::lifecycle:work-package", definition_digest="sha256:abc"),
                                                                                      row("WP01", "planned", "claimed", T(2), policy_metadata={"agent": "x", "definition": {"ref": "foundation::lifecycle:work-package", "sha256": "abc"}})]))

print("\n== I. A non-lane row (top-level event_type) carrying open state names, in the same log")
side = [row("WP01", "genesis", "planned", T(1)),
        {"event_type": "WorkUnitProgressed", "event_id": "01HZZZZZZZZZZZZZZZZZZZ7000", "at": T(2), "unit_id": "U1", "from_state": "prepare", "to_state": "assess",
         "definition": {"ref": "xdefs::lifecycle:publication", "sha256": "abc"}}]
show("raw log with one event_type row naming prepare/assess", lambda: fold_raw(side))
show("raw log with a lane-shaped row with unknown 'kind'", lambda: fold_raw([row("WP01", "genesis", "planned", T(1)), dict(row("WP01", "prepare", "assess", T(2)), kind="progression")]))
