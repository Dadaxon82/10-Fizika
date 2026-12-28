from umumiy import *
import re,sys
def xabarlar():
    s=open(ROOT+'/js/bayon.js',encoding='utf-8').read(); o={}
    for l in PRE:
        b=s[s.index(f"\n    {l}: {{"):]; o[l]={k:re.search(rf"\b{k}: '([^']+)'",b)[1] for k in('yuk','sekin','xato','yoq','aloqa','tugadi','lab')}
    return o
X=xabarlar(); HOL="document.querySelector('.bayon .hol').textContent"
async def och(br,port,l,w=1366,h=768,pre=None,**kw):
    c=await ctx(br,w,h,'light',**kw); p=await c.new_page(); log=watch(p)
    if pre: await pre(p)
    await p.goto(url(port,l),wait_until='load'); await p.wait_for_timeout(500); return c,p,log
async def osish(p,ms=None):   # vaqt o'sishini kutadi: band kompyuterda ham ishonchli
    a=await p.evaluate('F10B.ovoz.currentTime')
    if ms: await p.wait_for_timeout(ms)
    else:
        try: await p.wait_for_function(f'F10B.ovoz.currentTime>{a}+.5',timeout=9000)
        except Exception: pass
    return round(await p.evaluate('F10B.ovoz.currentTime')-a,2)
async def klaviatura(br,port,l):
    c,p,_=await och(br,port,l); N=NOM[l]; n=0; F="(()=>{const e=document.activeElement,s=getComputedStyle(e);return {b:e.dataset.b||e.dataset.s||e.tagName,kont:s.outlineStyle!=='none'&&parseFloat(s.outlineWidth)>=2,rang:s.outlineColor,nom:e.getAttribute('aria-label')||e.closest('label')?.textContent.slice(0,20)||e.textContent.trim()}})()"
    while n<60:
        await p.keyboard.press('Tab'); n+=1; f=await p.evaluate(F)
        if f['b']=='asosiy': break
    r={'hero tugmagacha Tab':n,'hero fokus':f}; ok=f['b']=='asosiy' and f['kont']
    await p.keyboard.press('Enter'); await hol(p,'ijro'); r['Enter']=await p.evaluate("document.activeElement===document.querySelector('.bayon .main')"); ok&=r['Enter']
    await p.keyboard.press('Space'); await hol(p,'pauza'); await p.keyboard.press('Space'); await hol(p,'ijro'); r['Space pauza/davom']=True
    tart=[]
    for _ in range(4): await p.keyboard.press('Tab'); f=await p.evaluate(F); tart.append(f['b']); ok&=f['kont']
    r['Tab tartibi']=tart; tart=[]
    for _ in range(6): await p.keyboard.press('Shift+Tab'); f=await p.evaluate(F); tart.append(f['b']); ok&=f['kont']
    r['Shift+Tab tartibi']=tart; ok&=tart==['tezlik','bosh','key','asosiy','old','bolim'] and r['Tab tartibi']==['key','bosh','tezlik','yop']; await p.keyboard.press('ArrowDown'); await p.wait_for_function("F10B.holat().bolim==='vektor'&&F10B.holat().h==='ijro'",timeout=9000); r['ArrowDown bilan bo‘lim']='vektor'
    for _ in range(6): await p.keyboard.press('Tab')
    ok&=(await p.evaluate(F))['b']=='yop'
    await p.keyboard.press('Enter'); await p.wait_for_timeout(150); r['yopilgach fokus']=(await p.evaluate(F))['b']; ok&=r['yopilgach fokus']=='asosiy' and await p.evaluate("F10B.holat().h==='kutish'"); await c.close(); return ok,r
async def tez(br,port,l):
    c,p,log=await och(br,port,l); await p.evaluate("(()=>{for(let i=0;i<11;i++)setTimeout(()=>document.querySelector('.voice-btn').click(),i*15)})()"); await p.wait_for_timeout(600); await hol(p,'ijro'); a=await p.evaluate(H); y=await yorliq(p); o=await osish(p); ok1=a['h']=='ijro' and o>.4 and y[1]==NOM[l]['pauza']   # 11 marta: toq son -> ijro
    await p.evaluate("(()=>{for(let i=0;i<10;i++)setTimeout(()=>document.querySelector('.bayon .main').click(),i*15);})()"); await p.wait_for_timeout(600); await hol(p,'ijro'); b=await p.evaluate(H); o2=await osish(p); ok2=b['h']=='ijro' and o2>.4
    await p.evaluate("(()=>{for(let i=0;i<6;i++)setTimeout(()=>document.querySelector('[data-b=key]').click(),i*25)})()"); await p.wait_for_function("F10B.holat().bolim==='kop-kuch'&&F10B.holat().h==='ijro'",timeout=9000); d=await p.evaluate("({n:__media.length,src:F10B.ovoz.src.split('/').pop(),oyn:__media.filter(m=>!m.el.paused).length})"); o3=await osish(p)
    await c.close(); return ok1 and ok2 and d['n']==1 and d['oyn']==1 and d['src']==f'{l}-kop-kuch-v1.mp3' and o3>.4 and not log['pageerror'] and not log['console'],dict(toq=a['h'],juft=b['h'],keyingi6=d,osish=[o,o2,o3],xato=log['pageerror']+log['console'])
