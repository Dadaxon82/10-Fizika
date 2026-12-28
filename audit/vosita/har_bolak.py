# Har bir bo'lak (117 x til): faollashish, faol belgi va uning ekrandaligi, Pauza (vaqt to'xtadi), Davom ettirish (o'sdi). Har bir fayl: Boshidan tinglash.
# python har_bolak.py <kenglik> <balandlik>
from umumiy import *
import sys,json,time
W,HH=int(sys.argv[1]),int(sys.argv[2]); QISM=[range(0,7),range(7,19)]
async def bir(br,port,l,k):
    c=await ctx(br,W,HH); p=await c.new_page(); log=watch(p); await p.goto(url(port,l),wait_until='load'); await p.wait_for_function('window.F10B'); B=await p.evaluate("F10_OVOZ.filter(x=>x.tur==='bayon').sort((a,b)=>a.tartib-b.tartib).map(x=>({b:x.bolim,t:Object.entries(x.t)}))"); O=[]; F=[]
    await p.locator('.voice-btn').click(); await hol(p,'ijro'); m=p.locator('.bayon [data-b=asosiy]')
    for i in QISM[k]:
        await p.locator('[data-s=bolim]').select_option(str(i)); await p.wait_for_function(f"F10B.holat().i==={i}&&F10B.holat().h==='ijro'",timeout=12000)
        for key,(a,d) in B[i]['t']:
            r={'til':l,'bolim':B[i]['b'],'seg':key}
            try:
                await p.evaluate(f'F10B.ovoz.currentTime={a}+.12'); await p.wait_for_function(f"F10B.holat().seg==={key!r}&&F10B.holat().h==='ijro'",timeout=6000,polling=30); t0=await p.evaluate('F10B.ovoz.currentTime')
                await m.click(); await p.wait_for_function("F10B.holat().h==='pauza'&&F10B.ovoz.paused",timeout=4000,polling=20); t1=await p.evaluate('F10B.ovoz.currentTime'); await p.wait_for_timeout(260); t2=await p.evaluate('F10B.ovoz.currentTime'); r['pauza']=round(t2-t1,3)
                k0=await p.evaluate("(async()=>{const f=()=>{const s=F10B.holat().seg,e=[...document.querySelectorAll('.reading')],v=e.filter(x=>x.getClientRects().length)[0];const T=document.querySelector('.site-header').getBoundingClientRect().bottom,Q=document.querySelector('.bayon').getBoundingClientRect().top;if(!v)return {mos:false};const b=v.getBoundingClientRect(),o=Math.min(b.bottom,Q)-Math.max(b.top,T);return {mos:e.length>0&&e.every(x=>x.dataset.ov===s),soni:e.length,korindi:Math.round(100*Math.max(0,o)/Math.min(b.height,Q-T)),tepa:Math.round(b.top-T),balandlik:Math.round(b.height),oyna:Math.round(Q-T)}};const t=performance.now();let r=f();while(!(r.korindi>=100)&&performance.now()-t<1500){await new Promise(q=>setTimeout(q,40));r=f()}r.korinish_ms=Math.round(performance.now()-t);return r})()"); r.update(k0)
                await m.click(); await p.wait_for_function(f"F10B.holat().h==='ijro'&&F10B.ovoz.currentTime>={t2}+.1",timeout=5000,polling=20); r['davom']=round(await p.evaluate('F10B.ovoz.currentTime')-t2,3); r['ok']=abs(r['pauza'])<.005 and r['davom']>=.1 and r['mos'] and r['korindi']>=60
            except Exception as e: r['ok']=False; r['istisno']=repr(e)[:260]
            O.append(r)
        await p.locator('.bayon [data-b=bosh]').click(); await p.wait_for_timeout(60); x=await p.evaluate(H); y={'til':l,'bolim':B[i]['b'],'boshidan':round(x['t'],2)}
        try: await p.wait_for_function(f"F10B.holat().h==='ijro'&&F10B.holat().i==={i}&&F10B.ovoz.currentTime>.3&&F10B.ovoz.currentTime<2.5",timeout=5000,polling=20); y['ok']=x['t']<.6 and (await p.evaluate(H))['seg']==B[i]['t'][0][0]
        except Exception as e: y['ok']=False; y['istisno']=repr(e)[:200]
        F.append(y)
    await c.close(); return dict(bolak=O,fayl=F,xato={k:v for k,v in log.items() if v and k!='failed'})
async def main():
    t=time.time(); s,port=server.start(ROOT)
    async with async_playwright() as pw:
        br=await launch(pw); await isit(br,port); R=await gather(6,[bir(br,port,l,k) for k in range(2) for l in PRE]); await br.close()
    X=[r for r in R if isinstance(r,Exception)]; print('istisno',[repr(x)[:300] for x in X]); R=[r for r in R if not isinstance(r,Exception)]; B=[b for r in R for b in r['bolak']]; F=[f for r in R for f in r['fayl']]
    print(f'{W}x{HH}','bo‘laklar',sum(b['ok'] for b in B),'/',len(B),'| fayllar (boshidan)',sum(f['ok'] for f in F),'/',len(F),'| konsol',[r['xato'] for r in R if r['xato']],round(time.time()-t),'s'); [print('  ',b) for b in B if not b['ok']][:1]; [print('  ',f) for f in F if not f['ok']]
    print('  eng kam ko‘ringan:',sorted((b.get('korindi',0),b['til'],b['seg'],b.get('balandlik'),b.get('oyna')) for b in B)[:5]); json.dump({'bolak':B,'fayl':F},open(f'natija/har-bolak-{W}.json','w',encoding='utf-8'),ensure_ascii=False)
if __name__=='__main__': asyncio.run(main())
