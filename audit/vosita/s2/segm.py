# Har segment: ovoz shu joydan yuradi, to'g'ri blok belgilanadi va ekranda ko'rinadi; har bo'lim oxirida keyingisi o'zi boshlanadi. Sahifa 3D ni yuklash bilan qisqa bo'lakdan uzoqroq band bo'lsa, o'sha bo'lak bir marta qaytariladi (`qayta` da yoziladi).  python -m s2.segm <nom> [til…] [mavzu…]   PAR, QISM, EKRAN=1366x768
ILDIZ=__import__('os').environ.get('F10_ILDIZ') or __import__('os').path.abspath(__file__+'/../../../..').replace('\\','/')   # loyiha papkasi
VOSITA=__import__('os').path.abspath(__file__+'/../..').replace('\\','/')
import os,sys,json,asyncio,time
from umumiy import *
from s2.pley import manifest,T,R
JS=r"""async()=>{const w=ms=>new Promise(r=>setTimeout(r,ms)),B=F10_OVOZ.filter(x=>x.tur==='bayon').sort((a,b)=>a.tartib-b.tartib),a=F10B.ovoz,S=document.querySelector('.bayon [data-s=bolim]'),O={seg:0,belgi:0,korin:0,baland:0,otish:[],qayta:[],xato:[]};
const kut=async(f,t)=>{const t0=performance.now();while(performance.now()-t0<t){if(f())return Math.round(performance.now()-t0);await w(15)}return -1};
for(let n=0;n<B.length;n++){const b=B[n];
 if(F10B.holat().i!==n||F10B.holat().h!=='ijro'){S.value=String(n);S.dispatchEvent(new Event('change',{bubbles:true}));if(F10B.holat().h!=='ijro'&&F10B.holat().h!=='yuk')document.querySelector('.bayon .main').click()}
 if(await kut(()=>F10B.holat().i===n&&F10B.holat().h==='ijro',20000)<0){O.xato.push([b.bolim,'boshlanmadi',F10B.holat().h]);continue}
 if(Math.abs(a.duration-b.fayl)>.08)O.xato.push([b.bolim,'davomiylik',a.duration,b.fayl]);
 for(const k in b.t){O.seg++;const t=b.t[k][0]+.04;let m=-1;for(let u=0;u<2&&m<0;u++){if(u)O.qayta.push([k,F10B.holat().seg,+a.currentTime.toFixed(2)]);a.currentTime=t;m=await kut(()=>F10B.holat().seg===k&&a.currentTime>=t&&!a.seeking,6000)}if(m<0){O.xato.push([k,'belgilanmadi',F10B.holat().seg,a.currentTime]);continue}
  const e=[...document.querySelectorAll('.reading')];if(!e.length||e.some(x=>x.dataset.ov!==k)||e.length!==document.querySelectorAll(`[data-ov="${CSS.escape(k)}"]`).length){O.xato.push([k,'belgi boshqa blokda',e.map(x=>x.dataset.ov).slice(0,3)]);continue}O.belgi++;
  let q;const g=()=>{const r=e.map(x=>x.getBoundingClientRect()).filter(r=>r.width),h=Math.max(0,document.querySelector('.site-header').getBoundingClientRect().bottom),p=document.querySelector('.bayon').getBoundingClientRect().top;q=[Math.min(...r.map(x=>x.top)),Math.max(...r.map(x=>x.bottom)),h,p,r.length];return r.length&&q[0]>=h-1&&(q[1]<=p+1||q[1]-q[0]>p-h-30)};
  const m2=await kut(g,2500);if(m2<0)O.xato.push([k,'ko‘rinmaydi',q.map(Math.round)]);else{O.korin++;if(q[1]>q[3]+1)O.baland++}}
 const t0=performance.now();let t1=0;a.addEventListener('ended',()=>{t1=performance.now()},{once:true});a.currentTime=b.fayl-.25;
 if(n+1<B.length){if(await kut(()=>F10B.holat().i===n+1&&F10B.holat().h==='ijro',15000)<0)O.xato.push([b.bolim,'keyingisi boshlanmadi',F10B.holat().h]);else O.otish.push(Math.round(performance.now()-t1))}
 else if(await kut(()=>F10B.holat().h==='tugadi',8000)<0)O.xato.push([b.bolim,'tugamadi',F10B.holat().h])}
O.ov=__media.filter(m=>!m.el.paused).length;return O}"""
async def one(br,port,t,l,w,h):
    t0=time.time(); c=await ctx(br,w,h,'light',reduced_motion='reduce'); p=await c.new_page(); p.set_default_timeout(300000); log=watch(p); r={'mavzu':t,'til':l,'olcham':f'{w}x{h}'}
    try:
        await p.goto(url(port,l,f'mavzu-{t}'),wait_until='load'); await p.wait_for_function('window.F10B'); await p.wait_for_timeout(300); await (p.locator('.voice-btn').tap() if w<768 else p.locator('.voice-btn').click()); await hol(p,'ijro'); r.update(await p.evaluate(JS))
    except Exception as e: r['xato']=r.get('xato',[])+[['SINOV',repr(e)[:300]]]
    k=log['console']+log['pageerror']+log['bad']
    if k: r['xato'].append(['konsol',k[:3]])
    r['kutilgan']=sum(len(b['t']) for b in manifest(t,l)); r['s']=round(time.time()-t0,1); await c.close(); return r
