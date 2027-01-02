# Bitta karta sahnasining harakatdagi bir necha lahzasi.   python -m s2.vaqt_rasm <chiqish.jpg> <ulushlar: 0,.2,1> <til:ID[:kamera]>…   (env ESKI=papka/)
ILDIZ=__import__('os').environ.get('F10_ILDIZ') or __import__('os').path.abspath(__file__+'/../../../..').replace('\\','/')   # loyiha papkasi
VOSITA=__import__('os').path.abspath(__file__+'/../..').replace('\\','/')
import asyncio,io,re,sys,os
import bt
from umumiy import *
from PIL import Image,ImageDraw,ImageFont
OCH="""async([id,kam])=>{const k=F10M.K.find(x=>x.p.id===id);k.el.scrollIntoView({block:'center'});if(!await k.och())return 'ochilmadi';const S=F10M.S;S.soat=false;S.toxta=true;k.s3.scrollIntoView({block:'center',behavior:'instant'});for(let i=0;i<50&&!S.kor;i++)await new Promise(r=>setTimeout(r,60));await new Promise(r=>setTimeout(r,300));S.kamera(kam,true);if(S.tw){S.cam.position.copy(S.tw.b);S.ctl.target.copy(S.tw.d);S.tw=null;S.ctl.update()}const o=k.p.shart.flatMap(x=>x[1].oq||[]);S.korsat([...new Set(o)],false);return S.tj&&S.tj.vaqt?S.tj.vaqt(S.q):0}"""
KADR="""([T,u])=>{const S=F10M.S;S.tt=T*u;S.kir=true;S.nk='';S.ko=1;S.t=1;S.chiz()}"""
async def main(out,U,J):
    s,port=server.start(ROOT); F=[]; E=os.environ.get('ESKI')
    async with async_playwright() as pw:
        br=await launch(pw)
        for j in J:
            til,i,kam=(j.split(':')+['umumiy'])[:3]; t=i[1:i.index('M' if 'M' in i else 'P')].replace('_','-'); c=await bt.ctx(br,900,768); p=await c.new_page(); p.set_default_timeout(90000)
            if E:
                async def h(r): await r.fulfill(path=f'{E}masala.js',content_type='text/javascript')
                await p.route(re.compile(r'/js/masala\.js'),h)
            await p.goto(url(port,til,('mashq-' if 'M' in i else 'masala-')+t),wait_until='load'); await p.wait_for_function('window.F10M'); T=await p.evaluate(OCH,[i,kam]); q=[]
            for u in U:
                await p.evaluate(KADR,[T,u]); im=Image.open(io.BytesIO(await p.locator(f'.mk[data-mid="{i}"] .s3 canvas').first.locator('xpath=..').screenshot())).convert('RGB'); d=ImageDraw.Draw(im); fo=ImageFont.truetype('arial.ttf',16); x=f'{til} {i} {kam} t={T*u:.2f}'; d.rectangle((0,im.height-22,d.textlength(x,font=fo)+8,im.height),fill='white'); d.text((4,im.height-20),x,fill='black',font=fo); q.append(im)
            F.append(q); await c.close(); print(j,T)
        await br.close()
    w=max(a.width for q in F for a in q); hs=[max(a.height for a in q) for q in F]; B=Image.new('RGB',((w+6)*len(U),sum(hs)+6*len(hs)),'white'); y=0
    for q,h in zip(F,hs):
        for n,a in enumerate(q): B.paste(a,(n*(w+6),y))
        y+=h+6
    if B.width>1900: B=B.resize((1900,round(B.height*1900/B.width)))
    B.save(out,quality=90); print(out,B.size)
if __name__=='__main__': asyncio.run(main(sys.argv[1],[float(x) for x in sys.argv[2].split(',')],sys.argv[3:]))
