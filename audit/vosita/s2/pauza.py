# Pauza va davom ettirish HAR BIR bo'lakda (bayon va laboratoriya namoyishi), «Boshidan tinglash» har bir bayon bo'limida va har bir namoyishda.  python -m s2.pauza <bayon|lab> <nom> [til…] [mavzu…]   PAR, CHEGARA, BOLIM=noaniqlik,kirish (faqat shu bo'limlarning qayta yozilganlari)
ILDIZ=__import__('os').environ.get('F10_ILDIZ') or __import__('os').path.abspath(__file__+'/../../../..').replace('\\','/')   # loyiha papkasi
VOSITA=__import__('os').path.abspath(__file__+'/../..').replace('\\','/')
import asyncio,json,os,sys,time
from umumiy import *
from s2.ovoz_farq import T
W="const w=ms=>new Promise(r=>setTimeout(r,ms)),kut=async(f,t)=>{const t0=performance.now();while(performance.now()-t0<t){if(f())return true;await w(8)}return !!f()};"
# bayon: bo'lak boshiga o'tiladi, ovoz yurgach asosiy tugma bosiladi: pauzadan 60 ms keyin o'lchangan vaqt yana 60 ms o'zgarmasligi, qayta bosilganda o'sha joydan o'sishi kerak
BAYON="async N=>{"+W+r"""const B=F10_OVOZ.filter(x=>x.tur==='bayon').sort((a,b)=>a.tartib-b.tartib),a=F10B.ovoz,S=document.querySelector('.bayon [data-s=bolim]'),T=document.querySelector('.bayon .main'),O={pz:[],bosh:[],xato:[]},nom=()=>T.getAttribute('aria-label');
// faqat ayrim bo'limlar sinalganda: sahifa 3D ni yuklab bo'lguncha kutiladi (to'liq sinovda buni birinchi bo'limlar o'tkazib yuboradi)
if(window.__bolim){let q=0;const t0=performance.now();while(q<6&&performance.now()-t0<30000){const x=performance.now();await w(100);q=performance.now()-x<160?q+1:0}O.tinch=Math.round(performance.now()-t0)}
for(let n=0;n<B.length;n++){const b=B[n];if(window.__bolim&&!window.__bolim.includes(b.bolim))continue;
 if(F10B.holat().i!==n||F10B.holat().h!=='ijro'){S.value=String(n);S.dispatchEvent(new Event('change',{bubbles:true}));if(F10B.holat().h!=='ijro'&&F10B.holat().h!=='yuk')T.click()}
 if(!await kut(()=>F10B.holat().i===n&&F10B.holat().h==='ijro',20000)){O.xato.push([b.bolim,'boshlanmadi',F10B.holat().h]);continue}
 for(const k in b.t){const t=b.t[k][0]+.03;a.currentTime=t;
  if(!await kut(()=>F10B.holat().seg===k&&a.currentTime>t+.01&&!a.seeking,6000)){O.xato.push([k,'yurmadi',F10B.holat().seg,a.currentTime]);continue}
  T.click();const p=await kut(()=>F10B.holat().h==='pauza'&&a.paused,2000),g=F10B.holat().seg;await w(60);const v=a.currentTime,n1=nom();await w(60);const s=a.currentTime;
  const tp=performance.now();T.click();const d=await kut(()=>F10B.holat().h==='ijro'&&!a.paused&&a.currentTime>v+.03,4000),el=(performance.now()-tp)/1000,j=__media.filter(m=>!m.el.paused).length;
  if(p&&s===v&&g===k&&n1===N.davom&&d&&nom()===N.pauza&&j===1&&a.currentTime<v+Math.max(2,el+.3))O.pz.push(k);else O.xato.push([k,'pauza',p,+(s-v).toFixed(3),g,n1,d,nom(),j,+(a.currentTime-v).toFixed(2)])}
 const k0=Object.keys(b.t)[0],t0=b.t[k0][0],tb=performance.now();let to=tb,bd=0;document.querySelector('.bayon [data-b=bosh]').click();
 // sahifa band bo'lib birinchi kuzatuv kech kelsa: joy bosilgandan beri o'tgan vaqtdan katta bo'lmasligi kerak (boshiga qaytmagan ovoz ancha oldinda turadi)
 if(await kut(()=>{const q=performance.now();bd=Math.max(bd,q-to);to=q;return F10B.holat().h==='ijro'&&F10B.holat().i===n&&F10B.holat().seg===k0&&a.currentTime>t0+.02&&a.currentTime<t0+Math.max(.8,(q-tb)/1000+.1)},5000)){O.bosh.push(b.bolim);if(bd>700)(O.band??=[]).push([b.bolim,Math.round(bd),+(a.currentTime-t0).toFixed(2)])}else O.xato.push([b.bolim,'boshidan',a.currentTime,F10B.holat().seg,F10B.holat().h])}
return O}"""
# laboratoriya: namoyish ketma-ket yuradi, har bo'lakda «Pauza» va «Davom etish»; keyin vaqtni tejash uchun bo'lak oxiriga o'tiladi
LAB="async()=>{"+W+r"""const P=document.querySelector('#d-play'),O={pz:[],bosh:[],xato:[],kutilgan:0},el=()=>__media.map(m=>m.el).filter(e=>!e.paused),M={};F10_OVOZ.forEach(e=>{for(const k in e.t)if(k.startsWith('lab'))M[k.replace(/^lab[\d.]*-/,'')]??=e.t[k]});O.kutilgan=Object.keys(M).length;
const joy=()=>(document.querySelector('#d-n').textContent.split(' / ')[0]-1)+'-'+[...document.querySelectorAll('#d-matn span')].findIndex(e=>e.className==='hozir'),tugadi=()=>document.body.classList.contains('demo-tugadi'),tz=setInterval(()=>{try{if(F10LAB.S&&F10LAB.tt>0&&F10LAB.tt<1e5&&!window.__tt)F10LAB.tt=F10LAB.tt+.05}catch{}},16);
const n0=P.textContent;P.click();let oldin='',n1='',n2='';
for(let q=0;q<80;q++){
 const ok=await kut(()=>tugadi()||(joy()!==oldin&&el().length===1&&M[joy()]&&el()[0].currentTime>=M[joy()][0]-.02&&el()[0].currentTime<M[joy()][0]+M[joy()][1]),40000);if(tugadi())break;const k=joy();if(!ok){O.xato.push([k,'yurmadi',el().map(e=>e.currentTime),M[k]]);break}
 const e=el()[0],t=e.currentTime;await kut(()=>e.currentTime>t+.02,2000);n1=P.textContent;
 P.click();const p=await kut(()=>!el().length,2000);await w(60);const v=e.currentTime;n2=P.textContent;await w(60);const s=e.currentTime;
 P.click();const d=await kut(()=>el().length===1&&e.currentTime>v+.03,4000);
 if(p&&s===v&&d&&n1!==n2&&n2!==n0&&P.textContent===n1&&joy()===k)O.pz.push(k);else O.xato.push([k,'pauza',p,+(s-v).toFixed(3),d,n0,n1,n2,P.textContent,joy()]);
 oldin=k;const o=M[k][0]+M[k][1]-.15;if(e.currentTime<o)e.currentTime=o}
clearInterval(tz);if(!tugadi())O.xato.push(['tugamadi',joy()]);O.nom=[n0,n1,n2];
// «Boshidan»: namoyish 1-bosqichning birinchi gapi boshidan yuradi; «To'xtatish» ovozni to'xtatib, tugmani boshlang'ich holatga qaytaradi
{const m=M['0-0'],e0=el().length;document.querySelector('#d-qayta').click();const a=await kut(()=>joy()==='0-0'&&el().length===1&&el()[0].currentTime>=m[0]-.02&&el()[0].currentTime<m[0]+1.2&&!tugadi(),20000);document.querySelector('#d-stop').click();const z=await kut(()=>!el().length,1500);await w(60);if(a&&z&&P.textContent===n0)O.bosh.push('0-0');else O.xato.push(['boshidan',a,z,P.textContent,joy(),e0])}
return O}"""
async def one(br,port,tur,t,l):
    t0=time.time(); c=await ctx(br,1366,768,'light',reduced_motion='reduce'); p=await c.new_page(); p.set_default_timeout(300000); log=watch(p); r={'mavzu':t,'til':l}
    try:
        if tur=='bayon':
            await p.goto(url(port,l,f'mavzu-{t}'),wait_until='load'); await p.wait_for_function('window.F10B'); await p.wait_for_timeout(300); await p.locator('.voice-btn').click(); await hol(p,'ijro'); from s2.pley import manifest
            B=manifest(t,l); F=os.environ.get('BOLIM')
            if F: F=[b['bolim'] for b in B if b['bolim'] in F.split(',') and b.get('versiya',1)>1]; B=[b for b in B if b['bolim'] in F]; await p.evaluate('F=>{window.__bolim=F}',F)      # faqat qayta yozilgan bo'limlar
            r.update(await p.evaluate(BAYON,NOM[l])); r['kutilgan']=sum(len(b['t']) for b in B); r['bolim']=len(B)
            if len(set(r['pz']))!=r['kutilgan'] or len(set(r['bosh']))!=r['bolim']: r['xato'].append(['soni',len(r['pz']),r['kutilgan'],len(r['bosh']),r['bolim']])
        else:
            await p.goto(url(port,l,f'lab-{t}'),wait_until='load'); await p.wait_for_function("window.F10LAB&&document.querySelector('#yuk').hidden",timeout=60000); await p.wait_for_timeout(300); r.update(await p.evaluate(LAB)); r['bolim']=1
            if len(set(r['pz']))!=r['kutilgan'] or r['bosh']!=['0-0']: r['xato'].append(['soni',len(r['pz']),r['kutilgan'],r['bosh']])
    except Exception as e: r['xato']=r.get('xato',[])+[['SINOV',repr(e)[:300]]]
    k=log['console']+log['pageerror']+log['bad']
    if k: r['xato'].append(['konsol',k[:3]])
    r['s']=round(time.time()-t0,1); await c.close(); return r
