# Har bir sahna turidan bitta surat (jadval ko'rinishida).   python -m s2.tur_rasm <chiqish-old qo'shimcha> [id…]
ILDIZ=__import__('os').environ.get('F10_ILDIZ') or __import__('os').path.abspath(__file__+'/../../../..').replace('\\','/')   # loyiha papkasi
VOSITA=__import__('os').path.abspath(__file__+'/../..').replace('\\','/')
import asyncio,io,json,sys,os
import bt
from umumiy import *
from PIL import Image,ImageDraw,ImageFont
KOD="""async id=>{const k=F10M.K.find(x=>x.p.id===id);k.el.scrollIntoView({block:'center'});if(!await k.och())return 'ochilmadi';const S=F10M.S;S.soat=false;k.s3.scrollIntoView({block:'center',behavior:'instant'});for(let i=0;i<50&&!S.kor;i++)await new Promise(r=>setTimeout(r,60));await new Promise(r=>setTimeout(r,300));S.kamera('umumiy',true);S.korsat([],false);S.tt=(S.tj&&S.tj.vaqt?S.tj.vaqt(S.q):0)*.4;S.kir=true;S.nk='';S.ko=1;S.t=1;S.chiz();return 'ok'}"""
async def main(out,I):
    T=json.load(open('s2/natija/sahna-tur.json')); J=[(a,v[0],len(v)) for a,v in T] if not I else [(i,i,1) for i in I]; s,port=server.start(ROOT); R={}
    async with async_playwright() as pw:
        br=await launch(pw); sem=asyncio.Semaphore(3)
        async def ish(a,i,n):
            async with sem:
                t=i[1:i.index('M' if 'M' in i else 'P')].replace('_','-'); sah=('mashq-' if 'M' in i else 'masala-')+t; c=await bt.ctx(br,900,768); p=await c.new_page(); p.set_default_timeout(90000)
                try:
                    await p.goto(url(port,'uz',sah),wait_until='load'); await p.wait_for_function('window.F10M'); r=await p.evaluate(KOD,i); el=p.locator(f'.mk[data-mid="{i}"] .s3 canvas').first.locator('xpath=..')
                    im=Image.open(io.BytesIO(await el.screenshot())).convert('RGB'); R[a]=(im,f'{a} ×{n} {i} {r if r!="ok" else ""}')
                except Exception as e: R[a]=(Image.new('RGB',(400,250),'red'),f'{a} {i} {e!r}'[:60])
                await c.close()
        await asyncio.gather(*[ish(*j) for j in J]); await br.close()
    fo=ImageFont.truetype('arial.ttf',13); W,H=330,206; K=5; L=[R[a] for a,_,_ in J]
    for b in range(0,len(L),25):
        q=L[b:b+25]; n=(len(q)+K-1)//K; B=Image.new('RGB',(W*K+4*K,(H+4)*n),'white'); d=ImageDraw.Draw(B)
        for m,(im,t) in enumerate(q):
            x,y=(m%K)*(W+4),(m//K)*(H+4); B.paste(im.resize((W,H)),(x,y)); d.rectangle((x,y+H-17,x+d.textlength(t,font=fo)+6,y+H),fill='white'); d.text((x+3,y+H-16),t,fill='black',font=fo)
        B.save(f'{out}-{b//25}.jpg',quality=88); print(f'{out}-{b//25}.jpg',B.size)
if __name__=='__main__': asyncio.run(main(sys.argv[1],sys.argv[2:]))
