from lib import *
lanes=collections.Counter(); act=collections.Counter(); ev=collections.Counter(); rr=collections.Counter(); pm=collections.Counter(); em=collections.Counter(); rs=collections.Counter()
ex={}
for r,m in missions():
  for d in read_log(m+'/status.events.jsonl',r):
    if classify(d)!='transition': continue
    lanes[(d['from_lane'],d['to_lane'])]+=0; lanes[d['from_lane']]+=1; lanes[d['to_lane']]+=1
    a=d['actor']; act[type(a).__name__ + (':'+','.join(sorted(a.keys())) if isinstance(a,dict) else '')]+=1
    e=d.get('evidence'); ev[type(e).__name__+(':'+','.join(sorted(e.keys())) if isinstance(e,dict) else '')]+=1
    if isinstance(e,dict): ex.setdefault('ev:'+','.join(sorted(e.keys())), json.dumps(e)[:700])
    x=d.get('review_result'); rr[type(x).__name__+(':'+','.join(sorted(x.keys())) if isinstance(x,dict) else '')]+=1
    if isinstance(x,dict): ex.setdefault('rr',json.dumps(x)[:500])
    p=d.get('policy_metadata'); pm[type(p).__name__+(':'+','.join(sorted(p.keys())) if isinstance(p,dict) else '')]+=1
    if isinstance(p,dict): ex.setdefault('pm:'+','.join(sorted(p.keys())),json.dumps(p)[:400])
    em[d.get('execution_mode')]+=1; rs[d.get('reason_source')]+=1
    if isinstance(a,dict): ex.setdefault('actor:'+','.join(sorted(a.keys())),json.dumps(a))
for n,c in [('lanes',lanes),('actor',act),('evidence',ev),('review_result',rr),('policy',pm),('exec',em),('reason_source',rs)]:
  print('==',n); [print(' ',v,k) for k,v in c.most_common() if v]
for k,v in ex.items(): print(k,'::',v)
