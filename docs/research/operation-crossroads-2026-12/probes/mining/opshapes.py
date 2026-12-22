from lib import *
OPS=dict(REPOS); OPS['wayfinder']='/home/user/wayfinder'
for r,p in OPS.items():
  sh=collections.Counter(); ev=collections.Counter(); bad=0; files=0
  for f in glob.glob(p+'/kitty-ops/*.jsonl'):
    files+=1
    for ln in open(f):
      if not ln.strip(): continue
      try: d=json.loads(ln)
      except: bad+=1; continue
      ev[d.get('event')]+=1; sh[(d.get('event'),tuple(sorted(d)))]+=1
  print(r,files,'bad',bad,dict(ev))
  for k,v in sh.most_common(): print('   ',v,k)
