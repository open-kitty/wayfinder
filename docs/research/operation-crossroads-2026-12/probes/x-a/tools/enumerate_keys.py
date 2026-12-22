"""X-A step 2: count sites in src/ that key on a lane/state name, a step id or a Mission Type id.

Usage: python3 enumerate_keys.py <src dir> [--json out.json]
Two counts per identifier class:
  all      = every occurrence (string literal equal to the identifier, or Lane.X attribute)
  decision = the literal sits in a comparison (==, !=, in, not in, incl. inside a tuple/set/list
             operand), a match-case pattern, a dict key, a subscript index, or a set/frozenset/
             tuple/list/dict assigned at module or class level to an UPPER_CASE name (a table)
Docstrings are excluded. Lane.X attribute references are all counted as decision sites.
"""
from __future__ import annotations
import ast, json, sys
from collections import Counter, defaultdict
from pathlib import Path

LANE_UNAMBIG = {"in_progress", "for_review", "in_review", "claimed", "canceled", "genesis", "doing", "cancelled"}
LANE_AMBIG = {"planned", "approved", "done", "blocked"}
STEP_UNAMBIG = {"implement", "specify", "analyze", "discovery", "tasks_outline", "tasks_packages", "tasks_finalize",
                "tasks-outline", "tasks-packages", "tasks-finalize", "finalize-tasks", "finalize_tasks"}
STEP_AMBIG = {"review", "plan", "tasks", "accept", "research", "merge", "consolidate"}
MTYPE = {"software-dev", "software_dev", "documentation", "erd", "mission-review", "plan-mission"}

def classify(v: str):
    if v in LANE_UNAMBIG: return "lane"
    if v in LANE_AMBIG: return "lane_ambiguous"
    if v in STEP_UNAMBIG: return "step"
    if v in STEP_AMBIG: return "step_ambiguous"
    if v in MTYPE: return "mission_type"
    return None

def scan(path: Path):
    try:
        tree = ast.parse(path.read_text(encoding="utf-8"))
    except SyntaxError:
        return []
    parents = {}
    for node in ast.walk(tree):
        for ch in ast.iter_child_nodes(node):
            parents[ch] = node
    doc = set()
    for node in ast.walk(tree):
        if isinstance(node, (ast.Module, ast.ClassDef, ast.FunctionDef, ast.AsyncFunctionDef)):
            b = getattr(node, "body", [])
            if b and isinstance(b[0], ast.Expr) and isinstance(b[0].value, ast.Constant) and isinstance(b[0].value.value, str):
                doc.add(b[0].value)
    out = []

    def where(node):
        """(statement line, level, qualname) of a site. X-E: level is 'function' only when the
        innermost enclosing statement lies in a function body; a site in a def/class header
        (defaults, decorators, bases) is 'def-header'; otherwise 'module' or 'class'."""
        stmt = node
        via_lambda = False
        sure = True  # X-E: False when the site may be skipped although its statement ran
        child = node
        while stmt is not None and not isinstance(stmt, ast.stmt):
            via_lambda = via_lambda or isinstance(stmt, ast.Lambda)
            if isinstance(stmt, ast.BoolOp) and child is not stmt.values[0]: sure = False
            if isinstance(stmt, ast.IfExp) and child is not stmt.test: sure = False
            if isinstance(stmt, (ast.Lambda, ast.match_case)): sure = False
            if isinstance(stmt, (ast.ListComp, ast.SetComp, ast.DictComp, ast.GeneratorExp)) and not (child is stmt.generators[0] and False): sure = False
            if isinstance(stmt, ast.comprehension) and child is stmt.iter: pass
            child = stmt
            stmt = parents.get(stmt)
        where.sure = sure
        if stmt is None:
            return node.lineno, "module", ""
        names = []; level = None
        anc = parents.get(stmt)
        header = isinstance(stmt, (ast.FunctionDef, ast.AsyncFunctionDef, ast.ClassDef))
        while anc is not None:
            if isinstance(anc, (ast.FunctionDef, ast.AsyncFunctionDef)):
                names.append(anc.name); level = level or "function"
            elif isinstance(anc, ast.ClassDef):
                names.append(anc.name); level = level or "class"
            anc = parents.get(anc)
        level = level or "module"
        if header:
            level = "def-header"
        elif via_lambda and level != "function":
            level = level + "-lambda"
        return stmt.lineno, level, ".".join(reversed(names))

    for node in ast.walk(tree):
        if isinstance(node, ast.Attribute) and isinstance(node.value, ast.Name) and node.value.id == "Lane" and node.attr.isupper():
            out.append(("Lane.attr", node.attr, True, node.lineno, *where(node), where.sure))
        elif isinstance(node, ast.Constant) and isinstance(node.value, str) and node not in doc:
            cls = classify(node.value)
            if not cls: continue
            decision = False
            p = parents.get(node); child = node; hops = 0
            while p is not None and hops < 4:
                if isinstance(p, ast.Compare): decision = True; break
                if isinstance(p, (ast.MatchValue, ast.MatchOr, ast.match_case)): decision = True; break
                if isinstance(p, ast.Dict) and child in p.keys: decision = True; break
                if isinstance(p, ast.Subscript) and child is p.slice: decision = True; break
                if isinstance(p, (ast.Assign, ast.AnnAssign)):
                    tg = p.targets if isinstance(p, ast.Assign) else [p.target]
                    if any(isinstance(t, ast.Name) and t.id.upper() == t.id for t in tg): decision = True
                    break
                if not isinstance(p, (ast.Tuple, ast.Set, ast.List, ast.Call, ast.Dict, ast.Starred)): break
                child = p; p = parents.get(p); hops += 1
            out.append((cls, node.value, decision, node.lineno, *where(node), where.sure))
    return out

