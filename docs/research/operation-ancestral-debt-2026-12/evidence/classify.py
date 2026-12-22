# Kept as research evidence, as written. It is not run here and is not
# maintained: it documents the path rules behind the census categories of
# Operation Ancestral Debt (see ../census.md and reproduction.md).
#
# WARNING: it loads its input with pickle.load from "rows.pkl", a working
# file of the research session that is not in this directory. Unpickling
# executes code from the file it reads. Do not run this against a rows.pkl
# you did not produce yourself.
import pickle,collections,re,os,json
rows=pickle.load(open('rows.pkl','rb'))
def cat(p):
    e=os.path.splitext(p)[1]
    if p.startswith('kitty-specs/'): return 'G. Mission and Op records (kitty-specs)'
    if p.startswith('tests/'):
        if p.startswith('tests/architectural/data/') or re.search(r'(golden|snapshot|baseline|allowlist|fixtures?)/', p) or e in ('.json','.yaml','.yml','.md','.toml','.txt','.feature','') :
            if p.startswith('tests/architectural/') and e in ('.yaml','.json'): return 'D. Gate baselines, allow-lists and removal records (tests/architectural data)'
            return 'C. Test fixtures, snapshots, golden and data files'
        if p.startswith('tests/architectural/'): return 'B2. Architectural gate code (tests/architectural/*.py)'
        if p.startswith('tests/_support/') or os.path.basename(p) in ('conftest.py',) : return 'B3. Test support code'
        return 'B1. Test code (other tests/**/*.py)'
    if p.startswith('src/'):
        if '/upgrade/' in p or p.startswith('src/specify_cli/migration') or '/drg/migration/' in p: 
            return 'A3. Migration and upgrade machinery (src)' if e=='.py' else 'A4. Authored and data material in src (md, yaml, templates, schemas)'
        if e=='.py':
            if p.startswith('src/charter/') or p.startswith('src/glossary/') or re.match(r'src/specify_cli/(charter|drg_writers|mission_step_contracts|calibration)',p) or 'charter' in os.path.basename(p) or 'glossary' in os.path.basename(p) or '/commands/charter/' in p:
                return 'A1. Governance implementation (src/charter, src/glossary, charter_* in the CLI)'
            return 'A2. Other production code touched (src/specify_cli, runtime, kernel)'
        return 'A4. Authored and data material in src (md, yaml, templates, schemas)'
    if p.startswith('.github/') or p.startswith('scripts/') or p in('pyproject.toml','ruff.toml','uv.lock','hatch_build.py','Makefile','.gitattributes') or p.startswith('.kittify'):
        return 'E. CI, build and tool configuration'
    if p.startswith('docs/') or p in ('README.md','AGENTS.md') or p.startswith('site/'): return 'F. Documentation and agent guidance'
    return 'H. Other'
agg=collections.defaultdict(lambda:[0,0,0,0,0,0])  # add, del, files, D, A, R
status={}
for l in open('namestatus-M.tsv'):
    p=l.rstrip('\n').split('\t')
    status[p[1]]=p[0][0]
for a,d,old,new,st,b in rows:
    c=cat(old)
    s=status.get(old,'M')
    v=agg[c]; v[0]+=a; v[1]+=d; v[2]+=1
    if s=='D': v[3]+=1
    elif s=='A': v[4]+=1
    elif s=='R': v[5]+=1
tot=[0]*6
print(f"{'category':92} {'removed':>8} {'added':>7} {'net':>8} {'files':>5} {'del':>5} {'new':>4} {'ren':>4}")
for k in sorted(agg):
    v=agg[k]; print(f"{k:92} {v[1]:>8} {v[0]:>7} {v[0]-v[1]:>8} {v[2]:>5} {v[3]:>5} {v[4]:>4} {v[5]:>4}")
    tot=[x+y for x,y in zip(tot,v)]
print(f"{'TOTAL':92} {tot[1]:>8} {tot[0]:>7} {tot[0]-tot[1]:>8} {tot[2]:>5} {tot[3]:>5} {tot[4]:>4} {tot[5]:>4}")
json.dump({k:v for k,v in agg.items()},open('census-categories.json','w'),indent=1)
# renames by direction
print('\nRenames by source area -> destination area')
ren=collections.Counter()
for a,d,old,new,st,b in rows:
    if st=='R':
        f=lambda p:'/'.join(p.split('/')[:3 if p.startswith(('src/','tests/')) else 1])
        ren[(f(old),f(new))]+=1
for k,v in ren.most_common(30): print(v,k[0],'->',k[1])
