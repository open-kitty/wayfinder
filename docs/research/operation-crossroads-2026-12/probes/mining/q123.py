"""Q1-3: types, shape, outcome. Re-run: python3 q123.py (needs missions.json)"""
import json,collections,statistics as st,datetime as dt
R=json.load(open('missions.json'))
for r in R: r['type']=r['type'] or 'NO-META'
def ts(s):
    if not s: return None
    s=str(s).replace('Z','+00:00')
    try:
        d=dt.datetime.fromisoformat(s)
        return d if d.tzinfo else d.replace(tzinfo=dt.timezone.utc)
    except: return None
def gen(r):
    if r['n_trans']==0: return 'no-transitions'
    if r['n_trans_migrated']==r['n_trans']: return 'migrated-only'
    if r['n_trans_migrated']>0: return 'mixed'
    return 'native'
print('== generations per repo')
g=collections.Counter((r['repo'],gen(r)) for r in R); print(sorted(g.items()))
print('== types per repo'); print(sorted(collections.Counter((r['repo'],r['type']) for r in R).items()))
print('== type by created quarter')
q=collections.Counter()
for r in R:
    t=ts(r['created']); k=f"{t.year}-Q{(t.month-1)//3+1}" if t else 'none'
    q[(k,r['type'])]+=1
for k in sorted(set(x for x,_ in q)): print(k,{t:q[(k,t)] for _,t in q if _==k})
print('== created per month all repos')
mo=collections.Counter((ts(r['created']).strftime('%Y-%m') if ts(r['created']) else 'none', r['repo']) for r in R)
for k in sorted(set(x for x,_ in mo)): print(k,{rp:mo[(k,rp)] for (kk,rp) in mo if kk==k})
print('== non-software missions')
for r in R:
    if r['type']!='software-dev':
        own=set()
        print(r['repo'],r['slug'],r['type'],'wp',r['n_wp'],'acc',bool(r['accepted_at']),'merged',bool(r['merged_at']),'final',collections.Counter(r['final_lanes'].values()),'files',[f for f in r['files'] if f not in('meta.json','status.events.jsonl','status.json')])
print('== WPs per mission (missions with >=1 WP)')
for rp in ['core','charter','doc','events','packs','ALL']:
    xs=[r['n_wp'] for r in R if (rp=='ALL' or r['repo']==rp)]
    nz=[x for x in xs if x]
    print(rp,'missions',len(xs),'zeroWP',len(xs)-len(nz),'median',st.median(nz) if nz else None,'mean',round(st.mean(nz),1) if nz else None,'max',max(nz) if nz else None, 'p90', sorted(nz)[int(.9*len(nz))] if nz else None)
hist=collections.Counter(min(r['n_wp'],15) for r in R); print('hist(15=15+)',sorted(hist.items()))
print('== dependencies')
def depth(wps):
    memo={}
    def d(w,seen=()):
        if w in memo: return memo[w]
        if w in seen or w not in wps: return 0
        v=1+max([d(x,seen+(w,)) for x in wps[w]['deps']] or [0]); memo[w]=v; return v
    return max([d(w) for w in wps] or [0])
def width(wps):
    # max number of WPs at same depth level
    lv={}
    def d(w,seen=()):
        if w in lv: return lv[w]
        if w in seen or w not in wps: return 0
        v=1+max([d(x,seen+(w,)) for x in wps[w]['deps']] or [0]); lv[w]=v; return v
    for w in wps: d(w)
    c=collections.Counter(lv.values()); return max(c.values() or [0])
withwp=[r for r in R if r['n_wp']>0]
usedeps=[r for r in withwp if any(w['deps'] for w in r['wps'].values())]
print('missions with WPs',len(withwp),'using any dependency',len(usedeps))
D=collections.Counter(depth(r['wps']) for r in withwp); W=collections.Counter(width(r['wps']) for r in withwp)
print('depth dist',sorted(D.items())); print('width dist',sorted(W.items()))
nd=[len(w['deps']) for r in withwp for w in r['wps'].values()]
print('WPs',len(nd),'WPs with deps',sum(1 for x in nd if x),'max deps',max(nd),'edges',sum(nd))
dangling=sum(1 for r in withwp for w in r['wps'].values() for x in w['deps'] if x not in r['wps'])
print('dangling dep refs',dangling)
# fully serial chain? depth==n_wp
print('pure chains (depth==n_wp, n>1)',sum(1 for r in withwp if r['n_wp']>1 and depth(r['wps'])==r['n_wp']),'all-parallel(depth1,n>1)',sum(1 for r in withwp if r['n_wp']>1 and depth(r['wps'])==1))
subs=[w['nsub'] for r in withwp for w in r['wps'].values() if w['nsub'] is not None]
print('subtasks per WP median',st.median(subs),'mean',round(st.mean(subs),1),'zero',sum(1 for s in subs if s==0),'of',len(subs))
print('== outcomes')
def outcome(r):
    fl=collections.Counter(r['final_lanes'].values())
    term=set(fl)<= {'done','approved','canceled'} and fl
    acc=bool(r['accepted_at']); mer=bool(r['merged_at'])
    if r['n_wp']==0 and not fl: return 'no-WPs (planning only)'
    if acc and mer: return 'accepted+merged'
    if acc: return 'accepted (no merge recorded)'
    if mer: return 'merged (no acceptance recorded)'
    if term and set(fl)=={'canceled'}: return 'all WPs canceled'
    if term: return 'all WPs terminal, not accepted/merged'
    if not fl: return 'WPs but no lane events'
    return 'open (WPs in non-terminal lanes)'
oc=collections.Counter((r['repo'],outcome(r)) for r in R)
for rp in ['core','charter','doc','events','packs','sg']:
    print(rp,{o:c for (x,o),c in oc.items() if x==rp})
tot=collections.Counter(outcome(r) for r in R); print('ALL',dict(tot))
print('outcome by generation', sorted(collections.Counter((gen(r),outcome(r)) for r in R).items()))
print('missions with any canceled WP',sum(1 for r in R if 'canceled' in r['final_lanes'].values()))
open_=[r for r in R if outcome(r).startswith('open')]
print('open missions final-lane mix',collections.Counter(l for r in open_ for l in r['final_lanes'].values()))
print('open missions by last event year-month',sorted(collections.Counter((r['last_ev'] or '')[:7] for r in open_).items()))
print('== durations (created -> accepted_at, or merged_at), native-generation only, days')
for rp in ['core','charter','doc','events','packs','ALL']:
    ds=[]
    for r in R:
        if rp!='ALL' and r['repo']!=rp: continue
        if gen(r) not in ('native','mixed'): continue
        a=ts(r['created']); b=ts(r['accepted_at']) or ts(r['merged_at'])
        if a and b and b>=a: ds.append((b-a).total_seconds()/86400)
    if ds: print(rp,'n',len(ds),'median',round(st.median(ds),2),'p75',round(sorted(ds)[int(.75*len(ds))],2),'p90',round(sorted(ds)[int(.9*len(ds))],2),'max',round(max(ds),1))
print('accepted_by',collections.Counter(r['accepted_by'] for r in R if r['accepted_by']).most_common(12))
print('acceptance_mode',collections.Counter(r['acceptance_mode'] for r in R if r['accepted_at']))
print('retrospective.yaml present',sum(r['has_retro_yaml'] for r in R),'RetrospectiveCaptured missions',sum(1 for r in R if r['n_retro']))
print('lanes.json present',collections.Counter((r['repo'],r['has_lanes_json']) for r in R))
