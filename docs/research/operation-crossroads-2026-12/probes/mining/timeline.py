"""Lane/edge first-appearance and monthly force rate (native transitions). Re-run: python3 timeline.py"""
from lib import *
exec(open('trans.py').read().split("M=collections.Counter()")[0])
first={}; fm=collections.Counter(); tm=collections.Counter(); cat=collections.Counter(); sa=[]
for r,mm in missions():
    for d in read_log(mm+'/status.events.jsonl',r):
        if classify(d)=='envelope' and d['event_type']=='ReviewerSelfApproval': sa.append(d)
        if classify(d)!='transition' or is_migrated(d): continue
        at=d.get('at') or ''
        for k in (d['to_lane'],(d['from_lane'],d['to_lane'])):
            if k not in first or at<first[k]: first[k]=at
        mo=at[:7]; tm[mo]+=1
        if d.get('force'): fm[mo]+=1; cat[(mo,force_cat(d)[0])]+=1
for k in ['genesis','claimed','in_review','approved','blocked','canceled',('for_review','in_review'),('genesis','planned'),('in_review','planned')]:
    print('first native',k,first.get(k) if not isinstance(k,str) else first.get(k))
for mo in sorted(tm): print(mo,tm[mo],'forced',fm[mo],f'{fm[mo]/tm[mo]:.0%}',{c:v for (m2,c),v in cat.items() if m2==mo})
print('ReviewerSelfApproval',len(sa)); [print(' ',json.dumps(d.get('payload'))[:300]) for d in sa[:3]]
