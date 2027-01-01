# serve.py: the test server. Threads, byte ranges (films need them), no caching
import http.server,os,re,socketserver
SEEN=set()
class H(http.server.SimpleHTTPRequestHandler):
    protocol_version='HTTP/1.1'
    def log_message(self,*a):pass
    def end_headers(self):self.send_header('Cache-Control','no-store');super().end_headers()
    def do_GET(self):
        q=self.path.split('?')[0]
        if q not in SEEN:
            SEEN.add(q)
            with open('/tmp/served.txt','a') as f:f.write(q+'\n')   # which files the game ever asks for
        r=self.headers.get('Range');p=self.translate_path(self.path)
        if not r or not os.path.isfile(p):return super().do_GET()
        m=re.match(r'bytes=(\d*)-(\d*)',r);n=os.path.getsize(p);a=int(m[1]) if m[1] else max(0,n-int(m[2]));b=min(n-1,int(m[2]) if m[1] and m[2] else n-1)
        if a>=n:self.send_response(416);self.send_header('Content-Range',f'bytes */{n}');self.send_header('Content-Length','0');self.end_headers();return
        self.send_response(206);self.send_header('Content-Type',self.guess_type(p));self.send_header('Accept-Ranges','bytes');self.send_header('Content-Range',f'bytes {a}-{b}/{n}');self.send_header('Content-Length',str(b-a+1));self.end_headers()
        with open(p,'rb') as f:f.seek(a);self.wfile.write(f.read(b-a+1))
class S(socketserver.ThreadingMixIn,http.server.HTTPServer):daemon_threads=True;allow_reuse_address=True
os.chdir('/home/claude/g/app');S(('127.0.0.1',8123),H).serve_forever()
