"""Static source closure (module-level imports only, package __init__ not followed)
of a set of start modules in Core B1, and the union. Read-only. A floor: imports
inside functions and dynamic imports are not counted."""
import ast, sys, pathlib, json
SRC = pathlib.Path(sys.argv[1])
def mod_path(name):
    p = SRC / pathlib.Path(*name.split("."))
    if p.with_suffix(".py").is_file(): return p.with_suffix(".py")
    if (p / "__init__.py").is_file(): return p / "__init__.py"
    return None
TOP = {d.name for d in SRC.iterdir() if d.is_dir() and (d / "__init__.py").exists()}
def imports(path, modname):
    tree = ast.parse(path.read_text(encoding="utf-8"))
    out = set()
    pkg = modname.split(".") if path.name == "__init__.py" else modname.split(".")[:-1]
    def visit(nodes, type_checking=False):
        for n in nodes:
            if isinstance(n, ast.Import):
                for a in n.names: out.add(a.name)
            elif isinstance(n, ast.ImportFrom):
                base = n.module or ""
                if n.level:
                    b = pkg[: len(pkg) - (n.level - 1)] if n.level > 1 else pkg
                    base = ".".join(b + ([n.module] if n.module else []))
                for a in n.names:
                    cand = f"{base}.{a.name}"
                    out.add(cand if mod_path(cand) else base)
            elif isinstance(n, ast.If):
                t = ast.unparse(n.test)
                if "TYPE_CHECKING" in t:
                    visit(n.orelse)
                else:
                    visit(n.body); visit(n.orelse)
            elif isinstance(n, ast.Try):
                visit(n.body); visit(n.orelse); visit(n.finalbody)
                for h in n.handlers: visit(h.body)
    visit(tree.body)
    return {m for m in out if m.split(".")[0] in TOP and mod_path(m)}
def closure(start):
    seen, todo = set(), [start]
    while todo:
        m = todo.pop()
        if m in seen: continue
        p = mod_path(m)
        if not p: continue
        seen.add(m); pp=m.split("."); todo.extend(".".join(pp[:i]) for i in range(1,len(pp)))
        todo.extend(imports(p, m))
    return seen
def lines(mods): return sum(len(mod_path(m).read_text(encoding="utf-8").splitlines()) for m in mods)
starts = sys.argv[2:]
union = set()
for s in starts:
    c = closure(s)
    union |= c
    print(f"{s:55s} {len(c):4d} modules {lines(c):7d} lines")
print(f"{'UNION':55s} {len(union):4d} modules {lines(union):7d} lines")
by = {}
for m in union: by.setdefault(".".join(m.split(".")[:2]), []).append(m)
for k in sorted(by, key=lambda k: -lines(by[k])): print(f"   {k:40s} {len(by[k]):3d} {lines(by[k]):6d}")
