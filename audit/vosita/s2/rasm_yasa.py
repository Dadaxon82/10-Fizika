# Mashq va masala kartalarining muqova rasmi va bayondagi 3D model tasvirlarini hozirgi sahnadan olish: 960x600, harakatning 0,45 qismida.
#   python -m s2.rasm_yasa muqova <papka> [uz ru en] [mashq masala] [mavzu…]      muqova varag'i: img/t-<mavzu>-<M|P>.webp (kartalar ustma-ust), 1.1 da img/s-<ID>.webp
#   python -m s2.rasm_yasa dars <papka> [uz ru en] [T7_1M01 …]                    bayon rasmi: ro'yxat s2/dars_rasm.json
ILDIZ=__import__('os').environ.get('F10_ILDIZ') or __import__('os').path.abspath(__file__+'/../../../..').replace('\\','/')   # loyiha papkasi
VOSITA=__import__('os').path.abspath(__file__+'/../..').replace('\\','/')
import asyncio,io,json,os,re,sys,time
import server,bt
from PIL import Image
from playwright.async_api import async_playwright
from s2.ovoz_farq import T
from s2.shkala import INIT
R=ILDIZ; PRE={'uz':'','ru':'ru-','en':'en-'}; SIFAT=int(os.environ.get('SIFAT','78')); TAS="(()=>{let s=20270101;Math.random=()=>{s=s*16807%2147483647;return(s-1)/2147483646}})();"
HARF="Promise.all(['800 40px Inter','700 40px Inter','600 40px Inter','italic 700 40px Inter',\"700 40px 'JetBrains Mono'\"].map(f=>document.fonts.load(f,'Aя0,κ₁'))).then(x=>x.map(y=>y.length))"      # kanvas yozuvi uchun shriftlar oldindan yuklanadi
QOY=r"""async([id,q,oq,kam,u,yal])=>{const k=F10M.K.find(k=>k.p.id===id);for(const x of document.querySelectorAll('.s3.keng'))x.classList.remove('keng');if(!await k.och())return null;const S=F10M.S;S.toxta=true;k.s3.classList.add('keng');
 for(const x of k.s3.querySelectorAll('.s3-sub,.s3-och'))x.style.display='none';S.olcham();if(yal){const h=S.Q.holat;S.Q.holat=(a,b)=>{const f=h(a,b);return{...f,oq:f.oq.map(x=>({...x,n:false}))}}}if(q){S.ozgart({...q});S.qv=0;S.chiz()}
 const T=S.tj?.vaqt?S.tj.vaqt(S.q):0,OQ=oq??k.p.shart.at(-1)[1].oq??[];S.tt=T*u;S.korsat(OQ,false);S.kamera(kam||'umumiy',true);S.tt=T*u;S.ko=1;S.t=1;S.tw=null;S.kir=true;S.nk='';S.yk='';S.chiz();S.kir=true;S.nk='';S.chiz();
 const Y=[];for(const s of S.S)if(s.g.visible)Y.push(s.el.textContent);for(const y of S.Y)Y.push(y.el.textContent);
 S.sc.traverse(e=>{const c=e.material?.map?.image;if(c?.getContext&&__sh.has(c)){let v=true;for(let p=e;p;p=p.parent)v=v&&p.visible;if(v)for(const x of __sh.get(c).t)Y.push(x[0])}});
 await new Promise(r=>requestAnimationFrame(()=>requestAnimationFrame(()=>setTimeout(r,60))));return{Y,T,oq:OQ,chiqqan:S.S.filter(s=>s.g.visible).map(s=>s.el.textContent)}}"""
LAHZA=json.load(open('s2/muqova_lahza.json',encoding='utf-8'))      # strelkasi faqat shu lahzada to'g'ri keladigan kartalar (zarbadan keyin, aylana yoki ko'prikning yuqori/pastki nuqtasi)
async def yonalt(p):
    d=os.environ.get('JS')      # JS=<papka/> — loyihadagi fayl o'rniga sinovdagi js/masala.js, js/lab4.js
    if d: await p.route(lambda u:os.path.exists(d+u.split('?')[0].rsplit('/',1)[-1]) and '/js/' in u,lambda q:q.fulfill(path=d+q.request.url.split('?')[0].rsplit('/',1)[-1],content_type='text/javascript; charset=utf-8'))
