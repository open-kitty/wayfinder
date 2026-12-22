"""Cross-check on the hand classification: static entry-point scan over the whole estate (candidates, not verdicts).
A test 'drives a boundary' if it, or a same-file helper/fixture it names (transitively), calls .invoke( on a runner or a subprocess/run helper
naming spec-kitty/specify_cli/run_terminus/_run_cli*; 'patched' if any of that code patches an attribute (patch(, patch.object, monkeypatch.setattr)."""
import ast,json,re,collections
exec(open('draw.py').read().split("out={}")[0])
BD=re.compile(r"\.invoke\(|run_terminus\(|_invoke_merge_cli\(|run_cli\w*\(|_run_cli\w*\(|['\"]-m['\"],\s*['\"]specify_cli|['\"]spec-kitty['\"]\s*,|isolated_env.*run")
PT=re.compile(r"\bpatch\(|patch\.object|monkeypatch\.setattr|patch\.dict|MagicMock|Mock\(")
cache={}
def load(f):
    if f not in cache:
        s=open('src/'+f).read(); T=ast.parse(s); d={}
        for n in T.body:
            if isinstance(n,(ast.FunctionDef,ast.AsyncFunctionDef,ast.ClassDef)) and not n.name.startswith('test'): d[n.name]=ast.get_source_segment(s,n)
            if isinstance(n,ast.ClassDef):
                for m in n.body:
                    if isinstance(m,(ast.FunctionDef,ast.AsyncFunctionDef)) and not m.name.startswith('test'): d.setdefault(m.name,ast.get_source_segment(s,m))
        d={k:v for k,v in d.items() if not k.startswith('Test')}
        cache[f]=(s.splitlines(),d)
    return cache[f]
res=collections.defaultdict(collections.Counter); flags={}
for st,ts in pop.items():
    for t in ts:
        L,d=load(t['file']); txt='\n'.join(L[t['line']-1:t['end']]); seen=set(); q=[txt]
        while q:
            x=q.pop()
            for w in set(re.findall(r'\w+',x)):
                if w in d and w not in seen: seen.add(w); q.append(d[w])
        allt=txt+'\n'.join(d[k] for k in seen)
        k=('B' if BD.search(allt) else 'I')+('p' if PT.search(allt) else 'c')
        res[st][k]+=1; flags[t['file'],t['cls'],t['name']]=k
print('Bc boundary clean / Bp boundary with patches / Ic internal clean / Ip internal with patches')
tot=collections.Counter()
for st,c in res.items():
    n=sum(c.values()); print(f"{st:40s} n={n:6d} "+' '.join(f"{k}={c[k]} ({100*c[k]/n:.0f}%)" for k in('Bc','Bp','Ic','Ip')))
    if st[0]!='Z': tot+=c
n=sum(tot.values());print('nine strata',n,{k:f'{v} ({100*v/n:.1f}%)' for k,v in tot.items()})
S=json.load(open('sample.json'))['strata']
for st,v in S.items(): print(st[0],[flags[t['file'],t['cls'],t['name']] for t in v['sample']])
print('\nConcentration: files with >=5 clean boundary tests, by directory')
d=collections.Counter(); a=collections.Counter()
for (f,c,n),k in flags.items():
    g='/'.join(f.split('/')[:-1]); a[g]+=1; d[g]+=k=='Bc'
for g,v in d.most_common(30): print(f"  {g}: {v}/{a[g]} ({100*v/a[g]:.0f}%)")
import statistics
