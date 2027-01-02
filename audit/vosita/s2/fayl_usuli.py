# Sahifalarni server'siz, fayl sifatida ochish (index.html ni ikki marta bosish).  python -m s2.fayl_usuli
ILDIZ=__import__('os').environ.get('F10_ILDIZ') or __import__('os').path.abspath(__file__+'/../../../..').replace('\\','/')   # loyiha papkasi
VOSITA=__import__('os').path.abspath(__file__+'/../..').replace('\\','/')
import asyncio,json,time
from bt import *
B=('file:///'+ILDIZ.lstrip('/')+'/')
async def bir(br,f,ish):
    c=await ctx(br); p=await c.new_page(); log=watch(p); r={'sahifa':f}; t=time.time()
    try: await p.goto(B+f,wait_until='load',timeout=45000); r['natija']=await ish(p)
    except Exception as e: r['XATO']=repr(e)[:300]
    r['log']={k:v[:3] for k,v in log.items() if v}; r['s']=round(time.time()-t,1); await c.close(); return r
async def dars(p):
    await p.wait_for_function("()=>window.F10B",timeout=9000); await p.locator('.voice-btn').first.click(timeout=8000); await p.wait_for_function("()=>__media.some(m=>m.ev.some(e=>e[0]==='playing'))",timeout=12000); a=await p.evaluate("()=>F10B.ovoz.currentTime"); await p.wait_for_timeout(1200); b=await p.evaluate("()=>F10B.ovoz.currentTime")
    await p.evaluate("()=>document.querySelector('.lab-wrap')?.scrollIntoView({block:'center',behavior:'instant'})"); await p.wait_for_timeout(2500); h=await p.query_selector('.lab-wrap iframe'); f=await h.content_frame() if h else None
    lb=await f.evaluate("()=>[!!window.F10LAB,document.querySelector('#yuk')?.hidden,document.querySelector('#yuk')?.textContent,!!document.querySelector('#sahna canvas')]") if f else None
    return {'bayon s':[round(a,2),round(b,2)],'lab':lb,'formula':await p.evaluate("()=>document.querySelectorAll('.katex').length")}
async def daftar(p):
    await p.wait_for_function('()=>window.F10M&&F10M.K.length',timeout=15000); r={}
    await p.locator('.mk [data-o=tingla]').first.click(timeout=8000); await p.wait_for_timeout(3500); r['ovoz']=await p.evaluate("()=>[F10M.ovoz.dvigatel,F10M.ovoz.faol,F10M.ovoz.vaqt,__media.map(m=>[m.el.src.slice(0,30),m.el.currentTime,m.ev.map(e=>e[0]).join()])]"); r['3D']=await p.evaluate("async()=>F10M.K[0].och()"); return r
async def labor(p):
    await p.wait_for_function("()=>window.F10LAB",timeout=15000); await p.wait_for_timeout(2500); r={'3D':await p.evaluate("()=>[document.querySelector('#yuk').hidden,document.querySelector('#yuk').textContent,!!document.querySelector('#sahna canvas')]")}
    await p.click('#d-play'); await p.wait_for_timeout(3500); r['namoyish']=await p.evaluate("()=>[document.querySelector('#d-play').textContent,document.querySelector('#d-dv').textContent,__media.map(m=>[m.el.currentTime,m.ev.map(e=>e[0]).join()])]"); return r
async def boshqa(p): await p.wait_for_timeout(400); return await p.evaluate("()=>[document.querySelector('h1').textContent.slice(0,40),document.styleSheets.length,[...document.images].filter(i=>i.complete&&!i.naturalWidth).length]")
async def main():
    async with async_playwright() as pw:
        br=await launch(pw); Z=await asyncio.gather(*[bir(br,f,i) for f,i in(('mavzu-7-3.html',dars),('ru-mavzu-1-1.html',dars),('en-mashq-7-3.html',daftar),('lab-7-3.html',labor),('lab-1-1.html',labor),('index.html',boshqa),('natijalarim.html',boshqa))]); await br.close()
    json.dump(Z,open('s2/natija/fayl_usuli.json','w',encoding='utf-8'),ensure_ascii=False,indent=0)
    for z in Z: print(json.dumps(z,ensure_ascii=False)[:1100]); print()
asyncio.run(main())
