# Har bir sahifadan qolgan ikki tilga haqiqiy bosish bilan o'tish (612 x 2 = 1224): mavzu IDsi va sahifa turi saqlanishi.  python -m s2.tilotish <nom>   PAR, QISM, CHEGARA
ILDIZ=__import__('os').environ.get('F10_ILDIZ') or __import__('os').path.abspath(__file__+'/../../../..').replace('\\','/')   # loyiha papkasi
VOSITA=__import__('os').path.abspath(__file__+'/../..').replace('\\','/')
import asyncio,json,os,sys,time
import server,bt
from s2.ovoz_farq import T
from playwright.async_api import async_playwright
R=ILDIZ; PRE={'uz':'','ru':'ru-','en':'en-'}; TUR=('mavzu','mashq','masala','lab')
JS="()=>[location.pathname.split('/').pop(),document.documentElement.lang.slice(0,2),(document.title+' '+(document.querySelector('h1')?.textContent||'')).replace(/\\s+/g,' ').trim(),document.querySelectorAll('h1').length,[...document.querySelectorAll('a[href]')].map(a=>a.getAttribute('href').split('#')[0])]"
async def one(br,port,t,tur,l):
    c=await bt.ctx(br,1366,768); p=await c.new_page(); log=bt.watch(p); r={'mavzu':t,'sahifa':tur,'til':l,'otish':{},'xato':[]}; t0=time.time(); u=f'http://127.0.0.1:{port}/10-Fizika/{PRE[l]}{tur}-{t}.html'
    try:
        for q in('uz','ru','en'):
            if q==l: continue
            h=f'{PRE[q]}{tur}-{t}.html'; await p.goto(u,wait_until='domcontentloaded',timeout=60000)
            a=p.locator(f'a[href="{h}"]:visible, a[href^="{h}#"]:visible'); n=await a.count()
            if not n:      # menyu ichida bo'lsa, ochiladi
                r['xato'].append(f'{q}: ko‘rinadigan havola yo‘q'); continue
            await a.first.click(timeout=15000); await p.wait_for_url(f'**/{h}*',wait_until='domcontentloaded',timeout=30000); z=await p.evaluate(JS); ok=z[0]==h and z[1]==q and (t.replace('-','.') in z[2] or f'{PRE[q]}mavzu-{t}.html' in z[4]) and z[3]==1; z=z[:4]; r['otish'][q]=[h,z[1],z[2][:70],ok]
            if not ok: r['xato'].append(f'{q}: {z}')
    except Exception as e: r['xato'].append('SINOV '+repr(e)[:200])
    r['log']={k:v[:3] for k,v in log.items() if v and not all('ERR_ABORTED' in x for x in v)}; await c.close(); r['s']=round(time.time()-t0,1); return r
async def main(nom):
    f=f's2/natija/tilotish-{nom}.jsonl'; bor=set()
    if os.path.exists(f): bor={(o['mavzu'],o['sahifa'],o['til']) for o in map(json.loads,open(f,encoding='utf-8'))}
    N=[(t,u,l) for t in T for u in TUR for l in PRE if (t,u,l) not in bor]; a,b=map(int,os.environ.get('QISM','0/1').split('/')); N=N[a::b]; t0=time.time(); ch=float(os.environ.get('CHEGARA','600')); srv,port=server.start(R); q=[0]
    async with async_playwright() as pw:
        br=await bt.launch(pw); v=br.version; sem=asyncio.Semaphore(int(os.environ.get('PAR','4')))
        async def ish(x):
            async with sem:
                if time.time()-t0>ch: q[0]+=1; return
                r=await one(br,port,*x); r['brauzer']=v; open(f,'a',encoding='utf-8').write(json.dumps(r,ensure_ascii=False)+'\n')
        await asyncio.gather(*[ish(x) for x in N]); await br.close()
    O=[json.loads(x) for x in open(f,encoding='utf-8')]; print('sahifa',len(O),'o‘tish',sum(len(o['otish']) for o in O),'to‘g‘ri',sum(z[3] for o in O for z in o['otish'].values()),'xatoli',sum(bool(o['xato']) for o in O),'qolgan',q[0],round(time.time()-t0),'s'); [print(o['sahifa'],o['mavzu'],o['til'],o['xato'][:2]) for o in O if o['xato']][:0]
    for o in [o for o in O if o['xato']][:12]: print(o['sahifa'],o['mavzu'],o['til'],o['xato'][:2])
asyncio.run(main(sys.argv[1]))
