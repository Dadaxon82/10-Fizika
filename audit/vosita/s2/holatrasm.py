# Berilgan holatdagi 3D sahna surati: python -m s2.holatrasm <chiqish.jpg> "1-5|{'al':60}|l1,H|1" ...   (oxirgi son: vaqt ulushi 0..1)
ILDIZ=__import__('os').environ.get('F10_ILDIZ') or __import__('os').path.abspath(__file__+'/../../../..').replace('\\','/')   # loyiha papkasi
VOSITA=__import__('os').path.abspath(__file__+'/../..').replace('\\','/')
import asyncio,sys,ast,io,os
import server,bt
from PIL import Image,ImageDraw
from s2.ovoz_farq import yukla
from playwright.async_api import async_playwright
R=ILDIZ
async def main(out,X):
    srv,port=server.start(R); I=[None]*len(X)
    async with async_playwright() as pw:
        br=await bt.launch(pw); sm=asyncio.Semaphore(int(os.environ.get('PAR','5')))
        async def bir(n,x):
            async with sm:
                t,q,o,u,*yng=x.split('|'); q=ast.literal_eval(q); c=await bt.ctx(br,*map(int,os.environ.get('OLCHAM','1366x768').split('x'))); p=await c.new_page()
                await p.goto(f'http://127.0.0.1:{port}/10-Fizika/lab-{t}.html',wait_until='load',timeout=60000); await p.wait_for_function("window.F10LAB&&F10LAB.S&&document.querySelector('#yuk').hidden",timeout=60000)
                await p.evaluate("([q,o])=>{F10LAB.qoy(q);F10LAB.korsat(o)}",[q,[k for k in o.split(',') if k]]); await p.wait_for_timeout(300)
                if 'B' in yng: await p.evaluate("async([t,o])=>{await F10LAB.S.och(document.querySelector('#sahna'),'lab',t,{...F10LAB.q});F10LAB.korsat(o)}",[yukla(f'{R}/js/l-{t}.js')['t'],[k for k in o.split(',') if k]])
                for k in yng:
                    if k!='B': await p.evaluate("k=>F10LAB.S.kamera(k,true)",k)
                await p.evaluate("u=>{F10LAB.tt=1e9;const T=F10LAB.S.tj.vaqt?F10LAB.S.tj.vaqt(F10LAB.q):0;F10LAB.tt=T*u}",float(u)); await p.wait_for_timeout(1500)
                b=await p.locator('#sahna').screenshot(type='jpeg',quality=80); im=Image.open(io.BytesIO(b)).convert('RGB'); ImageDraw.Draw(im).text((8,8),x,fill=(255,0,0)); I[n]=im; await c.close()
        await asyncio.gather(*[bir(n,x) for n,x in enumerate(X)]); await br.close()
    k=min(int(os.environ.get('USTUN','4')),len(I)); w=max(i.width for i in I); hh=max(i.height for i in I); r=(len(I)+k-1)//k; V=Image.new('RGB',(w*k,hh*r),'white')
    for n,i in enumerate(I): V.paste(i,((n%k)*w,(n//k)*hh))
    if V.width>1900: V=V.resize((1900,int(V.height*1900/V.width)))
    V.save(out,quality=85); print(V.size)
asyncio.run(main(sys.argv[1],sys.argv[2:]))
