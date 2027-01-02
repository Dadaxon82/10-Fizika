# Tasodifiy tez bosishlar: tugmalar tasodifiy tartib va oraliqda bosiladi, 3D model va ovoz fayllari tasodifiy kechikadi yoki yuklanmay qoladi. Har turkumdan keyin sahifa holati qoidalarga mos bo'lishi kerak.
# python -m s2.tasodif <nom> [til…] [mashq|masala|lab|mavzu…] [mavzu…]   TUR (turkum soni), URUG, YIQ (3D model yuklanmay qolish ehtimoli), PAR, ESKI=<papka/> (eski js fayllari)
ILDIZ=__import__('os').environ.get('F10_ILDIZ') or __import__('os').path.abspath(__file__+'/../../../..').replace('\\','/')   # loyiha papkasi
VOSITA=__import__('os').path.abspath(__file__+'/../..').replace('\\','/')
import asyncio,json,os,random,re,sys,time
from umumiy import *
from s2.ovoz_farq import T
BOSH=r"""let z=urug>>>0;const R=()=>{z=(Math.imul(z,1664525)+1013904223)>>>0;return z/4294967296},T=a=>a[Math.floor(R()*a.length)],w=ms=>new Promise(r=>setTimeout(r,ms)),X=[],iz=[],el=()=>__media.map(r=>r.el).filter(e=>!e.paused),kut=async(f,ms)=>{const t=performance.now();while(performance.now()-t<ms){if(f())return true;await w(30)}return false},och=Object.entries(OG).flatMap(([k,n])=>Array(n).fill(k));
 for(let i=0;i<N;i++){const a=T(och),d=T([0,0,15,40,90,180,350,700,1300]);let b='';try{b=A[a]()??''}catch(e){X.push(['amal xatosi',a,String(e).slice(0,160)])}iz.push(a+b+'+'+d);await w(d)}"""
