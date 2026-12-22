"""Read-only comparison of three work-package edge sets (no imports of the packages under study)."""
import ast, re, sys, yaml
core_src, events_src, lifecycle_path = sys.argv[1:4]

# --- Core: allowed_targets() per concrete state class, by AST
tree = ast.parse(open(core_src).read())
core = set(); core_states = {}
for cls in [n for n in tree.body if isinstance(n, ast.ClassDef)]:
    lane = None; targets = None
    for fn in [n for n in cls.body if isinstance(n, ast.FunctionDef)]:
        if fn.name == "lane":
            for r in ast.walk(fn):
                if isinstance(r, ast.Return) and isinstance(r.value, ast.Attribute):
                    lane = r.value.attr.lower()
        if fn.name == "allowed_targets":
            targets = sorted({a.attr.lower() for a in ast.walk(fn) if isinstance(a, ast.Attribute) and isinstance(a.value, ast.Name) and a.value.id == "Lane"})
    if lane is not None and targets is not None:
        core_states[lane] = targets
        core |= {(lane, t) for t in targets}

# --- Events: _ALLOWED_TRANSITIONS literal
src = open(events_src).read()
m = re.search(r"_ALLOWED_TRANSITIONS[^=]*=\s*frozenset\(\s*\{(.*?)\}\s*\)", src, re.S)
events = set()
for a, b in re.findall(r"\(\s*(None|Lane\.[A-Z_]+)\s*,\s*(Lane\.[A-Z_]+)\s*\)", m.group(1)):
    events.add((None if a == "None" else a.split(".")[1].lower(), b.split(".")[1].lower()))
ev_lanes = re.search(r"class Lane\(str, Enum\):(.*?)\n\n", src, re.S).group(1)
ev_lane_vals = re.findall(r'=\s*"([a-z_]+)"', ev_lanes)

# --- Open Packs lifecycle, expanded as Charter's contract describes ("*" = every non-terminal state other than target)
lc = yaml.safe_load(open(lifecycle_path))
states = [s["id"] for s in lc["states"]]; terminal = {s["id"] for s in lc["states"] if s.get("terminal")}
packs = {}; 
for t in lc["transitions"]:
    frm = t["from"]
    frms = [s for s in states if s not in terminal and s != t["to"]] if frm == "*" else (frm if isinstance(frm, list) else [frm])
    for f in frms:
        packs.setdefault((f, t["to"]), []).append((t.get("event", "next"), [g["ref"] for g in t.get("guard", [])]))
P = set(packs)
print("core states:", sorted(core_states)); print("events lanes:", ev_lane_vals); print("packs states:", states, "terminal:", sorted(terminal), "initial:", lc["initial"])
print("counts: core", len(core), "events", len(events), "packs", len(P))
fmt = lambda s: sorted(s, key=lambda e: (str(e[0]), e[1]))
print("core - packs:", fmt(core - P)); print("packs - core:", fmt(P - core))
print("events - core:", fmt(events - core)); print("core - events:", fmt(core - events))
print("events - packs:", fmt(events - P)); print("packs - events:", fmt(P - events))
dups = {k: v for k, v in packs.items() if len(v) > 1}; print("packs edges declared more than once:", dups)
print("--- packs edges with event and guards")
for k in fmt(P): print(f"{k[0]:>12} -> {k[1]:<12} {packs[k]}")
print("--- core per state"); 
for k, v in core_states.items(): print(f"{k:>14}: {v}")
