# 3D ochilmaydigan qurilmada laboratoriya: «O'zim bajaraman» rejimida surgichlar va tajriba ekran sonlarini 3D ochilgan qurilmadagidek o'zgartirishi kerak.
# python -m s2.webglsiz_lab <nom> [mavzu…]   PAR.  Ikki brauzerda (3D bor / yo'q) bir xil amallar, ekran matnlari solishtiriladi.
ILDIZ=__import__('os').environ.get('F10_ILDIZ') or __import__('os').path.abspath(__file__+'/../../../..').replace('\\','/')   # loyiha papkasi
VOSITA=__import__('os').path.abspath(__file__+'/../..').replace('\\','/')
import asyncio,json,os,sys,time
from umumiy import *
from s2.ovoz_farq import T
JS="""async()=>{const w=ms=>new Promise(r=>setTimeout(r,ms)),$=q=>document.querySelector(q),O={gl:!!document.createElement('canvas').getContext('webgl2'),h:[],run:[]};
const ek=()=>$('#asb').innerText.replace(/\\s+/g,' ').trim();document.querySelector('[data-rejim=ozim]')?.click();await w(200);
const S=[...document.querySelectorAll('#sur input[type=range]')],bosh=S.map(e=>e.value),qoy=(e,v)=>{e.value=v;e.dispatchEvent(new Event('input',{bubbles:true}));e.dispatchEvent(new Event('change',{bubbles:true}))};
for(const e of S){const b=e.value;for(const v of[e.min,e.max]){qoy(e,v);await w(60);O.h.push([e.dataset.p||e.id,v,ek()])}qoy(e,b)}
await w(60);O.bosh=ek();const r=$('#run');if(r&&r.offsetParent!==null&&!r.disabled){const n=r.textContent;r.click();await w(300);O.run=[n.trim(),r.textContent.trim(),ek()];const y=O.run[1],t0=performance.now();while(y!==O.run[0]&&performance.now()-t0<40000&&r.textContent.trim()===y)await w(40);O.run.push(r.textContent.trim()!==y,r.textContent.trim(),ek())}return O}"""
# 1.1 «Kuchlar stoli»: o'z paneli bor; massa va burchaklar qo'yiladi, hisoblangan muvozanat, ekran soni va xulosa matni solishtiriladi
H11=[[[0,0,0],[0,90,200]],[[200,0,0],[0,90,200]],[[50,50,50],[0,120,240]],[[150,200,250],[0,90,233]],[[200,200,200],[0,120,240]],[[400,400,400],[0,120,240]],[[150,200,255],[0,90,233]],[[150,200,250],[0,90,231]],[[400,400,50],[0,30,180]],[[150,200,345],[0,20,191]],[[200,120,80],[0,180,192]]]
JS11="""async H=>{const w=ms=>new Promise(r=>setTimeout(r,ms)),$=q=>document.querySelector(q),O={gl:!!document.createElement('canvas').getContext('webgl2'),h:[],run:[]},q=(id,v)=>{const e=$('#'+id);e.value=String(v);e.dispatchEvent(new Event('input',{bubbles:true}))};
document.querySelector('[data-rejim=ozim]')?.click();await w(200);
for(const[m,a]of H){for(let k=0;k<6&&F10LAB.holat().a.some((x,i)=>x!==a[i]);k++)for(const i of[2,1,0])q('a'+i,a[i]);for(let i=0;i<3;i++)q('m'+i,m[i]);await w(60);const h=F10LAB.holat();O.h.push([JSON.stringify([m,a]),'',JSON.stringify([h.m,h.a,h.nishon.x.toFixed(6),h.nishon.y.toFixed(6),h.markazda])+' '+[0,1,2].map(i=>$('#mo'+i).textContent+' '+$('#ao'+i).textContent).join(' ')+' '+$('#holat').textContent])}
O.bosh=O.h.at(-1)[2];O.rasm=[...document.querySelectorAll('#sahna canvas')].filter(c=>!c.hidden&&c.width>10).map(c=>c.id||'3d');return O}"""
async def bir(br,port,t):
    c=await ctx(br); await c.add_init_script('Math.random=()=>.37'); p=await c.new_page(); p.set_default_timeout(60000); log=watch(p)      # ikkala brauzerda bir xil variant
    try:
        await p.goto(url(port,'uz',f'lab-{t}'),wait_until='load'); await p.wait_for_function("()=>window.F10LAB||!document.querySelector('#yuk').hidden",timeout=60000); await p.wait_for_function("()=>{const e=document.querySelector('#yuk');return e.hidden||!/…/.test(e.textContent)}",timeout=60000); await p.wait_for_timeout(300); o=await (p.evaluate(JS11,H11) if t=='1-1' else p.evaluate(JS)); o['xabar']=await p.evaluate("()=>document.querySelector('#yuk').hidden?'':document.querySelector('#yuk').textContent")
    except Exception as e: o={'xatolik':repr(e)[:200]}
    o['log']=[x for x in log['console'] if 'WebGL' not in x]+log['pageerror']; await c.close(); return o
