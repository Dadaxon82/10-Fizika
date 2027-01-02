# Mashq/masala kartasidagi 3D sahna surati: python -m s2.kartarasm <chiqish.jpg> "T1_2P03|{'a':3}|mg,N|1[|yaqin]" ...   (oxirgi son: vaqt ulushi 0..1; kalitlar o'rnida * — kartaning oxirgi qatori)
ILDIZ=__import__('os').environ.get('F10_ILDIZ') or __import__('os').path.abspath(__file__+'/../../../..').replace('\\','/')   # loyiha papkasi
VOSITA=__import__('os').path.abspath(__file__+'/../..').replace('\\','/')
import asyncio,sys,ast,io,os,re
import server,bt
from PIL import Image,ImageDraw
from playwright.async_api import async_playwright
R=ILDIZ
async def main(out,X):
    srv,port=server.start(R); I=[None]*len(X)
    async with async_playwright() as pw:
        br=await bt.launch(pw); sm=asyncio.Semaphore(int(os.environ.get('PAR','4')))
        async def bir(n,x):
            async with sm:
                i,q,o,u,*yng=x.split('|'); q=ast.literal_eval(q); b,m,tur=(re.match(r'T(\d)_(\d)([MP])',i) or re.match(r'()()([MP])',i)).groups(); b,m=b or '1',m or '1'; c=await bt.ctx(br,*map(int,os.environ.get('OLCHAM','1000x640').split('x'))); p=await c.new_page()
                if os.environ.get('ESKI'):
                    await p.route('**/js/masala.js*',lambda r: r.fulfill(body=open(os.environ['ESKI'],encoding='utf-8').read(),content_type='application/javascript'))
                    for f in os.listdir('s2/dalil/karta-oldin'):
                        if f.endswith('.js'): await p.route('**/js/'+f+'*',lambda r,q=None,f=f: r.fulfill(body=open('s2/dalil/karta-oldin/'+f,encoding='utf-8').read(),content_type='application/javascript'))
                await p.goto(f"http://127.0.0.1:{port}/10-Fizika/{'mashq' if tur=='M' else 'masala'}-{b}-{m}.html",wait_until='load',timeout=60000); await p.wait_for_function('window.F10M&&F10M.K',timeout=60000)
                await p.evaluate("""async([i,q,o,u,y])=>{const k=F10M.K.find(k=>k.p.id===i);await k.och();const S=F10M.S;S.ozgart({ga:90,...k.p.sahna.q,...q});if(o!=='*')S.korsat(o.split(',').filter(Boolean),false);S.soat=false;const T=S.tj?.vaqt?S.tj.vaqt(S.q):0;S.tt=T*u;S.kamera(y||'umumiy',true);S.kir=true;S.nk='';S.yurit();k.s3.id='f10rasm';k.s3.scrollIntoView({block:'center'})}""",[i,q,o,float(u),(yng or [''])[0]]); await p.wait_for_timeout(1600)
                b=await p.locator('#f10rasm').screenshot(type='jpeg',quality=80); im=Image.open(io.BytesIO(b)).convert('RGB'); ImageDraw.Draw(im).text((8,8),x,fill=(255,0,0)); I[n]=im; await c.close()
        await asyncio.gather(*[bir(n,x) for n,x in enumerate(X)]); await br.close()
    k=min(int(os.environ.get('USTUN','4')),len(I)); w=max(i.width for i in I); hh=max(i.height for i in I); r=(len(I)+k-1)//k; V=Image.new('RGB',(w*k,hh*r),'white')
    for n,i in enumerate(I): V.paste(i,((n%k)*w,(n//k)*hh))
    if V.width>1900: V=V.resize((1900,int(V.height*1900/V.width)))
    V.save(out,quality=85); print(V.size)
asyncio.run(main(sys.argv[1],sys.argv[2:]))
