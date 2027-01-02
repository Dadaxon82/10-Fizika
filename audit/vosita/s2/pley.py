# Bayon pleyerining funksional sinovi, 1.2-8.4 mavzular.  python -m s2.pley <nom> [til…] [mavzu…]   PAR, QISM=i/n
ILDIZ=__import__('os').environ.get('F10_ILDIZ') or __import__('os').path.abspath(__file__+'/../../../..').replace('\\','/')   # loyiha papkasi
VOSITA=__import__('os').path.abspath(__file__+'/../..').replace('\\','/')
import os,sys,json,asyncio,time,re
from umumiy import *
from s2.ovoz_farq import T
R=os.environ.get('ILDIZ',ROOT)
def manifest(t,l):
    s=open(f'{R}/ovoz/b/{t}-{l}.js',encoding='utf-8').read(); return json.loads('['+s[s.index('push(')+5:s.rindex(')')]+']')
async def yur(p,d=.35,t=6000):
    """ovoz kamida d soniya oldinga siljiganini kutadi; (siljish, ketgan ms)"""
    a=await p.evaluate('F10B.ovoz.currentTime'); t0=time.time()
    try: await p.wait_for_function(f'F10B.ovoz.currentTime>={a+d}',timeout=t)
    except Exception: pass
    return round(await p.evaluate('F10B.ovoz.currentTime')-a,3)
async def korin(p,t=5000):
    t0=time.time()
    while True:
        q=await p.evaluate(KOR); q['ms']=round((time.time()-t0)*1000)
        if (q['mos'] and q['korinadi']) or q['ms']>t: return q
        await p.wait_for_timeout(100)
