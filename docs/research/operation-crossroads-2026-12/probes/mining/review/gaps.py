import sys,collections,statistics
sys.path.insert(0,'/tmp/claude-0/s/766853066813/scratchpad/crossroads/u1/mining')
from lib import *
src=open('/tmp/claude-0/s/766853066813/scratchpad/crossroads/u1/mining/trans.py').read().split("M=collections.Counter()")[0]
exec(src)
from datetime import datetime
def ts(s):
    try: return datetime.fromisoformat(s.replace('Z','+00:00'))
    except Exception: return None
def aid(a):
    if isinstance(a,dict): return json.dumps(a,sort_keys=True)
    return str(a)
gaps=[];diffactor=0;same=0;reclaim_diff=0;reclaim_same=0
for r,m in missions():
    seq=collections.defaultdict(list)
    for d in read_log(m+'/status.events.jsonl',r):
        if classify(d)=='transition' and not is_migrated(d): seq[d['wp_id']].append(d)
    for w,s in seq.items():
        s.sort(key=lambda d:d.get('at') or '')
        claimers=[]
        for i,d in enumerate(s):
            if d['to_lane']=='claimed':
                claimers.append(aid(d.get('actor')))
                if i+1<len(s) and s[i+1]['from_lane']=='claimed' and s[i+1]['to_lane']=='in_progress':
                    a,b=ts(d.get('at','')),ts(s[i+1].get('at',''))
                    if a and b: gaps.append((b-a).total_seconds())
        for x,y in zip(claimers,claimers[1:]):
            if x==y: reclaim_same+=1
            else: reclaim_diff+=1
gaps.sort()
n=len(gaps)
print('n',n,'median',statistics.median(gaps),'p90',gaps[int(n*.9)],'p99',gaps[int(n*.99)])
for t in (5,60,600,3600,86400): print('>%ds'%t,sum(1 for g in gaps if g>t))
print('re-claims same actor',reclaim_same,'different actor',reclaim_diff)
