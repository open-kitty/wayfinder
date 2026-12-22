"""Q12: Ops. Aggregates kitty-ops/*.jsonl records by invocation_id across files. Re-run: python3 ops.py"""
import datetime as dt,re,random
from lib import *
OPS=dict(REPOS); OPS['wayfinder']='/home/user/wayfinder'
def T(s):
    try:
        d=dt.datetime.fromisoformat(str(s).replace('Z','+00:00')); return d if d.tzinfo else d.replace(tzinfo=dt.timezone.utc)
    except: return None
ALL={}
for repo,p in OPS.items():
    inv={}; other=0; nf=0
    for f in glob.glob(p+'/kitty-ops/*.jsonl'):
        nf+=1
        for d in read_log(f,repo):
            if 'invocation_id' not in d or (d.get('event') is None and 'phase' in d): other+=1; continue
            i=inv.setdefault(d['invocation_id'],{'events':[], 'file':os.path.basename(f)})
            i['events'].append(d)
    ALL[repo]=(inv,other,nf)
mstats={}
for r,m in missions():
    md=meta(m) or {}; mstats.setdefault(r,[]).append(T(md.get('created_at')))
reqs=[]
for repo,(inv,other,nf) in ALL.items():
    out=collections.Counter(); closed=collections.Counter(); prof=collections.Counter(); act=collections.Counter(); actor=collections.Counter()
    dur=[]; mref=0; wpref=0; mode=collections.Counter(); model=collections.Counter(); art=0; com=0; months=collections.Counter(); xfile=0; ev_ref=0
    for iid,i in inv.items():
        st=[e for e in i['events'] if e.get('event')=='started']; co=[e for e in i['events'] if e.get('event')=='completed']
        s=st[0] if st else {}
        if not co: out['(left open: no completed record)']+=1
        else:
            c=co[-1]; out[c.get('outcome')]+=1; closed[c.get('closed_by')]+=1
            if c.get('evidence_ref'): ev_ref+=1
            if any(e.get('mission_id') for e in co): mref+=1
            if any(e.get('wp_id') for e in co): wpref+=1
            a,b=T(s.get('started_at')),T(c.get('completed_at'))
            if a and b: dur.append(((b-a).total_seconds()/60, c.get('closed_by')))
        if s:
            prof[s.get('profile_id')]+=1; act[s.get('action')]+=1; actor[s.get('actor')]+=1; mode[s.get('mode_of_work')]+=1; model[s.get('model_id') or '(none)']+=1
            months[(s.get('started_at') or '')[:7]]+=1
            reqs.append((repo,s.get('profile_id'),s.get('action'),(s.get('request_text') or '').replace('\n',' ')))
            if re.search(r'kitty-specs/|mission[- ]\S*-01[A-Z0-9]{6}|01[A-Z0-9]{24}',s.get('request_text') or ''): mref+=0
        art+=sum(1 for e in i['events'] if e.get('event')=='artifact_link'); com+=sum(1 for e in i['events'] if e.get('event')=='commit_link')
        if any(e.get('event')=='completed' for e in i['events']) and not st: xfile+=1
    print(f'\n##### {repo}: files {nf}, invocations {len(inv)}, non-Op mission-action lines in kitty-ops {other}')
    print(' outcomes',out.most_common()); print(' closed_by',closed.most_common())
    print(' completions w/ evidence_ref',ev_ref,' completions naming mission_id',mref,'wp_id',wpref,' artifact_links',art,'commit_links',com,' completion without start',xfile)
    print(' profiles',prof.most_common(12)); print(' actions',act.most_common(12)); print(' actor',actor.most_common(8)); print(' mode',mode.most_common()); print(' model',model.most_common(6))
    if dur:
        ag=sorted(x for x,c in dur if c not in ('doctor_sweep',)); sw=[x for x,c in dur if c=='doctor_sweep']
        if ag: print(' duration minutes (excl. doctor_sweep) n',len(ag),'median',round(ag[len(ag)//2],1),'p90',round(ag[int(.9*len(ag))],1))
        if sw: print(' doctor_sweep closures n',len(sw),'median age days',round(sorted(sw)[len(sw)//2]/1440,1))
    ms=collections.Counter(t.strftime('%Y-%m') for t in mstats.get(repo,[]) if t)
    print(' month: ops vs missions',[(k,months[k],ms[k]) for k in sorted(set(months)|set(ms)) if k])
json.dump(reqs,open('op_requests.json','w'),indent=0)
