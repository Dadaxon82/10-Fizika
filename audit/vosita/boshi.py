# Bo'lim boshlanganda sahifani nima band qiladi: bitta sahifa, boshqa yuklamasiz
from umumiy import *
import sys,json
KUZ="""()=>{window.__F=[];new PerformanceObserver(l=>{for(const e of l.getEntries())window.__F.push({t:e.startTime,dur:e.duration,blok:e.blockingDuration,render:e.renderStart?e.startTime+e.duration-e.renderStart:0,s:(e.scripts||[]).map(s=>({d:Math.round(s.duration),kim:(s.sourceURL||'').split('/').slice(-2).join('/')+' '+(s.sourceFunctionName||'')+' '+s.invokerType+' '+(s.invoker||'').slice(0,80),oyna:s.windowAttribution}))})}).observe({type:'long-animation-frame',buffered:true});
window.__P=[];F10B.ovoz.addEventListener('playing',()=>window.__P.push({t:performance.now(),ct:F10B.ovoz.currentTime}),{capture:true})}"""
async def bir(br,port,l,n,w,h,mob,fayl=None):
    c=await ctx(br,w,h) if not mob else await ctx(br,390,844); p=await c.new_page(); await p.goto(url(port,l),wait_until='load'); await p.wait_for_function('window.F10B'); await p.wait_for_timeout(1500)
    await p.locator('.voice-btn').click(); await hol(p,'ijro'); await p.locator('.bayon [data-b=asosiy]').click(); await p.evaluate(KUZ)
    t0=await p.evaluate('performance.now()'); await p.locator('[data-s=bolim]').select_option(str(n)); t1=await p.evaluate('performance.now()'); await p.locator('.bayon [data-b=asosiy]').click()
    await p.wait_for_function('window.__P.length>0',timeout=20000); await p.wait_for_timeout(2500)
    P=await p.evaluate('window.__P[0]'); F=await p.evaluate('window.__F'); await c.close(); return dict(t0=t0,t1=t1,P=P,F=[f for f in F if f['dur']>150 and f['t']+f['dur']>t0])
async def main():
    l,ns=sys.argv[1],[int(x) for x in sys.argv[2].split(',')]; mob=len(sys.argv)>3; s,port=server.start(ROOT)
    async with async_playwright() as pw:
        br=await launch(pw); await isit(br,port)
        for n in ns:
            r=await bir(br,port,l,n,1366,768,mob); print(l,'bolim',n,'| tanlashdan bosishgacha %d ms | bosishdan «playing»gacha %d ms | o‘sha paytda ovoz vaqti %.2f s'%(r['t1']-r['t0'],r['P']['t']-r['t1'],r['P']['ct']))
            for f in r['F']: print('     uzun kadr %+d ms, davomi %d ms, chizish %d ms'%(f['t']-r['t0'],f['dur'],f['render']),f['s'][:4])
        await br.close()
asyncio.run(main())
