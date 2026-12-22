"""Per-Mission records -> missions.json. Re-run: python3 missions.py"""
import re, yaml, datetime as dt
from lib import *
def ts(s):
    if not s: return None
    try:
        s=str(s).replace('Z','+00:00')
        d=dt.datetime.fromisoformat(s)
        if d.tzinfo is None: d=d.replace(tzinfo=dt.timezone.utc)
        return d
    except Exception: return None
def frontmatter(path):
    t=open(path,encoding='utf-8',errors='replace').read()
    if not t.startswith('---'): return None
    end=t.find('\n---',3)
    if end<0: return None
    try: return yaml.safe_load(t[3:end]) or {}
    except Exception: return 'BAD'
def is_migrated(d):
    a=d.get('actor'); r=d.get('reason') or ''
    return (isinstance(a,str) and a.startswith('migration')) or str(r).startswith('historical_frontmatter')
recs=[]; fm_bad=0; fm_none=0
for repo,m in missions(include_sg=True):
    md=meta(m) or {}
    rec=dict(repo=repo, slug=os.path.basename(m), type=md.get('mission_type'), created=md.get('created_at'),
             accepted_at=md.get('accepted_at'), merged_at=md.get('merged_at'), accepted_by=md.get('accepted_by'),
             acceptance_mode=md.get('acceptance_mode'), has_meta=bool(md))
    # WPs
    wps={}
    for f in sorted(glob.glob(m+'/tasks/WP*.md'))+sorted(glob.glob(m+'/tasks/*/WP*.md')):
        fm=frontmatter(f)
        if fm=='BAD': fm_bad+=1; continue
        if fm is None: fm_none+=1; continue
        wid=str(fm.get('work_package_id') or fm.get('wp_code') or re.match(r'(WP\d+)',os.path.basename(f)).group(1))
        if wid in wps: continue
        deps=fm.get('dependencies') or []
        if isinstance(deps,str): deps=[deps]
        subs=fm.get('subtasks') or []
        wps[wid]=dict(deps=[str(x) for x in deps], nsub=len(subs) if isinstance(subs,list) else None, fm_lane=fm.get('lane'),
                      agent_profile=fm.get('agent_profile'), history_len=len(fm.get('history') or []) if isinstance(fm.get('history'),list) else 0)
    rec['wps']=wps; rec['n_wp']=len(wps)
    ev=read_log(m+'/status.events.jsonl',repo)
    rec['n_events']=len(ev)
    tr=[d for d in ev if classify(d)=='transition']
    rec['n_trans']=len(tr); rec['n_trans_migrated']=sum(is_migrated(d) for d in tr)
    rec['envelope_types']=[d['event_type'] for d in ev if classify(d)=='envelope']
    rec['n_retro']=sum(1 for d in ev if d.get('type')=='RetrospectiveCaptured')
    lane={}
    for d in sorted(tr,key=lambda d:d.get('at') or ''):
        lane[d['wp_id']]=d['to_lane']
    rec['final_lanes']=lane
    times=[ts(d.get('at') or d.get('timestamp')) for d in ev]; times=[t for t in times if t]
    nat=[ts(d.get('at')) for d in tr if not is_migrated(d)]; nat=[t for t in nat if t]
    rec['first_ev']=min(times).isoformat() if times else None
    rec['last_ev']=max(times).isoformat() if times else None
    rec['first_native_tr']=min(nat).isoformat() if nat else None
    rec['last_native_tr']=max(nat).isoformat() if nat else None
    rec['has_retro_yaml']=os.path.exists(m+'/retrospective.yaml')
    rec['has_lanes_json']=os.path.exists(m+'/lanes.json')
    rec['files']=sorted(os.listdir(m))
    recs.append(rec)
json.dump(recs,open('missions.json','w'),indent=0,default=str)
print(len(recs),'missions; frontmatter bad',fm_bad,'none',fm_none,'bad event lines',dict(BAD))
