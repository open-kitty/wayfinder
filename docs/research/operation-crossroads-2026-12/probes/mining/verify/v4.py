import pickle,collections,re
T,_=pickle.load(open('T.pkl','rb'))
def mig(j):
    a=j.get('actor'); rs=j.get('reason') or ''
    return (isinstance(a,str) and a.startswith('migration')) or str(rs).startswith('historical_frontmatter')
N=[j for j in T if not mig(j)]
seq=collections.defaultdict(list)
for j in N: seq[(j['_m'],j['wp_id'])].append(j)
ex=0;un=0
for k,l in seq.items():
    l.sort(key=lambda j:j.get('at') or '')
    cl=sum(1 for j in l if j['to_lane']=='claimed'); rj=sum(1 for j in l if j['from_lane'] in('for_review','in_review','approved') and j['to_lane']=='planned')
    if cl>1:
        if cl-1<=rj: ex+=1
        else: un+=1
print('explained',ex,'not',un)
# force categories independent
def cat(j):
    r=str(j.get('reason') or '')
    if r.startswith('backward rewind'): return 'B'
    if r.startswith('Force move to'): return 'D'
    if r.startswith('Started review via'): return 'C'
    if 'bootstrap' in r.lower() or 'backfill' in r.lower() or 'historical' in r.lower(): return 'A'
    return 'F'
F=[j for j in N if j.get('force')]
c=collections.Counter(cat(j) for j in F); print(c)
print('tool-marked B',c['B'])
# 2551 'at least tool-set': A+B+C?
print('A+B+C',c['A']+c['B']+c['C'])
print('chosen D+F',c['D']+c['F'])
# SG forces
