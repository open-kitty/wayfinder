"""Q4-9: transition matrix, rework, force, blocked/canceled, actors, evidence.
Re-run: python3 trans.py > trans.out"""
import re,datetime as dt
from lib import *
DECLARED={('genesis','planned'),('genesis','canceled'),('planned','claimed'),('planned','blocked'),('planned','canceled'),
('claimed','in_progress'),('claimed','blocked'),('claimed','canceled'),
('in_progress','for_review'),('in_progress','approved'),('in_progress','planned'),('in_progress','blocked'),('in_progress','canceled'),
('for_review','in_review'),('for_review','blocked'),('for_review','canceled'),
('in_review','approved'),('in_review','done'),('in_review','in_progress'),('in_review','planned'),('in_review','blocked'),('in_review','canceled'),
('approved','done'),('approved','in_progress'),('approved','planned'),('approved','blocked'),('approved','canceled'),
('blocked','in_progress'),('blocked','canceled')}
ORDER=['genesis','planned','claimed','in_progress','for_review','in_review','approved','done']
def is_migrated(d):
    a=d.get('actor'); r=str(d.get('reason') or '')
    return (isinstance(a,str) and a.startswith('migration')) or r.startswith('historical_frontmatter')
REPAIR=re.compile(r'canonical bootstrap|historical_frontmatter|bootstrap from frontmatter|sync from frontmatter|wp-status backfill|historical migration|bootstrapped from legacy|backfill|reconstruct|repair|migrat',re.I)
def force_cat(d):
    r=str(d.get('reason') or '')
    a=d.get('actor'); a=a if isinstance(a,str) else (a or {}).get('tool','')
    if is_migrated(d) or REPAIR.search(r) or str(a).startswith('migration'): return 'A record-repair/bootstrap/migration (tool)'
    if r.startswith('backward rewind'): return 'B review-rejection rewind (tool auto-forced)'
    if r.startswith('Started review via'): return 'C tool review-start'
    if r.startswith('Force move to'): return 'D --force with no reason (synthesized text)'
    if not r or r=='None': return 'E no reason field'
    return 'F free-text reason'
def actor_id(a):
    if isinstance(a,dict):
        return ':'.join(str(a.get(k) or '') for k in ('tool','model','profile','role'))
    return str(a)
# Published copy: the personal names this set held are replaced by labels. The run behind
# the record used the names as they appear in the repositories' logs (two spellings of one,
# and a short form of another). See REDACTION.txt.
HUMAN={'user','maintainer-1','maintainer-3','maintainer-4','maintainer-2','human','operator'}
AGENTTOOLS=('claude','codex','cursor','opencode','pi','gemini','copilot','opus','windsurf','qwen','kilocode','auggie','amazonq','roo','droid')
SYSTEM={'finalize-tasks','merge','implement-command','system','coordinator','orchestrator','spec-kitty','runtime','unknown','claude-orchestrator'}
def actor_kind(a):
    if isinstance(a,dict):
        t=str(a.get('tool') or ''); role=a.get('role')
        base=actor_kind(t)
        return base
    s=str(a)
    if s.startswith('migration'): return 'migration'
    if s in SYSTEM: return 'system/command' if s!='unknown' else 'unknown'
    if s in HUMAN: return 'human-or-default("user")' if s=='user' else 'human (named)'
    if s.split(':')[0] in AGENTTOOLS or s.startswith('claude'): 
        return 'agent tool+model/profile' if ':' in s.strip(':') and len([p for p in s.split(':') if p])>1 else 'agent tool only'
    return 'profile/role name only'
M=collections.Counter(); MM=collections.defaultdict(set); MF=collections.Counter(); MN=collections.Counter()
FC=collections.Counter(); FCmove=collections.Counter(); FCactor=collections.Counter(); FREE=[]
rework=collections.Counter(); rework_wp=collections.Counter(); verdicts=collections.Counter(); rej_reason=collections.Counter()
blocked_next=collections.Counter(); cancel_ctx=collections.Counter(); claims=collections.Counter()
actor_kinds=collections.Counter(); actor_kinds_month=collections.Counter(); empty_actor=0
impl_rev=collections.Counter(); evid=collections.Counter(); evid_tot=collections.Counter()
native_total=0; total=0; months=collections.Counter()
wp_seq={}
for r,m in missions(include_sg=False):
  ev=[d for d in read_log(m+'/status.events.jsonl',r) if classify(d)=='transition']
  ev.sort(key=lambda d:(d.get('at') or ''))
  slug=os.path.basename(m)
  for d in ev:
    total+=1
    f,t=d['from_lane'],d['to_lane']; mig=is_migrated(d)
    key=(f,t)
    M[(key,'mig' if mig else 'nat')]+=1; MM[(key,'mig' if mig else 'nat')].add((r,slug))
    if d.get('force'): MF[(key,'mig' if mig else 'nat')]+=1
    if mig: continue
    native_total+=1
    mo=(d.get('at') or '')[:7]; months[mo]+=1
    a=d.get('actor'); k=actor_kind(a); actor_kinds[k]+=1; actor_kinds_month[(mo,k)]+=1
    if a in (None,'') or (isinstance(a,dict) and not a.get('tool')): empty_actor+=1
    wp_seq.setdefault((r,slug,d['wp_id']),[]).append(d)
    if d.get('force'):
        c=force_cat(d); FC[c]+=1; FCmove[(c,f,t)]+=1; FCactor[(c,k)]+=1
        if c.startswith('F'): FREE.append((r,slug,d['wp_id'],f,t,actor_id(a),str(d.get('reason'))))
    # evidence
    evid_tot[t]+=1
    if d.get('review_ref'): evid[(t,'review_ref')]+=1
    if isinstance(d.get('evidence'),dict): evid[(t,'evidence.review')]+=1
    if isinstance(d.get('review_result'),dict): evid[(t,'review_result')]+=1
    pm=d.get('policy_metadata') or {}
    if isinstance(pm,dict):
        if pm.get('lane_head'): evid[(t,'policy.lane_head(commit)')]+=1
        if pm.get('pre_review_gate'): evid[(t,'policy.pre_review_gate')]+=1
        if pm.get('attestation'): evid[(t,'policy.attestation')]+=1
        if pm.get('merge_phase'): evid[(t,'policy.merge_phase')]+=1
        if pm.get('rollback_reset'): evid[(t,'policy.rollback_reset')]+=1
