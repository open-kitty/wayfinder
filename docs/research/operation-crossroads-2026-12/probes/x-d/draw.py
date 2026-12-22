"""Strata by path (first matching rule wins) and a seeded draw of 10 test functions each.
python draw.py  (reads estate.json, writes sample.json). Seed fixed before any test body was read."""
import json,random,re,collections
SEED=20261221; N=10
R=[
("A architectural", r'^tests/(architectural|architecture)/'),
("O machine interface", r'orchestrator_api|^tests/contract/.*orchestrator'),
("E events and store", r'^tests/(specify_cli/events|status/.*(event|store|emit|journal)|unit/status|specify_cli/status/.*(event|store|emit)|contract/.*event|coordination|specify_cli/coordination)'),
("S status and lifecycle", r'^tests/(status|specify_cli/status|state|mission|missions|mission_metadata|specify_cli/missions|tasks|specify_cli/tasks|specify_cli/tasks_authoring)/'),
("L lanes and worktrees", r'^tests/(lanes|specify_cli/lanes|specify_cli/workspace|unit/workspace|git_ops|integration/sparse_checkout|specify_cli/ownership|terminus)/'),
("C consolidation and acceptance", r'^tests/(consolidation|specify_cli/consolidation|post_merge|specify_cli/post_merge|acceptance|specify_cli/acceptance)/|^tests/specify_cli/test_accept|^tests/specify_cli/test_canonical_accept'),
("N next runtime and definition intake", r'^tests/(next|specify_cli/next|runtime|specify_cli/runtime|unit/runtime|mission_runtime|unit/mission_loader|specify_cli/mission_v1|integration/.*(next|runtime|mission_type|definition))'),
("U upgrade and migration", r'^tests/(upgrade|specify_cli/upgrade|migration|specify_cli/migration|unit/migration|integration/migration|specify_cli/compat|compat|specify_cli/asset_preservation)/'),
("X CLI contract and command tree", r'^tests/(cli|specify_cli/cli|cli_gate|contract|agent|e2e|specify_cli/test_cli)/'),
]
T=json.load(open('estate.json'))['tests']
pop=collections.defaultdict(list)
for t in T:
    for n,r in R:
        if re.search(r,t['file']): pop[n].append(t); break
    else: pop['Z outside the nine strata'].append(t)
out={}
for n in [r[0] for r in R]+['Z outside the nine strata']:
    p=sorted(pop[n],key=lambda t:(t['file'],t['cls'] or '',t['line']))
    out[n]=dict(population=len(p),files=len({t['file'] for t in p}),mock=sum(t['mock'] for t in p),runner=sum(t['runner'] for t in p),sample=random.Random(f'{SEED}:{n}').sample(p,N))
json.dump(dict(seed=SEED,strata=out),open('sample.json','w'),indent=1)
for n,v in out.items():
    print(f"\n## {n}: {v['files']} files / {v['population']} functions, mock {v['mock']}, runner {v['runner']}")
    for i,t in enumerate(v['sample'],1): print(f"  {n[0]}{i} {t['file']}:{t['line']} {(t['cls']+'::') if t['cls'] else ''}{t['name']} ({t['end']-t['line']+1}l)")
