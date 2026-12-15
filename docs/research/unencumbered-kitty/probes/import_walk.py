import pkgutil, importlib, sys, collections, traceback
res=collections.Counter(); fails={}
def imp(name):
    try:
        importlib.import_module(name); res["ok"]+=1; return True
    except BaseException as e:
        res["fail"]+=1; fails[name]=f"{type(e).__name__}: {str(e)[:140]}"; return False
import pathlib
for top in ["specify_cli","runtime","kernel","glossary","mission_runtime"]:
    root=pathlib.Path("src")/top
    for p in sorted(root.rglob("*.py")):
        parts=list(p.with_suffix("").parts[1:])
        if parts[-1]=="__init__": parts=parts[:-1]
        if parts[-1]=="__main__": continue
        imp(".".join(parts))
print(dict(res))
c=collections.Counter(".".join(k.split(".")[:2]) for k in fails)
print("FAILS by package:"); 
for k,v in c.most_common(): print(" ",v,k)
print("--- errors not mentioning charter")
for k,v in fails.items():
    if "charter" not in v: print(" ",k,v)
print("--- distinct root causes")
rc=collections.Counter(v for v in fails.values())
for k,v in rc.most_common(40): print(" ",v,k)
