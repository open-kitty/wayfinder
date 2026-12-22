"""Core FSM vs Events validate_transition over every ordered pair, B1 build. Read-only."""
from specify_cli.status.models import Lane, GuardContext, ReviewResult, StatusEvent, DoneEvidence, ReviewApproval
from specify_cli.status.transitions import validate_transition as core, ALLOWED_TRANSITIONS
from specify_cli.status import wp_state, reducer
from spec_kitty_events.status import Lane as EL, StatusTransitionPayload as P, validate_transition as ev, ExecutionMode, _ALLOWED_TRANSITIONS as EA
import spec_kitty_events, importlib.metadata as m
print("events", m.version("spec-kitty-events"))
from spec_kitty_events.diary import Lane as DL, reduce_parsed
print("core Lane", [l.value for l in Lane]); print("status.Lane", [l.value for l in EL]); print("diary.Lane", [l.value for l in DL])
ce=set(ALLOWED_TRANSITIONS); ee={(a.value,b.value) for a,b in EA if a}
print("edges core",len(ce),"events",len(ee),"only core",sorted(ce-ee),"only events",sorted(ee-ce))
n=0
for a in EL:
  for b in EL:
    if a==b: continue
    for force in (False,True):
      for full in (False,True):
        rr=None;evd=None;edict=None
        if full:
          v="approved" if b.value in("approved","done") else "changes_requested"
          rr=ReviewResult(reviewer="r",verdict=v,reference="ref"); 
          if b.value in("approved","done"): evd=DoneEvidence(review=ReviewApproval(reviewer="r",verdict="approved",reference="ref")); edict={"review":{"reviewer":"r","verdict":"approved","reference":"ref"},"repos":[],"verification":[]}
        ctx=GuardContext(actor="x",force=force,reason="why",review_ref="ref" if full else None,review_result=rr,evidence=evd,workspace_context="w",subtasks_complete=True,implementation_evidence_present=True)
        c=core(a.value,b.value,ctx)
        try:
          r=ev(P(mission_slug="m",wp_id="WP01",from_lane=a,to_lane=b,actor="x",force=force,reason="why",execution_mode=ExecutionMode("direct_repo"),review_ref="ref" if full else None,evidence=edict)); e=(r.valid,r.violations)
        except Exception as x: e=(False,("MODEL: "+str(x).splitlines()[2].strip(),))
        if c[0]!=e[0]:
          n+=1; print("DISAGREE",a.value,"->",b.value,"force",force,"evidence" if full else "bare","| core",c,"| events",e)
print("disagreements",n)
# what if only Core had a new state: a Core StatusEvent whose lane is an unknown string, folded by Events
class L(str):
    value=property(lambda s:str(s))
def mk(i,f,t,**k): return StatusEvent(event_id="01ZZZZZZZZZZZZZZZZZZZZZZZ%d"%i,mission_slug="m",wp_id="WP01",from_lane=f,to_lane=t,at="2026-01-01T00:00:0%d+00:00"%i,actor="x",force=False,execution_mode="worktree",**k)
try:
    s=reduce_parsed([mk(1,Lane.GENESIS,Lane.PLANNED),mk(2,Lane.PLANNED,L("investigating")),mk(3,L("investigating"),L("accepted"))],[])
    print("reduce_parsed on Core objects with unknown names ->",s.work_packages["WP01"]["lane"],s.summary)
except Exception as x: print("reduce_parsed raised",type(x),x)
from spec_kitty_events.diary import reduce
try: reduce([dict(event_id="e",mission_slug="m",wp_id="WP01",from_lane="planned",to_lane="investigating",at="2026-01-01T00:00:00+00:00",actor="x",force=False,execution_mode="worktree")])
except Exception as x: print("reduce(raw) raised",type(x).__name__,x)
