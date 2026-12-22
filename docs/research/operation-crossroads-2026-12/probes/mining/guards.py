"""Which guard do forced free-text reasons name? keyword counts (non-exclusive). Re-run: python3 guards.py"""
import json,re,collections
F=json.load(open('free_force.json'))
G={'subtask/mark-status':r'subtask|mark-status|T\d{3}.*(unchecked|pending)','uncommitted/dirty tree':r'uncommitted|dirty|worktree dirt|unstaged',
'lane/branch/topology guard':r'lane[- ]?(purity|diff|currency|hygiene|guard|be)|single_branch|flatten|claim base|start marker|no lane|topology',
'review independence':r'REVIEW_NOT_INDEPENDENT|independen|same identity|self-approv',
'merge/landing reconciliation':r'merg|landed|squash|done override','pre-review/test gate':r'pre-review|gate|timeout|red\b|reds\b',
'tool bug/workaround':r'\bbug\b|workaround|hang|#\d{3,}','operator/arbiter authority':r'arbiter|operator|human-in-charge|maintainer-1','names --force explicitly':r'--force|forced|force '}
tot=collections.Counter(); bymove=collections.Counter(); none=0
for r,s,w,f,t,a,reason in F:
    hit=[k for k,rx in G.items() if re.search(rx,reason,re.I)]
    for k in hit: tot[k]+=1; bymove[(f'{f}->{t}',k)]+=1
    if not hit: none+=1
print('free-text forced',len(F),'naming none of these',none); print(tot.most_common())
for mv in ['in_progress->for_review','in_review->approved','for_review->approved','approved->done']:
    print(mv,[(k,v) for (m,k),v in bymove.most_common() if m==mv])
