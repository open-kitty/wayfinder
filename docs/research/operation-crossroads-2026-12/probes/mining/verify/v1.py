import json,glob,os,collections,datetime as dt,re
R={'core':'/home/user/open-kitty/spec-kitty','charter':'/home/user/open-kitty/spec-kitty-charter','doc':'/home/user/open-kitty/doc-kitty','events':'/home/user/open-kitty/spec-kitty-events','packs':'/home/user/open-kitty/open-packs'}
dirs=[]
for r,p in R.items():
    for d in sorted(glob.glob(p+'/kitty-specs/*/')): dirs.append((r,d.rstrip('/')))
dirs.append(('sg','/home/user/open-kitty/core-sg/kitty-specs/core-consumes-only-01MA3P9W'))
print('mission dirs',len(dirs),collections.Counter(r for r,_ in dirs))
types=collections.Counter(); 
lines=0;bad=0;T=[]
nowp=0;wpcount={}
deps_missions=0;with_wp=0;edges=0
for r,d in dirs:
    try: m=json.load(open(d+'/meta.json')); types[m.get('mission_type')]+=1
    except Exception: types['NOMETA']+=1
    wps=glob.glob(d+'/tasks/WP*.md')+glob.glob(d+'/tasks/*/WP*.md')
    ids=set()
    anydep=False
    for f in wps:
        t=open(f,errors='replace').read()
        mm=re.match(r'WP\d+',os.path.basename(f)); wid=mm.group(0) if mm else f
        if wid in ids: continue
        ids.add(wid)
    wpcount[d]=len(ids)
    p=d+'/status.events.jsonl'
    if os.path.exists(p):
        for ln in open(p,errors='replace'):
            ln=ln.strip()
            if not ln: continue
            if r!='sg': lines+=1
            try: j=json.loads(ln)
            except: bad+=1; continue
            if 'from_lane' in j and r!='sg': j['_m']=d; T.append(j)
print(types)
print('lines (5 repos)',lines,'bad',bad,'transitions',len(T))
def mig(j):
    a=j.get('actor'); rs=j.get('reason') or ''
    return (isinstance(a,str) and a.startswith('migration')) or str(rs).startswith('historical_frontmatter')
nat=[j for j in T if not mig(j)]
print('migrated',len(T)-len(nat),'native',len(nat))
# note SG is excluded here; the page says 38,050 incl SG? check
import pickle; pickle.dump((T,wpcount),open('/tmp/claude-0/s/766853066813/scratchpad/crossroads/u1/verify/T.pkl','wb'))
print('zero WP missions (5 repos, excl SG)',sum(1 for r,d in dirs if r!='sg' and wpcount[d]==0))
print('dirs with zero WP incl SG',sum(1 for r,d in dirs if wpcount[d]==0))
