# Probe for the reconciliation-event research, 18 December 2026. Evidence, not code to reuse.
# Usage (needs typer etc.; the released CLI interpreter works):
#   /opt/spec-kitty-cli/bin/python3 -I fork_resolutions.py <spec-kitty-events/src at 4d446ab6> <spec-kitty/src at 56cfbeab>
# Re-review finding 1: an approve/reject fork from in_review, and how each resolution folds.
import sys, logging; sys.path.insert(0,sys.argv[1]); sys.path.insert(0,sys.argv[2])
logging.disable(logging.CRITICAL)
from spec_kitty_events import diary
from specify_cli.status.event_log_merge import detect_concurrent_fork
def row(eid, fl, tl, at, force=False, actor='agent', reason=None, review_ref=None):
    return dict(event_id=eid, mission_slug='m', wp_id='WP01', from_lane=fl, to_lane=tl, at=f'2026-12-18T08:{at:02d}:00+00:00',
                actor=actor, force=force, execution_mode='worktree', reason=reason, review_ref=review_ref, evidence=None, policy_metadata=None)
base=[row('01A','planned','claimed',1),row('01B','claimed','in_progress',2),row('01C','in_progress','for_review',3),row('01D','for_review','in_review',4)]
ours=base+[row('01E','in_review','approved',25)]
theirs=base+[row('01F','in_review','planned',30,review_ref='rc-1')]
print('merge driver:', detect_concurrent_fork(base, ours, theirs))
def lane(rows): return diary.reduce(rows).work_packages['WP01'].lane if hasattr(diary.reduce(rows),'work_packages') else diary.reduce(rows)
st=diary.reduce(base+[ours[-1],theirs[-1]])


import spec_kitty_events; print('events from', spec_kitty_events.__file__)
def L(rows):
    w=diary.reduce(rows).work_packages['WP01']; return (w.get('lane') if isinstance(w,dict) else getattr(w,'lane',w))
A,R=ours[-1],theirs[-1]
print('both unforced, union:', L(base+[A,R]))
print('rejection forced:', L(base+[A,dict(R,force=True)]))
print('approval row deleted by hand:', L(base+[R]))
fix=row('01G','approved','planned',40,force=True,actor='human:reviewer',reason='reconcile fork 01E/01F: keep rejection')
print('union + appended forced repair approved->planned:', L(base+[A,R,fix]))
rec_unforced=dict(fix,force=False)
print('union + appended UNforced approved->planned (Option A edge with review_ref):', L(base+[A,R,dict(rec_unforced,review_ref='rc-1')]))
late=row('01H','planned','claimed',45)
print('... then rework claim:', L(base+[A,R,dict(rec_unforced,review_ref='rc-1'),late]))
