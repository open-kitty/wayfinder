#!/usr/bin/env python3
"""Pass-through logging proxy in front of the Charter service (trial instrument, not product).
usage: charter-proxy.py <listen-port> <upstream-host:port> <logfile> [fail-status]
Each request is forwarded unchanged; one line per request is appended to <logfile>:
  <utc-iso> <method> <path?query> -> <upstream status> (<bytes> bytes)
If [fail-status] is given, nothing is forwarded and that status is returned (simulated 5xx)."""
import sys, http.client, datetime, threading
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
PORT=int(sys.argv[1]); UP=sys.argv[2]; LOG=sys.argv[3]; FAIL=int(sys.argv[4]) if len(sys.argv)>4 else None
lock=threading.Lock()
HOP={'connection','keep-alive','proxy-authenticate','proxy-authorization','te','trailers','transfer-encoding','upgrade','content-length','host'}
class H(BaseHTTPRequestHandler):
    protocol_version='HTTP/1.1'
    def log_message(self,*a): pass
    def _do(self):
        n=int(self.headers.get('Content-Length') or 0); body=self.rfile.read(n) if n else None
        ts=datetime.datetime.now(datetime.timezone.utc).strftime('%Y-%m-%dT%H:%M:%S.%fZ')
        if FAIL is not None:
            data=b'{"title":"simulated by trial proxy","status":%d}'%FAIL; st=FAIL; hdrs=[('Content-Type','application/problem+json')]
        else:
            try:
                c=http.client.HTTPConnection(UP,timeout=60)
                h={k:v for k,v in self.headers.items() if k.lower() not in HOP}
                c.request(self.command,self.path,body=body,headers=h); r=c.getresponse(); data=r.read(); st=r.status
                hdrs=[(k,v) for k,v in r.getheaders() if k.lower() not in HOP]; c.close()
            except Exception as e:
                data=('proxy upstream error: %r'%e).encode(); st=502; hdrs=[('Content-Type','text/plain')]
        with lock:
            open(LOG,'a').write('%s %s %s -> %s (%d bytes)\n'%(ts,self.command,self.path,st,len(data)))
        self.send_response(st)
        for k,v in hdrs: self.send_header(k,v)
        self.send_header('Content-Length',str(len(data))); self.send_header('Connection','close'); self.end_headers()
        if self.command!='HEAD': self.wfile.write(data)
        self.close_connection=True
    do_GET=do_POST=do_PUT=do_DELETE=do_HEAD=do_PATCH=do_OPTIONS=_do
ThreadingHTTPServer(('127.0.0.1',PORT),H).serve_forever()