# per-WP sequences
REV={'for_review','in_review','approved'}; BACK={'in_progress','planned'}
for (r,slug,wp),seq in wp_seq.items():
    n=0; impl=None
    for i,d in enumerate(seq):
        f,t=d['from_lane'],d['to_lane']
        if t=='claimed': claims[(r,slug,wp)]+=1
        if t=='in_progress' and f in ('claimed','planned','blocked'): impl=actor_id(d['actor'])
        if f in REV and t in BACK:
            n+=1
            rr=d.get('review_result') or {}
            v=rr.get('verdict') if isinstance(rr,dict) else None
            if not v and isinstance(d.get('evidence'),dict): v=(d['evidence'].get('review') or {}).get('verdict')
            verdicts[v or ('(review_ref only)' if d.get('review_ref') else '(none)')]+=1
            rs=str(d.get('reason') or '')
            rej_reason['backward rewind (auto)' if rs.startswith('backward rewind') else ('Force move (no reason)' if rs.startswith('Force move') else ('other text' if rs else 'none'))]+=1
        if t=='approved' and f in ('in_review','for_review','in_progress'):
            rv=actor_id(d['actor'])
            if impl is None: impl_rev['no implementer move recorded']+=1
            elif rv==impl: impl_rev['same identity string']+=1
            else:
                it=impl.split(':')[0]; rt=rv.split(':')[0]
                impl_rev['different string, same tool prefix' if it==rt else 'different identity']+=1
        if t=='blocked':
            nxt=seq[i+1]['to_lane'] if i+1<len(seq) else '(last event)'
            blocked_next[nxt]+=1
        if t=='canceled': cancel_ctx[(f, str(d.get('reason_source')), (str(d.get('reason') or ''))[:50])]+=1
    rework[min(n,5)]+=1
    if n: rework_wp[(r,)]+=1
print('total transitions',total,'native',native_total,'migrated',total-native_total)
print('\n== MATRIX (native) from,to,count,missions,forced, declared?')
keys=sorted({k for k,_ in M}, key=lambda k:(ORDER.index(k[0]) if k[0] in ORDER else 99, ORDER.index(k[1]) if k[1] in ORDER else 99))
for k in keys:
    n=M[(k,'nat')]; g=M[(k,'mig')]
    print(f"{k[0]:>12} -> {k[1]:<12} nat={n:6d} missions={len(MM[(k,'nat')]):4d} forced={MF[(k,'nat')]:5d} | migrated={g:5d} forced={MF[(k,'mig')]:5d} | declared_now={'Y' if k in DECLARED else 'N'}")
ent=collections.Counter(); 
for (k,g),v in M.items():
    if g=='nat': ent[k[1]]+=v
print('entries into each lane (native)',ent.most_common())
print('\n== FORCE categories (native)',FC.most_common())
for c in sorted(FC):
    print(' ',c, [(f'{f}->{t}',v) for (cc,f,t),v in FCmove.most_common() if cc==c][:8])
    print('    actors', [(k,v) for (cc,k),v in FCactor.most_common() if cc==c][:6])
json.dump(FREE,open('free_force.json','w'),indent=0)
print('free text forced',len(FREE))
print('\n== REWORK rounds per WP (native WPs)',sorted(rework.items()),'WPs',sum(rework.values()))
print('verdict on rejection moves',verdicts.most_common()); print('reason on rejection moves',rej_reason.most_common())
print('\n== claims per WP',sorted(collections.Counter(min(v,5) for v in claims.values()).items()))
print('blocked -> next',blocked_next.most_common()); print('canceled ctx',cancel_ctx.most_common(20))
print('\n== actor kinds (native)',actor_kinds.most_common(),'empty actor',empty_actor)
for mo in sorted(months): print(' ',mo,months[mo],{k:v for (m2,k),v in actor_kinds_month.items() if m2==mo})
print('\n== implementer vs approver',impl_rev.most_common())
print('\n== evidence by target lane (native)')
for t in ['claimed','in_progress','for_review','in_review','approved','done','planned','blocked','canceled']:
    print(' ',t,evid_tot[t],{k2:v for (t2,k2),v in evid.items() if t2==t})
print('bad lines',dict(BAD))
