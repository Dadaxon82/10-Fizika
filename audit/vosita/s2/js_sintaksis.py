# Loyihadagi hamma .js fayl va HTML ichidagi skriptlar sintaksisi: Edge'da (V8) o'qib, bajarmasdan tahlil qilinadi.  python -m s2.js_sintaksis <nom>
ILDIZ=__import__('os').environ.get('F10_ILDIZ') or __import__('os').path.abspath(__file__+'/../../../..').replace('\\','/')   # loyiha papkasi
VOSITA=__import__('os').path.abspath(__file__+'/../..').replace('\\','/')
import asyncio,glob,json,os,re,sys,time
import server,bt
from playwright.async_api import async_playwright
R=(ILDIZ+'/')
async def main(nom):
    srv,port=server.start(R[:-1]); t0=time.time(); F=[f.replace('\\','/')[len(R):] for f in glob.glob(R+'**/*.js',recursive=True) if not f.replace('\\','/')[len(R):].startswith(('audit/','graphify-out/'))]; X=[]; n=0; mod=set(); I=[]
    for h in glob.glob(R+'*.html'):
        s=open(h,encoding='utf-8').read(); b=os.path.basename(h)
        for m in re.finditer(r'<script\b([^>]*)>(.*?)</script>',s,re.S):
            a=m[1]; src=re.search(r'src="([^"?#]+)',a)
            if src:
                if 'type="module"' in a: mod.add(src[1])
            elif m[2].strip(): I.append((b,'json' if 'json' in a else 'module' if 'type="module"' in a else 'js',m[2]))
    async with async_playwright() as pw:
        br=await bt.launch(pw); c=await bt.ctx(br,800,600); p=await c.new_page(); await p.goto(f'http://127.0.0.1:{port}/10-Fizika/index.html',wait_until='load'); ver=br.version
        KOD="""async([F,mod])=>{const X=[];for(const f of F){const s=await(await fetch('/10-Fizika/'+f)).text();try{mod.includes(f)?await modul(s):new Function(s)}catch(e){X.push([f,String(e).slice(0,160)])}}return X;
          async function modul(s){new Function('return async()=>{'+s.replace(/\\bimport\\s*[^;]*?from\\s*['"][^'"]*['"];?/g,'').replace(/\\bexport\\s*\\{[^}]*\\};?/g,'').replace(/\\bexport\\s+(default\\s+)?/g,'')+'}')}}"""
        for i in range(0,len(F),60): X+=await p.evaluate(KOD,[F[i:i+60],sorted(mod)])
        U={}
        for b,t,s in I: U.setdefault((t,s),[]).append(b)
        for (t,s),B in U.items():
            if t=='json':
                try: json.loads(s)
                except Exception as e: X.append([B[0]+f' (+{len(B)-1}) ichki json',str(e)[:160]])
            else:
                e=await p.evaluate("""s=>{try{new Function(s);return null}catch(e){return String(e).slice(0,160)}}""",s)
                if e: X.append([B[0]+f' (+{len(B)-1}) ichki skript',e])
        await br.close()
    o=dict(brauzer=ver,fayl=len(F),modul=sorted(mod),ichki_skript=len(I),ichki_turli=len(U),xato=X); json.dump(o,open(f's2/natija/sintaksis-{nom}.json','w',encoding='utf-8'),ensure_ascii=False,indent=1); print({k:(v if k!='xato' else len(v)) for k,v in o.items()},X[:5],round(time.time()-t0),'s')
asyncio.run(main(sys.argv[1]))