async def sahifa(br,port,l,pg):
    c=await bt.ctx(br,960,600,reduced_motion='reduce'); await c.add_init_script(INIT); await c.add_init_script(TAS); p=await c.new_page(); await yonalt(p); p.set_default_timeout(90000); p.xato=[]; p.on('pageerror',lambda e:p.xato.append(str(e)[:200]))
    await p.goto(f'http://127.0.0.1:{port}/10-Fizika/{PRE[l]}{pg}.html',wait_until='load'); await p.wait_for_function('window.F10M&&F10M.K&&F10M.K.length'); await p.add_style_tag(content='.s3-bar{display:none!important}.s3.keng{border:0!important;border-radius:0!important;box-shadow:none!important;outline:0!important}.s3.keng canvas{border:0!important;border-radius:0!important}html{scrollbar-width:none}'); H=await p.evaluate(HARF); assert all(H),H; return c,p
async def ol(p,i,q=None,oq=None,kam=None,u=.45,yal=False):
    r=await p.evaluate(QOY,[i,q,oq,kam,u,yal]); assert r,('ochilmadi',i); b=await p.screenshot(type='png'); im=Image.open(io.BytesIO(b)).convert('RGB'); assert im.size==(960,600),im.size; return im,r
async def muqova(D,LL,PP,TT):
    s,port=server.start(R); os.makedirs(D,exist_ok=True); J=[(l,w,t) for t in TT for w in PP for l in LL if not os.path.exists(f"{D}/{l}-{t}-{'M' if w=='mashq' else 'P'}.json")]; t0=time.time()
    async with async_playwright() as pw:
        br=await bt.launch(pw); sm=asyncio.Semaphore(int(os.environ.get('PAR','3')))
        async def ish(l,w,t):
            async with sm:
                if time.time()-t0>float(os.environ.get('CHEGARA','100000')): return
                H='M' if w=='mashq' else 'P'
                try:
                    c,p=await sahifa(br,port,l,f'{w}-{t}'); ID=await p.evaluate('F10M.K.map(k=>k.p.id)'); I=[]; Z={}
                    for i in ID: im,r=await ol(p,i,u=LAHZA.get(i,.45)); I.append(im); Z[i]=r
                    X=p.xato; await c.close()
                except Exception as e: print('XATO',l,w,t,repr(e)[:200]); return
                if t=='1-1':
                    for i,im in zip(ID,I): im.save(f'{D}/{l}-s-{i}.webp',quality=SIFAT,method=6)
                else:
                    V=Image.new('RGB',(960,600*len(I)))
                    for n,im in enumerate(I): V.paste(im,(0,600*n))
                    V.save(f'{D}/{l}-t-{t}-{H}.webp',quality=SIFAT,method=6)
                json.dump({'ID':ID,'K':Z,'xato':X},open(f'{D}/{l}-{t}-{H}.json','w',encoding='utf-8'),ensure_ascii=False)
        await asyncio.gather(*[ish(*j) for j in J]); await br.close()
    print('varaq',len(J),round(time.time()-t0),'s')
async def dars(D,LL,II):
    s,port=server.start(R); os.makedirs(D,exist_ok=True); X=json.load(open('s2/dars_rasm.json',encoding='utf-8')); G={}; t0=time.time(); YM={}
    for i,o in X.items():
        if II and i not in II: continue
        m=re.match(r'T(\d)_(\d)([MP])',i); G.setdefault(('mashq' if m[3]=='M' else 'masala')+f'-{m[1]}-{m[2]}',[]).append((i,o))
    async with async_playwright() as pw:
        br=await bt.launch(pw); sm=asyncio.Semaphore(int(os.environ.get('PAR','3')))
        async def ish(l,pg,K):
            async with sm:
                c,p=await sahifa(br,port,l,pg)
                for i,o in K: im,r=await ol(p,o.get('karta',i),o.get('q'),o.get('oq'),o.get('kam'),o.get('u',.45),True); im.save(f'{D}/{l}-s-{i}.webp',quality=SIFAT,method=6); YM[l,i]=r
                if p.xato: print('XATO',l,pg,p.xato[:2])
                await c.close()
        await asyncio.gather(*[ish(l,pg,K) for pg,K in G.items() for l in LL]); await br.close()
    f=f'{D}/dars.json'; O=json.load(open(f,encoding='utf-8')) if os.path.exists(f) else {}
    for (l,i),r in YM.items(): O.setdefault(i,{})[l]=r
    json.dump(O,open(f,'w',encoding='utf-8'),ensure_ascii=False); print('rasm',len(YM),round(time.time()-t0),'s')
