# Mashq/masala sahifalarida ovoz tugmalari: tinglash, pauza va davom (har bir shart bo'lagida), to'xtatish va qayta boshlash (har bir masalada), shart bo'laklari navbati va yoritilishi, yordam va xabar ovozi, bir vaqtda bitta ovoz.
# python -m s2.qtugma <nom> [til…] [mavzu…]   PAR, QISM, CHEGARA.  Birinchi masala 3D sahnasi bilan, qolganlari sahnasiz (sahna s2.sahna da alohida sinaladi).
ILDIZ=__import__('os').environ.get('F10_ILDIZ') or __import__('os').path.abspath(__file__+'/../../../..').replace('\\','/')   # loyiha papkasi
VOSITA=__import__('os').path.abspath(__file__+'/../..').replace('\\','/')
import os,sys,json,asyncio,time
from bt import *
from umumiy import url,PRE
from s2.ovoz_farq import T
JS=r"""async()=>{const w=ms=>new Promise(r=>setTimeout(r,ms)),M=F10M.ovoz,O={masala:0,segment:0,navbat:0,yordam:0,xabar:0,pz:[],qb:[],ochir:0,xato:[]},X=(...a)=>O.xato.push(a);
 const el=()=>(window.__media||[]).map(r=>r.el).filter(e=>!e.paused),man=k=>{const e=F10_OVOZ.find(e=>e.t[k]);return e&&e.t[k]},kut=async(f,ms)=>{const t=performance.now();while(performance.now()-t<ms){const v=f();if(v)return v;await w(8)}return null};
 const ichida=k=>{const m=man(k);return m&&M.dvigatel==='mp3'&&el().length===1&&M.vaqt>=m[0]-.01&&M.vaqt<=m[0]+m[1]+.12};
 const navbat=async(k,i)=>{const b=k.el.querySelector('[data-o=tingla]'),G=[...k.el.querySelectorAll('.shart [data-g]')];O.masala++;
  for(let j=0;j<k.p.shart.length;j++){O.segment++;const q=`${k.p.id}-${j}`,ok=await kut(()=>ichida(q)&&G[j].classList.contains('on')&&G.filter(g=>g.classList.contains('on')).length===1,9000);if(!ok){X('navbat',q,M.dvigatel,M.vaqt,man(q),G.findIndex(g=>g.classList.contains('on')));return M.toxta()}
   O.navbat++;const m=man(q);
   // pauza va davom ettirish har bir shart bo'lagida: pauzadan 80 ms keyin o'lchangan vaqt yana 60 ms o'zgarmaydi, tugma nomi almashadi, ovoz o'sha joydan yuradi
   {const n1=b.textContent;b.click();const p=await kut(()=>M.pauzada&&!el().length,2000);await w(80);const v=M.vaqt,n2=b.textContent;await w(60);const t=M.vaqt;b.click();const d=await kut(()=>!M.pauzada&&el().length===1&&M.vaqt>v+.03,4000);if(p&&t===v&&d&&n1!==n2&&b.textContent===n1&&M.vaqt<v+2&&G[j].classList.contains('on'))O.pz.push(q);else X('pauza bo‘lak',q,!!p,+(t-v).toFixed(3),!!d,n1,n2,b.textContent)}
   if(!el().length){X('davom etmadi',q);return M.toxta()}el()[0].currentTime=Math.max(M.vaqt,m[0]+m[1]-.12)}
  if(!await kut(()=>!M.faol&&k.el.querySelector('[data-o=toxta]').hidden&&!G.some(g=>g.classList.contains('on')),6000))X('yakuniy holat',k.p.id,b.textContent);
  // tugagan shart qayta bosilsa, birinchi gapining boshidan yangraydi; «To'xtatish» ovozni to'xtatib, tugmani boshlang'ich holatga qaytaradi
  {const q=k.p.id+'-0',m=man(q),s=k.el.querySelector('[data-o=toxta]'),n0=b.textContent;b.click();const a=await kut(()=>ichida(q)&&M.vaqt<m[0]+1.2,9000),v=M.vaqt,n1=b.textContent;s.click();const z=await kut(()=>!M.faol&&!el().length,1500);await w(40);if(a&&z&&n1!==n0&&b.textContent===n0&&s.hidden&&!G.some(g=>g.classList.contains('on')))O.qb.push(k.p.id);else X('qayta boshlash',q,!!a,v,m,!!z,n0,n1,b.textContent);M.toxta()}};
 const K=F10M.K;window.__navbat0=()=>navbat(K[0],0);
 window.__qolgan=async()=>{
  // qolgan masalalarda kartaning o'z och() kodi ishlaydi, faqat 3D dvigatelning sahna qurishi o'tkazib yuboriladi (sahnalar s2.sahna da sinaladi)
  const S=F10M.S;S.sc=null;S.och=async(h,id)=>{S.joriy=id;return true};for(const m of ['korsat','kamera','kirish','ozgart'])S[m]=()=>{};
  for(let i=1;i<K.length;i++){const k=K[i];k.el.querySelector('[data-o=tingla]').click();await navbat(k,i)}
  // bir vaqtda bitta ovoz: birinchisi yangrab turganda boshqasi bosiladi
  if(K.length>1){K[1].el.querySelector('[data-o=tingla]').click();await kut(()=>ichida(K[1].p.id+'-0'),8000);K[2%K.length].el.querySelector('[data-o=tingla]').click();const ok=await kut(()=>ichida(K[2%K.length].p.id+'-0'),8000);if(!ok||el().length!==1||!K[1].el.querySelector('[data-o=toxta]').hidden)X('ikki ovoz',el().length);M.toxta()}
  // yordam va xabar ovozi
  const o=document.getElementById('ovozli');if(o.getAttribute('aria-pressed')!=='true')o.click();
  for(const k of K){for(let j=0;j<k.p.yor.length;j++){k.el.querySelector('[data-o=yordam]').click();const q=`${k.p.id}-y${j}`;if(await kut(()=>ichida(q),8000))O.yordam++;else X('yordam',q,M.dvigatel,M.vaqt,man(q));M.toxta()}
   k.f.requestSubmit();const e=await kut(()=>k.f.querySelector('[data-o=eshit]'),3000);if(!e){X('eshitish tugmasi yo‘q',k.p.id);continue}
   if(!await kut(()=>M.faol&&M.dvigatel==='mp3'&&el().length===1,8000))X('xabar ovozi',k.p.id,M.dvigatel);M.toxta();await w(20);e.click();const q='x-'+e.dataset.k.split(' ')[0];if(await kut(()=>ichida(q),8000))O.xabar++;else X('xabar',q,M.dvigatel,M.vaqt,man(q));M.toxta()}
  // maslahat va xabar bitta qisqa gap, pauza tugmasi yo'q: «Ovozli yordam» o'chirilsa darhol to'xtashi kerak
  {const e=document.querySelector('[data-o=eshit]');e.click();await kut(()=>el().length===1,8000);o.click();if(await kut(()=>!el().length&&!M.faol,1000)&&o.getAttribute('aria-pressed')==='false')O.ochir++;else X('o‘chirilganda to‘xtamadi',el().length)}};
 return O}"""
