# 918 masalaning 3D sahnasi: ochilishi, ekrandagi/yorliqdagi sonlar, javob ko'rinib qolishi, tugmalar.  python -m s2.sahna <nom> [til] [mavzu…]   PAR, QISM, CHEGARA, RASM=1
ILDIZ=__import__('os').environ.get('F10_ILDIZ') or __import__('os').path.abspath(__file__+'/../../../..').replace('\\','/')   # loyiha papkasi
VOSITA=__import__('os').path.abspath(__file__+'/../..').replace('\\','/')
import asyncio,json,sys,os,math,re,time
import server,bt
from s2.ovoz_farq import T
from playwright.async_api import async_playwright
R=os.environ.get('ILDIZ',ILDIZ); PRE={'uz':'','ru':'ru-','en':'en-'}
INIT="""(()=>{window.__ft=new Set();const p=CanvasRenderingContext2D.prototype,o=p.fillText;p.fillText=function(s){__ft.add(String(s));return o.apply(this,arguments)}})();"""
JS=r"""async i=>{const k=F10M.K[i],w=ms=>new Promise(r=>setTimeout(r,ms)),kd=()=>new Promise(r=>requestAnimationFrame(()=>requestAnimationFrame(r)));__ft.clear();k.el.querySelector('.s3').scrollIntoView({block:'center',behavior:'instant'});await kd();await w(60);const o={id:k.p.id,t:k.p.sahna.t,xato:[]};
 const ok=await k.och();o.och=ok;if(!ok)return o;const S=F10M.S;await w(250);await kd();
 {const r=k.el.querySelector('.s3').getBoundingClientRect();let c=0;for(const a of [.2,.5,.8])for(const b of [.25,.5,.75]){const e=document.elementsFromPoint(r.x+r.width*a,r.y+r.height*b).find(e=>/^(CANVAS|IMG)$/.test(e.tagName));c+=e?.tagName==='CANVAS'}o.ust=c;if(c<9)o.xato.push('sahna yopiq '+c+'/9')}
 const yl=new Set(),tq=S.tj;const kor=()=>k.el.querySelectorAll('.yl').forEach(e=>{if(!e.hidden&&e.textContent)yl.add(e.textContent)});kor();o.vaqt=null;
 if(tq&&tq.vaqt){S.soat=false;const v=tq.vaqt(S.q);o.vaqt=v;for(const f of [0,.35,.7,1,1.2]){S.tt=v*f;S.yk='';S.nk='';S.kor=true;S.kir=true;S.yurit?.();await kd();await kd();kor()}S.soat=true}
 const hol=S.Q.holat(S.q,S.t);const nom=[...new Set(hol.oq.map(z=>z.k))];for(const n of nom){S.korsat([n],false);S.nk='';S.kor=true;S.kir=true;S.yurit?.();await kd();await kd();kor()}
 o.yoz0=[...__ft];S.korsat(k.oxirgi(),false);for(const b of k.el.querySelectorAll('[data-kam]')){b.click();await w(30);if(b.getAttribute('aria-pressed')!=='true')o.xato.push('kamera '+b.dataset.kam)}
 for(const e of k.el.querySelectorAll('input[type=range][data-s]')){const a=e.value;for(const v of [e.min,e.max]){e.value=v;e.dispatchEvent(new Event('input',{bubbles:true}));await kd();const x=e.parentElement.querySelector('output').textContent;if(+x.replace('\u2212','-').replace(',','.')!==+v)o.xato.push('surgich '+e.dataset.s+' '+x+' '+v)}e.value=a;e.dispatchEvent(new Event('input',{bubbles:true}))}
 const t=[...__ft];o.yoz=t;o.yl=[...yl];o.bad=[...t,...o.yl].filter(x=>/NaN|undefined|Infinity|null/.test(x));const c=S.r.domElement;o.gl=[c.width,c.height,S.r.getContext().isContextLost()];o.asl=JSON.stringify(k.p.sahna.q)===JSON.stringify(k.p.sahna.q);return o}"""