LABH="(()=>{const w=document.querySelector('.lab-wrap iframe').contentWindow,g=k=>w.document.getElementById(k);return {tayyor:!!(w.F10LAB&&g('d-play')&&!g('d-play').disabled),nom:g('d-play')?.textContent,stop:g('d-stop')?.disabled}})()"
# ovoz joyi sahifaning o'zida, «seeking» hodisasida yoziladi: sahifa 3D ni yuklash bilan 1–3 s band bo'lsa ham ovozning boshi ko'rinadi
BOSH="(()=>{window.__bq=null;const a=F10B.ovoz,f=()=>{a.removeEventListener('seeking',f);window.__bq={t:a.currentTime,seg:F10B.holat().seg}};a.addEventListener('seeking',f)})()"
async def one(br,port,t,l,w,h,th):
    N=NOM[l]; B=manifest(t,l); r={'mavzu':t,'til':l,'olcham':f'{w}x{h}','rejim':th}; X={}; ok=lambda k,v,**d: X.__setitem__(k,dict(ok=bool(v),**d)); mob=w<768; t0=time.time()
    c=await ctx(br,w,h,th); p=await c.new_page(); log=watch(p); mp3=[]; p.on('request',lambda q: mp3.append(q.url.split('/10-Fizika/')[-1]) if '/ovoz/b/' in q.url and '.mp3' in q.url else None)
    try:
        await p.goto(url(port,l,f'mavzu-{t}'),wait_until='load',timeout=60000); await p.wait_for_function('window.F10B',timeout=15000); await p.wait_for_timeout(300)
        bos=(lambda s:p.locator(s).tap()) if mob else (lambda s:p.locator(s).click())
        y=await yorliq(p); ok('ochilishda jim',not mp3 and await p.evaluate("F10B.holat().h==='kutish'&&F10B.ovoz.paused&&document.querySelector('.bayon').hidden") and y[0]==N['nom']+': '+N['ijro'],nom=y[0])
        s=await p.evaluate("[...document.querySelectorAll('[data-s=bolim] option')].map(o=>o.textContent)"); ok('bo‘limlar ro‘yxati',s==[b['nomi'] for b in B],soni=len(s))
        await bos('.voice-btn'); await hol(p,'ijro'); o=await yur(p); y=await yorliq(p); ok('Ijro',o>.25 and y[0].endswith(': '+N['pauza']) and y[1]==N['pauza'],osish=o)
        await bos('.bayon .main'); await hol(p,'pauza'); await p.wait_for_timeout(120); o=await osish(p,300); y=await yorliq(p); ok('Pauza',o==0 and y[1]==N['davom'],osish=o)
        a=await p.evaluate('F10B.ovoz.currentTime'); await bos('.bayon .main'); await hol(p,'ijro'); o=await yur(p); ok('Davom ettirish',o>.2 and await p.evaluate('F10B.ovoz.currentTime')>a,osish=o)
        k=list(B[0]['t'])[-1]; await p.evaluate(f"F10B.ovoz.currentTime={B[0]['t'][k][0]+.1}"); await p.wait_for_function(f"F10B.holat().seg==={k!r}",timeout=6000); await p.evaluate(BOSH); await bos('.bayon [data-b=bosh]'); await p.wait_for_function('window.__bq',timeout=15000); await hol(p,'ijro'); o=await yur(p); q=await p.evaluate('__bq'); ok('Boshidan tinglash',q['seg']==list(B[0]['t'])[0] and q['t']<.5 and o>.25,t=round(q['t'],2),osish=o)
        n=len(B)//2; b=B[n]; ks=list(b['t']); await p.locator('.bayon [data-s=bolim]').select_option(str(n)); await p.wait_for_function(f"F10B.holat().bolim==={b['bolim']!r}&&F10B.holat().h==='ijro'",timeout=20000); await p.evaluate(f"F10B.ovoz.currentTime={b['t'][ks[-1]][0]+.1}"); await p.wait_for_function(f"F10B.holat().seg==={ks[-1]!r}",timeout=6000);
        q=await korin(p); ok('Bo‘lim tanlash, belgi va ko‘rinish',q['mos'] and q['korinadi'],**q)
        if os.environ.get('RASM'): os.makedirs('s2/rasmpley',exist_ok=True); await p.screenshot(path=f's2/rasmpley/{t}-{l}-{w}-{th}.jpg',type='jpeg',quality=60)
        await bos('.bayon [data-b=key]'); await p.wait_for_function(f"F10B.holat().i==={n+1}&&F10B.holat().h==='ijro'",timeout=20000); await bos('.bayon [data-b=old]'); await p.wait_for_function(f"F10B.holat().i==={n}&&F10B.holat().h==='ijro'",timeout=20000); ok('Keyingi/oldingi',True)
        await p.locator('.bayon [data-s=tezlik]').select_option('1.5'); o=await yur(p,.7); ok('Tezlik 1,5×',await p.evaluate('F10B.ovoz.playbackRate')==1.5 and o>.6,osish=o); await p.locator('.bayon [data-s=tezlik]').select_option('1')
        # tez-tez bosish: 7 marta ketma-ket, oxirida holat va ovoz mos bo'lishi kerak
        await p.evaluate("(()=>{const b=document.querySelector('.bayon .main');for(let i=0;i<7;i++)b.click()})()"); await p.wait_for_timeout(500); q=await p.evaluate("({h:F10B.holat().h,j:F10B.ovoz.paused,n:__media.filter(m=>!m.el.paused).length})"); ok('tez bosish',(q['h']=='pauza')==q['j'] and q['n']<=1 and q['h'] in('pauza','ijro'),**q)
        ok('gorizontal ortiqcha 0',await p.evaluate('document.documentElement.scrollWidth<=innerWidth')); q=await p.evaluate("[...document.querySelectorAll('.bayon button,.bayon select')].map(x=>{const r=x.getBoundingClientRect();return [Math.round(r.width),Math.round(r.height),r.left>=0&&r.right<=innerWidth&&r.bottom<=innerHeight]})"); ok('tugmalar ekranda, kamida 36 px',all(z[2] and z[0]>=36 and z[1]>=36 for z in q))
        if not mob:
            # klaviatura: Tab bilan fokus, Enter/Space, ko'rinadigan fokus
            await p.locator('.bayon .main').focus(); h0=await p.evaluate('F10B.holat().h'); await p.keyboard.press('Shift+Tab'); await p.keyboard.press('Tab'); f=await p.evaluate("(()=>{const e=document.activeElement,s=getComputedStyle(e);return [e.className,s.outlineStyle,s.outlineWidth,s.boxShadow]})()"); await p.keyboard.press('Enter'); await p.wait_for_function(f"F10B.holat().h!=={h0!r}&&F10B.holat().h!=='yuk'",timeout=15000); h1=await p.evaluate('F10B.holat().h'); await p.keyboard.press('Space'); await p.wait_for_function(f"F10B.holat().h!=={h1!r}&&F10B.holat().h!=='yuk'",timeout=15000); ok('klaviatura va fokus',f[1]!='none' or f[3]!='none',fokus=f)
            # yo'q fayl va qayta urinish
            m=n+1 if n+1<len(B) else n-1; f=B[m]['src']; tt=f'**/{f}*'; await p.route(tt,lambda q: q.fulfill(status=404,body='')); await p.locator('.bayon [data-s=bolim]').select_option(str(m));
            if await p.evaluate("F10B.holat().h==='tayyor'"): await bos('.bayon .main')
            await hol(p,'xato'); await p.wait_for_timeout(300); q=await p.evaluate("[document.querySelector('.bayon .hol').textContent,document.querySelector('.bayon .main').getAttribute('aria-label')]"); await p.unroute(tt); await bos('.bayon .main'); await hol(p,'ijro',20000); o=await yur(p); ok('yo‘q fayl va qayta urinish',q[1]==N['qayta'] and q[0] and o>.2,xabar=q[0],osish=o)
            # laboratoriya bilan navbat
            await p.evaluate("document.querySelector('.lab-wrap').scrollIntoView({block:'center',behavior:'instant'})"); L=None
            for _ in range(60):
                try: L=await p.evaluate(LABH)
                except Exception: L=None
                if L and L['tayyor']: break
                await p.wait_for_timeout(250)
            fr=[x for x in p.frames if f'lab-{t}' in x.url][0]
            if await p.evaluate("F10B.holat().h!=='ijro'"): await bos('.bayon .main'); await hol(p,'ijro')
            nom0=L['nom']; await fr.locator('#d-play').click(); await p.wait_for_function("F10B.holat().h==='pauza'&&F10B.ovoz.paused",timeout=15000); x1=await p.evaluate("document.querySelector('.bayon .hol').textContent"); await p.wait_for_timeout(500); L1=await p.evaluate(LABH); j1=await fr.evaluate("!![...document.querySelectorAll('audio')].length||!!window.F10LAB")
            await bos('.bayon .main'); await hol(p,'ijro',20000); await p.wait_for_timeout(500); L2=await p.evaluate(LABH); o=await yur(p); ok('laboratoriya bilan navbat',bool(x1) and L1['stop'] is False and L1['nom']!=nom0 and L2['nom']!=L1['nom'] and o>.2,xabar=x1,nomlar=[nom0,L1['nom'],L2['nom']],osish=o)
        await bos('.bayon [data-b=yop]'); await p.wait_for_timeout(150); ok('Yopish',await p.evaluate("F10B.ovoz.paused&&document.querySelector('.bayon').hidden&&!document.querySelector('.reading')&&F10B.holat().h==='kutish'"))
        # boshqa tilga o'tish: ovoz to'xtaydi, mavzu saqlanadi
        l2={'uz':'ru','ru':'en','en':'uz'}[l]; await bos('.voice-btn'); await hol(p,'ijro'); a=p.locator(f'a[href*="{PRE[l2]}mavzu-{t}.html"]'); cnt=await a.count(); await p.evaluate(f"[...document.querySelectorAll('a[href]')].find(e=>e.getAttribute('href').split(/[?#]/)[0]==='{PRE[l2]}mavzu-{t}.html').click()"); await p.wait_for_url(f'**/{PRE[l2]}mavzu-{t}.html*',timeout=20000); await p.wait_for_function('window.F10B',timeout=15000); ok('til almashganda to‘xtaydi',await p.evaluate(f"F10B.holat().h==='kutish'&&F10B.ovoz.paused&&document.documentElement.lang.slice(0,2)==='{l2}'"),havola=cnt)
    except Exception as e: X['XATO']=dict(ok=False,matn=repr(e)[:400])
    f404=[z for z in log['bad'] if B[0]['src'].rsplit('/',1)[0] in z]; kons=[z for z in log['console'] if '404' not in z or not f404]
    ok('konsol va tarmoq xatosiz',not(kons or log['pageerror'] or [z for z in log['bad'] if z not in f404] or [z for z in log['failed'] if '.mp3' not in z and 'ERR_ABORTED' not in z]),konsol=kons[:3],bad=log['bad'][:3],js=log['pageerror'][:3],failed=[z for z in log['failed'] if '.mp3' not in z][:3])
    await c.close(); r['tekshiruv']=X; r['s']=round(time.time()-t0,1); return r