async def one(br,port,t,pg,l):
    c=await ctx(br); p=await c.new_page(); p.set_default_timeout(120000); log=watch(p); r={'mavzu':t,'sahifa':pg,'til':l,'xato':[]}; t0=time.time()
    V='()=>[F10M.ovoz.vaqt,F10M.ovoz.faol,F10M.ovoz.pauzada,(window.__media||[]).filter(r=>!r.el.paused).length]'
    try:
        await p.goto(url(port,l,f'{pg}-{t}'),wait_until='load'); await p.wait_for_function('window.F10M'); await p.evaluate(f"async()=>{{window.__O=await({JS})()}}")
        b=p.locator('.mk').first.locator('[data-o=tingla]'); s=p.locator('.mk').first.locator('[data-o=toxta]'); n0=(await b.inner_text()).strip(); await b.click(); q=await p.evaluate("()=>F10M.K[0].p.id+'-0'")
        await p.wait_for_function("()=>F10M.ovoz.faol&&F10M.ovoz.dvigatel==='mp3'&&(window.__media||[]).some(r=>!r.el.paused&&r.ev.some(e=>e[0]==='playing'))",timeout=30000); a=await p.evaluate(V); await p.wait_for_function(f'()=>F10M.ovoz.vaqt>{a[0]}+.15',timeout=15000); n1=(await b.inner_text()).strip()
        await b.click(); a=await p.evaluate(V); await p.wait_for_timeout(300); z=await p.evaluate(V); n2=(await b.inner_text()).strip(); r['pauza']=round(z[0]-a[0],3)
        if not(z[1] and z[2] and z[3]==0 and abs(z[0]-a[0])<.03): r['xato'].append(['pauza',a,z])
        await b.click(); await p.wait_for_function(f'()=>F10M.ovoz.vaqt>{z[0]}+.1&&F10M.ovoz.vaqt<{z[0]}+3',timeout=15000); n3=(await b.inner_text()).strip(); r['nom']=[n0,n1,n2,n3]
        if len({n0,n1,n2})!=3 or n3!=n1: r['xato'].append(['tugma nomi',n0,n1,n2,n3])
        await s.click(); await p.wait_for_timeout(120); z=await p.evaluate(V)
        if z[1] or z[3] or (await b.inner_text()).strip()!=n0 or await s.is_visible(): r['xato'].append(['to‘xtatish',z])
        await b.click(); await p.evaluate('()=>__navbat0()'); await asyncio.wait_for(p.evaluate('()=>__qolgan()'),200); o=await p.evaluate('()=>__O'); r['xato']+=o.pop('xato'); r.update(o)
    except Exception as e: r['xato'].append(['SINOV',repr(e)[:300]])
    k=log['console']+log['pageerror']+log['bad']
    if k: r['xato'].append(['konsol',k[:3]])
    if len(set(r.get('pz',[])))!=r.get('segment') or len(set(r.get('qb',[])))!=r.get('masala') or not r.get('ochir'): r['xato'].append(['soni',len(r.get('pz',[])),r.get('segment'),len(r.get('qb',[])),r.get('masala'),r.get('ochir')])
    r['s']=round(time.time()-t0,1); await c.close(); return r
