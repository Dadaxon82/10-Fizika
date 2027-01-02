# 3D (WebGL) ochilmaydigan qurilma: har bir mashq/masala sahifasida xabar chiqishi, shartni tinglash, pauza, davom ettirish va to'xtatish; laboratoriya va bayonda xabar, namoyish ovozi va pauza.
# python -m s2.webglsiz <nom> [til…] [mavzu…]   PAR, CHEGARA, ILDIZ
ILDIZ=__import__('os').environ.get('F10_ILDIZ') or __import__('os').path.abspath(__file__+'/../../../..').replace('\\','/')   # loyiha papkasi
VOSITA=__import__('os').path.abspath(__file__+'/../..').replace('\\','/')
import asyncio,json,os,sys,time
from umumiy import *
from s2.ovoz_farq import T
R=os.environ.get('ILDIZ',ROOT); KUT=('THREE.WebGLRenderer: A WebGL context could not be created','THREE.WebGLRenderer: Error creating WebGL context')
async def one(br,port,pg,t,l):
    t0=time.time(); c=await ctx(br); p=await c.new_page(); p.set_default_timeout(30000); log=watch(p); r={'mavzu':t,'sahifa':pg,'til':l,'xato':[]}; X=lambda *a:r['xato'].append(list(a))
    if os.environ.get('ESKI_JS'): await p.route('**/js/masala.js*',lambda q:q.fulfill(path=os.environ['ESKI_JS'],content_type='text/javascript'))      # tuzatishdan oldingi holat
    try:
        await p.goto(url(port,l,f'{pg}-{t}'),wait_until='load'); r['gl']=await p.evaluate("!!document.createElement('canvas').getContext('webgl2')")
        if r['gl']: X('webgl yoqiq')
        if pg=='lab':
            await p.wait_for_function("()=>{const e=document.querySelector('#yuk'),o=document.querySelector('#ogoh');return e&&(!e.hidden&&!/…|\\.\\.\\./.test(e.textContent)&&e.textContent.trim().length>20)||o&&!o.hidden&&o.textContent.trim().length>20}",timeout=30000)
            r['xabar']=await p.evaluate("()=>{const e=document.querySelector('#yuk'),o=document.querySelector('#ogoh');return (!e.hidden?e:o).textContent.trim().slice(0,160)}"); b=p.locator('#d-play'); V="()=>{const m=__media.map(m=>m.el),j=m.find(e=>!e.paused);return [j?j.currentTime:Math.max(0,...m.map(e=>e.currentTime)),!!j]}"
        else:
            await p.wait_for_function('window.F10M'); b=p.locator('.mk').first.locator('[data-o=tingla]'); V="()=>[F10M.ovoz.vaqt,__media.some(m=>!m.el.paused)]"
        n0=(await b.inner_text()).strip(); await b.click(); await p.wait_for_function("()=>__media.some(m=>!m.el.paused&&m.ev.some(e=>e[0]==='playing'))"); a=await p.evaluate(V); await p.wait_for_function(f"v=>({V})()[0]>v+.15",arg=a[0]); n1=(await b.inner_text()).strip()
        await b.click(); await p.wait_for_timeout(60); a=await p.evaluate(V); await p.wait_for_timeout(250); z=await p.evaluate(V); n2=(await b.inner_text()).strip()
        if z[1] or abs(z[0]-a[0])>1e-6 or n2==n1: X('pauza',a,z,n1,n2)
        await b.click(); await p.wait_for_function(f"v=>{{const z=({V})();return z[1]&&z[0]>v+.1}}",arg=z[0]); y=await p.evaluate(V); n3=(await b.inner_text()).strip()
        if y[0]>z[0]+4 or n3!=n1: X('davom',z,y,n3)
        s=p.locator('#d-stop' if pg=='lab' else '.mk >> nth=0 >> [data-o=toxta]'); await s.click(); await p.wait_for_timeout(120); z=await p.evaluate(V)
        if z[1] or (await b.inner_text()).strip()!=n0: X('to‘xtatish',z)
        if pg!='lab': r['xabar']=(await p.locator('.mk').first.locator('.dvg').inner_text()).strip()
    except Exception as e: X('SINOV',repr(e)[:300])
    k=[x for x in log['console'] if not x.startswith(KUT)]+log['pageerror']+log['bad']
    if k: X('konsol',k[:3])
    r['s']=round(time.time()-t0,1); await c.close(); return r
async def main(nom,LL,TT,PP):
    f=f's2/natija/webglsiz-{nom}.jsonl'; bor=set()
    if os.path.exists(f): bor={(o['mavzu'],o['sahifa'],o['til']) for o in map(json.loads,open(f,encoding='utf-8'))}
    J=[(pg,t,l) for t in TT for pg in PP for l in LL if (t,pg,l) not in bor]; s,port=server.start(R); t0=time.time(); ch=float(os.environ.get('CHEGARA','540')); q=[0]
    async with async_playwright() as pw:
        br=await pw.chromium.launch(channel='msedge',headless=True,args=['--disable-3d-apis']); v=br.version; sem=asyncio.Semaphore(int(os.environ.get('PAR','4')))
        async def ish(j):
            async with sem:
                if time.time()-t0>ch: q[0]+=1; return
                r=await one(br,port,*j); r['brauzer']=v; open(f,'a',encoding='utf-8').write(json.dumps(r,ensure_ascii=False)+'\n')
        await asyncio.gather(*[ish(j) for j in J]); await br.close()
    O=[json.loads(x) for x in open(f,encoding='utf-8')]; print('sahifa',len(O),'xatoli',sum(bool(o['xato']) for o in O),'o‘rtacha s',round(sum(o['s'] for o in O)/max(1,len(O)),1),'qolgan',q[0],round(time.time()-t0),'s')
    for o in [o for o in O if o['xato']][:12]: print(' ',o['mavzu'],o['sahifa'],o['til'],str(o['xato'])[:400])
if __name__=='__main__':
    a=sys.argv[1:]; P=[x for x in a[1:] if x in('lab','mashq','masala')] or ['lab','mashq','masala']; asyncio.run(main(a[0],[x for x in a[1:] if x in PRE] or list(PRE),[x for x in a[1:] if x in T] or T,P))
