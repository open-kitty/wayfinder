import importlib.util,sys,collections
from pathlib import Path
a=sys.argv; sys.argv=[a[0],'/tmp/claude-0/s/766853066813/scratchpad/emptysrc']
import io,contextlib
spec=importlib.util.spec_from_file_location('en',a[1]); en=importlib.util.module_from_spec(spec)
try:
  spec.loader.exec_module(en)
except BaseException: pass
root=Path(a[2]); c=collections.Counter()
for p in sorted(root.rglob('*.py')):
  for r in en.scan(p):
    cls,val,dec,line,st,level,q=r
    if cls in('lane','Lane.attr') and dec: c[(level if level in('function',) else 'import', str(p.relative_to(root)) , q)]+=1
print(collections.Counter({k:sum(v for (l,_,_),v in c.items() if l==k) for k in('function','import')}))
for (l,f,q),n in c.most_common(400):
  if l=='function': print(n,f.split('/')[-1],q)
