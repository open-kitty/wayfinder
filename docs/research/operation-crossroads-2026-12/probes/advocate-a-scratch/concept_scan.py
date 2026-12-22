"""Advocate A: read-only AST scan of core-b1/src. Splits Lane.<X> references by where they
sit (path rule) and counts existing concept indirections. Run: python3 -I concept_scan.py <src>"""
import ast, sys, pathlib, collections, json
src = pathlib.Path(sys.argv[1])
LANE_MEMBERS=None
def bucket(rel):
    p = rel.as_posix()
    rules = [
      ("A vocabulary+table (becomes data)", ["specify_cli/status/models.py","specify_cli/status/wp_state.py","specify_cli/status/transitions.py","specify_cli/status_lanes.py"]),
      ("H history readers (migration, upgrade, compat)", ["specify_cli/migration/","specify_cli/upgrade/","specify_cli/compat/"]),
      ("S specialised: landing/consolidation", ["specify_cli/consolidation/"]),
      ("S specialised: review", ["specify_cli/review/"]),
      ("S specialised: lanes/places", ["specify_cli/lanes/"]),
      ("S specialised: acceptance", ["specify_cli/acceptance/"]),
      ("P presentation (board, status views, doctor, shims)", ["specify_cli/agent_utils/","specify_cli/cli/commands/agent/tasks_status_cmd.py","specify_cli/shims/","specify_cli/status/progress.py","specify_cli/status/views.py","specify_cli/cli/commands/doctor","specify_cli/status/doctor.py"]),
      ("G generic path: status record+pipeline", ["specify_cli/status/","specify_cli/coordination/"]),
      ("G generic path: move commands", ["specify_cli/cli/commands/agent/"]),
      ("G generic path: next loop", ["runtime/next/","mission_runtime/","kernel/"]),
      ("G generic path: machine interface", ["specify_cli/orchestrator_api/"]),
    ]
    for name, pats in rules:
        for pat in pats:
            if p.startswith(pat) or p==pat: return name
    return "O other"
lane_attr=collections.Counter(); files=collections.defaultdict(set)
concept=collections.Counter(); concept_files=collections.defaultdict(set)
CONCEPT_ATTRS={"is_terminal","is_blocked","is_run_affecting","progress_bucket","display_category","allowed_targets","may_transition_to","can_transition_to","check_transition","guard_for"}
CONCEPT_NAMES={"TERMINAL_LANES","REVIEWED_LANES","NEVER_STARTED_LANES","NEVER_STARTED_FROM_LANES","is_acceptable_ending","CANONICAL_LANES","PACKAGE_LANES","wp_state_for","NON_DISPLAY_LANES","DEFAULT_LANE_WEIGHTS"}
cmp_sites=collections.Counter()
for f in sorted(src.rglob("*.py")):
    rel=f.relative_to(src)
    try: tree=ast.parse(f.read_text())
    except Exception as e: continue
    b=bucket(rel)
    parents={}
    for n in ast.walk(tree):
        for c in ast.iter_child_nodes(n): parents[c]=n
    for n in ast.walk(tree):
        if isinstance(n,ast.Attribute) and isinstance(n.value,ast.Name) and n.value.id=="Lane" and n.attr.isupper():
            lane_attr[b]+=1; files[b].add(rel.as_posix())
            p=parents.get(n)
            # is it inside a comparison?
            q=n; inside=False
            for _ in range(3):
                q=parents.get(q)
                if q is None: break
                if isinstance(q,(ast.Compare,ast.match_case,ast.MatchValue)): inside=True;break
            if inside: cmp_sites[b]+=1
        if isinstance(n,ast.Attribute) and n.attr in CONCEPT_ATTRS:
            concept[n.attr]+=1; concept_files[n.attr].add(rel.as_posix())
        if isinstance(n,ast.Name) and n.id in CONCEPT_NAMES and isinstance(n.ctx,ast.Load):
            concept[n.id]+=1; concept_files[n.id].add(rel.as_posix())
tot=sum(lane_attr.values())
print("Lane.<MEMBER> references by bucket (path rule), total",tot)
for k,v in sorted(lane_attr.items()):
    print(f"  {k:55s} {v:4d} refs  {len(files[k]):3d} files  in-comparison {cmp_sites[k]:4d}")
print()
print("Existing concept indirections (attribute or name loads, whole tree):")
for k,v in sorted(concept.items(), key=lambda kv:-kv[1]):
    print(f"  {k:28s} {v:4d} sites {len(concept_files[k]):3d} files")
