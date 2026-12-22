"""Theme-code free-text force reasons (first matching theme wins; order matters). Re-run: python3 forcecode.py"""
import json,collections,re
F=json.load(open('free_force.json'))
THEMES=[
 ('post-merge reconciliation (merged outside/after the lifecycle; done not recorded)', r'merg|landed|squash|done override|already on main|post-merge'),
 ('review-independence/identity guard bypass', r'independen|REVIEW_NOT_INDEPENDENT|identity|same agent|alias guard|persona'),
 ('arbiter/operator authority override', r'arbiter|operator|human|maintainer-1|maintainer-3|approved by the|authori[sz]ed'),
 ('branch/lane/worktree guard misfire or topology mismatch', r'lane[- ](purity|diff|currency|hygiene|be)|flatten|single_branch|worktree|cherry|claim base|start marker|branch|rebase|topology|coord'),
 ('tool defect workaround (named bug, hang, claim bug)', r'bug|workaround|hang|SK-\d|#\d{3,}|broken|misfire|stale'),
 ('rework/refresh after consolidation or re-review', r'rework|refresh|re-review|cycle \d|fixed|finding'),
 ('work done outside the WP loop / deferred', r'outside|deferred|defer|executed|manual'),
 ('ordinary completion/review statement (no stated obstacle)', r'review|approv|pass|complete|ready|implemented|validated|verified|done|tests'),
]
c=collections.Counter(); bymove=collections.Counter(); ex=collections.defaultdict(list)
for r,s,w,f,t,a,reason in F:
    th='other'
    for name,rx in THEMES:
        if re.search(rx,reason,re.I): th=name; break
    c[th]+=1; bymove[(th,f'{f}->{t}')]+=1
    if len(ex[th])<4: ex[th].append(f'{r}/{s}/{w} {f}->{t}: {reason[:200]}')
print('free-text forced reasons',len(F))
for k,v in c.most_common():
    print(f'{v:5d} {k}  top moves:',[m for (t,m),n in bymove.most_common() if t==k][:4])
    for e in ex[k]: print('        e.g.',e)
