# 3D sahna ichidagi shkalalar: chizg'ich bo'linmasi va birligi, grafik taxtasidagi nuqta va chiziq ekrandagi son hamda harakatga mosmi.
# python -m s2.shkala <nom> [uz|ru|en…] [lab|mashq|masala…] [mavzu…]   PAR, ESKI=<papka/>        python -m s2.shkala tahlil <nom>
ILDIZ=__import__('os').environ.get('F10_ILDIZ') or __import__('os').path.abspath(__file__+'/../../../..').replace('\\','/')   # loyiha papkasi
VOSITA=__import__('os').path.abspath(__file__+'/../..').replace('\\','/')
import asyncio,collections,json,math,os,re,sys,time
from umumiy import *
from s2.ovoz_farq import T
INIT="""(()=>{const W=window.__sh=new WeakMap(),p=CanvasRenderingContext2D.prototype,yangi=()=>({t:[],p:[],a:[],j:[]}),g=c=>{let o=W.get(c);o||W.set(c,o=yangi());return o};
const al=(n,f)=>{const e=p[n];p[n]=function(...a){f(this.canvas,a);return e.apply(this,a)}},toza=(c,[x,y,w,h])=>{x<=0&&y<=0&&w>=c.width&&h>=c.height&&W.set(c,yangi())};
al('fillText',(c,[s,x,y])=>g(c).t.push([String(s),x,y]));al('fillRect',toza);al('clearRect',toza);al('beginPath',c=>{g(c).j=[]});al('moveTo',(c,[x,y])=>g(c).j.push([x,y]));al('lineTo',(c,[x,y])=>g(c).j.push([x,y]));al('stroke',c=>{const o=g(c);o.p.length<400&&o.p.push(o.j.slice())});al('arc',(c,a)=>g(c).a.push(a.slice(0,3)))})();"""
OL=r"""const olch=(S,Q)=>{S.toxta=true;const M=S.tj,R=[],q5=v=>+v.toFixed(5);for(const[n,q]of Q){n!=='bosh'&&S.ozgart({...q});n!=='bosh'&&(S.qv=0,S.chiz());const tq=S.tq,q1=S.q,T=M.vaqt?M.vaqt(q1):0,o={n,q:{...q1},T,V:[]};
  for(const f of T?[0,.01,.13,.27,.4,.55,.7,.86,1]:[0]){const t=T*f;tq.yur?.(q1,t);S.sc.updateMatrixWorld(true);const v={t:q5(t),m:Object.fromEntries(Object.entries(M.olch(q1,t)).filter(([k,x])=>typeof x==='number').map(([k,x])=>[k,+x.toPrecision(7)])),lenta:[],taxta:[]};
   S.sc.traverse(e=>{if(typeof e.ch==='function'&&e.children?.length===4&&e.children[3].geometry?.type==='SphereGeometry'){const p=e.children[3].position;v.lenta.push([q5(p.x),q5(p.y)])}
    if(typeof e.chiz==='function'){const d=__sh.get(e.material.map.image);if(d&&d.a.length)v.taxta.push({oq:d.p[0],ch:d.p.slice(1).map(x=>x.map(y=>y.map(z=>+z.toFixed(1)))),n:d.a.at(-1).map(z=>+z.toFixed(2)),s:d.t.map(x=>x[0])})}});o.V.push(v)}
  const h=tq.holat(q1,T);o.oq=h.oq.map(a=>[a.k,+a.b.clone().sub(a.a).length().toFixed(5),a.a.toArray().map(q5),a.b.toArray().map(q5)]);o.chz=[];
  S.sc.traverse(e=>{const c=e.material?.map?.image;if(!c?.getContext||!__sh.has(c)||typeof e.chiz==='function')return;const d=__sh.get(c),s=d.t.filter(x=>/^\d+([.,]\d+)?$/.test(x[0]));if(c.width===2048&&s.length>2)o.chz.push({w:e.geometry.parameters.width*e.getWorldScale(e.position.clone()).x,px:c.width,s,u:[12,2036].map(z=>e.localToWorld(e.position.clone().set((z/2048-.5)*e.geometry.parameters.width,0,0)).toArray().map(q5)),b:d.t.map(x=>x[0]).filter(x=>!/^\d+([.,]\d+)?$/.test(x))});else if(d.t.some(x=>/^(mm|мм)$/.test(x[0])))o.sim=d.t.map(x=>x[0])});R.push(o)}return R};"""
