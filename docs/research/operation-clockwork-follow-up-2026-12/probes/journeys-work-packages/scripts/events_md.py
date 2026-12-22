#!/usr/bin/env python3
"""events_md.py <raw.jsonl> : markdown table, one row per event line (file order)."""
import sys,json
print('| # | event | WP | from → to | actor | force | reason (cut) | policy_metadata keys | other |'); print('|---|---|---|---|---|---|---|---|---|')
for i,l in enumerate(open(sys.argv[1])):
    l=l.strip()
    if not l: continue
    d=json.loads(l); p=d.get('payload') if isinstance(d.get('payload'),dict) else {}
    g=lambda k: d.get(k) if d.get(k) is not None else p.get(k)
    a=g('actor')
    if isinstance(a,dict): a=':'.join(str(a.get(k)) for k in ('tool','model','profile') if a.get(k)) or a.get('id') or '?'
    et=d.get('event_type') or d.get('kind') or ('lane' if g('to_lane') else ('retrospective' if 'findings_status' in d else '?'))
    pm=g('policy_metadata'); other=[]
    if g('review_ref'): other.append('review_ref=%s'%str(g('review_ref')).split('/')[-1])
    if g('reason_source'): other.append('reason_source=%s'%g('reason_source'))
    if isinstance(g('evidence'),dict): other.append('evidence:'+','.join(sorted(g('evidence').keys())))
    if isinstance(d.get('delta'),dict):
        dl=d['delta']; 
        if 'subtasks' in dl: other.append('subtasks=%s'%json.dumps(dl['subtasks']).replace('"',''))
        other.append('delta keys: '+','.join(k for k in sorted(dl.keys()) if k!='subtasks')) if [k for k in dl if k!='subtasks'] else None
    ft=('%s → %s'%(g('from_lane'),g('to_lane'))) if g('to_lane') else ''
    r=str(g('reason') or '')[:58].replace('|','/')
    print('| %d | %s | %s | %s | %s | %s | %s | %s | %s |'%(i,et,g('wp_id') or '',ft,a or '',g('force') if g('force') is not None else '',r,', '.join(sorted(pm.keys())) if isinstance(pm,dict) else '', '; '.join(x for x in other if x)))
