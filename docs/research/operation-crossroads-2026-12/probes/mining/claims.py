"""Repeated claims vs rejection rounds per WP (native). Re-run: python3 claims.py"""
from lib import *
exec(open('trans.py').read().split("M=collections.Counter()")[0])
c=collections.Counter()
for r,m in missions():
    seq=collections.defaultdict(list)
    for d in read_log(m+'/status.events.jsonl',r):
        if classify(d)=='transition' and not is_migrated(d): seq[d['wp_id']].append(d)
    for w,s in seq.items():
        s.sort(key=lambda d:d.get('at') or '')
        cl=sum(1 for d in s if d['to_lane']=='claimed'); rj=sum(1 for d in s if d['from_lane'] in('for_review','in_review','approved') and d['to_lane']=='planned')
        if cl>1: c['claims>1 & (claims-1)<=rejections-to-planned' if cl-1<=rj else 'claims>1 not explained by rejection-to-planned']+=1
print(c)
