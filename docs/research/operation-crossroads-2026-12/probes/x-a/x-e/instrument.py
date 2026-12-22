"""X-E extra measurement: count evaluation of each `Lane.<MEMBER>` expression, not lines.

Rewrites every .py under <src> in place (a scratch worktree only): `Lane.X` becomes `xe__hit("<file>:<line>:<name>", Lane.X)`,
which records the key and returns the same object. `case Lane.X:` patterns are left alone (a pattern cannot hold a call).
usage: instrument.py <src dir>
"""
import ast, sys
from pathlib import Path

class T(ast.NodeTransformer):
    def __init__(self, rel): self.rel = rel; self.n = 0
    def visit_MatchValue(self, node): return node      # do not descend: patterns must stay dotted names
    def visit_Attribute(self, node):
        self.generic_visit(node)
        if isinstance(node.value, ast.Name) and node.value.id == "Lane" and node.attr.isupper() and isinstance(node.ctx, ast.Load):
            self.n += 1
            return ast.copy_location(ast.Call(func=ast.Name(id="xe__hit", ctx=ast.Load()),
                                              args=[ast.Constant(f"{self.rel}:{node.lineno}:{node.attr}"), node], keywords=[]), node)
        return node

root = Path(sys.argv[1]); total = 0; files = 0
for f in sorted(root.rglob("*.py")):
    src = f.read_text(encoding="utf-8")
    if "Lane." not in src: continue
    tree = ast.parse(src); t = T(str(f.relative_to(root))); tree = t.visit(tree)
    if not t.n: continue
    # insert the import after the docstring and any __future__ imports
    i = 0
    body = tree.body
    if body and isinstance(body[0], ast.Expr) and isinstance(getattr(body[0], "value", None), ast.Constant) and isinstance(body[0].value.value, str): i = 1
    while i < len(body) and isinstance(body[i], ast.ImportFrom) and body[i].module == "__future__": i += 1
    body.insert(i, ast.ImportFrom(module="xe_hit", names=[ast.alias(name="hit", asname="xe__hit")], level=0))
    ast.fix_missing_locations(tree)
    f.write_text(ast.unparse(tree) + "\n", encoding="utf-8"); total += t.n; files += 1
print(f"instrumented {total} Lane.X expressions in {files} files")
