import ast, sys, pathlib, collections, json
src = pathlib.Path(sys.argv[1])
rows=[]
for f in src.rglob("*.py"):
    rel=f.relative_to(src)
    if rel.parts[0]=="charter": continue
    try: tree=ast.parse(f.read_text())
    except Exception: continue
    def visit(node, depth_local):
        for ch in ast.iter_child_nodes(node):
            loc = depth_local or isinstance(ch,(ast.FunctionDef,ast.AsyncFunctionDef))
            tc = isinstance(ch, ast.If) and "TYPE_CHECKING" in ast.dump(ch.test)
            if isinstance(ch, ast.ImportFrom) and ch.module and (ch.module=="charter" or ch.module.startswith("charter.")):
                for a in ch.names: rows.append((str(rel), ch.module, a.name, "local" if depth_local else "top"))
            elif isinstance(ch, ast.Import):
                for a in ch.names:
                    if a.name=="charter" or a.name.startswith("charter."): rows.append((str(rel), a.name, "*", "local" if depth_local else "top"))
            visit(ch, "tc" if (tc and not depth_local) else loc)
    visit(tree, False)
json.dump(rows, open(sys.argv[2],"w"))
files=set(r[0] for r in rows); top=[r for r in rows if r[3]==False or r[3]=="top"]
print("import stmts(symbols):",len(rows),"files:",len(files),"files with top-level:",len(set(r[0] for r in top)))
c=collections.Counter(r[1] for r in rows)
print("\nby charter module (all):"); [print(v,k) for k,v in c.most_common(60)]
