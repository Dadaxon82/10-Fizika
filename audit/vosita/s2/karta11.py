# 1.1 mavzu kartalari (Blender modelli sahnalar): surgichning 5 holatida sahna o'zgaradimi, strelka uzunligi bitta masshtabdami, kadr ichidami.
#   python -m s2.karta11 <nom> [OLCHAM env]   → s2/natija/karta11-<nom>.json
ILDIZ=__import__('os').environ.get('F10_ILDIZ') or __import__('os').path.abspath(__file__+'/../../../..').replace('\\','/')   # loyiha papkasi
VOSITA=__import__('os').path.abspath(__file__+'/../..').replace('\\','/')
import asyncio,json,os,sys,math
import server,bt
from math import *
from playwright.async_api import async_playwright
R=os.environ.get('ILDIZ',ILDIZ)
JS=r"""async()=>{const O=[],nd=(S,v)=>{const p=v.clone().project(S.cam);return[+p.x.toFixed(2),+p.y.toFixed(2)]};
 const imzo=S=>{const X=[];S.sc.updateMatrixWorld(true);S.sc.traverse(o=>{if(o.renderOrder>=8||o.isLight||!(o.isMesh||o.isLine||o.isPoints||o.isInstancedMesh))return;if(o.visible===false)return X.push(null);const g=o.geometry;g.computeBoundingBox();const b=g.boundingBox.clone().applyMatrix4(o.matrixWorld);X.push([b.min.x,b.min.y,b.min.z,b.max.x,b.max.y,b.max.z].map(v=>+v.toFixed(4)))});return X};
 for(const k of F10M.K){const s=[...k.el.querySelectorAll('[data-s]')],q0={...k.p.sahna.q},r={id:k.p.id,t:k.p.sahna.t,q0,kor:[...new Set(k.p.shart.flatMap(x=>x[1].oq||[]))],O:[]};O.push(r);
  if(!await k.och()){r.xato='ochilmadi';continue}const S=F10M.S;S.toxta=true;S.kamera('umumiy',true);
  const ol=n=>{S.qv=0;S.chiz();const h=S.Q.holat(S.q,1);S.cam.updateMatrixWorld(true);r.O.push({n,q:{...S.q},oq:h.oq.map(a=>[a.k,+a.a.distanceTo(a.b).toFixed(5),...nd(S,a.a),...nd(S,a.b),a.n?1:0]),yoy:(h.yoy||[]).map(y=>y.t),X:imzo(S),w:S.Q.w})};
  ol('bosh');for(const e of s){const a=+e.min,b=+e.max;for(const f of[0,.25,.5,.75,1]){const v=Math.round(a+(b-a)*f);e.value=v;e.dispatchEvent(new Event('input',{bubbles:true}));await new Promise(r=>setTimeout(r,60));ol(e.dataset.s+'='+v)}const d=e.defaultValue;e.value=d;e.dispatchEvent(new Event('input',{bubbles:true}))}}
 return O}"""
g=9.8
def rez(a,b,al): return sqrt(a*a+b*b+2*a*b*cos(radians(al)))
def kut(t,q):
    "strelka kaliti → kuch (N), mustaqil hisob"
    s=lambda x: sin(radians(x)); c=lambda x: cos(radians(x))
    if t=='chana' and q.get('ikki'): return {'F1':q['F1'],'F2':q['F2']}
    if t=='chana': return {'F':q['F'],'x':q['F']*c(q['al'])}
    if t=='dino': return {'1':q['F1'],'2':q['F2'],'3':rez(q['F1'],q['F2'],q['al'])}
    if t=='stol': a,b=q['m1']*g/1000,q['m2']*g/1000; return {'F1':a,'F2':b,'2':b,'3':rez(a,b,q['al'])}
    if t=='ramka': return {'mg':q['m']*g,'T':q['m']*g/2/s(q['al'])}
    if t=='kema' and q.get('bitta'): return {'F1':q['F'],'W':q['W'],'R':hypot(q['F'],q['W'])}
    if t=='kema': return {'F1':q['F'],'F2':q['F'],'R':2*q['F']*c(q['be'])}
    if t=='chiroq': P=q['m']*g; w=s(q['a']+q['b']); return {'mg':P,'T':[P*c(q['b'])/w,P*c(q['a'])/w],'T2':P*c(q['a'])/w}
    if t=='koprik': return {'T1':q['T'],'T2':q['T'],'R':2*q['T']*s(q['al'])}
    if t=='robot': return {'x':q['Fx'],'y':q['Fy'],'N':q['N']}
    if t=='dron': return {'F':q['F'],'y':q['F']*c(q['al'])}