LAB=r"""async()=>{for(let n=0;n<200&&!(window.F10LAB?.S?.sc);n++)await new Promise(r=>setTimeout(r,50));const S=F10LAB.S,h=S.host;await S.och(h,'lab',F10_L.t,{...S.q});S.toxta=true;h.style.cssText+=';position:fixed;inset:0;z-index:99999;width:960px;height:600px;max-width:none;max-height:none;margin:0;border:0;border-radius:0;aspect-ratio:auto';
 for(const x of h.children)if(x.tagName!=='CANVAS'&&!x.classList.contains('yorliqlar'))x.style.display='none';for(let e=h.parentElement;e;e=e.parentElement){e.style.transform='none';e.style.contain='none';e.style.filter='none';e.style.backdropFilter='none'}
 S.olcham();const T=S.tj?.vaqt?S.tj.vaqt(S.q):0;S.korsat([],false);S.kamera('umumiy',true);S.tt=T*.45;S.ko=1;S.t=1;S.tw=null;S.kir=true;S.nk='';S.yk='';S.chiz();S.kir=true;S.nk='';S.chiz();const Y=[];
 S.sc.traverse(e=>{const c=e.material?.map?.image;if(c?.getContext&&__sh.has(c)){let v=true;for(let p=e;p;p=p.parent)v=v&&p.visible;if(v)for(const x of __sh.get(c).t)Y.push(x[0])}});
 await new Promise(r=>requestAnimationFrame(()=>requestAnimationFrame(()=>setTimeout(r,60))));return{Y,T,q:{...S.q}}}"""
async def lab(D,LL,TT):
    s,port=server.start(R); os.makedirs(D,exist_ok=True); t0=time.time(); O={}
    async with async_playwright() as pw:
        br=await bt.launch(pw); sm=asyncio.Semaphore(int(os.environ.get('PAR','3')))
        async def ish(l,t):
            async with sm:
                c=await bt.ctx(br,960,600,reduced_motion='reduce'); await c.add_init_script(INIT); await c.add_init_script(TAS); p=await c.new_page(); await yonalt(p); p.set_default_timeout(90000); X=[]; p.on('pageerror',lambda e:X.append(str(e)[:200]))
                await p.goto(f'http://127.0.0.1:{port}/10-Fizika/{PRE[l]}lab-{t}.html',wait_until='load'); await p.add_style_tag(content='canvas{border:0!important;border-radius:0!important}html{scrollbar-width:none}')
                H=await p.evaluate(HARF); assert all(H),H; r=await p.evaluate(LAB); im=Image.open(io.BytesIO(await p.screenshot(type='png'))).convert('RGB'); im.save(f"{D}/{l}-lab-{t.replace('-','.')}.webp",quality=SIFAT,method=6); O.setdefault(t,{})[l]=r
                if X: print('XATO',l,t,X[:2])
                await c.close()
        await asyncio.gather(*[ish(l,t) for t in TT if t!='1-1' for l in LL]); await br.close()
    json.dump(O,open(f'{D}/lab.json','w',encoding='utf-8'),ensure_ascii=False); print('lab',sum(map(len,O.values())),round(time.time()-t0),'s')
if __name__=='__main__':
    a=sys.argv[1:]; LL=[x for x in a[2:] if x in PRE] or list(PRE)
    if a[0]=='muqova': asyncio.run(muqova(a[1],LL,[x for x in a[2:] if x in('mashq','masala')] or ['mashq','masala'],[x for x in a[2:] if x in T] or list(T)))
    elif a[0]=='lab': asyncio.run(lab(a[1],LL,[x for x in a[2:] if x in T] or list(T)))
    else: asyncio.run(dars(a[1],LL,[x for x in a[2:] if re.match(r'T\d_',x)]))
