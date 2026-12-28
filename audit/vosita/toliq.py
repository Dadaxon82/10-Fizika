# To'liq ijro, 1x tezlik: har bir bo'lak tartib bilan faollashadimi, bo'limlar o'zi almashadimi, oxirgi holat to'g'rimi
# Har bir til 3 qismga bo'lingan (bo'limlar 0-5, 6-12, 13-18); qism oxirida keyingi qismning birinchi bo'lagigacha kutiladi, ya'ni hamma o'tishlar qamraladi
from umumiy import *
import sys,json,time
QISM=[(0,6),(6,13),(13,19)]
KUZ="""()=>{const L=window.__L=[];let k='';const t0=performance.now();F10B.ovoz.addEventListener('ended',()=>L.push({t:performance.now()-t0,ev:'ended',src:F10B.ovoz.src.split('/').pop(),ct:F10B.ovoz.currentTime,dur:F10B.ovoz.duration}),{capture:true});F10B.ovoz.addEventListener('playing',()=>L.push({t:performance.now()-t0,ev:'playing',src:F10B.ovoz.src.split('/').pop(),ct:F10B.ovoz.currentTime}));
setInterval(()=>{const h=F10B.holat(),q=h.h+'|'+h.bolim+'|'+h.seg;if(q===k)return;k=q;const r={t:performance.now()-t0,h:h.h,bolim:h.bolim,seg:h.seg,ct:F10B.ovoz.currentTime,bel:[...new Set([...document.querySelectorAll('.reading')].map(e=>e.dataset.ov))],src:F10B.ovoz.src.split('/').pop(),rate:F10B.ovoz.playbackRate};L.push(r);if(h.seg)setTimeout(()=>{const e=[...document.querySelectorAll('.reading')].filter(x=>x.getClientRects().length)[0];if(!e){r.kor=null;return}const b=e.getBoundingClientRect(),T=document.querySelector('.site-header').getBoundingClientRect().bottom,Q=document.querySelector('.bayon').getBoundingClientRect().top;r.kor=b.top>=T-2&&b.top<Q-20;r.toliq=b.top>=T-2&&b.bottom<=Q+2},1300)},40)}"""
async def bir(br,port,l,k):
    a,b=QISM[k]; c=await ctx(br); p=await c.new_page(); log=watch(p); await p.goto(url(port,l),wait_until='load'); await p.wait_for_function('window.F10B'); await p.evaluate(KUZ); t0=time.time()
    if a: await p.locator('.voice-btn').click(); await hol(p,'ijro'); await p.locator('.bayon [data-b=asosiy]').click(); await p.locator('[data-s=bolim]').select_option(str(a)); await p.evaluate('window.__L.length=0'); await p.locator('.bayon [data-b=asosiy]').click()
    else: await p.locator('.voice-btn').click()
    oxir="F10B.holat().h==='tugadi'" if b==19 else f"F10B.holat().i==={b}&&F10B.holat().h==='ijro'&&!!F10B.holat().seg"
    try: await p.wait_for_function(oxir,timeout=11*60000,polling=300); ok=True
    except Exception as e: ok=repr(e)[:200]
    await p.wait_for_timeout(1700); L=await p.evaluate('window.__L'); M=await p.evaluate("F10_OVOZ.filter(x=>x.tur==='bayon').map(x=>({bolim:x.bolim,src:x.src.split('/').pop(),fayl:x.fayl,t:x.t}))"); x=await p.evaluate("document.querySelector('.bayon .hol').textContent"); await c.close()
    return dict(til=l,qism=k,tugadi=ok,sek=round(time.time()-t0,1),log=L,manifest=M,xabar=x,xato={k:v for k,v in log.items() if v and k!='failed'})
async def main():
    tl=sys.argv[1].split(','); s,port=server.start(ROOT)
    async with async_playwright() as pw:
        br=await launch(pw); R=await gather(9,[bir(br,port,l,k) for l in tl for k in range(3)]); v=br.version; await br.close()
    json.dump({'brauzer':'Microsoft Edge '+v,'natija':[r if isinstance(r,dict) else repr(r)[:500] for r in R]},open(f'natija/toliq-{"-".join(tl)}.json','w',encoding='utf-8'),ensure_ascii=False,indent=1); print('tugadi',[r['tugadi'] if isinstance(r,dict) else repr(r)[:200] for r in R])
if __name__=='__main__': asyncio.run(main())