async def sekin(br,port,l):
    async def pre(p):
        async def h(rt): await asyncio.sleep(10.5); await rt.continue_()
        await p.route('**/*-kirish-v1.mp3*',h)
    c,p,_=await och(br,port,l,pre=pre); await p.locator('.voice-btn').click(); await p.wait_for_timeout(400); m1=await p.evaluate(HOL); h1=(await p.evaluate(H))['h']; y=await yorliq(p); await p.wait_for_timeout(8300); m2=await p.evaluate(HOL); await hol(p,'ijro',12000); m3=await p.evaluate(HOL); o=await osish(p); await c.close()
    return h1=='yuk' and m1==X[l]['yuk'] and m2==X[l]['sekin'] and m3=='' and o>.4 and y[1]==NOM[l]['pauza'],dict(xabar1=m1,xabar2=m2,keyin=m3,osish=o)
async def sekin_pauza(br,port,l):
    async def pre(p):
        async def h(rt): await asyncio.sleep(2.5); await rt.continue_()
        await p.route('**/*-kirish-v1.mp3*',h)
    c,p,_=await och(br,port,l,pre=pre); await p.locator('.voice-btn').click(); await p.wait_for_timeout(500); await p.locator('.bayon .main').click(); a=await p.evaluate(H); await p.wait_for_timeout(3500); b=await p.evaluate(H); await p.locator('.bayon .main').click(); await hol(p,'ijro'); o=await osish(p); await c.close()
    return a['h']=='pauza' and b['h']=='pauza' and b['t']==0 and o>.4,dict(bosganda=a['h'],yuklangach=[b['h'],b['t']],davom=o)
async def yoq(br,port,l):
    q={'on':True}
    async def pre(p):
        async def h(rt): await (rt.fulfill(status=404,body='') if q['on'] else rt.continue_())
        await p.route('**/*-teng-v1.mp3*',h)
    c,p,_=await och(br,port,l,pre=pre); await p.locator('.voice-btn').click(); await hol(p,'ijro'); await p.locator('[data-s=bolim]').select_option('2'); await hol(p,'xato'); await p.wait_for_function(f"{HOL}==={json.dumps(X[l]['yoq'])}",timeout=5000); m=await p.evaluate(HOL); y=await yorliq(p); await p.screenshot(path=f'natija/skrin/xato-{l}.png')
    await p.locator('.bayon .main').click(); await p.wait_for_timeout(900); h2=(await p.evaluate(H))['h']; q['on']=False; await p.locator('.bayon .main').click(); await hol(p,'ijro'); a=await p.evaluate(H); m3=await p.evaluate(HOL); o=await osish(p)
    q['on']=True; await p.locator('[data-s=bolim]').select_option('0'); await hol(p,'ijro'); await p.locator('[data-s=bolim]').select_option('2'); await hol(p,'xato'); await p.locator('[data-s=bolim]').select_option('3'); s=(await p.evaluate(H))['h']; await p.locator('.bayon .main').click(); await p.wait_for_function("F10B.holat().bolim==='uch-tort'&&F10B.holat().h==='ijro'",timeout=9000); await c.close()
    return m==X[l]['yoq'] and y[1]==NOM[l]['qayta'] and h2=='xato' and a['bolim']=='teng' and m3=='' and o>.4 and s=='tayyor',dict(xabar=m,tugma=y[1],hali_yoq=h2,tiklangach=[a['bolim'],a['h'],o],boshqa_bolim=s)