LAB=r"""async par=>{"""+OL+r"""const S=F10LAB.S,q0={...F10LAB.q},Q=[['bosh',q0]];for(const x of par)for(const v of[x.a,(x.a+x.b)/2,x.b])Q.push([x.k+'='+v,{...q0,[x.k]:v}]);F10LAB.qoy(q0);return[{id:'lab',t:S.Q&&F10LAB.t||'',R:olch(S,Q)}]}"""
KARTA=r"""async()=>{"""+OL+r"""const O=[];for(const k of F10M.K){const p=k.p,q0={ga:90,...p.sahna.q};if(!await k.och()){O.push({id:p.id,xato:'ochilmadi'});continue}const S=F10M.S;if(!S.tj){O.push({id:p.id,t:p.sahna.t,R:[]});continue}const Q=[['bosh',q0]];for(const e of k.el.querySelectorAll('[data-s]'))for(const v of[+e.min,(+e.min+ +e.max)/2,+e.max])Q.push([e.dataset.s+'='+v,{...q0,[e.dataset.s]:v}]);O.push({id:p.id,t:p.sahna.t,R:olch(S,Q)})}return O}"""
async def main(nom,LL,PP,TT):
    from s2.ovoz_farq import yukla
    f=f's2/natija/shkala-{nom}.jsonl'; bor={(o['mavzu'],o['sahifa'],o['til']) for o in map(json.loads,open(f,encoding='utf-8'))} if os.path.exists(f) else set(); E=os.environ.get('ESKI')
    J=[(t,pg,l) for t in TT for pg in PP for l in LL if t!='1-1' and (t,pg,l) not in bor]; s,port=server.start(ROOT); t0=time.time()
    async with async_playwright() as pw:
        br=await launch(pw); sem=asyncio.Semaphore(int(os.environ.get('PAR','4')))
        async def ish(t,pg,l):
            async with sem:
                c=await ctx(br); await c.add_init_script(INIT); p=await c.new_page(); p.set_default_timeout(90000); O=[]
                if E: await p.route(re.compile(r'/js/(masala|lab4)\.js'),lambda q:q.fulfill(path=E+('masala.js' if 'masala' in q.request.url else 'lab4.js'),content_type='text/javascript'))
                try:
                    await p.goto(url(port,l,f'{pg}-{t}'),wait_until='load')
                    if pg=='lab':
                        d=yukla(f'{ROOT}/js/l-{t}.js'.replace('\\','/')); await p.wait_for_function("window.F10LAB&&F10LAB.S&&F10LAB.S.tq&&document.querySelector('#yuk').hidden"); O=await p.evaluate(LAB,[{k:x[k] for k in('k','a','b')} for x in d['par']]); O[0]['t']=d['t']
                    else: await p.wait_for_function('window.F10M'); O=await p.evaluate(KARTA)
                except Exception as e: O=[{'id':'SAHIFA','xato':repr(e)[:300]}]
                await c.close(); open(f,'a',encoding='utf-8').write(json.dumps({'mavzu':t,'sahifa':pg,'til':l,'K':O},ensure_ascii=False)+'\n')
        await asyncio.gather(*[ish(*j) for j in J]); await br.close()
    L=[json.loads(x) for x in open(f,encoding='utf-8')]; print('sahifa',len(L),'sahna',sum(len(x['K']) for x in L),'xato',[(x['mavzu'],x['sahifa'],x['til'],k['id'],k['xato']) for x in L for k in x['K'] if 'xato' in k][:5],round(time.time()-t0),'s')
