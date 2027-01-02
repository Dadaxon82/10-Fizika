# Elektr sahnalarida simlar sxemasi: har sahnadagi simlar geometriyasidan «tarmoq» tuziladi va asboblar to'g'ri ulangani tekshiriladi (F10-197).
#   python -m s2.ulanish <nom> [eski]        natija: s2/natija/ulanish-<nom>.json     (eski: tuzatishdan oldingi js fayllari)
ILDIZ=__import__('os').environ.get('F10_ILDIZ') or __import__('os').path.abspath(__file__+'/../../../..').replace('\\','/')   # loyiha papkasi
VOSITA=__import__('os').path.abspath(__file__+'/../..').replace('\\','/')
import asyncio,collections,json,math,os,re,sys,time
import server,bt
from playwright.async_api import async_playwright
from s2.shkala import INIT
from s2.ovoz_farq import T
R=ILDIZ; TUR=('zanjir','kond','batC','sim','plast'); QIZ,KOK='c62828','1b4fa0'
OL=r"""const chiq=S=>{S.sc.updateMatrixWorld(true);const V=S.cam.position,X={sim:[],quti:[],asbob:[],cam:V.toArray()},kor=e=>{for(let p=e;p;p=p.parent)if(!p.visible)return false;return true},h=e=>e.material?.color?.getHexString?.();
 S.sc.traverse(e=>{if(!kor(e))return;if(e.yoz&&!e.isMesh&&e.children.length===3){let n='';e.traverse(c=>{const k=c.material?.map?.image;if(k&&__sh.has(k)&&c.parent===e)n=__sh.get(k).t.map(x=>x[0]).join('')});e.children[0].geometry.computeBoundingBox();const b=e.children[0].geometry.boundingBox.clone().applyMatrix4(e.children[0].matrixWorld);X.asbob.push({n,a:b.min.toArray(),b:b.max.toArray()})}
  if(!e.isMesh||e.isInstancedMesh)return;const g=e.geometry,P=g.parameters||{};if(Object.hasOwn(e,'ch')){if(P.height!==1)return;const s=V.clone().set(0,-.5,0).applyMatrix4(e.matrixWorld),t=V.clone().set(0,.5,0).applyMatrix4(e.matrixWorld);X.sim.push({a:s.toArray(),b:t.toArray(),r:P.radiusTop,c:h(e)});return}
  if(!g.boundingBox)g.computeBoundingBox();const b=g.boundingBox.clone().applyMatrix4(e.matrixWorld);X.quti.push({a:b.min.toArray(),b:b.max.toArray(),c:h(e),t:g.type,P:[P.radiusTop,P.height]})});return X};"""
KARTA=r"""async([TUR])=>{"""+OL+r"""const A=[];for(const k of F10M.K){const t=k.p.sahna.t;if(!TUR.includes(t))continue;if(!await k.och()){A.push({id:k.p.id,xato:1});continue}const S=F10M.S;S.toxta=true;S.kamera('umumiy',true);if(S.tw){S.cam.position.copy(S.tw.b);S.tw=null}S.tt=S.tj.vaqt(S.q);S.kir=true;S.nk='';S.chiz();A.push({id:k.p.id,t,q:{...S.q},...chiq(S)})}return A}"""
LAB=r"""async([TUR])=>{"""+OL+r"""for(let n=0;n<200&&!(window.F10LAB?.S?.sc);n++)await new Promise(r=>setTimeout(r,50));const t=F10_L.t;if(!TUR.includes(t))return[];const S=F10LAB.S;S.toxta=true;S.tt=S.tj.vaqt(S.q);S.kir=true;S.nk='';S.chiz();return[{id:'lab'+F10_L.id,t,q:{...S.q},...chiq(S)}]}"""
def ay(a,b): return [x-y for x,y in zip(a,b)]
def uz(a): return math.sqrt(sum(x*x for x in a))
def nuq(p,a,b):      # nuqtadan kesmagacha masofa
    d=ay(b,a); L=sum(x*x for x in d); t=0 if L==0 else max(0,min(1,sum(x*y for x,y in zip(ay(p,a),d))/L)); return uz(ay(p,[x+t*y for x,y in zip(a,d)]))