def tahlil(nom):
    for r in json.load(open(f's2/natija/karta11-{nom}.json',encoding='utf-8')):
        K={k.replace('?','') for z in r['kor'] for k in z.split(',')}; print('##',r['id'],r['t'],r['q0'],'ko‘rsatiladi',sorted(K),r.get('xato','')); M=[]; A0=r['O'][0]['X'] if r['O'] else None
        for o in r['O']:
            e=kut(r['t'],o['q']) or {}; n={}; z=[]; ch=[]
            for k,L,ax,ay,bx,by,_ in o['oq']:
                w=e.get(k)
                if isinstance(w,list): i=n.get(k,0); n[k]=i+1; w=w[i]
                if w: z.append((k,L,L/w))
                if k in K and max(map(abs,(ax,ay,bx,by)))>1: ch.append((k,ax,ay,bx,by))
            dx=sum(1 for a,b in zip(A0,o['X']) if a!=b); ma=sorted(v[2] for v in z); nis=ma[-1]/ma[0] if ma and ma[0]>0 else None; M.append(ma[len(ma)//2] if ma else None)
            print('  ',o['n'],'| masshtab',' '.join(f'{k}:{m:.4g}' for k,L,m in z),'| nisbat',f'{nis:.3f}' if nis else '-','| o‘zgargan jism',dx,'| kadrdan',ch or '')
def hukm(nom):
    """{karta: [kamchiliklar]} — so'raladigan strelkalar kadrda va kuchlar bitta masshtabda (±2 %)"""
    Z={}
    for r in json.load(open(f's2/natija/karta11-{nom}.json',encoding='utf-8')):
        K={k.replace('?','') for z in r['kor'] for k in z.split(',')}; x=['ochilmadi'] if r.get('xato') or not r['O'] else []
        for o in r['O']:
            e=kut(r['t'],o['q']) or {}; n={}; m=[]
            for k,L,ax,ay,bx,by,_ in o['oq']:
                w=e.get(k)
                if isinstance(w,list): i=n.get(k,0); n[k]=i+1; w=w[i]
                if k in K and w: m.append(L/w)
                if k in K and max(map(abs,(ax,ay,bx,by)))>1: x.append(f"{o['n']}: {k} kadrdan tashqarida")
            if m and max(m)/min(m)>1.02: x.append(f"{o['n']}: masshtab nisbati {max(m)/min(m):.2f}")
        Z[r['id']]=x
    return Z
async def main(nom):
    srv,port=server.start(R); O=[]; log=[]; w,h=map(int,os.environ.get('OLCHAM','1366x768').split('x'))
    async with async_playwright() as pw:
        br=await bt.launch(pw)
        async def ish(f):
            c=await bt.ctx(br,w,h); p=await c.new_page(); p.on('console',lambda m: log.append(m.text[:200]) if m.type in('error','warning') else None); p.on('pageerror',lambda e: log.append('XATO '+str(e)[:300]))
            await p.goto(f'http://127.0.0.1:{port}/10-Fizika/{f}-1-1.html',wait_until='load'); await p.wait_for_function("window.F10M&&F10M.K&&F10M.K.length",timeout=60000); z=await p.evaluate(JS); await c.close(); return z
        for z in await asyncio.gather(ish('mashq'),ish('masala')): O+=z
        await br.close()
    json.dump(O,open(f's2/natija/karta11-{nom}.json','w',encoding='utf-8'),ensure_ascii=False); print('konsol',log[:4])
if __name__=='__main__':
    if sys.argv[1]=='hukm': z=hukm(sys.argv[2]); print(len(z),'karta; kamchilikli',{k:v[:3] for k,v in z.items() if v})
    else: asyncio.run(main(sys.argv[1])); tahlil(sys.argv[1])
