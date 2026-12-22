"""Q12b: split Op records into mission step-contract invocations vs requested Ops. Re-run: python3 ops2.py"""
import datetime as dt,re
from lib import *
OPS=dict(REPOS); OPS['wayfinder']='/home/user/wayfinder'
def T(s):
    try:
        d=dt.datetime.fromisoformat(str(s).replace('Z','+00:00')); return d if d.tzinfo else d.replace(tzinfo=dt.timezone.utc)
    except: return None
THEMES=[('fix/deliver tracker issue(s)',r'#\d+|issue'),('research/audit/assessment',r'research|audit|assess|investigat|reconcil|recover|survey|analy'),
 ('review/land a PR',r'\bPR\b|pull request|review'),('docs/guidance edit',r'doc|guide|guidance|AGENTS|README|glossary|wording|section'),('release/pin/CI',r'release|pin|bump|CI\b|workflow|tag')]
for repo,p in OPS.items():
    inv={}
    for f in glob.glob(p+'/kitty-ops/*.jsonl'):
        for d in read_log(f,repo):
            if 'invocation_id' in d and d.get('event'): inv.setdefault(d['invocation_id'],[]).append(d)
    rows=collections.Counter(); th=collections.Counter(); months=collections.Counter()
    for iid,evs in inv.items():
        s=next((e for e in evs if e['event']=='started'),{}); c=[e for e in evs if e['event']=='completed']
        kind='step-contract' if (s.get('request_text') or '').startswith('Execute mission step contract') else 'requested'
        oc=(str(c[-1].get('outcome')) if c else 'open')
        a,b=T(s.get('started_at')),(T(c[-1].get('completed_at')) if c else None)
        d=(b-a).total_seconds() if a and b else None
        rows[(kind,oc)]+=1
        rows[(kind,'dur<5s')]+= int(d is not None and d<5)
        rows[(kind,'has artifact/commit link')]+= int(any(e['event'] in('artifact_link','commit_link') for e in evs))
        months[((s.get('started_at') or '')[:7],kind)]+=1
        if kind=='requested':
            t=s.get('request_text') or ''; k='other'
            for n,rx in THEMES:
                if re.search(rx,t,re.I): k=n; break
            th[k]+=1
    print(f'\n## {repo} invocations {len(inv)}'); print(' ',sorted(rows.items(),key=str))
    print('  requested themes (first-match keyword)',th.most_common())
    print('  by month',sorted(months.items(),key=str))
# non-Op lines and lifecycle dir
for repo,p in OPS.items():
    lc=glob.glob(p+'/kitty-ops/lifecycle/*.json'); ph=collections.Counter()
    for f in lc:
        try: d=json.load(open(f)); ph[(d.get('phase'),d.get('canonical_action_id'))]+=1
        except: ph['BAD']+=1
    if lc: print(repo,'lifecycle/*.json',len(lc),ph.most_common(8))
