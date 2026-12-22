#!/usr/bin/env python3
"""events.py <status.events.jsonl>: one line per event: idx, type, wp, from->to, actor, force, reason, policy_metadata keys, evidence keys."""
import sys,json
for i,l in enumerate(open(sys.argv[1])):
    l=l.strip()
    if not l: continue
    try: d=json.loads(l)
    except Exception: print(i,'UNPARSEABLE',l[:100]); continue
    p=d.get('payload') if isinstance(d.get('payload'),dict) else {}
    g=lambda k: d.get(k) if d.get(k) is not None else p.get(k)
    a=g('actor'); 
    if isinstance(a,dict): a=':'.join(str(a.get(k)) for k in ('tool','model','profile') if a.get(k)) or json.dumps(a)[:60]
    pm=g('policy_metadata'); ev=g('evidence')
    et=d.get('event_type') or d.get('kind') or ('lane' if g('to_lane') else ('retrospective?' if 'findings_status' in d else '?'))
    extra={k:(v if (not isinstance(v,(dict,list)) or k=='delta') else '{..}') for k,v in d.items() if k not in ('event_id','at','timestamp','actor','wp_id','from_lane','to_lane','force','reason','policy_metadata','evidence','event_type','mission_slug','mission_id','feature_slug','execution_mode','payload','schema_version','kind') and v not in (None,'',[],{})}
    print('%2d %-22s %-5s %-12s -> %-12s actor=%-28s force=%-5s reason=%r pm=%s ev=%s extra=%s'%(i,et,g('wp_id') or '',g('from_lane') or '',g('to_lane') or '',a,g('force'),(str(g('reason'))[:70] if g('reason') else None),sorted(pm.keys()) if isinstance(pm,dict) else pm,sorted(ev.keys()) if isinstance(ev,dict) else ev,json.dumps(extra)[:260]))
