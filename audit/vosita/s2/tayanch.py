# 3D sahnadagi strelka ko'rinadigan uzunlikdami va harakatlanayotgan jismning o'zida turibdimi (karta qatorlari va laboratoriya namoyishi bloklari).
#   python -m s2.tayanch <nom> [lab|mashq|masala] [mavzu…]   env PAR, OLCHAM, ESKI=<papka/>        python -m s2.tayanch tahlil <nom>
ILDIZ=__import__('os').environ.get('F10_ILDIZ') or __import__('os').path.abspath(__file__+'/../../../..').replace('\\','/')   # loyiha papkasi
VOSITA=__import__('os').path.abspath(__file__+'/../..').replace('\\','/')
import asyncio,collections,json,os,re,sys,time
import server,bt
from playwright.async_api import async_playwright
from s2.ovoz_farq import T
R=ILDIZ
OL=r"""const korin=e=>{for(let p=e;p;p=p.parent)if(!p.visible)return false;return true};
const quti=(S,F)=>{S.Q.g.updateMatrixWorld(true);const M=new Map,ish=e=>{if(!e.isMesh||!korin(e))return;const g=e.geometry;if(e.isInstancedMesh){const a=e.instanceMatrix.array,P=[],V=S.cam.position;for(let i=0;i<e.count&&i<120;i++)P.push(V.clone().set(a[16*i+12],a[16*i+13],a[16*i+14]).applyMatrix4(e.matrixWorld));if(P.length)M.set(e,{P});return}const v=g.attributes.position?.version??0;if(!g.boundingBox||g.__v!==v){g.computeBoundingBox();g.__v=v}const b=g.boundingBox.clone().applyMatrix4(e.matrixWorld);M.set(e,{b,c:b.getCenter(S.cam.position.clone())})};if(F)for(const e of F)ish(e);else S.Q.g.traverse(ish);return M};
const mas=(m,v)=>m.P?Math.min(...m.P.map(p=>p.distanceTo(v))):m.b.distanceToPoint(v);
const holatlar=(S,OQ)=>{const T=S.tj?.vaqt?S.tj.vaqt(S.q):0,U=T>0?[0,.17,.41,.5,.68,.87,1]:[0],[k0,k1]=S.Q.kam.umumiy(S.q),D=k0.distanceTo(k1);S.korsat(OQ,false);S.t=1;S.ko=1;const yur=u=>{S.tt=T*u;S.kir=true;S.nk='';S.yk='';S.chiz();return S.Q.holat(S.q,1).oq.filter(o=>OQ.includes(o.k))};
 const X=[],surilgan=(A,B)=>{const R=new Set;for(const[m,b]of A){const y=B.get(m);if(!y){R.add(m);continue}if(m.isInstancedMesh?y.P.some((p,i)=>b.P[i]&&p.distanceTo(b.P[i])>.004*D):y.c.distanceTo(b.c)>.004*D)R.add(m)}for(const m of B.keys())if(!A.has(m))R.add(m);return R};
 let mov=new Set;if(T>0){const M=[0,.17,.41,.68].map(u=>{yur(u);return quti(S)});for(let i=1;i<M.length;i++)for(const m of surilgan(M[0],M[i]))mov.add(m)}
 for(const u of U){const q=yur(u),M=mov.size?[...quti(S,mov).values()]:[],c={};for(const o of q){const j=c[o.k]=(c[o.k]||0)+1,L=o.a.distanceTo(o.b);if(L<1e-6)continue;X.push({u,k:o.k+(j>1?'#'+j:''),z:o.k,a:o.a.clone(),b:o.b.clone(),L,d:M.length?Math.min(...M.map(m=>mas(m,o.a))):null})}}return{T,mov:mov.size,X}};
const qator=(S,HX,OQ,KAM)=>{const H=S.host.getBoundingClientRect(),W=H.width,h=H.height;S.korsat(OQ,false);S.kamera(KAM||'umumiy',true);if(S.tw){S.cam.position.copy(S.tw.b);S.ctl.target.copy(S.tw.d);S.tw=null;S.ctl.update()}S.chiz();S.cam.updateMatrixWorld(true);const f=2*Math.tan(S.cam.fov*Math.PI/360),px=v=>{const p=v.clone().project(S.cam);return[(p.x+1)/2*W,(1-p.y)/2*h]},O={};
 for(const x of HX.X){if(!OQ.includes(x.z))continue;const a=px(x.a),b=px(x.b),zz=f*S.cam.position.distanceTo(x.a);(O[x.k]??=[]).push([x.u,+Math.hypot(a[0]-b[0],a[1]-b[1]).toFixed(1),+(x.L/zz*h).toFixed(1),x.d===null?null:+(x.d/zz*h).toFixed(1),+(S.Q.w*3.6/zz*h).toFixed(1)])}return{T:+HX.T.toFixed(2),W:Math.round(W),h:Math.round(h),mov:HX.mov,O}};
const kal=so=>so.flatMap(n=>n.replace('?','').split(','));"""
KARTA=r"""async()=>{"""+OL+r"""const A=[];for(const k of F10M.K){const r={id:k.p.id,t:k.p.sahna.t,tur:k.p.sahna.q?.tur??null,Q:[]};A.push(r);if(!await k.och()){r.xato='ochilmadi';continue}const S=F10M.S;S.toxta=true;const L=k.p.shart.map((l,n)=>[n,l[1].k||'umumiy',kal(l[1].oq??[])]).filter(x=>x[2].length);if(!L.length)continue;const HX=holatlar(S,[...new Set(L.flatMap(x=>x[2]))]);for(const[n,kam,so]of L)r.Q.push({n,kam,so,...qator(S,HX,so,kam)})}return A}"""
LAB=r"""async()=>{"""+OL+r"""const L=window.F10_L,F=F10LAB,S=F.S;S.toxta=true;let q={...L.q},so=[],kam='umumiy';const r={id:'lab'+L.id,t:L.t,tur:L.q?.tur??null,Q:[]};for(const[i,d]of L.demo.entries())for(const[j,b]of d.b.entries()){Object.assign(q,b.q??{});if(b.k)kam=b.k;if(b.o)so=kal(b.o);F.qoy({...q});if(so.length)r.Q.push({n:(i+1)+'.'+(j+1),kam,so,...qator(S,holatlar(S,so),so,kam)})}return[r]}"""
async def main(nom,PP,TT):
    f=f's2/natija/tayanch-{nom}.jsonl'; bor={(o['mavzu'],o['sahifa']) for o in map(json.loads,open(f,encoding='utf-8'))} if os.path.exists(f) else set(); E=os.environ.get('ESKI'); J=[(t,pg) for t in TT for pg in PP if not(t=='1-1' and pg=='lab') and (t,pg) not in bor]; s,port=server.start(R); t0=time.time()
    async with async_playwright() as pw:
        br=await bt.launch(pw); sem=asyncio.Semaphore(int(os.environ.get('PAR','3')))
        async def ish(t,pg):
            async with sem:
                c=await bt.ctx(br,*map(int,os.environ.get('OLCHAM','1366x768').split('x'))); p=await c.new_page(); p.set_default_timeout(90000); log=[]; p.on('pageerror',lambda e:log.append(str(e)[:200]))
                if E: await p.route(re.compile(r'/js/(masala|lab4)\.js'),lambda q:q.fulfill(path=E+('masala.js' if 'masala' in q.request.url else 'lab4.js'),content_type='text/javascript'))
                try:
                    await p.goto(f'http://127.0.0.1:{port}/10-Fizika/{pg}-{t}.html',wait_until='load'); await p.wait_for_function("window.F10LAB&&F10LAB.S&&F10LAB.S.sc" if pg=='lab' else 'window.F10M&&F10M.K&&F10M.K.length'); O=await p.evaluate(LAB if pg=='lab' else KARTA)
                except Exception as e: O=[]; log.append('SAHIFA '+repr(e)[:300])
                await c.close(); open(f,'a',encoding='utf-8').write(json.dumps({'mavzu':t,'sahifa':pg,'K':O,'log':log},ensure_ascii=False)+'\n')
        await asyncio.gather(*[ish(*j) for j in J]); await br.close()
    print('sahifa',len(J),round(time.time()-t0),'s'); tahlil(nom)
