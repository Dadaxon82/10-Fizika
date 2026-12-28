"""1.1-mavzuning mashq, masala va laboratoriya sahifalari (3 til = 9 sahifa): ovoz, topshiriq va boshqaruvlar.
Ishlatish: python qoshni9.py <natija.json> [skrinshot papkasi]"""
import asyncio,json,sys,os
from bt import *
from umumiy import isit
OUT=sys.argv[1]; SH=sys.argv[2] if len(sys.argv)>2 else None
T="()=>{const m=(window.__media||[]).find(r=>r.ev.some(e=>e[0]==='playing'));return m?{t:m.el.currentTime,p:m.el.paused,ev:m.ev.map(e=>e[0])}:null}"
async def wait_play(p,ms=12000):
    try: await p.wait_for_function("()=>(window.__media||[]).some(r=>r.ev.some(e=>e[0]==='playing')&&!r.el.paused)",timeout=ms); return True
    except Exception: return False
async def grow(p,ms=700):
    a=await p.evaluate(T); await p.wait_for_timeout(ms); b=await p.evaluate(T); return (round(b['t']-a['t'],3) if a and b else None)
async def manif(p):
    return await p.evaluate("""async()=>{let n=0,bad=[],files=[];for(const m of window.F10_OVOZ||[]){const a=new Audio();a.preload='metadata';a.src=m.src;await new Promise((r,j)=>{a.onloadedmetadata=r;a.onerror=()=>j(new Error('yuklanmadi '+m.src));setTimeout(()=>j(new Error('vaqt tugadi '+m.src)),15000)});files.push([m.src,+a.duration.toFixed(3),Object.keys(m.t).length]);for(const[k,[s,d]]of Object.entries(m.t)){n++;if(!(s>=0&&d>0&&s+d<=a.duration+0.02))bad.push([k,s,d,a.duration])}}return{n,bad,files}}""")
async def daftar(br,base,lang,tur):
    c=await ctx(br); c.set_default_timeout(8000); p=await c.new_page(); log=watch(p); f={'uz':'','ru':'ru-','en':'en-'}[lang]+f'{tur}-1-1.html'; R={'sahifa':f,'lang':lang,'tur':tur}
    r=await p.goto(base+f,wait_until='load'); await p.wait_for_timeout(900); R['status']=r.status
    R['kartalar']=await p.evaluate("()=>document.querySelectorAll('.mk').length"); R['manifest']=await manif(p)
    k=p.locator('.mk').first; b=k.locator('[data-o="tingla"]')
    R['tugma0']=(await b.inner_text()).strip(); await b.click(); R['ijro']=await wait_play(p); R['o_sish']=await grow(p); R['dvigatel']=await p.evaluate("()=>F10M.ovoz.dvigatel"); R['tugma_ijro']=(await b.inner_text()).strip()
    await b.click(); await p.wait_for_timeout(250); R['pauzada']=await grow(p,500); R['tugma_pauza']=(await b.inner_text()).strip()
    await b.click(); await p.wait_for_timeout(250); R['davom']=await grow(p,600)
    await k.locator('[data-o="toxta"]').click(); await p.wait_for_timeout(250); R['toxtadi']=await p.evaluate("()=>!F10M.ovoz.faol&&__media.every(r=>r.el.paused)")
    await p.locator('#ovozli').click(); R['ovozli_ochirildi']=await p.evaluate("()=>document.getElementById('ovozli').getAttribute('aria-pressed')")
    ix="()=>[...document.querySelector('.mk').querySelectorAll('.qx')].filter(e=>!e.hidden&&e.textContent.trim()).length"
    await k.locator('[data-o="tekshir"]').click(); await p.wait_for_timeout(500); R['bosh_javob_izoh']=await p.evaluate(ix)
    inp=k.locator('input[type=text]').first; await inp.fill('1 kg'); await k.locator('[data-o="tekshir"]').click(); await p.wait_for_timeout(500); R['xato_javob_izoh']=await p.evaluate(ix); R['holat_xato']=await p.evaluate("()=>[...document.querySelectorAll('.mk')[0].querySelectorAll('.qd')].map(e=>e.className.replace('qd','').trim())")
    y=k.locator('[data-o="yordam"]'); y0=await y.inner_text(); await y.click(); await p.wait_for_timeout(300); R['yordam']=[y0.strip(),(await y.inner_text()).strip()]
    h0=await p.evaluate("()=>document.querySelector('.mk').innerText.length"); await k.locator('[data-o="yechim"]').click(); await p.wait_for_timeout(600); R['yechim_ochildi']=await p.evaluate("()=>document.querySelector('.mk').innerText.length")-h0
    o=k.locator('.s3-och')
    if await o.is_visible(): await o.click()
    try: await p.wait_for_function("()=>document.querySelector('.mk canvas')",timeout=10000); R['sahna3d']=True
    except Exception: R['sahna3d']=False
    R['tillar']=await p.evaluate("()=>[...document.querySelectorAll('[data-tilbar] a')].map(a=>a.getAttribute('href'))")
    if SH: await k.scroll_into_view_if_needed(); await p.wait_for_timeout(500); await p.screenshot(path=f'{SH}/{lang}-{tur}.png')
    log['failed']=[x for x in log['failed'] if 'ERR_ABORTED' not in x or '.mp3' not in x]; R['log']=log; await c.close(); return R
