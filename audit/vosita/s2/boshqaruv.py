# Boshqa sinovlar qamramagan tugmalar: rang rejimi, telefon menyusi, 7 qadam, taxmin, xato fikr, yordam, rejim, nusxalash, faraz, saqlanish, to'liq ekran, kalkulyator, formula klaviaturasi, vaqt tugmalari, klaviatura va barmoq bilan boshqaruv
#   python -m s2.boshqaruv <nom> [mavzu|mashq|masala|lab …] [1-2 …] | tahlil <nom>      (PAR, CHEGARA)
ILDIZ=__import__('os').environ.get('F10_ILDIZ') or __import__('os').path.abspath(__file__+'/../../../..').replace('\\','/')   # loyiha papkasi
VOSITA=__import__('os').path.abspath(__file__+'/../..').replace('\\','/')
import asyncio,json,sys,os,time,collections,math
sys.path.insert(0,os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from bt import *
from s2.ovoz_farq import T
PRE={'uz':'','ru':'ru-','en':'en-'}; TUR=('mavzu','mashq','masala','lab')
CLIP="Object.defineProperty(navigator,'clipboard',{configurable:true,value:{writeText:async t=>{window.__clip=t}}});"      # foydalanuvchining buferiga tegilmaydi
YOR=r"""const w=ms=>new Promise(r=>setTimeout(r,ms)),X=[],N={},ok=(k,c,m)=>{N[k]=(N[k]||0)+1;if(!c)X.push(k+': '+m)},kor=e=>!!e&&!e.hidden&&e.getClientRects().length>0;"""
MAVZU="async(l)=>{"+YOR+r"""
const $$=(s,r=document)=>[...r.querySelectorAll(s)],$=(s,r=document)=>r.querySelector(s),kl=f=>f.hidden?'':[...f.classList].filter(c=>/^(ok|no|info)$/.test(c)).join();
for(const r of $$('.reja')){const id=r.dataset.rid,t=$$('[role=tab]',r),P=$$('.step-pane',r),faqat=i=>P.every((p,j)=>p.hidden===(j!==i))&&t.every((x,j)=>(x.getAttribute('aria-selected')==='true')===(j===i));
 ok('7 qadam',t.length===7&&P.length===7,id+' '+t.length);t.forEach((x,i)=>{x.click();ok('7 qadam',faqat(i),`${id} ${i+1}-qadam ochilmadi`)});t[0].click();
 const key=k=>document.activeElement.dispatchEvent(new KeyboardEvent('keydown',{key:k,bubbles:true}));t[0].focus();key('ArrowRight');ok('qadam klaviaturada',faqat(1)&&document.activeElement===t[1],id+' →');key('ArrowLeft');ok('qadam klaviaturada',faqat(0)&&document.activeElement===t[0],id+' ←');
 const st=$$('[data-step]',r),ol=st.filter(b=>+b.dataset.step>0),or=st.filter(b=>+b.dataset.step<0);ok('oldingi/keyingi qadam',ol.length&&or.length,id);for(let i=1;i<=7;i++){const b=ol.find(kor)||ol[0];b.click();ok('oldingi/keyingi qadam',faqat(Math.min(6,i)),`${id} keyingi ${i}`)}for(let i=5;i>=-1;i--){(or.find(kor)||or[0]).click();ok('oldingi/keyingi qadam',faqat(Math.max(0,i)),`${id} oldingi ${i}`)}
 t[1].click();const sv=$('[data-save-tx]',r),fb=$('.fbk',P[1]),I=$$('input[type=radio]',P[1]),R=+r.dataset.tx,op=$$('.opt-list label > span',P[1]);sv.click();ok('taxmin',kl(fb)==='no'&&fb.textContent.trim(),id+' tanlovsiz: '+kl(fb));
 ok('taxmin',R>=0&&R<I.length,id+' to‘g‘ri raqam '+R);t[4].click();const tb=$('.tx-back',r);ok('taxmin',kor(tb)&&tb.innerHTML.includes(op[R].innerHTML),id+' saqlanmagan taxminda javob yo‘q');
 for(const j of[(R+1)%I.length,R]){t[1].click();I[j].click();sv.click();ok('taxmin',kl(fb)==='info',id+' saqlanmadi');t[4].click();ok('taxmin',kl(tb)===(j===R?'ok':'no')&&tb.innerHTML.includes(op[j].innerHTML)&&tb.innerHTML.includes(op[R].innerHTML),`${id} taxmin ${j}: ${kl(tb)}`)}
 t[5].click();const xb=$$('[data-xato]',r);ok('xato fikr',xb.length===2,id);for(const b of xb){b.click();const f=b.parentNode.nextElementSibling;ok('xato fikr',kl(f)===(b.dataset.xato===f.dataset.right?'ok':'no')&&f.textContent.length>f.dataset.why.length-3,`${id} ${b.dataset.xato}/${f.dataset.right}: ${kl(f)}`)}
 const k=$('textarea',P[3]);if(k){k.value='kuzatuv 123';k.dispatchEvent(new Event('change',{bubbles:true}));k.dataset.sinov='1'}t[0].click()}
for(const s of $$('.sub')){const h=$('[data-hint]',s),L=$$('.hints li',s);if(h){for(let i=1;i<=L.length+1;i++){h.click();const n=Math.min(i,L.length);ok('yordam',L.filter(x=>!x.hidden).length===n&&h.textContent.includes(`${n}/${L.length}`),`${i}-bosish: ${h.textContent}`)}}
 for(const b of $$('[data-self]',s)){b.click();const f=b.parentNode.nextElementSibling;ok('o‘zini baholash',f&&f.classList.contains(b.dataset.self==='ok'?'ok':'info')&&f.textContent.trim(),b.textContent)}}
for(const c of $$('.mcard')){const M=$$('[data-mode]',c),o=$('ol.steps8',c);if(!M.length||!o)continue;const L=$$('li',o),B=M.find(b=>b.dataset.mode==='learn'),S=M.find(b=>b.dataset.mode!=='learn');B.click();ok('rejim',L.filter(x=>!x.hidden).length===1&&o.closest('details').open,'«o‘rganish» boshlanmadi');let n=0;while($('.nextstep',o)&&n<30){$('.nextstep',o).click();n++}ok('rejim',L.every(x=>!x.hidden)&&n===L.length-1,`bosqichlar ${n}/${L.length}`);S.click();ok('rejim',!o.closest('details').open&&S.getAttribute('aria-pressed')==='true','«o‘zim» rejimi')}
for(const b of $$('[data-copy]')){const s=document.getElementById(b.dataset.copy),e=b.textContent;window.__clip=null;b.click();await w(30);ok('nusxalash',window.__clip===s.innerText&&s.innerText.length>50&&b.textContent!==e,b.dataset.copy)}
const E=$$('[data-eslab]');E.forEach((t,i)=>{t.value='sinov farazi '+i;t.dispatchEvent(new Event('input',{bubbles:true}))});const q=document.getElementById('faraz-qayt');ok('faraz',E.length&&q&&q.textContent.includes('sinov farazi'),q?.textContent);
const D=Math.PI/180,sn=s=>(s.replace(/\u2212/g,'-').match(/-?\d+(?:[.,]\d+)?/g)||[]).map(x=>parseFloat(x.replace(',','.')));
for(const v of $$('.v2')){const m=v.dataset.mode,S=$$('input[type=range]',v),q0=S.map(i=>i.value),ad=['F1','F2','F3','F','al','th'],kal=i=>ad.find(k=>i.id.endsWith(k)&&/^v\d+$/.test(i.id.slice(0,-k.length))),P0=JSON.parse(v.dataset.p);
 const H=[q0,...['min','max'].map(z=>S.map(i=>i[z])),S.map(i=>+i.min+(+i.max-+i.min)/2),S.map((i,j)=>j===S.length-1?(m==='muv'?233:120):5)];if(m==='muv')H.push(['5','233']);
 for(const h of H){S.forEach((i,j)=>{i.value=h[j];i.dispatchEvent(new Event('input',{bubbles:true}))});const q={...P0};S.forEach(i=>{q[kal(i)]=+i.value});const d=$$('dd',v).map(e=>sn(e.textContent)),V=(F,a)=>[F*Math.cos(a*D),F*Math.sin(a*D)],Y=(a,b)=>[a[0]+b[0],a[1]+b[1]];let kut,R,M2;
  if(m==='qosh'){R=Y(V(q.F1,0),V(q.F2,q.al));kut=[Math.hypot(...R),(Math.atan2(R[1],R[0])/D+360)%360,Math.abs(q.F1-q.F2),q.F1+q.F2];ok('2D chizma',Math.abs(d[0][0]-kut[0])<=.0051&&(kut[0]<1e-9?!d[1].length:Math.abs(d[1][0]-kut[1])<=.051)&&Math.abs(d[2].at(-2)-kut[2])<=.051&&Math.abs(d[2].at(-1)-kut[3])<=.051,`${m} ${h}: ${JSON.stringify(d)} kerak ${kut.map(x=>x.toFixed(3))}`);M2=[150,300,370/Math.max(6,q.F1+q.F2)]}
  if(m==='proy'){R=V(q.F,q.al);kut=[...R,q.F];ok('2D chizma',d.every((x,j)=>Math.abs(x.at(-1)-kut[j])<=.051),`${m} ${h}: ${JSON.stringify(d)} kerak ${kut.map(x=>x.toFixed(2))}`);M2=[280,185,160/Math.max(10,q.F*1.15)]}
  if(m==='muv'){R=Y(Y(V(q.F1,0),V(q.F2,q.al)),V(q.F3,q.th));kut=[Math.hypot(...R)];ok('2D chizma',Math.abs(d.at(-1).at(-1)-kut[0])<=.0051&&$('.v2-xb',v).textContent.trim().length>0,`${m} ${h}: ${JSON.stringify(d)} kerak ${kut}`);M2=[280,185,160/(Math.max(6,q.F1,q.F2,q.F3)*1.1)]}
  const G=$$('svg g',v).map(g=>$$('path',g).at(-1).getAttribute('d').match(/^M([\d.-]+),([\d.-]+)/)).map(x=>[(+x[1]-M2[0])/M2[2],(M2[1]- +x[2])/M2[2]]);if(Math.hypot(...R)*M2[2]>=2)ok('2D chizma: o‘q uchi',G.length&&Math.hypot(G.at(-1)[0]-R[0],G.at(-1)[1]-R[1])<.02*Math.max(1,Math.hypot(...R)),`${m} ${h}: ${JSON.stringify(G.at(-1))} kerak ${R}`)}
 const u=$('[data-u]',v);if(u){const a=u.textContent,b=$('svg',v).innerHTML;u.click();ok('2D chizma tugmalari',u.getAttribute('aria-pressed')==='true'&&u.textContent!==a&&$('svg',v).innerHTML!==b,'uchburchak qoidasi');u.click();ok('2D chizma tugmalari',u.textContent===a,'qaytish')}
 $('[data-0]',v).click();ok('2D chizma tugmalari',S.every((i,j)=>i.value===q0[j]),'boshlang‘ich holat '+S.map(i=>i.value))}
return {X,N,E:E.length,K:$$('[data-sinov]').length}}"""
MAVZU2="async(l)=>{"+YOR+r"""const $$=(s,r=document)=>[...r.querySelectorAll(s)];$$('[data-eslab]').forEach((t,i)=>ok('saqlanish',t.value==='sinov farazi '+i,'faraz '+t.value));ok('saqlanish',document.getElementById('faraz-qayt').textContent.includes('sinov farazi'),'refleksiyada faraz yo‘q');
for(const r of $$('.reja')){const P=$$('.step-pane',r),I=$$('input[type=radio]',P[1]);ok('saqlanish',I[+r.dataset.tx].checked,'taxmin');const k=P[3].querySelector('textarea');if(k)ok('saqlanish',k.value==='kuzatuv 123','kuzatuv '+k.value)}ok('saqlanish',document.documentElement.dataset.theme==='dark','rang rejimi');return {X,N}}"""
DAFTAR="async(l)=>{"+YOR+r"""const son=s=>parseFloat(s.replace('=','').replace(/\u2212/g,'-').replace(/\s/g,'').replace(',','.'));
for(const K of F10M.K){const c=K.el,k=c.querySelector('.klk');if(k){k.closest('details').open=true;const o=()=>[...k.parentNode.querySelectorAll('*')].concat([...k.closest('details').querySelectorAll('output,.klk-j,b')]).map(e=>e.textContent.trim()).find(t=>t.startsWith('='))??'';
  for(const [s,v] of[['2*sin(18)',2*Math.sin(Math.PI/10)],['sqrt(16)+2^3',12],['(1,5+2.5)/8',.5],['-3*4',-12]]){k.value=s;k.dispatchEvent(new Event('input',{bubbles:true}));ok('kalkulyator',Math.abs(son(o())-v)<1e-4*Math.max(1,Math.abs(v)),`${K.p.id} ${s} ${o()}`)}
  k.value='2*(';k.dispatchEvent(new Event('input',{bubbles:true}));ok('kalkulyator',!/\d/.test(o()),`${K.p.id} yarim ifoda ${o()}`);k.value='';k.dispatchEvent(new Event('input',{bubbles:true}))}
 const f=c.querySelector('[data-fm]');if(f){let e=f.closest('details');while(e){e.open=true;e=e.parentElement?.closest('details')}f.focus();await w(0);const kb=document.querySelector('.fk'),B=kb?[...kb.querySelectorAll('button')]:[];ok('formula klaviaturasi',kor(kb)&&B.length>=12,K.p.id+' ko‘rinmadi '+B.length);let n=0;for(const b of B){const a=f.value;b.dispatchEvent(new MouseEvent('mousedown',{bubbles:true,cancelable:true}));b.dispatchEvent(new PointerEvent('pointerdown',{bubbles:true,cancelable:true}));b.click();if(f.value!==a)n++}ok('formula klaviaturasi',n>=12,`${K.p.id} ${n}/${B.length} tugma yozdi: ${f.value}`);f.value='';f.dispatchEvent(new Event('input',{bubbles:true}));f.blur()}
}const o=document.querySelector('#ovozli'),a=o.getAttribute('aria-pressed');o.click();ok('ovozli yordam tugmasi',o.getAttribute('aria-pressed')!==a,'holat almashmadi');return {X,N,a}}"""
KAM="()=>{const S=window.F10LAB?(F10LAB.S||F10LAB.stol&&F10LAB.stol()):F10M.S,p=S.cam.position,t=S.ctl?S.ctl.target:{x:0,y:0,z:0};return [Math.atan2(p.x-t.x,p.z-t.z),Math.hypot(p.x-t.x,p.y-t.y,p.z-t.z),p.y]}"
burch=lambda a,b: abs((a-b+math.pi)%(2*math.pi)-math.pi)
VAQT=r"""async()=>{const r=document.querySelector('#run'),o=document.querySelector('#nol'),T=()=>F10LAB.tt,w=ms=>new Promise(q=>setTimeout(q,ms)),f=()=>new Promise(q=>requestAnimationFrame(q)),O=[],x=()=>r.textContent.trim(),kut=async s=>{const t=performance.now();while(!s()&&performance.now()-t<5000)await f();return s()};
 r.scrollIntoView({block:'center',behavior:'instant'});const q=r.getBoundingClientRect();O.push(['ustida boshqa narsa bor',r.contains(document.elementFromPoint(q.x+q.width/2,q.y+q.height/2)),'']);
 o.click();const bo=x();O.push(['boshida',T()===0,T()]);r.click();const pa=x();O.push(['boshlash',await kut(()=>T()>0),T()]);r.click();const a=T(),da=x();await w(300);O.push(['pauza',a===T()&&a>0&&new Set([bo,pa,da]).size===3,[a,T(),bo,pa,da]]);r.click();O.push(['davom',await kut(()=>T()>a),[a,T()]]);o.click();O.push(['boshiga',T()===0&&x()===bo,[T(),x()]]);return O}"""
async def barmoq(c,p,box,X,N,joy):
    """haqiqiy sensorli hodisalar: bitta barmoq bilan burish, ikki barmoq bilan yaqinlashtirish"""
    s=await c.new_cdp_session(p); x,y,w,h=box; E=lambda t,P: s.send('Input.dispatchTouchEvent',{'type':t,'touchPoints':[{'x':a,'y':b,'id':i} for i,(a,b) in enumerate(P)]})
    a=await p.evaluate(KAM); q=(x+w*.35,y+h*.25); await E('touchStart',[q])
    for i in range(1,9): await E('touchMove',[(q[0]+i*9,q[1])]); await p.wait_for_timeout(20)
    await E('touchEnd',[]); await p.wait_for_timeout(250); b=await p.evaluate(KAM); N['barmoq bilan burish']=N.get('barmoq bilan burish',0)+1
    if burch(a[0],b[0])<.05: X.append(f'barmoq bilan burish ({joy}): {a} → {b}')
    m=(x+w*.5,y+h*.4); await E('touchStart',[(m[0]-25,m[1]),(m[0]+25,m[1])])
    for i in range(1,9): await E('touchMove',[(m[0]-25-i*5,m[1]),(m[0]+25+i*5,m[1])]); await p.wait_for_timeout(20)
    await E('touchEnd',[]); await p.wait_for_timeout(250); d=await p.evaluate(KAM); N['ikki barmoq bilan yaqinlashtirish']=N.get('ikki barmoq bilan yaqinlashtirish',0)+1
    if not d[1]<b[1]*.98: X.append(f'yaqinlashtirish ({joy}): {b[1]:.3f} → {d[1]:.3f}')
YOQ="()=>{for(const P of [Element.prototype,HTMLElement.prototype,Document.prototype])for(const k of ['requestFullscreen','webkitRequestFullscreen','webkitRequestFullScreen'])delete P[k]}"
async def keng(p,fr,X,N):
    """to'liq ekran interfeysi yo'q brauzerda (iPhone Safari) tugma sahnani oynaga yoyadi va qayta yopadi"""
    N['to‘liq ekran: iPhone taqlidi']=N.get('to‘liq ekran: iPhone taqlidi',0)+1
    try:
        await (fr or p).evaluate(YOQ); k="()=>{const e=document.querySelector('.lab-wrap,.mk .s3'),r=e.getBoundingClientRect();return [e.classList.contains('keng'),Math.round(r.width),Math.round(r.height),innerWidth,innerHeight]}"; b='#toliq' if fr else '.mk .s3-t[data-o=toliq]'
        await (fr or p).locator(b).first.click(timeout=8000); await p.wait_for_timeout(300); a=await p.evaluate(k)
        if not a[0] or a[1]!=a[3] or a[2]!=a[4]: X.append(f'to‘liq ekran, iPhone taqlidi: ochilmadi {a}'); return
        await p.locator('.lab-yop' if fr else b).first.click(timeout=5000); await p.wait_for_timeout(200); a=await p.evaluate(k)
        if a[0]: X.append('to‘liq ekran, iPhone taqlidi: yopilmadi')
    except Exception as e: X.append('to‘liq ekran, iPhone taqlidi: '+str(e).split('\n')[0][:140])
async def ekran(p,sel,fr,X,N,el):
    """to'liq ekran: tugma bosilganda ochiladi, ikkinchi bosishda yopiladi (daftarda tugma sahnadan tashqarida: Esc bilan chiqiladi)"""
    N['to‘liq ekran']=N.get('to‘liq ekran',0)+1; f=fr or p; q="()=>document.fullscreenElement?(document.fullscreenElement.className||document.fullscreenElement.tagName):''"
    try:
        await f.locator(sel).first.scroll_into_view_if_needed(timeout=5000); await f.locator(sel).first.click(timeout=8000); await f.wait_for_function("()=>!!document.fullscreenElement",timeout=6000); v=await f.evaluate(q)
        if el not in v: X.append('to‘liq ekran: '+v)
        await (p.evaluate('()=>document.exitFullscreen()') if el=='s3' else f.locator(sel).first.click(timeout=8000)); await f.wait_for_function("()=>!document.fullscreenElement",timeout=6000)
    except Exception as e: X.append('to‘liq ekran: '+str(e).split('\n')[0][:140])
async def bir(br,port,pg,t,l):
    t0=time.time(); X=[]; N={}; O=dict(sahifa=pg,mavzu=t,til=l,xato=X,n=N); n=lambda k,c,m: (N.__setitem__(k,N.get(k,0)+1), None if c else X.append(k+': '+m))
    tel=pg=='lab' or T.index(t)%2==0       # daftar va bayonlarda mavzular navbat bilan telefon/kompyuter; menyu hammasida telefonda
    c=await ctx(br,390,844); await c.add_init_script(CLIP); p=await c.new_page(); log=watch(p); u=f'http://localhost:{port}/10-Fizika/{PRE[l]}{pg}-{t}.html'
    try:
        await p.goto(u,wait_until='load',timeout=60000)
        if pg!='lab':
            await p.wait_for_timeout(300); m=p.locator('.menu-toggle'); nv="()=>{const n=document.querySelector('.nav-links');return n.classList.contains('open')&&n.getClientRects().length>0&&getComputedStyle(n).visibility!=='hidden'}"
            await m.click(timeout=8000); n('telefon menyusi',await p.evaluate(nv) and await m.get_attribute('aria-expanded')=='true','ochilmadi'); await m.click(timeout=8000); n('telefon menyusi',not await p.evaluate(nv) and await m.get_attribute('aria-expanded')=='false','yopilmadi')
            th="()=>[document.documentElement.dataset.theme,localStorage.getItem('yaf-theme'),getComputedStyle(document.documentElement).backgroundColor+'|'+getComputedStyle(document.body).color]"; tb=p.locator('.theme-btn').first; vis=await tb.is_visible()
            if not vis: await m.click(timeout=8000)
            a=await p.evaluate(th); await tb.click(timeout=8000); b=await p.evaluate(th); n('kun/tun tugmasi',a[0]!=b[0] and b[1]==b[0] and a[2]!=b[2],f'{a} → {b}')
            if b[0]!='dark': await tb.click(timeout=8000)
            if not vis: await m.click(timeout=8000)
        if pg=='mavzu':
            r=await p.evaluate(MAVZU,l); X+=r['X']; N.update({**N,**r['N']}); await p.reload(wait_until='load',timeout=60000); await p.wait_for_timeout(250); r=await p.evaluate(MAVZU2,l); X+=r['X']; N.update({**N,**r['N']})
            await p.evaluate("()=>document.querySelector('.lab-wrap').scrollIntoView({block:'center',behavior:'instant'})"); h=await p.query_selector('.lab-wrap iframe'); f=await h.content_frame(); await f.wait_for_function("()=>window.F10LAB&&document.querySelector('#yuk')?.hidden",timeout=60000,polling=400); await ekran(p,'#toliq',f,X,N,'HTML'); await keng(p,f,X,N)
        elif pg in('mashq','masala'):
            await p.wait_for_function('()=>window.F10M&&F10M.K.length',timeout=30000); r=await p.evaluate(DAFTAR,l); X+=r['X']; N.update({**N,**r['N']}); a=await p.evaluate("()=>document.querySelector('#ovozli').getAttribute('aria-pressed')"); await p.reload(wait_until='load',timeout=60000); await p.wait_for_function('()=>window.F10M&&F10M.K.length',timeout=30000)
            n('saqlanish',await p.evaluate("()=>document.querySelector('#ovozli').getAttribute('aria-pressed')")==a and await p.evaluate("()=>document.documentElement.dataset.theme")=='dark','ovozli yordam yoki rang rejimi saqlanmadi'); await p.locator('#ovozli').click(timeout=8000)
            ok=await p.evaluate("async()=>{const k=F10M.K[0],r=await k.och();k.el.querySelector('.s3').scrollIntoView({block:'center',behavior:'instant'});await new Promise(q=>setTimeout(q,400));k.el.querySelector('.s3').scrollIntoView({block:'center',behavior:'instant'});return r}"); n('3D sahna',ok,'ochilmadi')
            b=await p.evaluate("()=>{const r=F10M.S.r.domElement.getBoundingClientRect();return [r.x,r.y,r.width,r.height]}"); await barmoq(c,p,b,X,N,'daftar'); await ekran(p,'.mk .s3-t[data-o=toliq]',None,X,N,'s3'); await keng(p,None,X,N)
        else:
            await p.wait_for_function("()=>window.F10LAB&&(F10LAB.S||F10LAB.stol&&F10LAB.stol())&&document.querySelector('#yuk').hidden",timeout=60000); cv="()=>{const S=F10LAB.S||F10LAB.stol(),e=S.r.domElement;e.scrollIntoView({block:'center',behavior:'instant'});const r=e.getBoundingClientRect();return [r.x,r.y,r.width,r.height]}"
            await barmoq(c,p,await p.evaluate(cv),X,N,'laboratoriya'); await ekran(p,'#toliq',None,X,N,'HTML'); await p.evaluate("()=>(F10LAB.S||F10LAB.stol()).r.domElement.focus()"); a=await p.evaluate(KAM); fo=await p.evaluate("()=>document.activeElement.tagName")
            if fo=='CANVAS':
                for _ in range(4): await p.keyboard.press('ArrowRight')
                await p.wait_for_timeout(150); b=await p.evaluate(KAM); n('3D klaviaturada',burch(a[0],b[0])>.2,f'{a} → {b}'); await p.keyboard.press('+'); await p.wait_for_timeout(150); d=await p.evaluate(KAM); n('3D klaviaturada',d[1]<b[1],f'yaqinlashmadi {b[1]} → {d[1]}')
            else: n('3D klaviaturada',False,'fokus '+fo)
            if t!='1-1':
                st=t in('2-3','3-3'); k=await p.evaluate("()=>['#run','#nol'].map(q=>document.querySelector(q).hidden)"); n('vaqt tugmalari',k==[st,st],f'kuzatuv rejimida {k}'); await p.click('[data-rejim=ozim]'); k=await p.evaluate("()=>['#run','#nol'].map(q=>document.querySelector(q).hidden)"); n('vaqt tugmalari',k==[False,st],f'tajriba rejimida {k}')
                if st:    # vaqt bo'yicha o'zgarmaydigan model: bosilganda o'lchov darhol olinadi
                    await p.click('#o-tek'); a=await p.text_content('#o-x'); await p.click('#run'); await p.wait_for_timeout(300); z=await p.text_content('#o-x'); n('vaqt tugmalari',z!=a and bool(z.strip()),f'o‘lchov {a!r} → {z!r}')
                else:
                    await p.click('#nol'); await p.click('#run'); z=await p.evaluate(VAQT); [n('vaqt tugmalari',q[1],f'{q[0]} {q[2]}') for q in z]; await p.click('#nol'); z=await p.evaluate("async()=>{const a=F10LAB.tt;await new Promise(r=>setTimeout(r,150));return [a,F10LAB.tt]}"); n('vaqt tugmalari',z==[0,0],f'tiklash {z}')
                S=await p.evaluate("()=>[...document.querySelectorAll('[data-p]')].map(e=>[e.dataset.p,+e.min,+e.max,+e.step])")
                for k,mn,mx,st in S:
                    q=f'[data-p="{k}"]'; await p.focus(q); g=lambda: p.evaluate("k=>[+document.querySelector(`[data-p=\"${k}\"]`).value,document.querySelector(`[data-o=\"${k}\"]`).textContent,F10LAB.q[k]]",k); await p.keyboard.press('Home'); a=await g(); await p.keyboard.press('ArrowRight'); b=await g(); await p.keyboard.press('End'); d=await g()
                    n('slayder klaviaturada',a[0]==mn and abs(b[0]-mn-st)<1e-9 and d[0]==mx and a[1]!=d[1] and all(abs(v[0]-v[2])<1e-9 for v in(a,b,d)),f'{k} {a} {b} {d}')
                await p.click('[data-rejim=demo]'); D="()=>[document.querySelector('#d-n').textContent.trim(),document.querySelector('#d-matn').textContent.trim().length,F10LAB&&[...document.querySelectorAll('#d-nuq button')].findIndex(b=>b.classList.contains('on')||b.getAttribute('aria-current')||b.getAttribute('aria-pressed')==='true')]"; nb=await p.locator('#d-nuq button').count()
                for i in range(nb): await p.locator('#d-nuq button').nth(i).click(timeout=8000); z=await p.evaluate(D); n('namoyish qadami',z[0]==f'{i+1} / {nb}' and z[1]>20,f'{i+1}: {z}')
                await p.click('#d-qayta'); await p.wait_for_function("()=>document.querySelector('#d-n').textContent.trim().startsWith('1 /')&&__media.some(m=>!m.el.paused&&m.el.currentTime>0)",timeout=20000); N['namoyishni boshidan']=1; await p.click('#d-stop'); await p.wait_for_timeout(150); n('namoyishni boshidan',await p.evaluate("()=>__media.every(m=>m.el.paused)"),'to‘xtatishdan keyin ovoz bor')
    except Exception as e: X.append('SINOV TO‘XTADI '+str(e).split('\n')[0][:220])
    finally:
        O['log']={k:v for k,v in log.items() if v}; O['s']=round(time.time()-t0,1); await c.close()
    return O
async def main(nom,PG,TT):
    f=f's2/natija/bosh-{nom}.jsonl'; bor=set()
    if os.path.exists(f): bor={(o['sahifa'],o['mavzu'],o['til']) for o in map(json.loads,open(f,encoding='utf-8'))}
    N=[(pg,t,l) for pg in PG for t in TT for l in PRE if (pg,t,l) not in bor]; s,port=server.start(ROOT); t0=time.time(); ch=float(os.environ.get('CHEGARA','3600'))
    async with async_playwright() as pw:
        br=await launch(pw); v=br.version; F=open(f,'a',encoding='utf-8')
        async def z(a):
            if time.time()-t0>ch: return
            o=await bir(br,port,*a); o['brauzer']=v; F.write(json.dumps(o,ensure_ascii=False)+'\n'); F.flush()
        await gather(int(os.environ.get('PAR','6')),[z(a) for a in N]); await br.close()
    print('navbatda',len(N),round(time.time()-t0),'s')
def tahlil(nom):
    O=[json.loads(x) for x in open(f's2/natija/bosh-{nom}.jsonl',encoding='utf-8')]; C=collections.Counter(); [C.update({(o['sahifa'],k):v for k,v in o['n'].items()}) for o in O]; print(len(O),'sahifa',collections.Counter(o['sahifa'] for o in O),'o‘rtacha',round(sum(o['s'] for o in O)/len(O),1),'s'); print('; '.join(f'{a} {b} {v}' for (a,b),v in sorted(C.items())))
    X=collections.defaultdict(list); [X[o['sahifa'],x[:90]].append((o['mavzu'],o['til'])) for o in O for x in o['xato']]; print('xatoli',sum(bool(o['xato']) for o in O),'log',[o['log'] for o in O if o['log']][:4])
    for k,v in sorted(X.items(),key=lambda a:-len(a[1]))[:40]: print(len(v),k,v[:4])
if __name__=='__main__':
    A=sys.argv[1:]
    if A[0]=='tahlil': tahlil(A[1])
    else: asyncio.run(main(A[0],[x for x in A[1:] if x in TUR] or TUR,[x for x in A[1:] if x in T] or T))
