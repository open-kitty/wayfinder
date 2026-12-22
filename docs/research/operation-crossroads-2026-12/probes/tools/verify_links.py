import re,os,sys
P=sys.argv[1]; base='/home/user/wayfinder/docs/research/operation-crossroads-2026-12/'
t=open(P).read()
def slug(h):
    h=re.sub(r'`','',h.strip()).lower()
    h=re.sub(r'\[([^\]]*)\]\([^)]*\)',r'\1',h)
    h=re.sub(r'[^\w\- ]','',h); return h.replace(' ','-')
cache={}
def anchors(f):
    if f not in cache:
        c={};out=set()
        for l in open(f).read().split('\n'):
            m=re.match(r'^#{1,6}\s+(.*)',l)
            if m:
                s=slug(m.group(1)); n=c.get(s,0); out.add(s if n==0 else f'{s}-{n}'); c[s]=n+1
        cache[f]=out
    return cache[f]
bad=[];ok=0;pending=[]
for m in re.finditer(r'\]\(([^)\s]+)\)',t):
    u=m.group(1)
    if u.startswith('http'): continue
    f,_,a=u.partition('#')
    if f.startswith('./'): pending.append(u); continue
    p=os.path.normpath(os.path.join(base,f))
    if not os.path.exists(p): bad.append(('nofile',u)); continue
    if a and a not in anchors(p): bad.append(('noanchor',u)); continue
    ok+=1
print('ok',ok,'bad',bad); print('pending(sibling pages)',sorted(set(pending)))
