import json,glob,os,re,collections,yaml,datetime as dt,statistics as st
R={'core':'/home/user/open-kitty/spec-kitty','charter':'/home/user/open-kitty/spec-kitty-charter','doc':'/home/user/open-kitty/doc-kitty','events':'/home/user/open-kitty/spec-kitty-events','packs':'/home/user/open-kitty/open-packs'}
dirs=[(r,d.rstrip('/')) for r,p in R.items() for d in sorted(glob.glob(p+'/kitty-specs/*/'))]+[('sg','/home/user/open-kitty/core-sg/kitty-specs/core-consumes-only-01MA3P9W')]
def fm(f):
    t=open(f,errors='replace').read()
    if not t.startswith('---'): return {}
    e=t.find('\n---',3)
    try: return yaml.safe_load(t[3:e]) or {}
    except: return {}
withwp=0;withdep=0;edges=0;wpsn=0
open_m=0;stranded=0;claimedip=0;lanes=collections.Counter()
nm=0; zero=0
phase=collections.Counter()
specified=0;order_bad=0
plan_s=plan_c=0
decres=collections.Counter(); deferred=0
nopl=0
for r,d in dirs:
    wps={}
    for f in sorted(glob.glob(d+'/tasks/WP*.md'))+sorted(glob.glob(d+'/tasks/*/WP*.md')):
        x=fm(f); w=str(x.get('work_package_id') or re.match(r'WP\d+',os.path.basename(f)).group(0))
        if w not in wps:
            dd=x.get('dependencies') or []
            if isinstance(dd,str): dd=[dd]
            wps[w]=dd
    if wps:
        withwp+=1
        if any(wps.values()): withdep+=1
        edges+=sum(len(v) for v in wps.values()); wpsn+=len(wps)
    # final lanes and events
    final={}; ev=[]
    p=d+'/status.events.jsonl'
    if os.path.exists(p):
        for ln in open(p,errors='replace'):
            try: j=json.loads(ln)
            except: continue
            ev.append(j)
    tr=sorted([j for j in ev if 'from_lane' in j],key=lambda j:j.get('at') or '')
    for j in tr: final[j['wp_id']]=j['to_lane']
    # open definition: WPs present with some non-terminal final lane, no accepted/merged, per q123 outcome()
    try: m=json.load(open(d+'/meta.json'))
    except: m={}
    acc=bool(m.get('accepted_at')); mer=bool(m.get('merged_at'))
    fl=collections.Counter(final.values())
    term=bool(fl) and set(fl)<={'done','approved','canceled'}
    if not(acc or mer) and fl and not term and not (not wps and not fl):
        open_m+=1
        for l in final.values(): lanes[l]+=1
    # phases
    et=[(j.get('at') or j.get('timestamp') or '',j['event_type']) for j in ev if 'event_type' in j]
    if any(t=='SpecifyStarted' for _,t in et): 
        specified+=1
        plan_s+=sum(1 for _,t in et if t=='PlanStarted'); plan_c+=sum(1 for _,t in et if t=='PlanCompleted')
    for j in ev:
        if j.get('event_type')=='DecisionPointResolved': decres[str((j.get('payload') or j).get('final_answer') is None)]+=1
print('withwp',withwp,'withdep',withdep,'edges',edges,'wps',wpsn)
print('open',open_m,lanes)
print('specified',specified,'plan started',plan_s,'completed',plan_c)