def ichida(p,B,e=.03): return all(l-e<=x<=h+e for x,l,h in zip(p,B['a'],B['b']))
class Tarmoq:
    def __init__(s,S): s.S=S; s.p=list(range(len(S))); [s.qosh(i,j) for i in range(len(S)) for j in range(i) if s.teg(S[i],S[j])]
    def teg(s,x,y): return any(nuq(p,y['a'],y['b'])<.011 for p in(x['a'],x['b'])) or any(nuq(p,x['a'],x['b'])<.011 for p in(y['a'],y['b']))
    def t(s,i):
        while s.p[i]!=i: i=s.p[i]
        return i
    def qosh(s,i,j): s.p[s.t(i)]=s.t(j)
    def asbob(s,B,e=.012):
        for r in(QIZ,KOK):
            J=[i for i,x in enumerate(s.S) if x['c']==r and any(ichida(p,B,e) for p in(x['a'],x['b']))]; [s.qosh(J[0],j) for j in J[1:]]
    def quti(s,B,e=.03): return {s.t(i) for i,x in enumerate(s.S) for p in(x['a'],x['b']) if ichida(p,B,e)}
def kes(S,cx,cz,r):     # vertikal silindr ichidan o'tgan simni ikkiga bo'lish
    O=[]
    for x in S:
        a,b=x['a'],x['b']; d=ay(b,a); A=d[0]**2+d[2]**2; B=2*((a[0]-cx)*d[0]+(a[2]-cz)*d[2]); C=(a[0]-cx)**2+(a[2]-cz)**2-r*r; D=B*B-4*A*C
        if A<1e-12 or D<=0: O.append(x); continue
        t1,t2=(-B-D**.5)/2/A,(-B+D**.5)/2/A
        if t2<=0 or t1>=1: O.append(x); continue
        n=lambda t:[u+t*v for u,v in zip(a,d)]
        if t1>0: O.append({**x,'b':n(t1)})
        if t2<1: O.append({**x,'a':n(t2)})
    return O
def birlash(A,Q):    # bir-biriga kirishgan asbob qutilari bitta asbob
    G=[dict(n=x['n'],a=list(x['a']),b=list(x['b'])) for x in A]; K=[q for q in Q if q['c']=='e9ede2' or abs((q['b'][0]-q['a'][0])-.42)<.004]
    for k in [q for q in Q if abs((q['b'][0]-q['a'][0])-.42)<.004 and .1<q['b'][1]-q['a'][1]<.13]:
        J=[g for g in G if all(k['a'][i]<g['b'][i] and g['a'][i]<k['b'][i] for i in range(3))]
        if len(J)>1: G=[g for g in G if g not in J]+[dict(n='+'.join(g['n'] for g in J),a=[min(k['a'][i],*(g['a'][i] for g in J)) for i in range(3)],b=[max(k['b'][i],*(g['b'][i] for g in J)) for i in range(3)])]
    return G
