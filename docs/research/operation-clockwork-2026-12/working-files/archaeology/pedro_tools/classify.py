import re,sys,os,tokenize,io,collections
root=sys.argv[1]; pat=re.compile(sys.argv[2]); scope=sys.argv[3]
res=collections.Counter(); rows=[]
for dp,dn,fn in os.walk(os.path.join(root,scope)):
    for f in fn:
        if not f.endswith('.py'): continue
        p=os.path.join(dp,f); src=open(p,encoding='utf-8').read()
        # find string tokens that are docstrings/comments
        doclines=set(); comlines=set()
        try:
            toks=list(tokenize.generate_tokens(io.StringIO(src).readline))
        except Exception: toks=[]
        prev=None
        for i,t in enumerate(toks):
            if t.type==tokenize.COMMENT: comlines.add(t.start[0])
            if t.type==tokenize.STRING and (prev is None or prev.type in (tokenize.INDENT,tokenize.NEWLINE,tokenize.NL,tokenize.DEDENT)) and t.end[0]-t.start[0]>=0 and (t.string.startswith(('"""',"'''",'r"""','f"""'))):
                for l in range(t.start[0],t.end[0]+1): doclines.add(l)
            if t.type not in (tokenize.NL,tokenize.COMMENT): prev=t
        for n,line in enumerate(src.splitlines(),1):
            m=pat.search(line)
            if not m: continue
            code=line.split('#')[0]
            if n in doclines or not pat.search(code): c='c-doc/comment'
            elif re.search(r'(==|!=|\bin\b|\bnot in\b|startswith|\bif\b|\belif\b|case )',code) : c='b-branch/compare'
            elif re.search(r'(console\.print|help=|echo|f"|print\(|raise |Error\()',code): c='c-message'
            elif re.search(r'^\s*[\'"].*[\'"]\s*:\s',code) or re.search(r'[\'"]\s*:\s*_?[A-Za-z]',code): c='b?-table/mapping'
            elif re.search(r'(=\s*[\'"]|: str = |default|setdefault|or [\'"])',code): c='a-default/data'
            elif re.search(r'^\s*(from|import) ',code): c='import'
            else: c='?-other'
            res[c]+=1; rows.append((c,os.path.relpath(p,root),n,line.strip()[:140]))
for k,v in sorted(res.items()): print(f"{k:20s}{v}")
if len(sys.argv)>4:
    for r in rows:
        if r[0].startswith(sys.argv[4]): print(*r,sep=' | ')