async def main(nom,LL,TT):
    f=f's2/natija/segm-{nom}.jsonl'; E=[tuple(map(int,x.split('x'))) for x in os.environ.get('EKRAN','1366x768,390x844').split(',')]; bor=set()
    if os.path.exists(f): bor={(o['mavzu'],o['til'],o['olcham']) for o in map(json.loads,open(f,encoding='utf-8'))}
    J=[(t,l,w,h) for t in TT for l in LL for w,h in E if (t,l,f'{w}x{h}') not in bor]; a,b=map(int,os.environ.get('QISM','0/1').split('/')); J=J[a::b]; s,port=server.start(R); t0=time.time(); ch=float(os.environ.get('CHEGARA','540')); q=[0]
    async with async_playwright() as pw:
        br=await launch(pw); await isit(br,port); sem=asyncio.Semaphore(int(os.environ.get('PAR','3')))
        async def ish(j):
            async with sem:
                if time.time()-t0>ch: q[0]+=1; return
                r=await one(br,port,*j); open(f,'a',encoding='utf-8').write(json.dumps(r,ensure_ascii=False)+'\n')
        await asyncio.gather(*[ish(j) for j in J]); await br.close()
    print('qism',a,'navbatda',len(J),'qolgan',q[0],round(time.time()-t0),'s')
def tahlil(nom):
    O=[json.loads(x) for x in open(f's2/natija/segm-{nom}.jsonl',encoding='utf-8')]; g=lambda k:sum(o.get(k,0) for o in O); v=[x for o in O for x in o.get('otish',[])]; y=[(o['mavzu'],o['til'],o['olcham'],x) for o in O for x in o['xato']]
    print('sahifa×ekran',len(O),'kutilgan',g('kutilgan'),'segment',g('seg'),'belgilandi',g('belgi'),'ko‘rindi',g('korin'),'ekrandan baland blok',g('baland'),'| o‘tish',len(v),'o‘rtacha',round(sum(v)/max(1,len(v))),'eng ko‘p',max(v or [0]),'ms | xato',len(y),'sahifa s',max(o['s'] for o in O),'| qayta urinilgan bo‘lak',sum(len(o.get('qayta',[])) for o in O)); [print(' ',str(x)[:300]) for x in y[:30]]
if __name__=='__main__':
    a=sys.argv[1:]
    if a[0]=='tahlil': tahlil(a[1])
    else: asyncio.run(main(a[0],[x for x in a[1:] if x in PRE] or list(PRE),[x for x in a[1:] if x in T] or [t for t in T if t!='1-1']))
