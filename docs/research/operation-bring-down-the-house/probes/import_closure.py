import ast, sys, pathlib, collections
src = pathlib.Path(sys.argv[1]); mode = sys.argv[2]  # top | all
seeds = sys.argv[3:]
def modpath(m):
    p = src / (m.replace(".", "/") + ".py")
    if p.exists(): return p
    p = src / m.replace(".", "/") / "__init__.py"
    return p if p.exists() else None
def imports(path, modname, is_pkg):
    tree = ast.parse(path.read_text()); out=set()
    def visit(node, local):
        for ch in ast.iter_child_nodes(node):
            loc = local or isinstance(ch,(ast.FunctionDef,ast.AsyncFunctionDef))
            if isinstance(ch, ast.If) and "TYPE_CHECKING" in ast.dump(ch.test): continue
            if isinstance(ch, ast.ImportFrom):
                if ch.level:
                    base = modname.split(".") if is_pkg else modname.split(".")[:-1]
                    base = base[:len(base)-(ch.level-1)]
                    m = ".".join(base+([ch.module] if ch.module else []))
                else: m = ch.module or ""
                if m.startswith("charter") and (mode=="all" or not loc):
                    out.add(m)
                    for a in ch.names:
                        if modpath(m+"."+a.name): out.add(m+"."+a.name)
            elif isinstance(ch, ast.Import):
                for a in ch.names:
                    if a.name.startswith("charter") and (mode=="all" or not loc): out.add(a.name)
            visit(ch, loc)
    visit(tree, False); return out
seen={}; todo=list(seeds)
while todo:
    m=todo.pop()
    if m in seen: continue
    p=modpath(m)
    if not p: continue
    seen[m]=p
    # parent package __init__ runs on import too (unless we ignore inits)
    if "--with-inits" in sys.argv:
        parts=m.split(".")
        for i in range(1,len(parts)): todo.append(".".join(parts[:i]))
    todo += [x for x in imports(p, m, p.name=="__init__.py") if not x.startswith("--")]
loc=sum(sum(1 for l in p.read_text().splitlines() if l.strip()) for p in seen.values())
print(f"mode={mode} inits={'--with-inits' in sys.argv} modules={len(seen)} loc={loc}")
by=collections.Counter()
for m,p in seen.items(): by[".".join(m.split(".")[:3])]+=sum(1 for l in p.read_text().splitlines() if l.strip())
print(by.most_common(25))