KARTA=r"""async([urug,N])=>{const M=F10M.ovoz,KK=F10M.K,K=KK.slice(0,4),q=(k,s)=>k.el.querySelector(s),J=()=>T(K);
 if(F10M.S&&!F10M.S.__f){const S=F10M.S,o=S.muhit.bind(S);S.__f=1;S.__k=0;S.muhit=async x=>{S.__k++;try{await w([0,0,60,300,900,1600][Math.floor(Math.random()*6)]);if(Math.random()<.08)throw new Error('sinov: model yuklanmadi');return await o(x)}finally{S.__k--}}}
 const no=k=>':'+KK.indexOf(k),OG={tingla:6,toxta:2,och:3,kam:2,sur:3,yordam:1,tekshir:1,eshit:1,qayta:1,shartga:1,ovozli:1},A={tingla(){const k=J();q(k,'[data-o=tingla]').click();return no(k)},toxta(){const k=KK.find(k=>!q(k,'[data-o=toxta]').hidden);if(k)q(k,'[data-o=toxta]').click();return k?no(k):'-'},och(){const k=J(),b=q(k,'.s3-och');if(!b.hidden&&!b.disabled)b.click();return no(k)},kam(){const k=J();T([...k.el.querySelectorAll('[data-kam]')]).click();return no(k)},sur(){const k=J(),L=[...k.el.querySelectorAll('[data-s]')];if(!L.length)return'-';const e=T(L);e.value=+e.min+(e.max-e.min)*R();e.dispatchEvent(new Event('input',{bubbles:true}));return no(k)},yordam(){const k=J();q(k,'[data-o=yordam]').click();return no(k)},tekshir(){const k=J();k.f.requestSubmit();return no(k)},eshit(){const k=J(),e=q(k,'[data-o=eshit]');if(e)e.click();return no(k)},qayta(){const k=J();q(k,'[data-o=qayta]')?.click();return no(k)},shartga(){const k=J();q(k,'[data-o=shartga]')?.click();return no(k)},ovozli(){document.querySelector('#ovozli').click()}};
 window.__n0??=q(KK[0],'[data-o=tingla]').textContent;window.__o0??=q(KK[0],'.s3-och').textContent;
 """+BOSH+r"""
 await kut(()=>!(F10M.S?.__k)&&!KK.some(k=>{const b=q(k,'.s3-och');return b.disabled&&!b.hidden}),20000);await w(700);if(M.faol&&!M.pauzada)await kut(()=>el().length===1,7000);
 const S=F10M.S,on=KK.filter(k=>k.s3.classList.contains('on')),sh=KK.filter(k=>!q(k,'[data-o=toxta]').hidden),yo=[...document.querySelectorAll('.shart [data-g].on')],nom=k=>q(k,'[data-o=tingla]').textContent,B=(s,...a)=>X.push([s,...a]);
 if(el().length>1)B('ikki ovoz birga',el().length);
 if(!M.faol){if(el().length)B('ovoz bor, holat yo‘q');if(sh.length)B('to‘xtatish tugmasi qolgan',sh.map(k=>k.p.id));if(yo.length)B('belgi qolgan',yo.length);const b=KK.filter(k=>nom(k)!==__n0);if(b.length)B('tugma nomi',b.map(k=>[k.p.id,nom(k)]))}
 else if(sh.length>1)B('ikki masala faol',sh.map(k=>k.p.id));
 else if(sh.length===1){const k=sh[0],G=[...k.el.querySelectorAll('.shart [data-g]')],c=()=>{const j=G.findIndex(g=>g.classList.contains('on')),m=F10_OVOZ.find(e=>e.t[k.p.id+'-'+j])?.t[k.p.id+'-'+j],t=M.vaqt;return document.querySelectorAll('.shart [data-g].on').length===1&&m&&t>=m[0]-.05&&t<=m[0]+m[1]+.2&&el().length===(M.pauzada?0:1)};
  if(!await kut(c,2500)&&M.faol)B('belgi va ovoz mos emas',k.p.id,G.findIndex(g=>g.classList.contains('on')),M.vaqt,M.pauzada,el().length);
  if(M.faol&&!sh[0].hidden){const n=nom(k);if(M.pauzada?!n.startsWith('▶')||n===__n0:!n.startsWith('❚❚'))B('tugma nomi',k.p.id,n,M.pauzada)}const b=KK.filter(x=>x!==k&&nom(x)!==__n0);if(b.length)B('boshqa tugma nomi',b.map(k=>k.p.id));
  if(M.faol&&!M.pauzada&&on[0]===k&&S?.sc){const j=G.findIndex(g=>g.classList.contains('on'));if(j>=0&&j<G.length-1){const m=F10_OVOZ.find(e=>e.t[k.p.id+'-'+j]).t[k.p.id+'-'+j];if(el()[0])el()[0].currentTime=Math.max(M.vaqt,m[0]+m[1]-.1);if(await kut(()=>G[j+1].classList.contains('on'),4000)){await w(60);const a=[...S.oq].sort().join(),e=(k.p.shart[j+1][1].oq??[]).flatMap(n=>n.replace('?','').split(',')).sort().join();if(a!==e)B('3D strelkalar gapga mos emas',k.p.id,j+1,a,e);if(k.p.shart[j+1][1].k&&q(k,`[data-kam=${k.p.shart[j+1][1].k}]`)&&q(k,'[data-kam][aria-pressed=true]')?.dataset.kam!==k.p.shart[j+1][1].k)B('kamera gapga mos emas',k.p.id,j+1)}else B('keyingi gapga o‘tmadi',k.p.id,j)}}}
 else if(yo.length)B('belgi qolgan (xabar ovozida)',yo.length);
 if(S){if(on.length>1)B('ikki sahna ochiq',on.map(k=>k.p.id));const cv=S.r.domElement;if(on.length&&(cv.parentElement!==on[0].s3||S.joriy!==on[0].p.id))B('ochiq masalada rasm yo‘q',on[0].p.id,S.joriy);for(const k of KK){const b=q(k,'.s3-och');if(k===on[0]?!b.hidden:(b.hidden||b.disabled||b.textContent!==__o0))B('3D tugmasi',k.p.id,k===on[0],b.hidden,b.disabled,b.textContent)}
  if(on.length===1&&S.sc)for(const e of on[0].el.querySelectorAll('[data-s]')){const s=e.dataset.s,v=S.q[s==='ab'?'a':s],o=e.parentElement.querySelector('output').textContent;if(v!==undefined&&Math.abs(v-e.value)>1e-9+Math.abs(e.step||0)*.51)B('surgich va 3D har xil',on[0].p.id,s,+e.value,v,o)}}
 if(R()<.5)M.toxta();
 return {iz:iz.join(' '),X,holat:[M.faol,M.pauzada,on.map(k=>k.p.id)]}}"""
