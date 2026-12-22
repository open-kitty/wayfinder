import pickle,collections,re
T,_=pickle.load(open('T.pkl','rb'))
def mig(j):
    a=j.get('actor'); rs=j.get('reason') or ''
    return (isinstance(a,str) and a.startswith('migration')) or str(rs).startswith('historical_frontmatter')
N=[j for j in T if not mig(j)]
rr=re.compile(r'canonical bootstrap|historical_frontmatter|bootstrap from frontmatter|sync from frontmatter|wp-status backfill|historical migration|bootstrapped from legacy|backfill|reconstruct|repair|migrat',re.I)
bw=[j for j in N if j.get('force') and str(j.get('reason') or '').startswith('backward rewind')]
print('forced backward-rewind prefix',len(bw),'of which matching repair regex',sum(1 for j in bw if rr.search(j['reason'])))
BACK={'for_review','in_review','approved'}
rej=[j for j in N if j['from_lane'] in BACK and j['to_lane'] in('in_progress','planned')]
print('rejection moves with backward-rewind reason & forced',sum(1 for j in rej if j.get('force') and str(j.get('reason') or '').startswith('backward rewind')))
print('rejection moves forced',sum(1 for j in rej if j.get('force')))