async def aloqa(br,port,l):
    q={'on':True}
    async def pre(p):
        async def h(rt): await (rt.abort('internetdisconnected') if q['on'] else rt.continue_())
        await p.route('**/*.mp3*',h)
    c,p,_=await och(br,port,l,pre=pre); await p.locator('.voice-btn').click(); await hol(p,'xato'); await p.wait_for_timeout(700); m=await p.evaluate(HOL); q['on']=False; await p.locator('.voice-btn').click(); await hol(p,'ijro'); o=await osish(p); await c.close(); return m==X[l]['aloqa'] and o>.4,dict(xabar=m,qayta=o)
async def tugash(br,port,l):
    c,p,_=await och(br,port,l); await p.locator('.voice-btn').click(); await hol(p,'ijro'); await p.locator('[data-s=bolim]').select_option('17'); await p.wait_for_function("F10B.holat().bolim==='blits'&&F10B.holat().h==='ijro'",timeout=9000); await p.evaluate('F10B.ovoz.currentTime=F10B.ovoz.duration-.8'); await p.wait_for_function("F10B.holat().bolim==='refleksiya'&&F10B.holat().h==='ijro'",timeout=9000); a=await p.evaluate(H); await p.evaluate('F10B.ovoz.currentTime=F10B.ovoz.duration-.8'); await hol(p,'tugadi',9000); m=await p.evaluate(HOL); y=await yorliq(p); b=await p.evaluate(H); await p.locator('.bayon .main').click(); await p.wait_for_function("F10B.holat().bolim==='kirish'&&F10B.holat().h==='ijro'",timeout=9000); await c.close()
    return a['seg']=='b1.1-refleksiya-0' and m==X[l]['tugadi'] and y[1]==NOM[l]['ijro'] and b['seg'] is None,dict(otish=a['seg'],xabar=m,tugma=y[1])
async def til(br,port,l):
    c,p,_=await och(br,port,l); k={'uz':'ru','ru':'en','en':'uz'}[l]; await p.locator('.voice-btn').click(); await hol(p,'ijro'); await p.evaluate("addEventListener('pagehide',()=>sessionStorage.setItem('ph',String(F10B.ovoz.paused)))"); await p.locator(f'[data-tilbar] a[data-til={k}]').click(); await p.wait_for_url('**/'+PRE[k]+'mavzu-1-1.html'); await p.wait_for_function('window.F10B'); await p.wait_for_timeout(900); a=await p.evaluate("({h:F10B.holat().h,jim:F10B.ovoz.paused&&!F10B.ovoz.src,ph:sessionStorage.getItem('ph'),til:F10_OVOZ[0].til,lang:document.documentElement.lang})")
    await p.locator('.voice-btn').click(); await hol(p,'ijro'); s=await p.evaluate("F10B.ovoz.src.split('/').pop()"); await p.locator('nav.uch a').nth(1).click(); await p.wait_for_url('**/'+PRE[k]+'mashq-1-1.html'); await p.go_back(); await p.wait_for_function('window.F10B'); await p.wait_for_timeout(700); b=await p.evaluate("({h:F10B.holat().h,paused:F10B.ovoz.paused})"); await c.close()
    return a['h']=='kutish' and a['jim'] and a['ph']=='true' and a['til']==k and s==f'{k}-kirish-v1.mp3' and b['paused'],dict(yangi_til=a,yangi_ovoz=s,orqaga=b)
async def lab(br,port,l):
    c,p,log=await och(br,port,l); await p.locator('.lab-wrap iframe').scroll_into_view_if_needed(); f=None
    for _ in range(60):
        f=next((x for x in p.frames if 'lab-1-1' in x.url),None)
        if f and await f.evaluate('!!window.F10LAB&&!!document.getElementById("d-play")'): break
        await p.wait_for_timeout(250)
    await p.wait_for_timeout(1200); await p.locator('.voice-btn').evaluate('e=>e.click()'); await hol(p,'ijro'); await f.locator('#d-play').click(); await f.wait_for_function("F10LAB.demo().h==='ijro'",timeout=15000); await p.wait_for_function("F10B.holat().h==='pauza'",timeout=6000); m=await p.evaluate(HOL); o1=await osish(p,700); a=await f.evaluate("({h:F10LAB.demo().h,ij:(window.__media||[]).some(x=>!x.el.paused)})")
    for _ in range(40):
        if await f.evaluate("(window.__media||[]).some(x=>!x.el.paused)"): break
        await p.wait_for_timeout(100)
    lj=await f.evaluate("(window.__media||[]).some(x=>!x.el.paused)"); await p.locator('.bayon .main').click(); await hol(p,'ijro'); await p.wait_for_timeout(400); b=await f.evaluate("({h:F10LAB.demo().h,ij:(window.__media||[]).some(x=>!x.el.paused)})"); o2=await osish(p); await c.close()
    return m==X[l]['lab'] and o1==0 and lj and b['h']=='pauza' and not b['ij'] and o2>.4,dict(xabar=m,bayon_osish=o1,lab_ovozi=lj,bayon_davom=[b['h'],b['ij'],o2])