async def main(nom,LL,TT):
    f=f's2/natija/qtugma-{nom}.jsonl'; bor=set()
    if os.path.exists(f): bor={(o['mavzu'],o['sahifa'],o['til']) for o in map(json.loads,open(f,encoding='utf-8'))}
    J=[(t,pg,l) for t in TT for pg in('mashq','masala') for l in LL if (t,pg,l) not in bor]; a,b=map(int,os.environ.get('QISM','0/1').split('/')); J=J[a::b]; s,port=server.start(ROOT); t0=time.time(); ch=float(os.environ.get('CHEGARA','540')); q=[0]
    async with async_playwright() as pw:
        br=await pw.chromium.launch(channel='msedge',headless=True,args=['--autoplay-policy=no-user-gesture-required']); v=br.version; sem=asyncio.Semaphore(int(os.environ.get('PAR','3')))
        async def ish(j):
            async with sem:
                if time.time()-t0>ch: q[0]+=1; return
                r=await one(br,port,*j); r['brauzer']=v; open(f,'a',encoding='utf-8').write(json.dumps(r,ensure_ascii=False)+'\n')
        await asyncio.gather(*[ish(j) for j in J]); await br.close()
    O=[json.loads(x) for x in open(f,encoding='utf-8')]; g=lambda k:sum(o.get(k,0) for o in O); print('sahifa',len(O),'masala',g('masala'),'shart bo‘lagi',g('navbat'),'/',g('segment'),'pauza-davom',sum(len(o.get('pz',[])) for o in O),'qayta boshlash',sum(len(o.get('qb',[])) for o in O),'o‘chirish',g('ochir'),'yordam',g('yordam'),'xabar',g('xabar'),'xatoli',sum(bool(o['xato']) for o in O),'o‘rtacha',round(sum(o['s'] for o in O)/len(O),1),'s; qolgan',q[0],round(time.time()-t0),'s')
    for o in [o for o in O if o['xato']][:10]: print(o['mavzu'],o['sahifa'],o['til'],str(o['xato'])[:420])
if __name__=='__main__':
    a=sys.argv[1:]; asyncio.run(main(a[0],[x for x in a[1:] if x in PRE] or list(PRE),[x for x in a[1:] if x in T] or T))