SON=lambda s:float(s.replace(',','.'))
# sahna turi → (birlik, strelka, strelka uzunligiga mos kattalik shu birlikda)
CH={'otish':None,'konus':('cm','r',lambda q,m:m['r']*100),'gravit':('cm','r',lambda q,m:q['r']*100),'prujina':('cm','A',lambda q,m:q['A']),'rezonans':('cm','A',lambda q,m:min(15,m['A'])),'kapil':('mm','h',lambda q,m:abs(m['h'])),'kulon':('cm','r',lambda q,m:q['r']),'yogpar':('cm','D',lambda q,m:m['D']),'bloklar':('cm','h',lambda q,m:m['x']*100),'atvud':('cm',None,None),'tortish':('m',None,None),'toqnash':('cm',None,None)}
RU={'cm':'см','m':'м','mm':'мм'}
def tek(x,k):
    """→ [(tur, izoh)]"""
    t=k['t']; X=[]; L=x['til']; n=collections.Counter()
    for o in k['R']:
        q=o['q']; m=o['V'][-1]['m']; oq=collections.defaultdict(list); [oq[a[0]].append(a[1:]) for a in o['oq']]
        for c in o['chz']:
            n['chizg‘ich']+=1; s=sorted((SON(a),b) for a,b,_ in c['s']); d=[b[0]-a[0] for a,b in zip(s,s[1:])]; h=min(d); man=h/10**math.floor(math.log10(h)+1e-9)
            if max(d)-min(d)>1e-3*h or min(abs(man-v) for v in(1,2,2.5,4,5,10))>.002: X.append(('bo‘linma',f"{o['n']}: {' '.join(a[0] for a in c['s'][:5])}"))
            # birlik: masshtab = son / sahnadagi uzunlik (1 birlik = 1 m)
            (v0,p0),(v1,p1)=(s[1],s[-2]) if len(s)>3 else (s[0],s[-1])
            if len(s)<=3: p0,p1=(12 if p0>12 else p0),(c['px']-12 if c['px']*.9<p1 else p1)      # chetdagi raqam matni ichkariga surilgan, bo'linma chizig'i 12 va px-12 da
            ms=(v1-v0)/((p1-p0)/c['px']*c['w']) if p1!=p0 else 0
            bir=('m' if (t=='otish' and q.get('tur',0)) or (t=='qiya' and q['L']>1.6) else 'cm') if t in('otish','qiya') else CH[t][0]; kut=bir if L!='ru' else RU[bir]
            if c['b']!=[kut]: X.append(('birlik',f"{o['n']}: {c['b'] or 'yozilmagan'}, kerak {kut}"))
            asl={'m':1,'cm':100}.get(bir)
            if t in('kapil','kulon','bloklar'): asl=None      # bu sahnalarda masshtab alohida: chizg‘ich strelka bilan solishtiriladi
            if asl and abs(ms/asl-1)>.01 and not(t=='prujina' and abs(ms-asl)>1e9): X.append(('masshtab',f"{o['n']}: 1 m = {ms:.3g}, kerak {asl} {bir}"))
            k_,fn=(CH[t][1:] if CH.get(t) else (None,None)) if t not in('otish','qiya') else ((('l','l1'),lambda q,m:m['l']*(1 if q.get('tur',0) else 100)) if t=='otish' else ('L',lambda q,m:q['L']*(1 if q['L']>1.6 else 100)))
            if k_:
                u=next((oq[z] for z in((k_,) if isinstance(k_,str) else k_) if z in oq),None)
                if u:
                    A,B=c['u']; e=[y-x_ for x_,y in zip(A,B)]; L2=math.hypot(*e); e=[v/L2 for v in e]; oqi=lambda p:sum((p[i]-A[i])*e[i] for i in range(3))*ms
                    r=[abs(oqi(y[2])-oqi(y[1])) for y in u]; w=fn(q,m); nol=oqi(u[0][1])
                    if not any(abs(z-w)<=max(.02*abs(w),.3*h/10) for z in r): X.append(('strelka',f"{o['n']}: chizg‘ichdan {r[0]:.4g}, son {w:.4g}"))
                    if t in('otish','kulon','kapil','yogpar_') and abs(nol)>.3*h/10+.02*abs(w): X.append(('nol belgisi',f"{o['n']}: strelka boshi chizg‘ichda {nol:.3g}"))
                n['strelka bilan solishtirildi']+=bool(u)
        if 'sim' in o and L=='ru' and 'mm' in o['sim']: X.append(('birlik','sim shkalasida lotincha mm'))
        n['sim shkalasi']+='sim' in o
    # lenta: nuqta balandligi siljishga mutanosib (bir xil ishora), vaqt masshtabi surgichga bog'liq emas
    P=[(v['m'].get('x'),v['lenta'][0],o['n'],v['t']) for o in k['R'] for v in o['V'] if v['lenta']]
    if P and P[0][0] is not None:
        n['lenta nuqtasi']+=len(P); A=max(P,key=lambda z:abs(z[0])); r=A[1][1]/A[0]; mx=max(abs(z[0]) for z in P); bad=[z for z in P if abs(z[1][1]-z[0]*r)>.03*abs(mx*r)+1e-4]
        if bad: X.append(('grafik fazasi',f"{len(bad)}/{len(P)} nuqta; masalan {bad[0][2]}, t={bad[0][3]:.2f} s: siljish {bad[0][0]:.2f}, grafikda {bad[0][1][1]/r:.2f}"))
        V=[(o['n'],(o['V'][1]['lenta'][0][0]-o['V'][0]['lenta'][0][0])/(o['V'][1]['t']-o['V'][0]['t'])) for o in k['R'] if o['V'][0]['lenta']]; z=[v for _,v in V]
        if max(z)-min(z)>.03*max(z): X.append(('grafik vaqti',f"vaqt masshtabi {min(z):.3g}…{max(z):.3g}"))
    # taxta: nuqta = ekrandagi son, o'qdan o'lchanadi, masshtab o'zgarmaydi; nuqta chiziq ustida
    B=[(o['n'],o['q'],v['m'],b) for o in k['R'] for v in (o['V'] if t!='choz' else o['V'][-1:]) for b in v['taxta']]
    if B:
        nm={'gaz':('V','p'),'choz':('e','s'),'shar':('r',None)}.get(t)
        for j in(0,1):
            K=[]
            for a,q,m,b in B:
                ox,oy=b['oq'][1]; px=(b['n'][0]-ox) if j==0 else (oy-b['n'][1]); key=nm[j] if nm else None
                u=m.get(key) if key else None
                if t=='shar': continue
                if u: K.append((px/u,a,u,px))
            if K:
                z=sorted(c[0] for c in K); md=z[len(z)//2]; bad=[c for c in K if abs(c[3]-c[2]*md)>2.5]; n['taxta nuqtasi']+=len(K)
                if bad: X.append(('taxta masshtabi',f"{'xy'[j]}: {len(bad)}/{len(K)}; {bad[0][1]}: {bad[0][3]:.1f} px, kerak {bad[0][2]*md:.1f}"))
        for a,q,m,b in B:
            if t=='shar' and b['n'][0]>max(z[0] for z in b['ch'][-1])+.5:      # datchik hali chiziq oxiridan uzoqda, 1,8 s da yetib keladi
                n['datchik hali taxta chegarasidan tashqarida']+=1; continue
            # shar sirtida (r = R) chiziq uchi chizish qadami tufayli bir necha piksel past, nuqta radiusi 9 px uni yopadi
            d=min((uzoq(b['n'],c) for c in b['ch'] if len(c)>1),default=99); n['nuqta chiziqda']+=1
            if d>(9 if t=='shar' and abs(m['E']/m['Es']-1)<1e-9 else 3.5): X.append(('nuqta chiziqda emas',f"{a}: {d:.1f} px")); break
            if not(0<=b['n'][0]<=520 and 0<=b['n'][1]<=520): X.append(('nuqta taxtadan tashqarida',a)); break
    return X,n
def uzoq(p,c):
    best=1e9
    for (ax,ay),(bx,by) in zip(c,c[1:]):
        dx,dy=bx-ax,by-ay; l=dx*dx+dy*dy; u=0 if l==0 else max(0,min(1,((p[0]-ax)*dx+(p[1]-ay)*dy)/l)); best=min(best,math.hypot(p[0]-ax-u*dx,p[1]-ay-u*dy))
    return best
def tahlil(nom):
    L=[json.loads(x) for x in open(f's2/natija/shkala-{nom}.jsonl',encoding='utf-8')]; C=collections.Counter(); N=collections.Counter(); Z=collections.defaultdict(list); sahna=0
    for x in L:
        for k in x['K']:
            if 'xato' in k: C['XATO']+=1; Z['XATO'].append((x['mavzu'],x['sahifa'],x['til'],k['xato'])); continue
            sahna+=1; X,n=tek(x,k); N+=n
            for a,i in X: Z[a].append((x['mavzu'],x['sahifa'],x['til'],k['id'],k['t'],i))
    J={'sahifa':len(L),'sahna':sahna,'solishtirildi':dict(N),'xato_sahna':{a:len({v[:4] for v in b}) for a,b in Z.items()},'xato_sahifa':sorted({'|'.join(v[:3]) for b in Z.values() for v in b}),'misol':{a:b[:6] for a,b in Z.items()}}
    json.dump(J,open(f's2/natija/shkala-{nom}.json','w',encoding='utf-8'),ensure_ascii=False,indent=1); print(json.dumps({k:v for k,v in J.items() if k!='misol'},ensure_ascii=False));
    for a,b in Z.items(): print(' ',a,len(b),sorted({v[4] for v in b if len(v)>4}),*b[:3],sep='\n     ')
if __name__=='__main__':
    a=sys.argv[1:]; PG=('lab','mashq','masala')
    if a[0]=='tahlil': tahlil(a[1])
    else: asyncio.run(main(a[0],[x for x in a[1:] if x in('uz','ru','en')] or ['uz'],[x for x in a[1:] if x in PG] or list(PG),[x for x in a[1:] if x in T] or T))