async def sahifa(br,port,t,pg,l,rasm):
    c=await bt.ctx(br,1000,768); await c.add_init_script(INIT); p=await c.new_page(); log=bt.watch(p); O=[]; t0=time.time()
    try:
        await p.goto(f'http://127.0.0.1:{port}/10-Fizika/{PRE[l]}{pg}-{t}.html',wait_until='load',timeout=60000); n=await p.evaluate('()=>F10M.K.length')
        for i in range(n):
            try: r=await asyncio.wait_for(p.evaluate(JS,i),60)
            except Exception as e: r={'id':f'#{i}','xato':['TO‘XTADI '+repr(e)[:200]]}
            if rasm and r.get('och'):
                os.makedirs('s2/rasm',exist_ok=True); h=p.locator('.mk').nth(i).locator('.s3').first
                try: await h.scroll_into_view_if_needed(); await p.wait_for_timeout(150); await h.screenshot(path=f"s2/rasm/{t}-{r['id']}-{l}.jpg",type='jpeg',quality=60)
                except Exception as e: r['xato'].append('rasm '+repr(e)[:100])
            r.update(mavzu=t,sahifa=pg,til=l); O.append(r)
    except Exception as e: O.append(dict(id='SAHIFA',mavzu=t,sahifa=pg,til=l,xato=[repr(e)[:200]]))
    try:
        q=await p.evaluate("async()=>{const e=F10M.K.at(-1).el.querySelector('.s3');e.scrollIntoView({block:'center',behavior:'instant'});await new Promise(r=>setTimeout(r,250));e.scrollIntoView({block:'center',behavior:'instant'});const s=e.getBoundingClientRect();return [s.x,s.y,s.width,s.height]}"); f='()=>F10M.S.cam.position.toArray().map(v=>+v.toFixed(3))'; k0=await p.evaluate(f); x,y,w,h=q
        await p.mouse.move(x+w*.5,y+h*.3); await p.mouse.down(); await p.mouse.move(x+w*.62,y+h*.34,steps=5); await p.mouse.up(); k1=await p.evaluate(f); O.append(dict(id='SUDRASH',mavzu=t,sahifa=pg,til=l,ok=k0!=k1,xato=[] if k0!=k1 else ['sudrash kamerani aylantirmadi']))
    except Exception as e: O.append(dict(id='SUDRASH',mavzu=t,sahifa=pg,til=l,ok=False,xato=[repr(e)[:150]]))
    z=[f'{k}: {v[:3]}' for k,v in log.items() if v and not all('ERR_ABORTED' in x for x in v)]
    if z: O.append(dict(id='KONSOL',mavzu=t,sahifa=pg,til=l,xato=z))
    await c.close(); O.append(dict(id='VAQT',mavzu=t,sahifa=pg,til=l,s=round(time.time()-t0,1))); return O
async def main(nom,l,tt):
    f=f's2/natija/sahna-{nom}.jsonl'; bor=set()
    if os.path.exists(f): bor={(o['mavzu'],o['sahifa'],o['til']) for o in map(json.loads,open(f,encoding='utf-8')) if o['id']=='VAQT'}
    N=[(t,pg,l) for t in tt for pg in('mashq','masala') if (t,pg,l) not in bor]; a,b=map(int,os.environ.get('QISM','0/1').split('/')); N=N[a::b]; t0=time.time(); ch=float(os.environ.get('CHEGARA','540')); srv,port=server.start(R)
    async with async_playwright() as pw:
        br=await bt.launch(pw); sem=asyncio.Semaphore(int(os.environ.get('PAR','4'))); q=[0]
        async def ish(x):
            async with sem:
                if time.time()-t0>ch: q[0]+=1; return
                O=await sahifa(br,port,*x,os.environ.get('RASM')); open(f,'a',encoding='utf-8').write(''.join(json.dumps(o,ensure_ascii=False)+'\n' for o in O))
        await asyncio.gather(*[ish(x) for x in N]); await br.close()
    print('qism',a,b,'navbatda',len(N),'qolgan',q[0],round(time.time()-t0),'s')
if __name__=='__main__':
    a=sys.argv[1:]; L=[x for x in a[1:] if x in PRE] or ['uz']; asyncio.run(main(a[0],L[0],[x for x in a[1:] if x in T] or T))
