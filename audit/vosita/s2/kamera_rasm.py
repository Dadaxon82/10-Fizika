# Kamera tugmalari va bosqich kameralari suratlari: bir necha JS variantini yonma-yon qo'yadi.
#   python -m s2.kamera_rasm <chiqish.jpg> <variant,variant…> <til:sahifa:ID:tugma|#bosqich[:{"q":…}]>…       variant: hozir | papka (masala.js, lab4.js bor joy)
ILDIZ=__import__('os').environ.get('F10_ILDIZ') or __import__('os').path.abspath(__file__+'/../../../..').replace('\\','/')   # loyiha papkasi
VOSITA=__import__('os').path.abspath(__file__+'/../..').replace('\\','/')
import asyncio,io,json,re,sys,os
import bt
from umumiy import *
from PIL import Image,ImageDraw,ImageFont
OCH="""async([id,w,q])=>{const k=F10M.K.find(x=>x.p.id===id);k.el.scrollIntoView({block:'center'});if(!await k.och())return 'ochilmadi';const S=F10M.S;S.soat=false;k.s3.scrollIntoView({block:'center',behavior:'instant'});for(let i=0;i<50&&!S.kor;i++)await new Promise(r=>setTimeout(r,60));await new Promise(r=>setTimeout(r,300));
 if(q)S.ozgart(q);if(w[0]==='#'){const x=k.p.shart[+w.slice(1)-1][1];k.kam(x.k||'umumiy');S.korsat(x.oq||[],false)}else k.el.querySelector(`[data-kam="${w}"]`).click();
 for(let i=0;i<200&&(i<8||S.tw);i++)await new Promise(r=>setTimeout(r,60));if(S.tw)return 'kamera yetib bormadi';S.tt=S.tj&&S.tj.vaqt?S.tj.vaqt(S.q):0;S.kir=true;S.nk='';S.ko=1;S.t=1;S.chiz();return [S.kn,[...S.oq].join()]}"""
LAB="""async([w,q,o])=>{const S=F10LAB.S;F10LAB.qoy({...F10LAB.q,...q});if(w[0]==='!'){S.kamera(w.slice(1),true);S.korsat(o,false);}else{S.korsat(o,false);document.querySelector(`[data-kam="${w}"]`).click()}for(let i=0;i<200&&(i<8||S.tw);i++)await new Promise(r=>setTimeout(r,60));if(S.tw)return 'kamera yetib bormadi';S.tt=S.tj&&S.tj.vaqt?S.tj.vaqt(S.q):0;S.kir=true;S.nk='';S.ko=1;S.t=1;S.chiz();return [S.kn,[...S.oq].join()]}"""
def almash(v):
    async def h(r): await r.fulfill(path=f"{v}/{'masala' if 'masala' in r.request.url else 'lab4'}.js",content_type='text/javascript')
    return h
async def main(out,V,J):
    s,port=server.start(ROOT); W=int(os.environ.get('W','1366')); F=[]; K=float(os.environ.get('DSF','1.5'))
    async with async_playwright() as pw:
        br=await launch(pw)
        for j in J:
            til,sah,i,w,*q=j.split(':',4); q=json.loads(q[0]) if q else None; qator=[]
            for v in V:
                c=await bt.ctx(br,W,844 if W<768 else 768,device_scale_factor=K); p=await c.new_page(); p.set_default_timeout(90000)
                if v!='hozir': await p.route(re.compile(r'/js/(masala|lab4)\.js'),almash(v))
                await p.goto(url(port,til,sah),wait_until='load')
                if sah.startswith('lab'):
                    await p.wait_for_function("window.F10LAB&&F10LAB.S&&F10LAB.S.tq&&document.querySelector('#yuk').hidden"); o=(q or {}).pop('_oq',[]); r=await p.evaluate(LAB,[w,q or {},o]); el=p.locator('#d3, .d3, canvas').first
                else: await p.wait_for_function('window.F10M'); r=await p.evaluate(OCH,[i,w,q]); el=p.locator(f'.mk[data-mid="{i}"] .s3 canvas').first; el=el.locator('xpath=..')
                im=Image.open(io.BytesIO(await el.screenshot())).convert('RGB'); d=ImageDraw.Draw(im); t=f'{til} {i} {w} {r} · {os.path.basename(v)}'; fo=ImageFont.truetype('arial.ttf',15); d.rectangle((0,im.height-22,d.textlength(t,font=fo)+10,im.height),fill='white'); d.text((5,im.height-20),t,fill='black',font=fo); qator.append(im); await c.close(); print(j,v,r,im.size)
            F.append(qator)
        await br.close()
    w=max(a.width for q in F for a in q); hs=[max(a.height for a in q) for q in F]; B=Image.new('RGB',((w+8)*len(V),sum(hs)+8*len(hs)),'white'); y=0
    for q,h in zip(F,hs):
        for n,a in enumerate(q): B.paste(a,(n*(w+8),y))
        y+=h+8
    B.save(out,quality=90); print(out,B.size)
if __name__=='__main__': asyncio.run(main(sys.argv[1],sys.argv[2].split(','),sys.argv[3:]))