async def aylan(br,port,l):
    c,p,_=await och(br,port,l); await p.locator('.voice-btn').click(); await hol(p,'ijro'); await p.mouse.move(700,300); await p.mouse.wheel(0,2600); await p.wait_for_timeout(500); y1=await p.evaluate('scrollY'); await p.evaluate("F10B.ovoz.currentTime=25.3"); await p.wait_for_function('F10B.holat().seg==="b1.1-kirish-3"'); await p.wait_for_timeout(1000); y2=await p.evaluate('scrollY'); await p.locator('.bayon .main').click(); await p.wait_for_timeout(1200); k=await p.evaluate(KOR); y3=await p.evaluate('scrollY')
    await p.locator('.bayon .main').click(); await p.locator('#farazim').click(); await p.keyboard.type('Agar'); y4=await p.evaluate('scrollY'); await p.locator('[data-s=bolim]').evaluate("e=>0"); await p.evaluate("F10B.ovoz.currentTime=0.2"); await p.wait_for_function('F10B.holat().seg==="b1.1-kirish-0"'); await p.wait_for_timeout(900); y5=await p.evaluate('scrollY'); await c.close()
    return y1==y2 and k['korinadi'] and y3!=y2 and y4==y5,dict(qolda=[y1,y2],tugma_bosilgach=[y3,k['korinadi']],yozayotganda=[y4,y5])
async def reja(br,port,l):
    c,p,_=await och(br,port,l,390,844); await p.evaluate("document.getElementById('F10-B01-M01-R1-t3').click()"); await p.locator('.voice-btn').tap(); await hol(p,'ijro'); await p.locator('[data-s=bolim]').select_option('12'); await p.wait_for_function("F10B.holat().bolim==='reja'&&F10B.holat().h==='ijro'",timeout=9000); await p.evaluate("F10B.ovoz.currentTime=F10_OVOZ.find(x=>x.bolim==='reja').t['b1.1-reja-1'][0]+.1"); await p.wait_for_function('F10B.holat().seg==="b1.1-reja-1"'); await p.wait_for_timeout(1200); k=await p.evaluate("(()=>{const e=[...document.querySelectorAll('.reading')].filter(x=>x.getClientRects().length),r=e[0]?.getBoundingClientRect();return {tag:e[0]?.tagName,ekranda:!!r&&r.top>60&&r.bottom<innerHeight-100,qadam:document.getElementById('F10-B01-M01-R1-t3').getAttribute('aria-selected')}})()"); await c.close(); return k['tag']=='H3' and k['ekranda'] and k['qadam']=='true',k
async def fayl(br,port,l):
    c=await ctx(br); p=await c.new_page(); log=watch(p); await p.goto('file:///'+ROOT+f'/{PRE[l]}mavzu-1-1.html',wait_until='load'); await p.wait_for_timeout(600); await p.locator('.voice-btn').click(); await hol(p,'ijro'); o=await osish(p); await c.close(); return o>.4 and not log['pageerror'],dict(osish=o,xato=log['pageerror'])
TESTS=[klaviatura,tez,sekin,sekin_pauza,yoq,aloqa,tugash,til,lab,aylan,reja,fayl]
async def main():
    names=sys.argv[1:]; ts=[t for t in TESTS if not names or t.__name__ in names]; s,port=server.start(ROOT); t0=time.time()
    async with async_playwright() as pw:
        br=await launch(pw); await isit(br,port); J=[(t,l) for t in ts for l in PRE]; out=[]
        async def bir(t,l):
            t1=time.time()
            try: ok,d=await asyncio.wait_for(t(br,port,l),45)
            except BaseException as e: ok,d=False,{'istisno':repr(e)[:600]}
            out.append(dict(sinov=t.__name__,til=l,ok=bool(ok),dalil=d)); print('PASS' if ok else 'FAIL',t.__name__,l,f'{time.time()-t1:.0f}s',json.dumps(d,ensure_ascii=False)[:330 if ok else 900],flush=True)
        await gather(3,[bir(t,l) for t,l in J])
        json.dump(out,open(f'natija/chekka-{"-".join(names)}.json','w',encoding='utf-8'),ensure_ascii=False,indent=1); print(round(time.time()-t0,1),'s',flush=True); os._exit(0)
asyncio.run(main())
