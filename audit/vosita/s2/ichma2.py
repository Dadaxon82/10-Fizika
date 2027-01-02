# dars ichidagi laboratoriyada til tugmalari va «Mavzuga» ko'rinmasin; alohida ochilganda ko'rinsin.  python -m s2.ichma2 <nom> [mavzu…]   PAR, CHEGARA;  natija: s2/natija/ichma-<nom>.jsonl (borlari o'tkaziladi)
ILDIZ=__import__('os').environ.get('F10_ILDIZ') or __import__('os').path.abspath(__file__+'/../../../..').replace('\\','/')   # loyiha papkasi
VOSITA=__import__('os').path.abspath(__file__+'/../..').replace('\\','/')
import sys,json,os,time
from umumiy import *
from s2.ovoz_farq import T
JS="()=>['tillar','mavzuga'].map(i=>{const e=document.getElementById(i);return e?[e.hidden,getComputedStyle(e).display,e.getClientRects().length]:null})"
async def main(nom,TT):
    f=f's2/natija/ichma-{nom}.jsonl'; bor={(o['mavzu'],o['til']) for o in map(json.loads,open(f,encoding='utf-8'))} if os.path.exists(f) else set(); s,port=server.start(ROOT); t0=time.time(); ch=float(os.environ.get('CHEGARA','540'))
    async with async_playwright() as pw:
        br=await launch(pw); sem=asyncio.Semaphore(int(os.environ.get('PAR','5')))
        async def bir(t,l):
            async with sem:
                if time.time()-t0>ch: return
                c=await ctx(br); p=await c.new_page(); log=watch(p); t1=time.time(); r=dict(mavzu=t,til=l,ok=False)
                try:
                    await p.route('**/*.mp3',lambda q:q.abort()); await p.goto(url(port,l,f'mavzu-{t}'),wait_until='domcontentloaded',timeout=60000); await p.evaluate("document.querySelector('.lab-wrap').scrollIntoView({behavior:'instant'})"); h=await p.wait_for_selector('.lab-wrap iframe',state='attached'); fr=await h.content_frame()
                    await fr.wait_for_selector('#tillar',state='attached',timeout=60000); await fr.wait_for_load_state('domcontentloaded',timeout=60000); a=await fr.evaluate(JS); til=await fr.evaluate("document.documentElement.lang")
                    await p.goto(url(port,l,f'lab-{t}'),wait_until='domcontentloaded',timeout=60000); b=await p.evaluate(JS); k=[x for x in log['console']+log['pageerror']+log['bad'] if 'ERR_FAILED' not in x]
                    r.update(ichkarida=a,alohida=b,lab_tili=til,log=k[:3],ok=not(any(z is None or z[2] for z in a) or any(z is None or not z[2] for z in b) or not til.startswith(l) or k),brauzer=br.version)
                except Exception as e: r['xato']=repr(e)[:300]
                r['s']=round(time.time()-t1,1); open(f,'a',encoding='utf-8').write(json.dumps(r,ensure_ascii=False)+'\n'); await c.close()
        await asyncio.gather(*[bir(t,l) for t in TT for l in PRE if (t,l) not in bor]); await br.close()
    D=[json.loads(x) for x in open(f,encoding='utf-8')]; print('sahifa',len(D),'o‘tdi',sum(o['ok'] for o in D),'xato',[(o['mavzu'],o['til'],str(o)[:200]) for o in D if not o['ok']][:6],round(time.time()-t0),'s')
if __name__=='__main__': asyncio.run(main(sys.argv[1],[x for x in sys.argv[2:] if x in T] or T))
