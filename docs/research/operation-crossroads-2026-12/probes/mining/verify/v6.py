import json,glob,collections,datetime as dt,statistics as st
P={'core':'/home/user/open-kitty/spec-kitty','charter':'/home/user/open-kitty/spec-kitty-charter','doc':'/home/user/open-kitty/doc-kitty','events':'/home/user/open-kitty/spec-kitty-events','packs':'/home/user/open-kitty/open-packs','way':'/home/wayfinder' if False else '/home/user/wayfinder'}
def T(s):
    try:
        d=dt.datetime.fromisoformat(str(s).replace('Z','+00:00')); return d if d.tzinfo else d.replace(tzinfo=dt.timezone.utc)
    except: return None
tot=collections.Counter();req=collections.Counter()
reqmonth=collections.Counter(); sweep=[]
mid=0
for r,p in P.items():
    inv=collections.defaultdict(list)
    for f in glob.glob(p+'/kitty-ops/*.jsonl'):
        for ln in open(f,errors='replace'):
            try: d=json.loads(ln)
            except: continue
            if 'invocation_id' in d and d.get('event'): inv[d['invocation_id']].append(d)
    for iid,ev in inv.items():
        s=[e for e in ev if e['event']=='started']
        if not s: continue
        s=s[0]; tot[r]+=1
        rt=(s.get('request_text') or '')
        if rt.startswith('Execute mission step contract'): req[(r,'step')]+=1
        else:
            req[(r,'req')]+=1; reqmonth[(r,(s.get('started_at') or '')[:7])]+=1
            for e in ev:
                if e['event']=='completed' and (e.get('mission_id') or e.get('wp_id')): mid+=1
        for e in ev:
            if e['event']=='completed' and e.get('closed_by')=='doctor_sweep':
                a=T(s.get('started_at')); b=T(e.get('completed_at'))
                if a and b: sweep.append((b-a).total_seconds()/86400)
print(tot); print(sorted(req.items())); print('requested total',sum(v for (r,k),v in req.items() if k=='req'))
print('step total',sum(v for (r,k),v in req.items() if k=='step'))
print('sweeps',len(sweep),'median',round(st.median(sweep),1) if sweep else None)
print('mission/wp-id on requested completions',mid)
dec=sum(v for (r,m),v in reqmonth.items() if m=='2026-12'); print('Dec requested',dec,{r:v for (r,m),v in reqmonth.items() if m=='2026-12'})
print({k:v for k,v in sorted(reqmonth.items()) if k[1]>='2026-10' and k[0] in('charter','packs','way','doc','events')})