async def main(nom,TT):
    s,port=server.start(ROOT); f=f's2/natija/webglsiz-lab-{nom}.jsonl'; t0=time.time()
    async with async_playwright() as pw:
        A=await launch(pw); B=await pw.chromium.launch(channel='msedge',headless=True,args=['--disable-3d-apis']); sem=asyncio.Semaphore(int(os.environ.get('PAR','2')))
        async def ish(t):
            async with sem:
                a,b=await bir(A,port,t),await bir(B,port,t); open(f,'a',encoding='utf-8').write(json.dumps(dict(t=t,bor=a,yoq=b),ensure_ascii=False)+'\n')
        await asyncio.gather(*[ish(t) for t in TT]); await A.close(); await B.close()
    tahlil(nom); print(round(time.time()-t0),'s')
def hukm(o):
    """3D bor va 3D yo'q brauzer orasidagi farqlar (bo'sh ro'yxat — bir xil)"""
    a,b=o['bor'],o['yoq']; x=[]
    if 'xatolik' in a or 'xatolik' in b: return [[a.get('xatolik'),b.get('xatolik')]]
    if not a['gl'] or b['gl']: x.append(['webgl',a['gl'],b['gl']])
    q=[(p,y) for p,y in zip(a['h'],b['h']) if p!=y]
    if q or len(a['h'])!=len(b['h']): x.append(['surgich farqi',len(q),len(a['h']),q[:1]])
    if a['bosh']!=b['bosh']: x.append(['bosh holat',a['bosh'][:80],b['bosh'][:80]])
    if b['run'][:2]!=a['run'][:2]: x.append(['tugma',a['run'][:2],b['run'][:2]])
    if (bool(a['run']) and a['run'][2]!=a['bosh'])!=(bool(b['run']) and b['run'][2]!=b['bosh']): x.append(['tajriba yurishi',a['run'],b['run']])
    if a['run'][3:4]!=b['run'][3:4] or (a['run'] and a['run'][3] and a['run'][4:]!=b['run'][4:]): x.append(['tajriba oxiri',a['run'][3:],b['run'][3:]])
    if o['t']=='1-1':      # 1.1 da 3D o'rniga ustdan ko'rinish chiziladi, shuning uchun xabar chiqmaydi
        if a.get('rasm')!=['3d'] or b.get('rasm')!=['c2d']: x.append(['rasm',a.get('rasm'),b.get('rasm')])
    elif not b.get('xabar'): x.append(['xabar yo‘q'])
    if b.get('log'): x.append(['log',b['log'][:2]])
    return x
def tahlil(nom):
    O=[json.loads(x) for x in open(f's2/natija/webglsiz-lab-{nom}.jsonl',encoding='utf-8')]; X=[(o['t'],hukm(o)) for o in O]
    print('laboratoriya',len(O),'surgich holati',sum(len(o['yoq'].get('h',[])) for o in O),'farqli',sum(bool(x) for _,x in X))
    for t,x in X:
        if x: print(' ',t,json.dumps(x,ensure_ascii=False)[:600])
if __name__=='__main__':
    a=sys.argv[1:]; tahlil(a[1]) if a[0]=='tahlil' else asyncio.run(main(a[0],[x for x in a[1:] if x in T] or T))
