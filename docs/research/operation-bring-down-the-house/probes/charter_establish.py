import sys,json,collections; sys.path.insert(0,"<lab>/charter-run"); from q import call
A="/activations/bdth-all"
proj=[l.strip() for l in open("<lab>/projected.txt")]
def profiles():
    d=call("GET",A+"/artifacts?kind=agent_profile")[2]["items"]; return {i["artifactId"]:(i["state"],i.get("reason"),i.get("required")) for i in d}
def summary(tag):
    d=call("GET",A+"/artifacts")[2]; p=profiles(); act=sorted(k for k,v in p.items() if v[0]=="active")
    print(f"[{tag}] summary:",json.dumps(d.get("summary"))[:300]); print(f"[{tag}] profiles active {len(act)}/33:",act); print(f"[{tag}] of Core's 25 projected, active:",len(set(proj)&set(act)),"missing:",sorted(set(proj)-set(act)))
def select(kind,aid,body=None):
    rev=call("GET",A)[2]["revision"]; s,h,d,n=call("PUT",f"{A}/selections/{kind}/{aid}",body or {},{"If-Match":f'"{rev}"'})
    print(f"select {kind}/{aid} {body}:",s,(json.dumps(d)[:300] if s>=300 else {k:(v if not isinstance(v,(list,dict)) else len(v)) for k,v in d.items()})); return s,d
