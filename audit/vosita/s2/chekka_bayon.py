# Bayon pleyerining chekka vaziyatlari 1.1 dan boshqa mavzularda ham: sekin yuklanish, yuklanayotganda pauza / bo'lim almashtirish / yopish, uzilgan aloqa, yo'q fayl, qayta urinish, sahifadan chiqish.
# python -m s2.chekka_bayon <nom> [til…] [mavzu…]   PAR
ILDIZ=__import__('os').environ.get('F10_ILDIZ') or __import__('os').path.abspath(__file__+'/../../../..').replace('\\','/')   # loyiha papkasi
VOSITA=__import__('os').path.abspath(__file__+'/../..').replace('\\','/')
import asyncio,json,os,re,sys,time
from umumiy import *
from s2.ovoz_farq import T
KECH=1.5; NAMUNA=['1-1','2-3','4-6','5-7','7-2','8-4']
def xabarlar():
    s=open(ROOT+'/js/bayon.js',encoding='utf-8').read(); o={}
    for l in PRE:
        b=s[s.index(f"\n    {l}: {{"):]; o[l]={k:re.search(rf"\b{k}: '([^']+)'",b)[1] for k in('yuk','sekin','xato','yoq','aloqa','tugadi','lab')}
    return o
X=xabarlar(); HOL="document.querySelector('.bayon .hol').textContent"
async def bir(br,port,t,l):
    t0=time.time(); c=await ctx(br); p=await c.new_page(); p.set_default_timeout(30000); log=watch(p); R={}; rej={'m':'ok'}; w=p.wait_for_timeout; V=p.locator('.voice-btn'); M=p.locator('.bayon .main')
    async def yol(q):
        m=rej['m']
        try:
            if m=='sekin': await asyncio.sleep(KECH); await q.continue_()
            elif m=='404': await q.fulfill(status=404,body='')
            elif m=='uzilgan': await q.abort('internetdisconnected')
            else: await q.continue_()
        except Exception: pass
    await p.route(re.compile(r'/ovoz/b/.*\.mp3'),yol)
    async def yangi(m):
        rej['m']='ok'; await p.goto(url(port,l,f'mavzu-{t}'),wait_until='load'); await p.wait_for_function('window.F10B'); await w(300); rej['m']=m
    H=lambda:p.evaluate("({...F10B.holat(),p:F10B.ovoz.paused,x:"+HOL+",n:__media.filter(m=>!m.el.paused).length})")
    async def ijro(): await p.wait_for_function("F10B.holat().h==='ijro'&&!F10B.ovoz.paused&&F10B.ovoz.currentTime>0",timeout=9000)
    async def osadi(): a=await p.evaluate('F10B.ovoz.currentTime'); await w(450); return await p.evaluate('F10B.ovoz.currentTime')>a
    async def xato(): await p.wait_for_function("F10B.holat().h==='xato'",timeout=9000); await w(700); return await H()
    async def sekin():
        await yangi('sekin'); await V.click(); await w(350); a=await H(); await ijro(); o=await osadi(); b=await H(); return [a['h']=='yuk' and a['x']==X[l]['yuk'] and o and b['x']=='' and b['n']==1,a['h'],a['x'],b['h'],b['x']]
    async def sekin_pauza():
        await yangi('sekin'); await V.click(); await w(350); await M.click(); await w(int(KECH*1000)+1300); a=await H(); await M.click(); await ijro(); return [a['h']=='pauza' and a['p'] and a['t']==0 and await osadi(),a['h'],a['t']]
    async def sekin_bolim():
        await yangi('sekin'); await V.click(); await w(300); await p.locator('[data-b=key]').click(); await p.wait_for_function("F10B.holat().i===1&&F10B.holat().h==='ijro'&&F10B.ovoz.currentTime>0",timeout=12000); o=await osadi(); a=await H(); s=await p.evaluate("F10B.ovoz.src.split('/').pop()"); k=await p.evaluate("F10_OVOZ.filter(r=>r.tur==='bayon').map(r=>r.src.split('/').pop())"); return [o and a['i']==1 and a['n']==1 and s.split('?')[0]==k[1],a['i'],s,k[1]]
    async def sekin_yop():
        await yangi('sekin'); await V.click(); await w(300); await p.locator('[data-b=yop]').click(); await w(int(KECH*1000)+900); a=await H(); return [a['h']=='kutish' and a['p'] and a['n']==0,a['h'],a['p']]
    async def uzilgan():
        await yangi('uzilgan'); await V.click(); a=await xato(); await V.click(); b=await xato(); rej['m']='ok'; await V.click(); await ijro(); z=await H(); return [a['x']==X[l]['aloqa']==b['x'] and z['x']=='' and await osadi(),a['x'],b['x'],z['h']]
    async def yoq():
        await yangi('404'); await V.click(); a=await xato(); await M.click(); b=await xato(); rej['m']='ok'; await M.click(); await ijro(); z=await H(); return [a['x']==X[l]['yoq']==b['x'] and z['x']=='' and await osadi(),a['x'],b['x'],z['h']]
    async def chiqish():
        await yangi('ok'); await V.click(); await ijro(); await p.evaluate("()=>dispatchEvent(new PageTransitionEvent('pagehide',{persisted:true}))"); await w(200); a=await H(); return [a['p'] and a['n']==0,a['h'],a['p']]
    for k,f in (('sekin: xabar va ijro',sekin),('sekin: pauza',sekin_pauza),('sekin: bo‘lim almashtirish',sekin_bolim),('sekin: yopish',sekin_yop),('aloqa uzilgan, qayta urinish',uzilgan),('fayl yo‘q, qayta urinish',yoq),('sahifadan chiqish',chiqish)):
        try: R[k]=await f()
        except Exception as e: R[k]=[False,repr(e)[:200]]
    k=[x for x in log['console'] if not re.search(r'Failed to load resource|ERR_INTERNET|404',x)]+log['pageerror']; R['konsol']=[not k,k[:3]]; await c.close()
    return {'mavzu':t,'til':l,'R':R,'xato':[x for x,y in R.items() if not y[0]],'s':round(time.time()-t0,1),'brauzer':br.version}
async def main(nom,LL,TT):
    f=f's2/natija/chekka-bayon-{nom}.jsonl'; bor={(o['mavzu'],o['til']) for o in map(json.loads,open(f,encoding='utf-8'))} if os.path.exists(f) else set()
    J=[(t,l) for t in TT for l in LL if (t,l) not in bor]; s,port=server.start(ROOT); t0=time.time()
    async with async_playwright() as pw:
        br=await launch(pw); sem=asyncio.Semaphore(int(os.environ.get('PAR','3')))
        async def ish(j):
            async with sem: r=await bir(br,port,*j); open(f,'a',encoding='utf-8').write(json.dumps(r,ensure_ascii=False)+'\n')
        await asyncio.gather(*[ish(j) for j in J]); await br.close()
    O=[json.loads(x) for x in open(f,encoding='utf-8')]; print('sahifa',len(O),'vaziyat',sum(len(o['R']) for o in O),'xato',sum(len(o['xato']) for o in O),'o‘rtacha s',round(sum(o['s'] for o in O)/max(1,len(O)),1),round(time.time()-t0),'s')
    for o in [o for o in O if o['xato']][:12]: print(' ',o['mavzu'],o['til'],json.dumps({k:o['R'][k] for k in o['xato']},ensure_ascii=False)[:700])
if __name__=='__main__':
    a=sys.argv[1:]; asyncio.run(main(a[0],[x for x in a[1:] if x in PRE] or list(PRE),[x for x in a[1:] if x in T+['1-1']] or NAMUNA))