LAB=r"""async([urug,N])=>{const g=s=>document.querySelector(s),gg=s=>[...document.querySelectorAll(s)],b=s=>{const e=g(s);if(e&&!e.disabled&&e.offsetParent!==null)e.click()},OG={play:7,stop:2,old:1,key:2,qayta:1,nuq:2,rejim:3,kam:2,sur:3,run:2,nol:1},
 A={play(){b('#d-play')},stop(){b('#d-stop')},old(){b('#d-old')},key(){b('#d-key')},qayta(){b('#d-qayta')},nuq(){const e=T(gg('#d-nuq button'));if(e&&e.offsetParent)e.click()},rejim(){const e=T(gg('[data-rejim]'));e.click();return':'+e.dataset.rejim},kam(){T(gg('[data-kam]')).click()},sur(){const L=gg('#sur input[type=range]').filter(e=>e.offsetParent);if(!L.length)return'-';const e=T(L);e.value=+e.min+(e.max-e.min)*R();e.dispatchEvent(new Event('input',{bubbles:true}))},run(){b('#run')},nol(){b('#nol')}};
 window.__n0??=g('#d-play').textContent.trim();
 """+BOSH+r"""
 await kut(()=>g('#yuk').hidden,20000);await w(700);const nom=()=>g('#d-play').textContent.trim(),B=(s,...a)=>X.push([s,...a]),L=()=>window.F10LAB,S=()=>L()?.S??L()?.stol?.();if(nom().startsWith('❚❚'))await kut(()=>el().length===1||!nom().startsWith('❚❚'),7000);
 const kal=()=>{const n=+g('#d-n').textContent.split(' / ')[0]-1,j=gg('#d-matn span').findIndex(e=>e.className==='hozir');return n+'-'+j},man=()=>{const k=kal();for(const e of F10_OVOZ)for(const q in e.t)if(/^lab/.test(q)&&q.replace(/^lab[\d.]*-/,'')===k&&F10_OVOZ.find(x=>x.t[q])===e)return e.t[q];return null},rj=g('[data-rejim][aria-pressed=true]')?.dataset.rejim;
 if(el().length>1)B('ikki ovoz birga',el().length);
 if(rj&&(g('#demo').hidden!==(rj!=='demo')||g('#ozim').hidden!==(rj==='demo')))B('rejim va panel har xil',rj);
 if(rj==='ozim'&&el().length)B('o‘z rejimida namoyish ovozi');
 const tugadi=document.body.classList.contains('demo-tugadi');
 if(rj!=='ozim'){const ij=nom().startsWith('❚❚'),st=g('#d-stop');
  if(ij){const c=()=>{const m=man(),e=el();return !nom().startsWith('❚❚')||m&&e.length===1&&e[0].currentTime>=m[0]-.05&&e[0].currentTime<=m[0]+m[1]+.2};if(!await kut(c,9000))B('belgi va ovoz mos emas',kal(),man(),el().map(e=>e.currentTime));if(nom().startsWith('❚❚')&&st.disabled)B('to‘xtatish o‘chiq')}
  else{if(el().length)B('ovoz bor, tugma «ijro» emas',nom());const pa=/Davom|Продолж|Resume|Continue/.test(nom());if(st.disabled===pa)B('to‘xtatish tugmasi',nom(),st.disabled)}
  const i=gg('#d-nuq button').findIndex(e=>e.getAttribute('aria-current')==='true');if(i>=0&&i!==+g('#d-n').textContent.split(' / ')[0]-1)B('bosqich raqami',i,g('#d-n').textContent)}
 const s=S();if(s?.sc&&L().oqlar){const a=[...s.oq].sort().join(),e=L().oqlar().flatMap(x=>x.replace('?','').split(',')).sort().join();if(a!==e)B('3D strelkalar',a,e);const k=g('[data-kam][aria-pressed=true]')?.dataset.kam;if(s.kn&&k&&s.kn!==k)B('kamera',s.kn,k)}
 if(L()?.q)for(const e of gg('[data-p]')){const v=L().q[e.dataset.p];if(v!==undefined&&Math.abs(v-e.value)>1e-9+Math.abs(e.step||0)*.51)B('surgich va model har xil',e.dataset.p,+e.value,v);if(s?.q&&v!==undefined&&Math.abs(s.q[e.dataset.p]-v)>1e-9)B('model va 3D har xil',e.dataset.p,v,s.q[e.dataset.p])}
 return {iz:iz.join(' '),X,holat:[rj,nom(),kal()]}}"""