def tek(x):
    S,Q,X,q,t=x['sim'],x['quti'],[],x['q'],x['t']; A=birlash(x['asbob'],Q)
    if t=='zanjir':
        N=Tarmoq(S); bat=next(b for b in Q if b['t']=='CylinderGeometry' and abs(b['P'][0]-.045)<1e-6); o=(bat['a'][0]+bat['b'][0])/2; pol={}
        for i,s in enumerate(S):
            for p in(s['a'],s['b']):
                if ichida(p,bat,.05): pol.setdefault('+' if p[0]>o else '-',set()).add(N.t(i))
        V=next(a for a in A if a['n']=='V'); v=N.quti(V,.012); reo=sorted([b for b in Q if abs(b['b'][0]-b['a'][0]-.02)<.002 and abs(b['b'][1]-b['a'][1]-.12)<.002],key=lambda b:b['a'][0]); rz=[N.quti(b,.02) for b in reo]
        togri=len(v)==2 and (v==pol.get('+',set())|pol.get('-',set()) if not q.get('vr') else len(rz)==2 and v&rz[0] and v&rz[1] and not rz[0]&rz[1]&v)
        if not togri: X.append('voltmetr '+('rezistor uchlariga' if q.get('vr') else 'batareya qutblariga')+' ulanmagan')
    elif t=='kond':
        P=sorted([b for b in Q if b['t']=='CylinderGeometry' and abs((b['P'][1] or 0)-.008)<1e-6 and b['P'][0]>.1],key=lambda b:b['a'][0]); assert len(P)==2,(x['id'],len(P)); N=Tarmoq(S); [N.asbob(a) for a in A]; tp=[]
        for p in P:
            c=[(u+v)/2 for u,v in zip(p['a'],p['b'])]; r=p['P'][0]; tp.append({N.t(i) for i,s in enumerate(S) for e in(s['a'],s['b']) if abs(e[0]-c[0])<.011 and math.hypot(e[1]-c[1],e[2]-c[2])<=r+.008})
            for i,s in enumerate(S):
                a,b=s['a'],s['b']; d=b[0]-a[0]
                if abs(d)<1e-9: continue
                u=(c[0]-a[0])/d
                if 0.02<u<.98 and math.hypot(a[1]+u*(b[1]-a[1])-c[1],a[2]+u*(b[2]-a[2])-c[2])<r-.002: X.append('sim plastina ichidan o‘tgan')
        if tp[0]&tp[1]: X.append('ikki plastina qisqa tutashgan')
        for a in A:
            v=N.quti(a,.012)
            if not(v&tp[0] and v&tp[1]): X.append(f"{a['n']} ikkala plastinaga ulanmagan")
    elif t=='batC':
        W=[b for b in Q if b['t']=='LatheGeometry' and abs(b['b'][0]-b['a'][0]-.092)<.004]; n=sum(1 for k in('C1','C2','C3') if (q.get(k) or 0)>0); assert len(W)==n,(x['id'],len(W),n); Z=S
        for b in W: Z=kes(Z,(b['a'][0]+b['b'][0])/2,(b['a'][2]+b['b'][2])/2,.045)
        N=Tarmoq(Z); D=[a for a in A if len(N.quti(a,.012))]; U=[N.quti(a,.012) for a in A]; B=[N.quti({'a':b['a'],'b':b['b']},.004) for b in W]
        if len(A)!=1 or len(U[0])!=2: X.append('U va C asbobining ikkinchi uchi ulanmagan')
        if any(len(b)!=2 for b in B): X.append('kondensator zanjirga ikki uchi bilan ulanmagan')
        chiq=set().union(*U);
        if len(chiq)<2: X.append('kondensatorlar qisqa tutashgan')
        if q.get('tur') and len(set().union(*B))!=n+1: X.append('ketma-ket zanjir emas')
        if not q.get('tur') and len(set().union(*B))!=2: X.append('parallel zanjir emas')
    elif t=='sim':
        N=Tarmoq(S); U=[N.quti(a,.012) for a in A]; L=[s for s in S if s['c'] in(QIZ,KOK)]; M=Tarmoq(L); u=[M.quti(a,.012) for a in A]
        if len(A)!=1 or len(u[0])!=2: X.append('A va V asbobining ikkinchi uchi ulanmagan')
        if len({N.t(i) for i in range(len(S))})!=1: X.append('sim uchlari ulanmagan')
    else:
        P=sorted([b for b in Q if abs(b['b'][0]-b['a'][0]-.66)<.01 and abs(b['b'][1]-b['a'][1]-.012)<.002],key=lambda b:b['a'][1]); assert len(P)==2,(x['id'],len(P)); N=Tarmoq(S); tp=[N.quti(p,.006) for p in P]; u=next((N.quti(a,.012) for a in A if a['n']=='U'),set())
        if not(u&tp[0] and u&tp[1]) or len(u)!=2: X.append('U plastinalarga ulanmagan')
    # asbob yozuvi (old yuzi) oldidan sim o'tmaganmi: kameradan yozuvgacha to'siq
    C=x['cam']
    for a in x['asbob']:
        z=a['b'][2]; yom=0
        for i in range(9):
            for y in(.025,.035,.065,.1):
                p=[a['a'][0]+.02+i*(a['b'][0]-a['a'][0]-.04)/8,a['a'][1]+y*(a['b'][1]-a['a'][1])/.12,z]; v=ay(C,p); L=uz(v); v=[k/L for k in v]
                for s in S:
                    d=ay(s['b'],s['a'])
                    if any(0.004<sum(k*m for k,m in zip(ay(g,p),v)) and uz(ay(g,[k+m*sum(kk*mm for kk,mm in zip(ay(g,p),v)) for k,m in zip(p,v)]))<s['r'] for g in([k+w/40*m for k,m in zip(s['a'],d)] for w in range(41))): yom+=1; break
        if yom>2: X.append(f"{a['n']} yozuvini sim to‘sgan")
    return sorted(set(X))