MIN=float(os.environ.get('MIN','12'))      # ekranda bundan kalta strelkaning yo'nalishi ko'rinmaydi
UZOQ=float(os.environ.get('UZOQ','15'))    # strelka boshi harakatdagi jismdan shuncha piksel uzoq bo'lsa, "jismda emas"
OLCH={'r','R','R1','R2','h','h1','h2','H','d','d0','l','l1','l2','L','A','A1','A2','lam','lam1','lam2','x','x1','x2','dl','b1','b2','S'}      # bular uzunlik (o'lcham) chizig'i, yo'nalishli kattalik emas
def yuk(nom): return [json.loads(x) for x in open(f's2/natija/tayanch-{nom}.jsonl',encoding='utf-8')]
def tahlil(nom):
    C=collections.Counter(); K=collections.defaultdict(list); U=collections.defaultdict(list); G=collections.Counter()
    for o in yuk(nom):
        C['sahifa']+=1; C['jurnal']+=len(o['log'])
        for k in o['K']:
            C['sahna']+=1; C['ochilmadi']+='xato' in k
            for q in k['Q']:
                C['qator']+=1
                for a,Z in q['O'].items():
                    C['strelka']+=1; g=(k['t'],k['tur'],re.sub(r'#\d','',a)); G[g]+=1; m=max(z[1] for z in Z)
                    if m<MIN: K[g].append((k['id'],q['n'],q['kam'],m,max(z[2] for z in Z)))
                    d=[z[3] for z in Z]
                    if d[0] is not None and len(d)>1 and sum(x>UZOQ for x in d)>=2: U[g].append((k['id'],q['n'],q['kam'],d))
    X=sorted({x[0] for g,v in K.items() if g[2] not in OLCH for x in v if x[3]<4}); json.dump({**C,'kalta_xato':len(X),'kalta_karta':X,'kalta':{' '.join(map(str,g)):v for g,v in K.items()}},open(f's2/natija/tayanch-{nom}.json','w',encoding='utf-8'),ensure_ascii=False); print('yo‘nalishi ko‘rinmaydigan',len(X),X)
    print(dict(C)); print('KALTA strelka (<%g px):'%MIN,sum(map(len,K.values())),'guruh',len(K))
    for g,v in sorted(K.items(),key=str): print('  kalta',g,f'{len(v)}/{G[g]}',v[:3])
    print('JISMDA EMAS:',sum(map(len,U.values())),'guruh',len(U))
    for g,v in sorted(U.items(),key=str): print('  uzoq',g,f'{len(v)}/{G[g]}',v[:2])
    return C,K,U,G
if __name__=='__main__':
    a=sys.argv[1:]
    if a[0]=='tahlil': tahlil(a[1])
    else: asyncio.run(main(a[0],[x for x in a[1:] if x in('lab','mashq','masala')] or ['lab','mashq','masala'],[x for x in a[1:] if x in T] or list(T)))
