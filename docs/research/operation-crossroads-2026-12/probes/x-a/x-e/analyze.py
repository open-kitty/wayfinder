"""X-E: which strict name-keyed sites did a journey execute?

usage: analyze.py <sites.json> <name=coverage.json>... [--union name,name] [--out prefix]
A function-body site is REACHED when the first line of its innermost enclosing statement was executed by at
least one tagged CLI process (coverage context other than 'untagged'). Module-, class- and def-header-level
sites are counted apart ("import-time").
"""
import json, sys, random
from collections import Counter, defaultdict
from pathlib import Path

def load_cov(path):
    data = json.load(open(path)); out = {}
    for fname, rec in data["files"].items():
        rel = fname[fname.rindex("/src/") + 5:] if "/src/" in fname else fname
        ctx = rec.get("contexts") or {}
        lines = {}
        for line in rec["executed_lines"]:
            tags = {c.removesuffix(" claude").removesuffix(" codex") for c in ctx.get(str(line), []) if c and c != "untagged"} if ctx else {"?"}
            if tags: lines[line] = tags
        out[rel] = lines
    return out

def key(s): return (s["file"], s["qualname"], s["kind"], s["name"], s["ordinal"])

def main():
    args = sys.argv[1:]
    sites = json.load(open(args[0])); covs = {}; union = None; out = None
    i = 1
    while i < len(args):
        if args[i] == "--union": union = args[i+1].split(","); i += 2
        elif args[i] == "--out": out = args[i+1]; i += 2
        else:
            n, p = args[i].split("=", 1); covs[n] = load_cov(p); i += 1
    FUNC = [s for s in sites if s["level"] == "function"]
    IMPORT = [s for s in sites if s["level"] != "function"]
    def reached(cov, s): return cov.get(s["file"], {}).get(s["stmt_line"])
    result = {}
    sets = dict(covs)
    if union:
        u = defaultdict(dict)
        for n in union:
            for f, lines in covs[n].items():
                for l, t in lines.items(): u[f].setdefault(l, set()).update(t)
        sets["UNION(" + "+".join(union) + ")"] = u
    for name, cov in sets.items():
        print(f"\n=== {name}")
        r = {}
        for label, pred in (("state", lambda s: s["kind"] == "state"), ("step", lambda s: s["kind"] == "step"), ("mission_type", lambda s: s["kind"] == "mission_type"),
                            ("ALL strict", lambda s: s["strict"]), ("state_wide (R1 extra)", lambda s: s["kind"] == "state_wide")):
            tot = [s for s in FUNC if pred(s)]; hit = [s for s in tot if reached(cov, s)]
            imp = [s for s in IMPORT if pred(s)]; imp_hit = [s for s in imp if reached(cov, s)]
            stm = {(s["file"], s["stmt_line"]) for s in hit}
            print(f"  {label:24s} function-body reached {len(hit):4d} / {len(tot):4d}   distinct statements reached {len(stm):4d}   | import-time sites {len(imp):4d} (their line executed: {len(imp_hit)})")
            r[label] = {"reached": len(hit), "total": len(tot), "statements": len(stm), "import_time": len(imp), "import_time_executed": len(imp_hit)}
        st = [s for s in FUNC if s["kind"] == "state"]; hit = [s for s in st if reached(cov, s)]
        raw = [s for s in st if cov.get(s["file"], {}).get(s["line"])]
        allcmds = set()
        for lines in cov.values():
            for t in lines.values(): allcmds |= t
        every = [s for s in hit if len(reached(cov, s)) >= max(1, len(allcmds) - 1)]
        sure = [s for s in hit if s.get("unconditional_in_statement")]
        print(f"  R2 alternative (the site's own line listed as executed): {len(raw)} / {len(st)}")
        print(f"  R4 bound: reached and not behind and/or, a conditional expression, a comprehension, a lambda or a match pattern: {len(sure)} / {len(st)}")
        r["state_sure"] = len(sure)
        print(f"  reached by every command but at most one (function bodies run at import): {len(every)}; commands tagged: {len(allcmds)}")
        r["state_rawline"] = len(raw); r["state_every_command"] = len(every); r["commands"] = sorted(allcmds)
        touched_files = {f for f, lines in cov.items() if lines}
        func_exec_files = {s["file"] for s in FUNC if reached(cov, s)}
        # R6: denominators restricted to files where any function-body strict site statement executed / any line executed
        d_any = [s for s in st if s["file"] in touched_files]; d_hit = [s for s in st if s["file"] in func_exec_files]
        print(f"  R6 denominators: state sites in files with any executed line {len(d_any)}; in files with a reached site {len(d_hit)}")
        bymod = Counter(s["module"] for s in hit); totmod = Counter(s["module"] for s in st)
        print("  state, by module (reached/total):", ", ".join(f"{m} {bymod[m]}/{totmod[m]}" for m, _ in totmod.most_common()))
        byfile = Counter(s["file"] for s in hit); totfile = Counter(s["file"] for s in st)
        print("  ten files with most reached state sites:")
        for f, n in byfile.most_common(10): print(f"    {n:3d}/{totfile[f]:3d}  {f}")
        bycmd = Counter()
        for s in hit:
            for c in reached(cov, s): bycmd[c] += 1
        print("  state sites reached, per command (a site counts once per command that executed it):")
        print("    " + "; ".join(f"{c} {n}" for c, n in bycmd.most_common(40)))
        r["by_module"] = {m: [bymod[m], totmod[m]] for m in totmod}; r["by_command"] = dict(bycmd)
        r["reached_state_keys"] = [list(key(s)) for s in hit]
        result[name] = r
    if out: Path(out + ".json").write_text(json.dumps(result, indent=1))
main()
