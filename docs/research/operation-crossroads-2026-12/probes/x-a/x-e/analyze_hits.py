"""X-E extra: expression-level evaluation of Lane.X sites (instrumented B1 worktree) beside the line-coverage figures.
usage: analyze_hits.py <hits dir>..."""
import json, sys, glob, os
from collections import Counter
src = open("analyze.py").read().replace("\nmain()\n", "\n"); an = {}; exec(compile(src, "analyze.py", "exec"), an)
sites = [s for s in json.load(open("sites-b1.json")) if s["kind"] == "state"]
func = [s for s in sites if s["level"] == "function"]
attr = [s for s in func if s["class"] == "Lane.attr"]; lit = [s for s in func if s["class"] != "Lane.attr"]
hits = {}; procs = 0; ctxs = set()
for d in sys.argv[1:]:
    for f in glob.glob(os.path.join(d, "hits.*")):
        lines = open(f).read().splitlines(); ctx = lines[0].removesuffix(" claude").removesuffix(" codex"); procs += 1; ctxs.add(ctx)
        for k in lines[1:]: hits.setdefault(k, set()).add(ctx)
k = lambda s: f'{s["file"]}:{s["line"]}:{s["name"]}'
ev = [s for s in attr if k(s) in hits]
cov = {}
for n in ("cov/j1-b1.json", "cov/j1lclean-b1.json"):
    for f, lines in an["load_cov"](n).items():
        for l, t in lines.items(): cov.setdefault(f, {}).setdefault(l, set()).update(t)
stmt = lambda s: cov.get(s["file"], {}).get(s["stmt_line"])
attr_stmt = [s for s in attr if stmt(s)]; lit_stmt = [s for s in lit if stmt(s)]; lit_raw = [s for s in lit if cov.get(s["file"], {}).get(s["line"])]
every = [s for s in ev if len(hits[k(s)]) >= len(ctxs) - 1]
print(f"processes with hit files: {procs}; commands: {len(ctxs)}")
print(f"state function-body sites: {len(func)} = Lane.X {len(attr)} + string literals {len(lit)}")
print(f"Lane.X sites: statement executed (line coverage) {len(attr_stmt)}; expression EVALUATED (instrumented) {len(ev)}")
print(f"  evaluated but statement not listed by coverage: {len([s for s in ev if not stmt(s)])}; statement executed but never evaluated: {len([s for s in attr_stmt if k(s) not in hits])}")
print(f"  evaluated by every command but at most one (import-time): {len(every)}")
print(f"string-literal sites (not instrumented): statement executed {len(lit_stmt)}; own line listed {len(lit_raw)}")
print(f"BEST FIGURE: evaluated Lane.X + literal sites by statement = {len(ev) + len(lit_stmt)} / {len(func)}  ({100*(len(ev)+len(lit_stmt))/len(func):.1f}%);  with literal sites by own line = {len(ev) + len(lit_raw)}")
print(f"  without the import-time ones: {len(ev) - len(every) + len(lit_stmt)}")
imp = [s for s in sites if s["level"] != "function" and s["class"] == "Lane.attr"]
print(f"module/class-level Lane.X sites: {len(imp)}; evaluated: {len([s for s in imp if k(s) in hits])}")
bymod = Counter(s["module"] for s in ev); print("evaluated Lane.X by module:", dict(bymod.most_common()))
json.dump({"lane_attr_function": len(attr), "evaluated": len(ev), "statement_rule_attr": len(attr_stmt), "literal_stmt": len(lit_stmt), "literal_raw": len(lit_raw), "every": len(every)}, open("results-hits.json", "w"), indent=1)
