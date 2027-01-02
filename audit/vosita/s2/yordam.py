# Mashq va masalalardagi «Yordam» qutisi telefon kengligida: matn sig'adimi, sahifa yonga surilmaydimi, rang va chetki joy to'g'rimi.  python -m s2.yordam <nom>   (PAR)
ILDIZ=__import__('os').environ.get('F10_ILDIZ') or __import__('os').path.abspath(__file__+'/../../../..').replace('\\','/')   # loyiha papkasi
VOSITA=__import__('os').path.abspath(__file__+'/../..').replace('\\','/')
import asyncio,json,os,sys,time
from bt import *
from s2.ovoz_farq import T
JS="""async()=>{const w=ms=>new Promise(r=>setTimeout(r,ms));F10M.ovoz.ayt=async()=>{};const X=[];let n=0;for(let i=0;i<4;i++){document.querySelectorAll('.mk [data-o="yordam"]').forEach(b=>b.click());await w(30)}for(const y of document.querySelectorAll('.yor')){if(y.hidden||!y.children.length){X.push(['bo‘sh',y.closest('.mk')?.id]);continue}n++;const s=getComputedStyle(y),l=getComputedStyle(y.querySelector('li'));if(y.scrollWidth>y.clientWidth+1)X.push(['sig‘magan',y.closest('.mk')?.id,y.scrollWidth,y.clientWidth]);if(l.color!==s.color||s.color!=='rgb(66, 32, 6)')X.push(['rang',l.color]);if(s.paddingLeft!=='32px')X.push(['chet',s.paddingLeft])}if(document.documentElement.scrollWidth>innerWidth+1)X.push(['yonga suriladi',document.documentElement.scrollWidth]);return {n,X}}"""
async def main(nom):
    F=[f'{p}{u}-{t}.html' for t in T for u in('mashq','masala') for p in('','ru-','en-')]; O=[]; s,port=server.start(ROOT); t0=time.time(); Q=list(enumerate(F))
    async with async_playwright() as pw:
        br=await pw.chromium.launch(channel='msedge',headless=True,args=['--blink-settings=imagesEnabled=false'])
        async def ish(k):
            c=await ctx(br,390,844,'dark' if k%2 else 'light'); await c.add_init_script("const g=HTMLCanvasElement.prototype.getContext;HTMLCanvasElement.prototype.getContext=function(t,...a){return /webgl/.test(t)?null:g.call(this,t,...a)}"); p=await c.new_page()
            while Q:
                i,f=Q.pop(0)
                try: await p.goto(f'http://127.0.0.1:{port}/10-Fizika/{f}',wait_until='load',timeout=60000); await p.wait_for_function('window.F10M',timeout=30000); r=await p.evaluate(JS)
                except Exception as e: r={'n':0,'X':[['SINOV',repr(e)[:160]]]}
                O.append({'f':f,'rejim':'dark' if k%2 else 'light',**r})
            await c.close()
        await asyncio.gather(*[ish(k) for k in range(int(os.environ.get('PAR','6')))]); await br.close()
    json.dump(O,open(f's2/natija/yordam-{nom}.json','w',encoding='utf-8'),ensure_ascii=False); x=[o for o in O if o['X']]; print('sahifa',len(O),'quti',sum(o['n'] for o in O),'xatoli sahifa',len(x),round(time.time()-t0),'s'); [print(o['f'],o['X'][:3]) for o in x[:12]]
asyncio.run(main(sys.argv[1]))