async def lab(br,base,lang):
    c=await ctx(br); c.set_default_timeout(8000); p=await c.new_page(); log=watch(p); f={'uz':'','ru':'ru-','en':'en-'}[lang]+'lab-1-1.html'; R={'sahifa':f,'lang':lang,'tur':'lab'}
    r=await p.goto(base+f,wait_until='load'); await p.wait_for_timeout(1200); R['status']=r.status; R['manifest']=await manif(p); D="()=>F10LAB.demo()"
    b=p.locator('#d-play'); R['tugma0']=(await b.inner_text()).strip(); await b.click(); R['ijro']=await wait_play(p); R['o_sish']=await grow(p); R['demo_ijro']=await p.evaluate(D); R['tugma_ijro']=(await b.inner_text()).strip()
    await b.click(); await p.wait_for_timeout(250); R['pauzada']=await grow(p,500); R['demo_pauza']=await p.evaluate(D)
    await b.click(); await p.wait_for_timeout(250); R['davom']=await grow(p,600)
    await p.locator('#d-key').click(); await p.wait_for_timeout(900); R['keyingi']=await p.evaluate(D)
    await p.locator('#d-old').click(); await p.wait_for_timeout(600); R['oldingi']=await p.evaluate(D)
    await p.locator('#d-stop').click(); await p.wait_for_timeout(300); R['toxtadi']=await p.evaluate("()=>F10LAB.demo().h!=='ijro'&&__media.every(r=>r.el.paused)")
    if SH: await p.screenshot(path=f'{SH}/{lang}-lab-demo.png')
    await p.locator('.rejim [data-rejim="ozim"]').click(); await p.wait_for_timeout(500); R['ozim_ochildi']=await p.locator('#ozim').is_visible()
    await p.evaluate("()=>{const u=F10LAB.urinish();const s=(id,v)=>{const e=document.getElementById(id);e.value=v;e.dispatchEvent(new Event('input',{bubbles:true}))};s('m0',u.m1);s('m1',u.m2);s('a0',0);s('a1',u.q[0]);const n=F10LAB.nazariy(0);window.__n=n;}")
    R['nazariy']=await p.evaluate("()=>window.__n"); R['urinish']=await p.evaluate("()=>F10LAB.urinish()"); await p.wait_for_timeout(500); R['holat']=(await p.locator('#holat').inner_text()).strip()[:160]
    await p.locator('#q-tek').click(); await p.wait_for_timeout(300); R['jadval_bosh']=(await p.locator('#q-xb').inner_text()).strip()[:120]
    if SH: await p.screenshot(path=f'{SH}/{lang}-lab-ozim.png')
    log['failed']=[x for x in log['failed'] if 'ERR_ABORTED' not in x or '.mp3' not in x]; R['log']=log; await c.close(); return R
async def main():
    s,port=server.start(ROOT); base=f'http://localhost:{port}/10-Fizika/'
    async with async_playwright() as pw:
        br=await launch(pw); await isit(br,port); jobs=[daftar(br,base,l,t) for l in('uz','ru','en') for t in('mashq','masala')]+[lab(br,base,l) for l in('uz','ru','en')]
        res=await gather(3,jobs); v=br.version; await br.close()
    json.dump({'brauzer':'Microsoft Edge '+v,'natija':[r if isinstance(r,dict) else repr(r) for r in res]},open(OUT,'w',encoding='utf-8'),ensure_ascii=False,indent=1)
    for r in res: print(json.dumps(r,ensure_ascii=False)[:1500] if isinstance(r,dict) else 'XATO '+repr(r)[:600])
if __name__=='__main__': asyncio.run(main())
