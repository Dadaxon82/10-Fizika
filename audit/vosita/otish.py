# Bo'limdan bo'limga o'tish: ended -> playing oralig'i, oldingi fayl oxirigacha o'qilgani, belgi va ro'yxat yangilangani.  python otish.py tinch | sekin
from umumiy import *
import sys,json,time
REJIM=sys.argv[1]
KUZ="""()=>{window.__O=[];const a=F10B.ovoz;a.addEventListener('ended',()=>__O.push(['ended',performance.now(),a.src.split('/').pop().split('?')[0],a.currentTime,a.duration]),{capture:true});a.addEventListener('playing',()=>__O.push(['playing',performance.now(),a.src.split('/').pop().split('?')[0],a.currentTime]),{capture:true})}"""
async def bir(br,port,l):
    c=await ctx(br); p=await c.new_page()
    await p.goto(url(port,l),wait_until='load'); await p.wait_for_function('window.F10B'); await p.evaluate(KUZ); n=await p.evaluate("F10_OVOZ.filter(x=>x.tur==='bayon').length"); O=[]
    if REJIM=='sekin':
        cd=await c.new_cdp_session(p); await cd.send('Network.enable'); await cd.send('Network.emulateNetworkConditions',{'offline':False,'latency':200,'downloadThroughput':1.5e6/8,'uploadThroughput':0.75e6/8})
    await p.locator('.voice-btn').click(); await hol(p,'ijro',40000); qator=range(n-1) if REJIM=='tinch' else (0,3,12); oldin=1.0 if REJIM=='tinch' else 14.0
    for i in qator:
        await p.locator('[data-s=bolim]').select_option(str(i)); await p.wait_for_function(f"F10B.holat().i==={i}&&F10B.holat().h==='ijro'",timeout=40000); t0=time.time()
        if REJIM=='sekin': await p.wait_for_function("F10B.ovoz.buffered.length&&F10B.ovoz.buffered.end(F10B.ovoz.buffered.length-1)>F10B.ovoz.duration-.5",timeout=40000)
        await p.evaluate(f'__O.length=0;F10B.ovoz.currentTime=F10B.ovoz.duration-{oldin}'); await p.wait_for_function(f"F10B.holat().i==={i+1}&&F10B.holat().h==='ijro'&&__O.some(x=>x[0]==='playing'&&__O.some(y=>y[0]==='ended'&&y[1]<x[1]))",timeout=60000); await p.wait_for_timeout(250)
        r=await p.evaluate("(()=>{const e=__O.find(x=>x[0]==='ended'),q=__O.find(x=>x[0]==='playing'&&x[1]>e[1]),R=F10_OVOZ.filter(x=>x.tur==='bayon').sort((a,b)=>a.tartib-b.tartib),i=F10B.holat().i;return {til:document.documentElement.lang.slice(0,2),dan:e[2],ga:q[2],oxirigacha:+(e[4]-e[3]).toFixed(3),oraliq_ms:Math.round(q[1]-e[1]),togri:q[2]===R[i].src.split('/').pop()&&e[2]===R[i-1].src.split('/').pop(),belgi:F10B.holat().seg===Object.keys(R[i].t)[0]&&[...document.querySelectorAll('.reading')].every(x=>x.dataset.ov===F10B.holat().seg),royxat:document.querySelector('[data-s=bolim]').value===String(i)}})()"); O.append(r)
    await c.close(); return O
async def main():
    t=time.time(); s,port=server.start(ROOT)
    async with async_playwright() as pw:
        br=await launch(pw); await isit(br,port); R=await gather(3,[bir(br,port,l) for l in PRE]); await br.close()
    O=[]
    for l,r in zip(PRE,R):
        if isinstance(r,Exception): print('XATO',l,repr(r)[:500]); continue
        O+=r; g=[x['oraliq_ms'] for x in r]; b=[x for x in r if not(x['togri'] and x['belgi'] and x['royxat'] and x['oxirigacha']<=.06)]; print('PASS' if not b else 'FAIL',REJIM,l,len(r),'o‘tish; oraliq ms: min',min(g),'o‘rtacha',round(sum(g)/len(g)),'max',max(g),'| oxirigacha farq max',max(x['oxirigacha'] for x in r),b[:3])
    json.dump(O,open(f'natija/otish-{REJIM}.json','w',encoding='utf-8'),ensure_ascii=False,indent=1); print(round(time.time()-t),'s')
asyncio.run(main())