def main():
    root = Path(sys.argv[1])
    sites = []
    per_mod = defaultdict(lambda: Counter()); per_file = defaultdict(Counter); totals = Counter(); files_with = defaultdict(set)
    for f in sorted(root.rglob("*.py")):
        rel = f.relative_to(root)
        parts = rel.parts
        mod = "/".join(parts[:2]) if len(parts) > 2 else parts[0] + ("/" + parts[1] if len(parts) > 1 else "")
        if len(parts) > 3 and parts[1] == "cli": mod = "/".join(parts[:3])
        for cls, val, dec, line, stmt_line, level, qual, sure in scan(f):
            if dec:
                kind = {"Lane.attr": "state", "lane": "state", "step": "step", "mission_type": "mission_type",
                        "lane_ambiguous": "state_wide", "step_ambiguous": "step_wide"}[cls]
                sites.append({"file": str(rel), "line": line, "stmt_line": stmt_line, "level": level, "qualname": qual,
                              "kind": kind, "class": cls, "name": val, "module": mod, "strict": not kind.endswith("_wide"), "unconditional_in_statement": sure})
            for key in (cls + ":all", *( [cls + ":decision"] if dec else [])):
                per_mod[mod][key] += 1; totals[key] += 1; per_file[str(rel)][key] += 1; files_with[key].add(str(rel))
    keys = ["Lane.attr:all", "lane:all", "lane:decision", "lane_ambiguous:all", "lane_ambiguous:decision", "step:all", "step:decision",
            "step_ambiguous:all", "step_ambiguous:decision", "mission_type:all", "mission_type:decision"]
    print("TOTALS (sites / files):")
    for k in keys: print(f"  {k:28s} {totals[k]:6d} sites in {len(files_with[k]):4d} files")
    strict = lambda c: c["Lane.attr:all"] + c["lane:decision"] + c["step:decision"] + c["mission_type:decision"]
    wide = lambda c: strict(c) + c["lane_ambiguous:decision"] + c["step_ambiguous:decision"]
    tot = Counter();
    for c in per_mod.values(): tot.update(c)
    strict_files = {f for f, c in per_file.items() if strict(c)}
    wide_files = {f for f, c in per_file.items() if wide(c)}
    print(f"\nSTRICT decision sites (Lane.X + unambiguous lane/step/mission-type literals in decision position): {strict(tot)} in {len(strict_files)} files, {sum(1 for c in per_mod.values() if strict(c))} modules")
    print(f"WIDE decision sites (adds ambiguous names in decision position): {wide(tot)} in {len(wide_files)} files, {sum(1 for c in per_mod.values() if wide(c))} modules")
    print("\nPER MODULE (strict, wide, Lane.X, lane lit dec, step lit dec, mtype dec), sorted by strict:")
    for mod, c in sorted(per_mod.items(), key=lambda kv: -strict(kv[1])):
        if wide(c) == 0: continue
        print(f"  {mod:45s} {strict(c):5d} {wide(c):5d} {c['Lane.attr:all']:5d} {c['lane:decision']:5d} {c['step:decision']:5d} {c['mission_type:decision']:5d}")
    if "--json" in sys.argv:
        Path(sys.argv[sys.argv.index("--json") + 1]).write_text(json.dumps({"totals": totals, "per_module": per_mod, "per_file": per_file}, indent=1, default=dict))
    if "--sites" in sys.argv:  # X-E: one row per decision-position site (strict and wide), with its statement line and level
        ordinal = Counter()
        for site in sites:
            key = (site["file"], site["qualname"], site["kind"], site["name"])
            site["ordinal"] = ordinal[key]; ordinal[key] += 1
        Path(sys.argv[sys.argv.index("--sites") + 1]).write_text(json.dumps(sites, indent=0))
main()
