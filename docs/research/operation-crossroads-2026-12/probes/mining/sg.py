"""Saving Grace Mission core-consumes-only-01MA3P9W. Re-run: python3 sg.py"""
import yaml,re
from lib import *
m=SG
for f in sorted(glob.glob(m+'/tasks/WP*.md')):
    t=open(f).read(); fm=yaml.safe_load(t[3:t.find('\n---',3)])
    print(fm.get('work_package_id'),'deps',fm.get('dependencies'),'subtasks',len(fm.get('subtasks') or []),'profile',fm.get('agent_profile'),'| title',fm.get('title'))
L=json.load(open(m+'/lanes.json')); print('lanes',[(l['lane_id'],l['wp_ids'],l.get('depends_on_lanes')) for l in L['lanes']])
ev=read_log(m+'/status.events.jsonl','sg')
print('events',len(ev),collections.Counter(classify(d) for d in ev))
print('envelope',collections.Counter(d['event_type'] for d in ev if classify(d)=='envelope'))
tr=sorted([d for d in ev if classify(d)=='transition'],key=lambda d:d['at'])
def aid(a): return ':'.join(str(a.get(k) or '') for k in ('tool','model','profile','role')) if isinstance(a,dict) else str(a)
mv=collections.Counter(); 
for d in tr: mv[(d['from_lane'],d['to_lane'],bool(d['force']))]+=1
print('moves',sorted(mv.items(),key=lambda x:-x[1]))
print('\nSEQUENCE (forced or non-forward moves, and notes):')
for d in tr:
    f,t=d['from_lane'],d['to_lane']
    pm=d.get('policy_metadata') or {}
    flag='F' if d['force'] else ' '
    print(f"{d['at'][:16]} {d['wp_id']} {flag} {f}->{t} actor={aid(d['actor'])} rr={(d.get('review_result') or {}).get('verdict') if isinstance(d.get('review_result'),dict) else None} ref={'Y' if d.get('review_ref') else '-'} | {str(d.get('reason') or '')[:260]}")
for d in ev:
    if classify(d)=='envelope' and d['event_type']=='ReviewerSelfApproval': print('SELFAPPROVAL',json.dumps(d)[:500])