async def main(tur,nom,LL,TT):
    f=f's2/natija/pauza-{tur}-{nom}.jsonl'; bor=set()
    if os.path.exists(f): bor={(o['mavzu'],o['til']) for o in map(json.loads,open(f,encoding='utf-8'))}
    J=[(t,l) for t in TT for l in LL if (t,l) not in bor]; s,port=server.start(ROOT); t0=time.time(); ch=float(os.environ.get('CHEGARA','540')); q=[0]
    async with async_playwright() as pw:
        br=await launch(pw); v=br.version; await isit(br,port); sem=asyncio.Semaphore(int(os.environ.get('PAR','3')))
        async def ish(j):
            async with sem:
                if time.time()-t0>ch: q[0]+=1; return
                r=await one(br,port,tur,*j); r['brauzer']=v; open(f,'a',encoding='utf-8').write(json.dumps(r,ensure_ascii=False)+'\n')
        await asyncio.gather(*[ish(j) for j in J]); await br.close()
    O=[json.loads(x) for x in open(f,encoding='utf-8')]; print(tur,'sahifa',len(O),'pauza va davom',sum(len(o.get('pz',[])) for o in O),'/',sum(o.get('kutilgan',0) for o in O),'boshidan',sum(len(o.get('bosh',[])) for o in O),'/',sum(o.get('bolim',0) for o in O),'xatoli',sum(bool(o['xato']) for o in O),'o‘rtacha s',round(sum(o['s'] for o in O)/max(1,len(O)),1),'qolgan',q[0],round(time.time()-t0),'s')
    for o in [o for o in O if o['xato']][:10]: print(' ',o['mavzu'],o['til'],str(o['xato'])[:500])
if __name__=='__main__':
    a=sys.argv[1:]; asyncio.run(main(a[0],a[1],[x for x in a[2:] if x in PRE] or list(PRE),[x for x in a[2:] if x in T] or T))
