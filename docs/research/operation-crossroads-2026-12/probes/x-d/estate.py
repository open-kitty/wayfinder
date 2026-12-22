"""Estate map: AST over src/tests. A 'test function' = def test_* at module level or in class Test*, in test_*.py/*_test.py.
Usage: python estate.py <repo> -> estate.json"""
import ast,sys,json,pathlib,collections
repo=pathlib.Path(sys.argv[1]); out=[]; files=0; pyfiles=0; bad=[]
def marks(decs):
    r=[]
    for d in decs:
        s=ast.unparse(d)
        if 'mark.' in s: r.append(s.split('mark.')[1].split('(')[0])
    return r
def modmarks(t):
    r=[]
    for n in t.body:
        if isinstance(n,(ast.Assign,ast.AnnAssign)):
            tg=n.targets[0] if isinstance(n,ast.Assign) else n.target
            if isinstance(tg,ast.Name) and tg.id=='pytestmark' and n.value: r+= [x.split('(')[0].split(',')[0].strip(' ])') for x in ast.unparse(n.value).split('mark.')[1:]]
    return r
for p in sorted((repo/'tests').rglob('*.py')):
    pyfiles+=1
    if not (p.name.startswith('test_') or p.name.endswith('_test.py')): continue
    rel=str(p.relative_to(repo))
    if '/fixtures/' in rel: continue
    src=p.read_text()
    try: t=ast.parse(src)
    except SyntaxError as e: bad.append(rel); continue
    files+=1; mm=modmarks(t)
    imps=sorted({(n.module or '') if isinstance(n,ast.ImportFrom) else a.name for n in ast.walk(t) if isinstance(n,(ast.Import,ast.ImportFrom)) for a in n.names})
    def add(f,cls,cm):
        body=ast.get_source_segment(src,f) or ''
        out.append(dict(file=rel,cls=cls,name=f.name,line=f.lineno,end=f.end_lineno,marks=sorted(set(mm+cm+marks(f.decorator_list))),mock=('patch' in body or 'Mock' in body or 'monkeypatch.setattr' in body),runner=('.invoke(' in body or 'subprocess' in body or 'run_cli' in body)))
    for n in t.body:
        if isinstance(n,(ast.FunctionDef,ast.AsyncFunctionDef)) and n.name.startswith('test'): add(n,None,[])
        elif isinstance(n,ast.ClassDef) and n.name.startswith('Test'):
            for m in n.body:
                if isinstance(m,(ast.FunctionDef,ast.AsyncFunctionDef)) and m.name.startswith('test'): add(m,n.name,marks(n.decorator_list))
json.dump(dict(files=files,pyfiles=pyfiles,bad=bad,tests=out),open('estate.json','w'))
print('py files',pyfiles,'test files',files,'functions',len(out),'bad',bad)