MAVZU=r"""async([urug,N])=>{const g=s=>document.querySelector(s),gg=s=>[...document.querySelectorAll(s)],b=s=>{const e=g(s);if(e&&e.offsetParent!==null)e.click()},F=()=>g('.lab-wrap iframe')?.contentWindow,lb=s=>{const w=F(),e=w?.F10LAB&&w.document.querySelector(s);if(!e||e.disabled)return'-';e.click()},OG={tugma:4,asos:6,bosh:2,key:3,old:2,yop:1,bolim:2,tezlik:1,lab:2,labstop:1},
 A={tugma(){b('.voice-btn')},asos(){b('.bayon .main')},bosh(){b('[data-b=bosh]')},key(){b('[data-b=key]')},old(){b('[data-b=old]')},yop(){b('[data-b=yop]')},bolim(){const e=g('[data-s=bolim]');if(e.offsetParent===null)return'-';e.value=T([...e.options]).value;e.dispatchEvent(new Event('change',{bubbles:true}));return':'+e.value},tezlik(){const e=g('[data-s=tezlik]');if(e.offsetParent===null)return'-';e.value=T([...e.options]).value;e.dispatchEvent(new Event('change',{bubbles:true}));return':'+e.value},lab(){return lb('#d-play')},labstop(){return lb('#d-stop')}};
 """+BOSH+r"""
 const H=()=>F10B.holat(),B=(s,...a)=>X.push([s,...a]),il=()=>(F()?.__media??[]).map(r=>r.el).filter(e=>!e.paused),au=__media.map(r=>r.el).at(-1),LT={uz:['Ijro','Pauza','Davom ettirish','Qayta urinish'],ru:['Воспроизвести','Пауза','Продолжить','Повторить попытку'],en:['Play','Pause','Resume','Try again']}[document.documentElement.lang.slice(0,2)];
 await w(700);await kut(()=>H().h!=='yuk'&&(H().h!=='ijro'||el().length===1),12000);await w(300);
 const c=()=>{const E=[],h=H(),O=F10_OVOZ.filter(x=>x.tur==='bayon'&&x.til===document.documentElement.lang.slice(0,2)).sort((a,b)=>a.tartib-b.tartib),r=[...new Set(gg('.reading').map(e=>e.dataset.ov))],e=el().filter(x=>!x.error),P=g('.bayon');
  if(h.h==='yuk')E.push(['yuklash tugamadi',h]);
  if(e.length+il().length>1)E.push(['ikki ovoz birga',e.length,il().length]);
  if(h.h==='ijro'?e.length!==1:e.length)E.push(['holat va ovoz',h,e.length]);
  const n=h.h==='ijro'?LT[1]:h.h==='pauza'?LT[2]:h.h==='xato'?LT[3]:LT[0];if(g('.bayon .main').title!==n||!g('.voice-btn').textContent.endsWith(': '+n))E.push(['tugma nomi',h.h,g('.bayon .main').title,g('.voice-btn').textContent]);
  if(P.hidden!==(h.h==='kutish')||document.body.classList.contains('has-player')===P.hidden)E.push(['pleyer ko‘rinishi',h.h,P.hidden]);
  if(g('[data-s=bolim]').value!==String(h.i)||g('[data-b=old]').getAttribute('aria-disabled')!==String(!h.i)||g('[data-b=key]').getAttribute('aria-disabled')!==String(h.i===O.length-1))E.push(['bo‘lim tanlovi',h.i,g('[data-s=bolim]').value]);
  if(['kutish','tugadi'].includes(h.h)){if(r.length)E.push(['belgi qolgan',h.h,r])}else{const t=e[0]?.currentTime??0,S=Object.entries(O[h.i].t);let k=S[0][0];if(h.h==='ijro'){for(const[n,[a]]of S)if(t>=a-.06)k=n}else k=h.seg;if(r.length!==1||r[0]!==k||!(k in O[h.i].t))E.push(['belgi va ovoz mos emas',h,r,k,t])}
  if(h.h==='ijro'&&(Math.abs(e[0].playbackRate-g('[data-s=tezlik]').value)>1e-9||!decodeURI(e[0].src).includes(O[h.i].src)))E.push(['tezlik yoki fayl',e[0].playbackRate,g('[data-s=tezlik]').value,e[0].src]);
  return E};
 let E;await kut(()=>!(E=c()).length,2500);X.push(...E);
 return {iz:iz.join(' '),X,holat:[H().h,H().i,H().seg,il().length]}}"""
