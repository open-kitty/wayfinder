import re,os,sys,unicodedata
def slug(h):
    h=h.strip().lower()
    h=re.sub(r'[^\w\- ]','',h)
    return h.replace(' ','-')
def anchors(p):
    s=set();
    for l in open(p,encoding='utf-8'):
        m=re.match(r'^#+\s+(.*)',l)
        if m:
            t=re.sub(r'[*`]','',m.group(1)); t=re.sub(r'\[([^\]]*)\]\([^)]*\)',r'\1',t)
            s.add(slug(t))
    return s
for f in sys.argv[1:]:
    txt=open(f,encoding='utf-8').read()
    for m in re.finditer(r'\]\(([^)\s]+)\)',txt):
        u=m.group(1)
        if u.startswith('http'): continue
        path,_,frag=u.partition('#')
        tgt=os.path.normpath(os.path.join(os.path.dirname(f),path)) if path else f
        if not os.path.exists(tgt): print(f,'MISSING',u); continue
        if os.path.isdir(tgt): tgt=os.path.join(tgt,'README.md')
        if frag and frag not in anchors(tgt): print(f,'BADFRAG',u)
print('done')
