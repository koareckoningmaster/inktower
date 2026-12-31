# a stand-in for GitHub's gist service, for the two-device tests: python3 ghstub.py port
import json,sys,threading,hashlib,time
from http.server import BaseHTTPRequestHandler,ThreadingHTTPServer
G={};N=[0];MODE={'m':'ok'};LOG=[]
class H(BaseHTTPRequestHandler):
    def log_message(self,*a):pass
    def head(self,c,extra=None):
        self.send_response(c)
        for k,v in {'Access-Control-Allow-Origin':'*','Access-Control-Allow-Headers':'authorization,accept,content-type,if-none-match','Access-Control-Allow-Methods':'GET,POST,PATCH,DELETE,OPTIONS','Access-Control-Expose-Headers':'ETag, Link, X-RateLimit-Remaining','Content-Type':'application/json',**(extra or {})}.items():self.send_header(k,v)
    def out(self,c,o,extra=None):
        b=json.dumps(o).encode();self.head(c,{**(extra or {}),'Content-Length':str(len(b))});self.end_headers();self.wfile.write(b)
    def do_OPTIONS(self):self.head(204);self.end_headers()
    def body(self):return json.loads(self.rfile.read(int(self.headers.get('Content-Length') or 0)) or b'{}')
    def ok(self):
        LOG.append((self.command,self.path))
        if MODE['m']=='401' or not (self.headers.get('Authorization') or '').startswith('Bearer github_pat_'):self.out(401,{'message':'Bad credentials'});return False
        if MODE['m']=='403' and self.command!='GET':self.out(403,{'message':'Resource not accessible by personal access token'});return False
        if MODE['m']=='slow':self.out(403,{'message':'API rate limit exceeded'},{'X-RateLimit-Remaining':'0'});return False
        return True
    def do_GET(self):
        if self.path.startswith('/_mode/'):MODE['m']=self.path[7:];return self.out(200,MODE)
        if self.path=='/_dump':return self.out(200,{'g':G,'log':LOG})
        if not self.ok():return
        if self.path.startswith('/gists?'):return self.out(200,[{'id':g['id'],'description':g['description'],'created_at':g['created_at']} for g in G.values()])
        g=G.get(self.path.split('/')[-1])
        if not g:return self.out(404,{'message':'Not Found'})
        e='W/"'+hashlib.md5(json.dumps(g).encode()).hexdigest()+'"'
        if self.headers.get('If-None-Match')==e:self.head(304,{'ETag':e});self.end_headers();return
        self.out(200,g,{'ETag':e})
    def do_POST(self):
        b=self.body()
        if not self.ok():return
        N[0]+=1;i='gist%04d'%N[0];G[i]={'id':i,'description':b['description'],'public':b['public'],'created_at':'2026-12-31T00:00:%02dZ'%N[0],'files':{k:{'filename':k,'content':v['content'],'truncated':False} for k,v in b['files'].items()}};self.out(201,G[i])
    def do_PATCH(self):
        b=self.body()
        if not self.ok():return
        g=G.get(self.path.split('/')[-1])
        if not g:return self.out(404,{'message':'Not Found'})
        for k,v in b['files'].items():
            if v is None:g['files'].pop(k,None)
            else:g['files'][k]={'filename':k,'content':v['content'],'truncated':False}
        self.out(200,g)
if __name__=='__main__':ThreadingHTTPServer(('127.0.0.1',int(sys.argv[1])),H).serve_forever()
