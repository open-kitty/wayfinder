import json,glob,sys,collections
repos={'core':'/home/user/open-kitty/spec-kitty','charter':'/home/user/open-kitty/spec-kitty-charter','doc':'/home/user/open-kitty/doc-kitty','events':'/home/user/open-kitty/spec-kitty-events','packs':'/home/user/open-kitty/open-packs'}
shape=collections.Counter(); et=collections.Counter(); bad=0; tot=0
for r,p in repos.items():
  for f in glob.glob(p+'/kitty-specs/*/status.events.jsonl'):
    for ln in open(f):
      ln=ln.strip()
      if not ln: continue
      tot+=1
      try: d=json.loads(ln)
      except Exception: bad+=1; continue
      k=tuple(sorted(d.keys())); shape[k]+=1
      et[d.get('event_type', 'BARE:'+str(d.get('from_lane'))[:0])]+=1
print('total',tot,'bad',bad)
for k,v in shape.most_common(): print(v,k)
for k,v in et.most_common(): print(v,k)
