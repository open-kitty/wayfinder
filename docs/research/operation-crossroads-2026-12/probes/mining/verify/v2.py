import pickle,collections,json,re
T,wpcount=pickle.load(open('T.pkl','rb'))
def mig(j):
    a=j.get('actor'); rs=j.get('reason') or ''
    return (isinstance(a,str) and a.startswith('migration')) or str(rs).startswith('historical_frontmatter')
N=[j for j in T if not mig(j)]
print('native',len(N))
forced=[j for j in N if j.get('force')]
print('forced',len(forced), round(100*len(forced)/len(N),1))
ent=collections.Counter(j['to_lane'] for j in N); print(ent)
# force by month
mo=collections.defaultdict(lambda:[0,0])
for j in N:
    k=(j.get('at') or '')[:7]; mo[k][0]+=1; mo[k][1]+=bool(j.get('force'))
for k in sorted(mo): print(k,mo[k],round(100*mo[k][1]/mo[k][0]))
tot=sum(v[0] for k,v in mo.items() if k in('2026-10','2026-11')); print('Oct+Nov share',tot,round(100*tot/len(N),1))
# rejections
BACK={'for_review','in_review','approved'}
rej=[j for j in N if j['from_lane'] in BACK and j['to_lane'] in('in_progress','planned')]
print('rejections',len(rej))
v=sum(1 for j in rej if (j.get('review_result') or {}).get('verdict')=='changes_requested')
ref=sum(1 for j in rej if not (j.get('review_result') or {}).get('verdict') and j.get('review_ref'))
non=sum(1 for j in rej if not (j.get('review_result') or {}).get('verdict') and not j.get('review_ref'))
print('verdict',v,'ref only',ref,'neither',non)
print('rej forced',sum(1 for j in rej if j.get('force')))
# WPs with rework
seq=collections.defaultdict(list)
for j in N: seq[(j['_m'],j['wp_id'])].append(j)
cnt=collections.Counter()
for k,l in seq.items():
    l.sort(key=lambda j:j.get('at') or '')
    cnt[sum(1 for j in l if j in rej_set)] if False else None
rids={id(j) for j in rej}
rc=collections.Counter(sum(1 for j in l if id(j) in rids) for l in seq.values())
print('WPs',len(seq),sorted(rc.items()),'>=1',sum(c for k,c in rc.items() if k>=1),'>=2',sum(c for k,c in rc.items() if k>=2))
# repeated claims
cl=collections.Counter()
for k,l in seq.items():
    n=sum(1 for j in l if j['to_lane']=='claimed')
    if n: cl[n]+=1
print('claimed WPs',sum(cl.values()),'more than once',sum(c for n,c in cl.items() if n>1),sorted(cl.items()))
# explained by rejection: WP claimed >1 and had a rejection to planned
ex=0
for k,l in seq.items():
    n=sum(1 for j in l if j['to_lane']=='claimed')
    if n>1 and any(id(j) in rids and j['to_lane']=='planned' for j in l): ex+=1
print('repeated claims with rejection to planned',ex)
# out of approved
oa=[j for j in N if j['from_lane']=='approved' and j['to_lane'] not in('approved','done')]
print('out of approved (not done/self)',len(oa),'forced',sum(1 for j in oa if j.get('force')))
oa2=[j for j in N if j['from_lane']=='approved' and j['to_lane'] in('planned','in_progress','claimed','for_review','in_review','blocked')]
print('approved->work',len(oa2))
sm=[j for j in N if j['from_lane']==j['to_lane']]
print('self moves',len(sm),collections.Counter((j['from_lane']) for j in sm))
print('self moves excluding planned-planned bootstrap',len([j for j in sm if j['from_lane']!='planned']))
print('blocked ent',ent['blocked'],'canceled',ent['canceled'])
bm=set(j['_m'] for j in N if j['to_lane']=='blocked'); print('blocked missions',len(bm))
# 1062 missions share
pickle.dump(None,open('/dev/null','wb'))
# actor
au=collections.Counter()
print('user/unknown',sum(1 for j in N if j.get('actor') in('user','unknown')),round(100*sum(1 for j in N if j.get('actor') in('user','unknown'))/len(N),1))
sa=set(j['actor'] for j in N if isinstance(j.get('actor'),str)); print('string actors',len(sa))
# spine
spine={('planned','claimed'),('claimed','in_progress'),('in_progress','for_review'),('for_review','in_review'),('in_review','approved'),('approved','done')}
print('spine',sum(1 for j in N if (j['from_lane'],j['to_lane']) in spine), round(100*sum(1 for j in N if (j['from_lane'],j['to_lane']) in spine)/len(N)))
print('in_review ever missions',len(set(j['_m'] for j in N if j['to_lane']=='in_review')))