async def main(nom,eski):
    s,port=server.start(R); J=[('mashq',t) for t in T if t!='1-1']+[('masala',t) for t in T if t!='1-1']+[('lab',t) for t in T if t!='1-1']; J=[(w,t) for w,t in J if t[0] in'78']; O=[]; t0=time.time(); ED='s2/natija/eski/f10-197-oldin/js/'
    async with async_playwright() as pw:
        br=await bt.launch(pw); sm=asyncio.Semaphore(int(os.environ.get('PAR','3')))
        async def ish(w,t):
            async with sm:
                c=await bt.ctx(br,1366,768,reduced_motion='reduce'); await c.add_init_script(INIT); p=await c.new_page(); p.set_default_timeout(90000); E=[]; p.on('pageerror',lambda e:E.append(str(e)[:150]))
                if eski: await p.route(lambda u:'/js/' in u and os.path.exists(ED+u.split('?')[0].rsplit('/',1)[-1]),lambda q:q.fulfill(path=ED+q.request.url.split('?')[0].rsplit('/',1)[-1],content_type='text/javascript; charset=utf-8'))
                await p.goto(f'http://127.0.0.1:{port}/10-Fizika/{w}-{t}.html',wait_until='load')
                if w!='lab': await p.wait_for_function('window.F10M&&F10M.K&&F10M.K.length')
                Z=await p.evaluate(LAB if w=='lab' else KARTA,[list(TUR)]); O.extend(Z); [O.append({'id':f'{w}-{t}','xato':e}) for e in E]; await c.close()
        await asyncio.gather(*[ish(*j) for j in J]); await br.close()
    N=collections.Counter(); K=collections.Counter(); XX=collections.defaultdict(list); sah={}
    for x in O:
        if x.get('xato'): XX['ochilmadi'].append(x['id']); continue
        N[x['t']]+=1; e=tek(x); sah[x['id']]=e
        if e: K[x['t']]+=1
        for y in e: XX[y].append(x['id'])
    J={'sahna':sum(N.values()),'tur':dict(N),'xatoli':dict(K),'xatoli_jami':sum(K.values()),'xato':{k:sorted(v) for k,v in XX.items()}}; json.dump({**J,'karta':sah},open(f's2/natija/ulanish-{nom}.json','w',encoding='utf-8'),ensure_ascii=False); print(round(time.time()-t0),'s',{k:v for k,v in J.items() if k!='xato'}); [print('  ',k,len(v),v[:12]) for k,v in J['xato'].items()]
if __name__=='__main__': asyncio.run(main(sys.argv[1],'eski' in sys.argv[2:]))
