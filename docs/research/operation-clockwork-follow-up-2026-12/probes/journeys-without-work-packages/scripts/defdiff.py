#!/usr/bin/env python3
"""defdiff.py <pack-source.mission-type.yaml> <recorded.mission-type.yaml>: field-by-field difference."""
import sys,yaml,json
a=yaml.safe_load(open(sys.argv[1])); b=yaml.safe_load(open(sys.argv[2]))
n=0
def walk(x,y,p=''):
    global n
    if isinstance(x,dict) and isinstance(y,dict):
        for k in sorted(set(x)|set(y)):
            if k not in y: n+=1; print('ONLY IN PACK   ',p+'/'+k,'=',json.dumps(x[k])[:140])
            elif k not in x: n+=1; print('ONLY IN RECORD ',p+'/'+k,'=',json.dumps(y[k])[:140])
            else: walk(x[k],y[k],p+'/'+k)
    elif isinstance(x,list) and isinstance(y,list) and len(x)==len(y):
        for i,(u,v) in enumerate(zip(x,y)): walk(u,v,p+'[%d]'%i)
    elif x!=y: n+=1; print('DIFFERENT      ',p,':',json.dumps(x)[:120],'->',json.dumps(y)[:120])
walk(a,b); print('differences:',n); print('top-level keys pack  :',sorted(a)); print('top-level keys record:',sorted(b))
print('pack steps  :',[s['id'] for s in a.get('steps',[])],'on_demand:',[s['id'] if isinstance(s,dict) else s for s in a.get('on_demand_steps',[])])
print('record steps:',[s['id'] for s in b.get('steps',[])],'on_demand:',[s['id'] if isinstance(s,dict) else s for s in b.get('on_demand_steps',[])])
