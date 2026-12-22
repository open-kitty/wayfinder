import ast,sys,collections,importlib.util
from pathlib import Path
spec=importlib.util.spec_from_file_location('en',sys.argv[1]); en=importlib.util.module_from_spec(spec); spec.loader.exec_module(en)
root=Path(sys.argv[2])
tot=collections.Counter(); mod=collections.defaultdict(collections.Counter); f=collections.Counter()
import inspect
def fnstatus(line,tree):
    best=None
    for n in ast.walk(tree):
        if isinstance(n,(ast.FunctionDef,ast.AsyncFunctionDef)):
            if n.body[0].lineno<=line<=n.end_lineno and (best is None or n.lineno>best.lineno): best=n
    return best
first=True
fns=collections.defaultdict(set)
for p in sorted(root.rglob('*.py')):
    t=p.read_text()
    tree=ast.parse(t)
    r=en.scan(p)
    if r and first: print(r[:3]); first=False
    for x in r:
        # expected (cls, decision, line,...)
        kind,line,dec=None,None,None
        for v in (x if isinstance(x,(tuple,list)) else x.values()):
            if isinstance(v,bool): dec=v
            elif isinstance(v,int): line=v
            elif isinstance(v,str) and kind is None: kind=v
        if kind not in('lane','Lane.attr'): continue
        if dec is False: continue
        b=fnstatus(line,tree); k='fn' if b else 'mod'
        tot[k]+=1; rel=str(p.relative_to(root))
        m='/'.join(rel.split('/')[:3]) if 'cli/commands' in rel else '/'.join(rel.split('/')[:2])
        mod[m][k]+=1
        if b: f[rel]+=1
print(tot); 
for m,c in sorted(mod.items(),key=lambda x:-x[1]['fn']): print(m,dict(c))
for a,b in f.most_common(60): print(b,a)
