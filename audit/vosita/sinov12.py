from umumiy import *
async def one(br,port,l,w,h,th):
    N=NOM[l]; r={'til':l,'olcham':f'{w}x{h}','rejim':th,'tekshiruv':{}}; T=r['tekshiruv']; ok=lambda k,v,**d: T.__setitem__(k,dict(ok=bool(v),**d))
    c=await ctx(br,w,h,th); p=await c.new_page(); log=watch(p); mp3=[]; p.on('request',lambda q: mp3.append(q.url.split('/10-Fizika/')[-1]) if '.mp3' in q.url else None)
    await p.goto(url(port,l),wait_until='load'); await p.wait_for_timeout(900)
    y=await yorliq(p); ok('ochilishda jim',not mp3 and await p.evaluate("F10B.holat().h==='kutish'&&F10B.ovoz.paused&&document.querySelector('.bayon').hidden"),mp3=mp3[:]); ok('nom: Ijro',y[0]==N['nom']+': '+N['ijro'],matn=y[0])
    bos=(lambda s:p.locator(s).tap()) if w<768 else (lambda s:p.locator(s).click())
    await bos('.voice-btn'); await hol(p,'ijro'); o=await osish(p); ev=await p.evaluate("__media.flatMap(m=>m.ev.map(e=>e[0]))"); ok('Ijro',o>.4 and 'playing' in ev,osish=o); y=await yorliq(p); ok('nom: Pauza',y[0].endswith(': '+N['pauza']) and y[1]==y[2]==N['pauza'],matn=y)
    await bos('.bayon .main'); await hol(p,'pauza'); await p.wait_for_timeout(120); o=await osish(p); y=await yorliq(p); ok('Pauza',o==0 and await p.evaluate('F10B.ovoz.paused'),osish=o); ok('nom: Davom ettirish',y[0].endswith(': '+N['davom']) and y[1]==N['davom'],matn=y)
    t0=await p.evaluate('F10B.ovoz.currentTime'); await bos('.bayon .main'); await hol(p,'ijro'); o=await osish(p); t1=await p.evaluate('F10B.ovoz.currentTime'); ok('Davom ettirish',o>.4 and t1>t0,joyidan=round(t0,2),osish=o)
    await p.evaluate('F10B.ovoz.currentTime=30'); await p.wait_for_function('F10B.holat().seg==="b1.1-kirish-3"',timeout=5000); await bos('[data-b=bosh]'); await p.wait_for_timeout(250); t=await p.evaluate(H); o=await osish(p); ok('Boshidan tinglash',t['t']<.8 and t['seg']=='b1.1-kirish-0' and o>.4,t=round(t['t'],2),seg=t['seg'],osish=o)
    a=await p.evaluate("['old','key','bosh','yop'].map(k=>document.querySelector(`.bayon [data-b=${k}]`).getAttribute('aria-label'))"); ok('tugma nomlari',a==[N['old'],N['key'],N['bosh'],N['yop']],nomlar=a)
    await p.locator('[data-s=bolim]').select_option('4'); await p.wait_for_function("F10B.holat().bolim==='proyeksiya'&&F10B.holat().h==='ijro'",timeout=15000); t=await p.evaluate(H); o=await osish(p); ok('Bo‘lim tanlash',t['seg']=='b1.1-proyeksiya-0' and o>.4,seg=t['seg'],osish=o)
    await p.evaluate("F10B.ovoz.currentTime=F10_OVOZ.find(x=>x.bolim==='proyeksiya').t['b1.1-proyeksiya-3'][0]+.1"); await p.wait_for_function('F10B.holat().seg==="b1.1-proyeksiya-3"',timeout=5000); await p.wait_for_timeout(1300)
    k=await p.evaluate(KOR); ok('Faol bo‘lim belgisi va ko‘rinishi',k['mos'] and k['korinadi'] and k['seg']=='b1.1-proyeksiya-3',**k); f=f'natija/skrin/{l}-{w}x{h}-{th}.png'; await p.screenshot(path=f); r['skrinshot']=f
    await bos('[data-b=key]'); await p.wait_for_function("F10B.holat().bolim==='xarita'&&F10B.holat().h==='ijro'",timeout=15000); await bos('[data-b=old]'); await p.wait_for_function("F10B.holat().bolim==='proyeksiya'&&F10B.holat().h==='ijro'",timeout=15000); ok('Keyingi/oldingi bo‘lim',await p.evaluate("document.querySelector('[data-s=bolim]').selectedOptions[0].textContent===F10_OVOZ.find(x=>x.bolim==='proyeksiya').nomi"))
    await p.locator('[data-s=tezlik]').select_option('1.5'); o=await osish(p,1000); ok('Tezlik 1,5×',await p.evaluate('F10B.ovoz.playbackRate===1.5') and o>1.2,osish=o); await p.locator('[data-s=tezlik]').select_option('1')
    ok('gorizontal ortiqcha 0',await p.evaluate('document.documentElement.scrollWidth<=innerWidth')); q=await p.evaluate("[...document.querySelectorAll('.bayon button,.bayon select')].map(x=>{const r=x.getBoundingClientRect();return [Math.round(r.width),Math.round(r.height),r.left>=0&&r.right<=innerWidth&&r.bottom<=innerHeight]})"); ok('pleyer tugmalari ekranda, kamida 36 px',all(x[2] and x[0]>=36 and x[1]>=36 for x in q),olcham=q)
    await bos('[data-b=yop]'); await p.wait_for_timeout(200); ok('Yopish',await p.evaluate("F10B.ovoz.paused&&document.querySelector('.bayon').hidden&&!document.querySelector('.reading')&&F10B.holat().h==='kutish'"))
    ok('konsol va tarmoq xatosiz',not(log['console'] or log['pageerror'] or log['bad'] or [x for x in log['failed'] if '.mp3' not in x]),**log); r['katex']=await p.evaluate("[document.querySelectorAll('.katex').length,document.querySelectorAll('.katex-error').length]"); r['brauzer']='Microsoft Edge '+br.version+(' (mobil emulyatsiya, sensorli)' if w<768 else ' (desktop)'); await c.close(); return r
async def main():
    s,port=server.start(ROOT); t0=time.time()
    async with async_playwright() as pw:
        br=await launch(pw); await isit(br,port); J=[(l,w,h,th) for l in PRE for w,h in VIEWS for th in('light','dark')]; R=await gather(3,[one(br,port,*j) for j in J]); await br.close()
    out=[]; 
    for j,r in zip(J,R):
        if isinstance(r,Exception): print(j,'XATO',repr(r)[:700]); out.append({'til':j[0],'xato':repr(r)[:900]}); continue
        bad={k:v for k,v in r['tekshiruv'].items() if not v['ok']}; print(*j,'PASS' if not bad else 'FAIL',f"{len(r['tekshiruv'])-len(bad)}/{len(r['tekshiruv'])}",r['katex'],bad or ''); out.append(r)
    json.dump(out,open('natija/sinov12.json','w',encoding='utf-8'),ensure_ascii=False,indent=1); print(round(time.time()-t0,1),'s')
asyncio.run(main())
