import json,glob,os,collections
REPOS={'core':'/home/user/open-kitty/spec-kitty','charter':'/home/user/open-kitty/spec-kitty-charter','doc':'/home/user/open-kitty/doc-kitty','events':'/home/user/open-kitty/spec-kitty-events','packs':'/home/user/open-kitty/open-packs'}
SG='/home/user/open-kitty/core-sg/kitty-specs/core-consumes-only-01MA3P9W'
BAD=collections.Counter()
def classify(d):
    if 'event_type' in d: return 'envelope'
    if d.get('kind')=='annotation': return 'annotation'
    if 'from_lane' in d: return 'transition'
    if 'type' in d: return 'typed'
    return 'other'
def read_log(path,repo=None):
    out=[]
    if not os.path.exists(path): return out
    for i,ln in enumerate(open(path,encoding='utf-8',errors='replace')):
        ln=ln.strip()
        if not ln: continue
        try: d=json.loads(ln)
        except Exception: BAD[(repo,path)]+=1; continue
        out.append(d)
    return out
def missions(repo_filter=None, include_sg=False):
    for r,p in REPOS.items():
        if repo_filter and r not in repo_filter: continue
        for m in sorted(glob.glob(p+'/kitty-specs/*/')):
            yield r,m.rstrip('/')
    if include_sg: yield 'sg',SG
def meta(m):
    try: return json.load(open(m+'/meta.json'))
    except Exception: return None
