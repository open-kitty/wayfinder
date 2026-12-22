#!/usr/bin/env python3
"""summarize.py <transcript> : print a step table (line, exit, charter-requests, command, purpose) for the report."""
import sys,re
p=sys.argv[1]; L=open(p,errors='replace').read().split('\n'); SK='/tmp/claude-0/s/948274972839/scratchpad/trials/venv-core/bin/spec-kitty'
cur=None; rows=[]
for i,l in enumerate(L,1):
    if l.startswith('$ '):
        cur={'line':i,'cmd':l[2:].replace(SK,'sk'),'desc':'','exit':'?','ch':''}; rows.append(cur)
        if i<len(L) and L[i].startswith('# '): cur['desc']=L[i][2:]
    elif l.startswith('##### '): rows.append({'note':l[6:],'line':i})
    elif cur is not None and re.match(r'^\[exit=(\d+)\]$',l): cur['exit']=re.match(r'^\[exit=(\d+)\]$',l).group(1)
    elif cur is not None and l.startswith('[charter: '): cur['ch']=l[10:].split(' ')[0]; 
    elif cur is not None and l.startswith('[charter] '):
        m=re.search(r' (GET|PUT|POST|DELETE) (\S+) -> (\d+)',l)
        if m: cur.setdefault('paths',[]).append(m.group(2).split('/api/v1')[-1][:70]+'->'+m.group(3))
w=int(sys.argv[2]) if len(sys.argv)>2 else 110
for r in rows:
    if 'note' in r: print('L%-5d ## %s'%(r['line'],r['note'][:150])); continue
    paths=r.get('paths',[]); ps=''
    if paths: ps=' {'+(paths[-1] if len(paths)<=2 else '%d reqs, last %s'%(len(paths),paths[-1]))+'}'
    c=r['cmd'].split('\n')[0]
    print('L%-5d exit=%s ch=%-2s %s  # %s%s'%(r['line'],r['exit'],r['ch'] or '-',c[:w],r['desc'][:80],ps))
