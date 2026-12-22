"""X-E: journey 2 (changed copy) against journey 1 (B1). Sites are matched by file, enclosing function, kind, name and ordinal."""
import json, sys
from collections import Counter
sys.path.insert(0, ".")
import importlib.util
spec = importlib.util.spec_from_file_location("an", "analyze.py"); src = open("analyze.py").read().replace("\nmain()\n", "\n")
an = {}; exec(compile(src, "analyze.py", "exec"), an)
key = an["key"]
b1 = [s for s in json.load(open("sites-b1.json")) if s["level"] == "function" and s["kind"] == "state"]
xa = [s for s in json.load(open("sites-xa.json")) if s["level"] == "function" and s["kind"] == "state"]
c1 = an["load_cov"]("cov/j1-b1.json"); c2 = an["load_cov"]("cov/j2-research-xa.json")
r1 = {key(s): c1.get(s["file"], {}).get(s["stmt_line"]) for s in b1}
r2 = {key(s): c2.get(s["file"], {}).get(s["stmt_line"]) for s in xa}
hit1 = {k for k, v in r1.items() if v}; hit2 = {k for k, v in r2.items() if v}
only_xa = set(r2) - set(r1); only_b1 = set(r1) - set(r2)
print(f"journey 2 (research, changed copy): state function-body reached {len(hit2)} / {len(xa)}")
print(f"  sites present only in the changed copy: {len(only_xa)} (reached: {len(only_xa & hit2)}); only in B1: {len(only_b1)}")
both = hit1 & hit2; missed = hit1 - hit2; extra = (hit2 - hit1) & set(r1)
print(f"journey 1 reached {len(hit1)}; of those journey 2 also reached {len(both)}, did not reach {len(missed)}; journey 2 reached {len(extra)} that journey 1 did not")
j2cmds = set()
for lines in c2.values():
    for t in lines.values(): j2cmds |= t
print("journey 2 commands:", sorted(j2cmds))
per = Counter(); excl = Counter(); files = Counter()
for k in missed:
    cmds = r1[k]
    for c in cmds: per[c] += 1
    core = cmds - {"next"} if len(cmds) > 1 else cmds
    excl[" + ".join(sorted(cmds)) if len(cmds) <= 2 else f"{len(cmds)} commands"] += 1
    files[k[0]] += 1
print("\nmissed sites by the journey-1 command that executed them (a site counts under each such command):")
for c, n in per.most_common(): print(f"  {n:4d}  {c:34s} {'(journey 2 ran this command)' if c in j2cmds else '(journey 2 never ran it)'}")
print("\nmissed sites by the exact set of journey-1 commands:")
for c, n in excl.most_common(14): print(f"  {n:4d}  {c}")
print("\nmissed sites by file:")
for f, n in files.most_common(14): print(f"  {n:4d}  {f}")
by2 = Counter()
for k in hit2:
    for c in r2[k]: by2[c] += 1
print("\njourney 2: state sites reached per command:", "; ".join(f"{c} {n}" for c, n in by2.most_common(30)))
json.dump({"j2_reached": len(hit2), "j2_total": len(xa), "j1_reached": len(hit1), "both": len(both), "missed": len(missed), "extra": len(extra), "missed_per_command": dict(per), "missed_by_file": dict(files)}, open("results-j2-vs-j1.json", "w"), indent=1)
