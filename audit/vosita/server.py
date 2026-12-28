"""Sinov serveri: loyihani GitHub Pages dagi kabi /10-Fizika/ yo'lida beradi, Range so'rovlarini qo'llaydi.
Faqat 127.0.0.1 da ishlaydi. Ishlatish: python server.py <port> <loyiha papkasi>"""
import http.server,os,re,sys,socketserver,urllib.parse
BASE='/10-Fizika/'
class H(http.server.SimpleHTTPRequestHandler):
    root='.'
    protocol_version='HTTP/1.1'
    def log_message(self,*a): pass
    def translate_path(self,p):
        p=urllib.parse.unquote(p.split('?',1)[0].split('#',1)[0])
        if not p.startswith(BASE): return os.path.join(self.root,'__yoq__')
        rel=os.path.normpath(p[len(BASE):] or 'index.html')
        if rel.startswith('..') or os.path.isabs(rel): return os.path.join(self.root,'__yoq__')
        return os.path.join(self.root,rel)
    def send_head(self):
        f=self.translate_path(self.path)
        if os.path.isdir(f): f=os.path.join(f,'index.html')
        # GitHub Pages kabi: fayl nomining harf registri aynan mos bo'lishi shart
        if not os.path.isfile(f) or os.path.basename(f) not in os.listdir(os.path.dirname(f)):
            self.send_response(404); self.send_header('Content-Length','0'); self.end_headers(); return None
        n=os.path.getsize(f); fh=open(f,'rb'); r=self.headers.get('Range'); m=r and re.match(r'bytes=(\d*)-(\d*)$',r)
        ct=self.guess_type(f)
        if ct.startswith('text/') or ct.endswith('javascript'): ct+='; charset=utf-8'
        if m and (m[1] or m[2]):
            a=int(m[1]) if m[1] else max(0,n-int(m[2])); b=min(int(m[2]),n-1) if m[1] and m[2] else n-1
            if a>=n: self.send_response(416); self.send_header('Content-Range',f'bytes */{n}'); self.send_header('Content-Length','0'); self.end_headers(); fh.close(); return None
            fh.seek(a); self.left=b-a+1; self.send_response(206); self.send_header('Content-Range',f'bytes {a}-{b}/{n}')
        else: self.left=n; self.send_response(200)
        self.send_header('Content-Type',ct); self.send_header('Content-Length',str(self.left)); self.send_header('Accept-Ranges','bytes'); self.send_header('Cache-Control',os.environ.get('KESH','no-store')); self.end_headers()
        return fh
    def copyfile(self,src,dst):
        left=self.left
        try:
            while left>0:
                b=src.read(min(65536,left))
                if not b: break
                dst.write(b); left-=len(b)
        except (ConnectionError,OSError): pass
class S(socketserver.ThreadingMixIn,http.server.HTTPServer):
    daemon_threads=True; allow_reuse_address=False; request_queue_size=256
    def handle_error(self,*a): pass
def start(root,port=0):
    H.root=os.path.abspath(root); s=S(('127.0.0.1',port),H)
    import threading; threading.Thread(target=s.serve_forever,daemon=True).start(); return s,s.server_address[1]
if __name__=='__main__':
    H.root=os.path.abspath(sys.argv[2]); s=S(('127.0.0.1',int(sys.argv[1])),H); print(f'http://localhost:{sys.argv[1]}{BASE}',flush=True); s.serve_forever()
