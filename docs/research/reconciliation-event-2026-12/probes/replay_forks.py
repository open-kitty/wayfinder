# Probe for the reconciliation-event research, 18 December 2026. Evidence, not code to reuse.
# Usage: python3 -I replay_forks.py <spec-kitty-events/src at 4d446ab6> <spec-kitty checkout at 56cfbeab>
# Replays every status.events.jsonl with diary.reduce, counts rows dropped on continuity,
# and lists lane occurrences left to more than one lane by non-seed rows.
import json, sys, logging, glob, collections, os
sys.path.insert(0, sys.argv[1])
from spec_kitty_events import diary
CORE = sys.argv[2]
dropped = []
class H(logging.Handler):
    def emit(self, r): dropped.append(r.args)
logging.getLogger("spec_kitty_events.diary").addHandler(H()); logging.getLogger("spec_kitty_events.diary").propagate=False
files = sorted(glob.glob(CORE + "/**/status.events.jsonl", recursive=True))
stats = collections.Counter(); forks=[]; fork_kinds=collections.Counter()
for f in files:
    rows=[]
    try:
        for line in open(f):
            line=line.strip()
            if line: rows.append(json.loads(line))
    except Exception: stats['unparsable']+=1; continue
    before=len(dropped)
    try: st = diary.reduce(rows)
    except Exception as e: stats['refused']+=1; continue
    stats['logs']+=1
    rel=os.path.relpath(f,CORE)
    if '/fixtures/' in rel or '/tests/' in rel or rel.startswith('tests'): stats['fixture_logs']+=1
    trans=[r for r in rows if 'from_lane' in r and 'to_lane' in r and 'event_id' in r]
    byid={r['event_id']:r for r in trans}
    stats['rows']+=len(trans); stats['forced']+=sum(1 for r in trans if r.get('force'))
    # raw forks: same wp, same from_lane, >1 real(non-migration) unforced? Count exits per (wp, from_lane) grouped by entering occurrences
    per=collections.defaultdict(list)
    for r in sorted(trans,key=lambda r:(r['at'],r['event_id'])): per[r['wp_id']].append(r)
    for wp,rs in per.items():
        # walk: track the entering event for each lane occurrence; an exit 'from X' consumes the latest entry into X
        entries=collections.defaultdict(list)  # lane -> list of entering event ids
        consumed=collections.defaultdict(list)
        for r in rs:
            fl=r['from_lane']
            key=entries[fl][-1] if entries[fl] else ('init',fl)
            consumed[(fl,key)].append(r)
            entries[r['to_lane']].append(r['event_id'])
        for (fl,key),exits in consumed.items():
            real=[e for e in exits if not str(e.get('actor','')).startswith('migration:') and not (isinstance(e.get('actor'),dict))]
            real=[e for e in exits if not (isinstance(e.get('actor'),str) and e['actor'].startswith('migration:'))]
            tos=set(e['to_lane'] for e in real)
            if len(real)>1 and len(tos)>1:
                forks.append((rel,wp,fl,[(e['at'],e['to_lane'],bool(e.get('force')),str(e.get('actor'))[:40]) for e in real]))
                fork_kinds[(fl,tuple(sorted(tos)))]+=1
    for a in dropped[before:]:
        stats['dropped_real_unforced']+=1
print(dict(stats))
print('divergent exits (same lane occurrence left to >1 different lanes by real rows):',len(forks))
for k,v in fork_kinds.most_common(20): print(v,k)
json.dump(forks,open('forks.json','w'),indent=1)  
print('DROPPED:')
for a in dropped: print(a)
