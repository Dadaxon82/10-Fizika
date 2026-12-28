# 3D laboratoriya birinchi ochilganda sahifa qancha band bo'ladi: asl va yangi nusxa, ovozsiz, faqat o'sha joyga siljitib
from umumiy import *
import os
async def bir(br,port,l,asl):
    c=await ctx(br); p=await c.new_page()
    if asl:
        async def almash(route):
            f=route.request.url.split('/10-Fizika/')[-1].split('?')[0]
            await (route.fulfill(path='asl/'+f) if os.path.isfile('asl/'+f) else route.continue_())
        await p.route('**/10-Fizika/**',almash)
    await p.goto(url(port,l),wait_until='load'); await p.wait_for_timeout(1500); bor=await p.evaluate('!!window.F10B')
    await p.evaluate("()=>{window.__F=[];new PerformanceObserver(l=>{for(const e of l.getEntries())window.__F.push([Math.round(e.duration),(e.scripts||[]).map(s=>(s.sourceURL||'').split('/').pop()).join()])}).observe({type:'long-animation-frame'});const f=document.querySelector('.lab-wrap iframe');scrollTo({top:f.getBoundingClientRect().top+scrollY-200,behavior:'instant'})}")
    await p.wait_for_timeout(4500); F=await p.evaluate('window.__F'); await c.close(); return bor,F
async def main():
    s,port=server.start(ROOT)
    async with async_playwright() as pw:
        br=await launch(pw)
        for l in('uz','ru','en'):
            for asl in(True,False):
                b,F=await bir(br,port,l,asl); U=[f for f in F if f[0]>150]; print(l,'ASL ' if asl else 'YANGI','pleyer',b,'| uzun kadrlar',U,'| jami',sum(f[0] for f in U),'ms')
        await br.close()
asyncio.run(main())
