"""Q10-11: mission-level progression. Re-run: python3 phases.py"""
import datetime as dt
from lib import *
def T(s):
    if not s: return None
    s=str(s).replace('Z','+00:00')
    try:
        d=dt.datetime.fromisoformat(s); return d if d.tzinfo else d.replace(tzinfo=dt.timezone.utc)
    except: return None
CANON=['specify','plan','tasks','implement','review','accept','merge']
cover=collections.Counter(); orders=collections.Counter(); skipped=collections.Counter(); repeated=collections.Counter()
noncanon=0; n_with=0; seqs_by_type=collections.defaultdict(collections.Counter); envtypes=collections.Counter()
nextact=collections.Counter(); nextmiss=set(); nextbytype=collections.defaultdict(collections.Counter); dp=collections.Counter(); dpq=collections.Counter()
for r,m in missions():
    md=meta(m) or {}; typ=md.get('mission_type','NO-META')
    ev=read_log(m+'/status.events.jsonl',r)
    first={}; cnt=collections.Counter()
    for d in ev:
        k=classify(d)
        if k=='envelope':
            et=d['event_type']; envtypes[et]+=1
            t=T(d.get('timestamp') or d.get('at'))
            for ph in ('Specify','Plan','Tasks'):
                if et==ph+'Started':
                    cnt[ph.lower()]+=1; first.setdefault(ph.lower(),t)
                    if t and t<first[ph.lower()]: first[ph.lower()]=t
            if et.startswith('DecisionPoint'):
                p=d.get('payload',{}); dp[(et,p.get('origin_flow') or p.get('phase'))]+=1
                if et=='DecisionPointResolved': dpq[('answered' if p.get('final_answer') else 'no final_answer', (p.get('rationale') or '')[:40])]+=1
        elif k=='transition':
            t=T(d.get('at'))
            if d['to_lane'] in ('claimed','in_progress') and 'implement' not in first: first['implement']=t
            if d['to_lane'] in ('in_review','approved') and t and ('review' not in first or t<first['review']): first['review']=t
    if T(md.get('accepted_at')): first['accept']=T(md.get('accepted_at'))
    if T(md.get('merged_at')): first['merge']=T(md.get('merged_at'))
    if not any(k in first for k in ('specify','plan','tasks')): 
        cover['no planning-phase events']+=1
    else: cover['has planning-phase events']+=1
    if 'specify' in first:
        n_with+=1
        present=[p for p in CANON if p in first and first[p]]
        actual=sorted(present,key=lambda p:first[p])
        # treat accept/merge as unordered pair
        a2=[('accept/merge' if p in('accept','merge') else p) for p in actual]; c2=[('accept/merge' if p in('accept','merge') else p) for p in present]
        dedup=lambda xs:[x for i,x in enumerate(xs) if i==0 or xs[i-1]!=x]
        if dedup(a2)!=dedup(c2): noncanon+=1; orders[' > '.join(dedup(a2))]+=1
        for p in CANON:
            if p not in first: skipped[p]+=1
        for p,c in cnt.items():
            if c>1: repeated[p]+=1
        seqs_by_type[typ][' > '.join(dedup(c2))]+=1
    p=m+'/mission-events.jsonl'
    for d in read_log(p,r):
        a=(d.get('payload') or {}).get('action'); nextact[a]+=1; nextmiss.add(m); nextbytype[typ][a]+=1
print('coverage',cover); print('missions with SpecifyStarted',n_with,'non-canonical order',noncanon)
print('non-canonical orders',orders.most_common(12))
print('skipped (absent) phases among those',dict(skipped)); print('repeated Started events',dict(repeated))
print('envelope event types',envtypes.most_common())
print('phase sets by mission type'); [print(' ',t,c.most_common(6)) for t,c in seqs_by_type.items()]
print('MissionNextInvoked: missions',len(nextmiss),'actions',nextact.most_common(30))
for t,c in nextbytype.items(): print('  next by type',t,c.most_common(15))
print('DecisionPoint by flow',dp.most_common(12)); print('resolved',dpq.most_common(8))
