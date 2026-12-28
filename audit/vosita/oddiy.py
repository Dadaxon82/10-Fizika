# Foydalanuvchiga beriladigan buyruq: python -m http.server 8010 --directory <10-Fizika turgan papka>  (Range qo'llamaydi)
from umumiy import *
import subprocess,sys,socket,json
def band(p):
    with socket.socket() as s: s.settimeout(.5); return s.connect_ex(('127.0.0.1',p))==0
async def bir(br,l,w,h,PORT):
    c=await ctx(br,w,h); p=await c.new_page(); log=watch(p); r=await p.goto(f'http://localhost:{PORT}/10-Fizika/{PRE[l]}mavzu-1-1.html',wait_until='load'); await p.wait_for_function('window.F10B'); R={'til':l,'ekran':f'{w}x{h}','status':r.status}
    await p.locator('.voice-btn').click(); await hol(p,'ijro'); R['ijro']=await osish(p); await p.locator('.bayon [data-b=asosiy]').click(); R['pauza']=await osish(p,500); await p.locator('.bayon [data-b=asosiy]').click(); await hol(p,'ijro'); R['davom']=await osish(p)
    await p.wait_for_timeout(1500); t0=await p.evaluate('F10B.ovoz.currentTime'); await p.locator('.bayon [data-b=bosh]').click(); await p.wait_for_timeout(500); t1=await p.evaluate('F10B.ovoz.currentTime'); await hol(p,'ijro'); R['boshidan']=[round(t0,2),round(t1,2),await osish(p)]
    await p.locator('[data-s=bolim]').select_option('4'); await p.wait_for_function("F10B.holat().bolim==='proyeksiya'&&F10B.holat().h==='ijro'",timeout=9000); R['bolim']=[await osish(p),(await p.evaluate(H))['seg']]
    R['range']=await p.evaluate("fetch(F10B.ovoz.src,{headers:{Range:'bytes=0-9'}}).then(r=>r.status)"); R['log']={k:v for k,v in log.items() if v and k!='failed'}
    R['ok']=R['ijro']>.4 and abs(R['pauza'])<.02 and R['davom']>.4 and R['boshidan'][1]<1.2 and R['boshidan'][2]>.4 and R['bolim'][0]>.4 and not R['log']; await c.close(); return R
async def main():
    print('8010 band:',band(8010)); PORT=8010 if not band(8010) else 8017
    P=subprocess.Popen([sys.executable,'-m','http.server',str(PORT),'--directory',os.path.dirname(ROOT)],stdout=subprocess.DEVNULL,stderr=subprocess.DEVNULL)
    try:
        for _ in range(40):
            if band(PORT): break
            await asyncio.sleep(.1)
        async with async_playwright() as pw:
            br=await launch(pw); await isit(br,PORT); R=await gather(3,[bir(br,l,w,h,PORT) for w,h in((1366,768),(390,844)) for l in PRE]); await br.close()
        for r in R: print('PASS' if isinstance(r,dict) and r['ok'] else 'FAIL',r if isinstance(r,dict) else repr(r)[:400])
        json.dump([r if isinstance(r,dict) else repr(r) for r in R],open('natija/oddiy-server.json','w',encoding='utf-8'),ensure_ascii=False,indent=1)
    finally: P.terminate(); P.wait()
asyncio.run(main())
