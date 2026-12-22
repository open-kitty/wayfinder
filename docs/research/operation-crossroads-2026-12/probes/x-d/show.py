import json,sys,ast
S=json.load(open('sample.json'))['strata']
for n,v in S.items():
    if n[0] not in sys.argv[1]: continue
    for i,t in enumerate(v['sample'],1):
        src=open('src/'+t['file']).read(); L=src.splitlines(); T=ast.parse(src)
        print(f"\n######## {n[0]}{i} {t['file']}::{t['cls'] or ''}::{t['name']}")
        print('DOC:',(ast.get_docstring(T) or '')[:450])
        body='\n'.join(L[t['line']-1:t['end']])
        import re
        names=set(re.findall(r'\w+',body))
        for x in T.body:
            if isinstance(x,(ast.Import,ast.ImportFrom)):
                s=ast.unparse(x); 
                if names & set(re.findall(r'\w+',s.split('import')[-1])): print('  I',s[:200])
            elif isinstance(x,(ast.FunctionDef,ast.ClassDef)) and x.name in names and not x.name.startswith(('test','Test')):
                print('  H','\n    '.join(ast.get_source_segment(src,x).splitlines()[:28]))
        st=t['line']-1
        while st>0 and L[st-1].strip().startswith(('@',')')): st-=1
        print('\n'.join(L[st:min(t['end'],t['line']+64)]))
