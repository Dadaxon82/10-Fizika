# Umumiy sahifalarda foydalanuvchi ma'lumoti bor holat: natijalarim (saqlangan javoblar bilan), o'qituvchi sahifasi (hamma bo'lim ochiq), haqida.  python -m s2.kontrast_umumiy
ILDIZ=__import__('os').environ.get('F10_ILDIZ') or __import__('os').path.abspath(__file__+'/../../../..').replace('\\','/')   # loyiha papkasi
VOSITA=__import__('os').path.abspath(__file__+'/../..').replace('\\','/')
import asyncio,json
from bt import *
from s2 import kontrast2 as K
YECH="""()=>{for(const s of document.querySelectorAll('[data-ans]')){const A=JSON.parse(s.dataset.ans),I=[...s.querySelectorAll('.ans-row input[type=text]')];I.forEach((i,k)=>{i.value=String(A[k][0]).replace('.',',')+(A[k][1]?' '+F7.eb(A[k][1]):'');i.dispatchEvent(new Event('input',{bubbles:true}))});s.querySelector('[data-check-ans]')?.click()}for(const z of document.querySelectorAll('.quiz')){z.querySelectorAll('.q').forEach((q,i)=>{const v=q.querySelectorAll('input');v[(+q.dataset.a+i%2)%v.length]?.click()});z.querySelector('[data-check]')?.click()}}"""
HOLAT=r"""()=>(document.body.innerText.match(/\d+ ?\/ ?\d+/g)||[]).filter(x=>!/^0/.test(x)).slice(0,5)"""
async def main():
    O=[]; s,port=server.start(ROOT); u=lambda l,f:f"http://127.0.0.1:{port}/10-Fizika/{K.PRE[l]}{f}.html"
    async with async_playwright() as pw:
        br=await launch(pw)
        async def ish(l,th):
            c=await ctx(br,1366,768,th); await c.add_init_script(K.TINCH); p=await c.new_page(); p.on('dialog',lambda d: asyncio.ensure_future(d.dismiss()))
            for f in('mavzu-2-5','mavzu-1-1','mashq-2-5'): await p.goto(u(l,f),wait_until='load',timeout=60000); await p.wait_for_function('window.F7||window.F10M'); await p.evaluate(YECH); await p.wait_for_timeout(120)
            for f in('natijalarim','oqituvchi','haqida'):
                await p.goto(u(l,f),wait_until='load',timeout=60000); await p.wait_for_timeout(300); await p.evaluate("document.querySelectorAll('details').forEach(d=>d.open=true)"); r=await p.evaluate('('+K.JS+')(false)'); O.append({'f':K.PRE[l]+f+'.html','rejim':th,'n':r['n'],'x':r['x'],'holat':await p.evaluate(HOLAT)})
            await c.close()
        await asyncio.gather(*[ish(l,th) for l in('uz',) for th in('light','dark')]); await br.close()
    json.dump(O,open('s2/natija/kontrast-umumiy.json','w',encoding='utf-8'),ensure_ascii=False)
    for o in O: print(o['f'],o['rejim'],o['n'],o['holat'],[(k[-70:],v[:4],v[6]) for k,v in o['x'].items()][:5])
asyncio.run(main())