async def bir(br,port,pg,t,l,urug,TUR):
    t0=time.time(); c=await ctx(br); p=await c.new_page(); p.set_default_timeout(60000); log=watch(p); r=random.Random(f'{pg}{t}{l}{urug}'); O=[]; X=[]
    async def kech(q):
        await asyncio.sleep(r.choice([0,0,.2,.6,1.2,2]))
        try:
            if pg=='mavzu' and r.random()<.06: await q.abort()
            else: await q.continue_()
        except Exception: pass
    await p.route(re.compile(r'/js/m-\w+\.js|/ovoz/.*\.mp3'),kech)
    if os.environ.get('ESKI'): await p.route(re.compile(r'/js/(masala|lab4|lab|bayon)\.js'),lambda q:q.fulfill(path=os.environ['ESKI']+re.search(r'/js/(\w+\.js)',q.request.url)[1],content_type='text/javascript') if os.path.exists(os.environ['ESKI']+re.search(r'/js/(\w+\.js)',q.request.url)[1]) else q.continue_())
    KA=KARTA.replace('Math.random()<.08','Math.random()<'+os.environ.get('YIQ','.08')); JS={'mashq':KA,'masala':KA,'lab':LAB,'mavzu':MAVZU}[pg]; TAY={'mashq':'window.F10M','masala':'window.F10M','lab':"!!document.querySelector('#d-play')?.onclick",'mavzu':'window.F10B'}[pg]
    try:
        await p.goto(url(port,l,f'{pg}-{t}'),wait_until='commit')
        for i in range(TUR):
            if i==0 or (pg=='lab' and i%4==0):
                if i: await p.goto(url(port,l,f'{pg}-{t}'),wait_until='commit')
                await p.wait_for_function(TAY)
                if pg in('mashq','masala'): await p.evaluate("()=>{const o=document.querySelector('#ovozli');if(o.getAttribute('aria-pressed')!=='true')o.click()}")
            o=await asyncio.wait_for(p.evaluate(JS,[r.randrange(1,2**31),r.choice([4,8,14,22])]),150); O.append(o); X+=[[i,*x,o['iz']] for x in o['X']]
    except Exception as e: X.append(['SINOV',repr(e)[:250]])
    k=[x for x in log['console']+log['pageerror'] if 'sinov: model' not in x and not(pg=='mavzu' and 'ERR_FAILED' in x)]
    if k: X.append(['konsol',k[:4]])
    await c.close(); return {'sahifa':pg,'mavzu':t,'til':l,'urug':urug,'turkum':len(O),'amal':sum(len(o['iz'].split()) for o in O),'holatlar':[o['holat'] for o in O],'xato':X,'s':round(time.time()-t0,1)}
async def main(nom,LL,PP,TT):
    f=f's2/natija/tasodif-{nom}.jsonl'; TUR=int(os.environ.get('TUR','10')); U=[int(x) for x in os.environ.get('URUG','1').split(',')]
    bor={(o['sahifa'],o['mavzu'],o['til'],o['urug']) for o in map(json.loads,open(f,encoding='utf-8'))} if os.path.exists(f) else set()
    J=[(pg,t,l,u) for u in U for t in TT for pg in PP for l in LL if (pg,t,l,u) not in bor]; s,port=server.start(ROOT); t0=time.time()
    async with async_playwright() as pw:
        br=await pw.chromium.launch(channel='msedge',headless=True,args=['--autoplay-policy=no-user-gesture-required']); sem=asyncio.Semaphore(int(os.environ.get('PAR','3')))
        async def ish(j):
            async with sem: r=await bir(br,port,*j,TUR); open(f,'a',encoding='utf-8').write(json.dumps(r,ensure_ascii=False)+'\n')
        await asyncio.gather(*[ish(j) for j in J]); await br.close()
    O=[json.loads(x) for x in open(f,encoding='utf-8')]; print('sahifa',len(O),'turkum',sum(o['turkum'] for o in O),'amal',sum(o['amal'] for o in O),'xatoli sahifa',sum(bool(o['xato']) for o in O),round(time.time()-t0),'s')
    for o in [o for o in O if o['xato']][:10]: print(' ',o['sahifa'],o['mavzu'],o['til'],len(o['xato']),json.dumps(o['xato'][:2],ensure_ascii=False)[:700])
if __name__=='__main__':
    a=sys.argv[1:]; PG=('mashq','masala','lab','mavzu'); asyncio.run(main(a[0],[x for x in a[1:] if x in PRE] or ['uz'],[x for x in a[1:] if x in PG] or list(PG),[x for x in a[1:] if x in T] or ['1-1','2-3','5-7','8-4']))