async def main(nom,LL,TT):
    f=f's2/natija/pley-{nom}.jsonl'; bor=set()
    if os.path.exists(f): bor={(o['mavzu'],o['til'],o['olcham']) for o in map(json.loads,open(f,encoding='utf-8'))}
    J=[(t,l,w,h,th) for t in TT for l in LL for w,h,th in((1366,768,'light'),(390,844,'dark')) if (t,l,f'{w}x{h}') not in bor]; a,b=map(int,os.environ.get('QISM','0/1').split('/')); J=J[a::b]; s,port=server.start(R); t0=time.time(); ch=float(os.environ.get('CHEGARA','540')); q=[0]
    async with async_playwright() as pw:
        br=await launch(pw); await isit(br,port); sem=asyncio.Semaphore(int(os.environ.get('PAR','3')))
        async def ish(j):
            async with sem:
                if time.time()-t0>ch: q[0]+=1; return
                r=await one(br,port,*j); open(f,'a',encoding='utf-8').write(json.dumps(r,ensure_ascii=False)+'\n')
        await asyncio.gather(*[ish(j) for j in J]); await br.close()
    print('qism',a,'navbatda',len(J),'qolgan',q[0],round(time.time()-t0),'s')
def tahlil(nom):
    O=[json.loads(x) for x in open(f's2/natija/pley-{nom}.jsonl',encoding='utf-8')]; n=sum(len(o['tekshiruv']) for o in O); y=[(o['mavzu'],o['til'],o['olcham'],k,{a:b for a,b in v.items() if a!='ok'}) for o in O for k,v in o['tekshiruv'].items() if not v['ok']]
    print('sahifa×ekran',len(O),'tekshiruv',n,'xato',len(y),'eng uzun',max(o['s'] for o in O),'s'); [print(' ',str(x)[:600]) for x in y[:25]]
if __name__=='__main__':
    a=sys.argv[1:]
    if a[0]=='tahlil': tahlil(a[1])
    else: asyncio.run(main(a[0],[x for x in a[1:] if x in PRE] or list(PRE),[x for x in a[1:] if x in T] or [t for t in T if t!='1-1']))
