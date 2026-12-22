import pickle,collections
T,_=pickle.load(open('T.pkl','rb'))
def mig(j):
    a=j.get('actor'); rs=j.get('reason') or ''
    return (isinstance(a,str) and a.startswith('migration')) or str(rs).startswith('historical_frontmatter')
N=[j for j in T if not mig(j)]
c=collections.Counter((j['from_lane'],j['to_lane']) for j in N)
spine=[('planned','claimed'),('claimed','in_progress'),('in_progress','for_review'),('for_review','in_review'),('in_review','approved'),('approved','done')]
s=sum(c[e] for e in spine); print(s)
# include genesis->planned
print(s+c[('genesis','planned')])
print(s+c[('genesis','planned')]+c[('in_review','planned')])
print(s+c[('genesis','planned')]+c[('in_review','planned')]+c[('planned','planned')])
# 36442 candidates: moves forward in order
ORDER=['genesis','planned','claimed','in_progress','for_review','in_review','approved','done']
fw=sum(v for (a,b),v in c.items() if a in ORDER and b in ORDER and ORDER.index(b)==ORDER.index(a)+1); print('adjacent forward',fw)
fw2=sum(v for (a,b),v in c.items() if a in ORDER and b in ORDER and ORDER.index(b)>ORDER.index(a)); print('any forward',fw2)
# actor fix
a=collections.Counter()
for j in N:
    x=j.get('actor')
    t=x if isinstance(x,str) else (x or {}).get('tool')
    a[t if t in('user','unknown') else 'other']+=1
print(a, a['user']+a['unknown'], round(100*(a['user']+a['unknown'])/len(N),1))
sa=set(j['actor'] for j in T if isinstance(j.get('actor'),str)); print('string actors all',len(sa))
sa=set(j['actor'] for j in N if isinstance(j.get('actor'),str)); print('string actors native',len(sa))
st=set(tuple((j['actor'].get(k) or '') for k in('tool','model','profile','role')) for j in N if isinstance(j.get('actor'),dict)); print('struct combos',len(st))
