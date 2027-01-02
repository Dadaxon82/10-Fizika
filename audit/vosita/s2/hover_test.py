# Sichqoncha test varianti ustida turganda matn kontrasti: 306 bayon va mashq sahifasi, ikki rejim, har testdan birinchi savolning hamma varianti.  python -m s2.hover_test <nom>   (PAR)
ILDIZ=__import__('os').environ.get('F10_ILDIZ') or __import__('os').path.abspath(__file__+'/../../../..').replace('\\','/')   # loyiha papkasi
VOSITA=__import__('os').path.abspath(__file__+'/../..').replace('\\','/')
import asyncio,json,os,sys,time
from bt import *
from s2 import kontrast2 as K
from s2.ovoz_farq import T
async def main(nom):
    t0=time.time(); fl=f's2/natija/hover-test-{nom}.jsonl'; bor={(o['f'],o['rejim']) for o in map(json.loads,open(fl,encoding='utf-8'))} if os.path.exists(fl) else set(); s,port=server.start(ROOT); Q={th:[f'{p}{u}-{t}.html' for t in T for u in('mavzu','mashq') for p in('','ru-','en-') if (f'{p}{u}-{t}.html',th) not in bor] for th in('light','dark')}; f='('+K.JS+')(false).x'
    async with async_playwright() as pw:
        br=await pw.chromium.launch(channel='msedge',headless=True,args=['--blink-settings=imagesEnabled=false'])
        async def ish(th):
            c,p=await K.sahifa(br,th)
            while Q[th]:
                a=Q[th].pop(0); r={'f':a,'rejim':th,'variant':0,'hover':0,'x':{}}
                try:
                    await p.goto(f'http://127.0.0.1:{port}/10-Fizika/{a}',wait_until='load',timeout=60000); n=await p.evaluate("()=>{window.__T=[...document.querySelectorAll('.quiz')].flatMap(z=>[...z.querySelectorAll('.q')].slice(0,1).flatMap(q=>[...q.querySelectorAll('label')]));return __T.length}"); r['variant']=n
                    for i in range(n):
                        b=await p.evaluate("i=>{const e=__T[i];window.__ILDIZ=e;e.scrollIntoView({block:'center',behavior:'instant'});const r=e.getBoundingClientRect();return [r.x+r.width/2,r.y+r.height/2]}",i); await p.mouse.move(*b); r['hover']+=await p.evaluate("i=>__T[i].matches(':hover')",i); r['x'].update(await p.evaluate(f))
                except Exception as e: r['xato']=repr(e)[:160]
                open(fl,'a',encoding='utf-8').write(json.dumps(r,ensure_ascii=False)+'\n')
            await c.close()
        await asyncio.gather(*[ish(th) for th in('light','dark') for _ in range(max(1,int(os.environ.get('PAR','6'))//2))]); await br.close()
    O=[json.loads(x) for x in open(fl,encoding='utf-8')]; B=[o for o in O if o['x'] or o.get('xato') or o['hover']<o['variant'] or not o['variant']]; print('ko‘rinish',len(O),'variant',sum(o['variant'] for o in O),'ustida turdi',sum(o['hover'] for o in O),'yetarsiz yoki xato',len(B),round(time.time()-t0),'s'); [print(o['f'],o['rejim'],o['variant'],o['hover'],str(o['x'])[:200],o.get('xato')) for o in B[:8]]
asyncio.run(main(sys.argv[1]))
