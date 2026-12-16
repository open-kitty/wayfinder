import json,sys,urllib.request,os
tok=open(os.path.dirname(__file__)+"/token").read().strip(); api="http://127.0.0.1:18080/api/v1"
def call(method,path,body=None,headers=None):
    h={"Authorization":"Bearer "+tok,"Accept":"application/json"}; h.update(headers or {})
    data=None
    if body is not None: data=json.dumps(body).encode(); h["Content-Type"]="application/json"
    req=urllib.request.Request(api+path,data=data,method=method,headers=h)
    try:
        r=urllib.request.urlopen(req,timeout=60); raw=r.read(); return r.status,dict(r.headers),(json.loads(raw) if raw else None),len(raw)
    except urllib.error.HTTPError as e:
        raw=e.read(); 
        try: return e.code,dict(e.headers),json.loads(raw),len(raw)
        except Exception: return e.code,dict(e.headers),raw.decode()[:300],len(raw)
