from lib import *
c=collections.Counter(); ex={}
for r,m in missions():
  for d in read_log(m+'/status.events.jsonl',r):
    k=classify(d)
    if k=='typed': c[d['type']]+=1; ex.setdefault(d['type'],json.dumps(d)[:800])
    if k=='envelope' and 'aggregate_type' not in d: c['env-noagg:'+d['event_type']]+=1; ex.setdefault('env-noagg:'+d['event_type'],json.dumps(d)[:600])
print(c); [print(k,v) for k,v in ex.items()]; print(BAD)
