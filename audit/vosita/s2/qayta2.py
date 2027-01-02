# F10-167 dan keyingi tekshiruv. (A) surgich bilan o'zgartirilgan jonli sahna, (B) xuddi shu qiymat va xuddi shu masshtab bilan boshidan qurilgan sahna.
# Shakl, strelka, kamera solishtiriladi; strelka uchlari kadr ichidami — ham yoziladi.
# python -m s2.qayta2 <lab|mashq|masala> <nom> [mavzu…]   ;  python -m s2.qayta2 kor <lab|karta> <nom>      (PAR, OLCHAM, CHEGARA)
ILDIZ=__import__('os').environ.get('F10_ILDIZ') or __import__('os').path.abspath(__file__+'/../../../..').replace('\\','/')   # loyiha papkasi
VOSITA=__import__('os').path.abspath(__file__+'/../..').replace('\\','/')
import asyncio,json,os,sys,time
import server,bt
from s2.ovoz_farq import T,yukla
from s2.harakat import namoyish
from playwright.async_api import async_playwright
R=ILDIZ
IMZO=r"""const imzo=(S,q,u)=>{const tq=S.tq,M=S.tj,T=M.vaqt?M.vaqt(q)*u:0;tq.yur?.(q,T);S.sc.updateMatrixWorld(true);S.cam.updateMatrixWorld(true);const X=[];S.sc.traverse(o=>{if(o.renderOrder>=8||o.isLight||!(o.isMesh||o.isLine||o.isPoints||o.isInstancedMesh))return;if(o.visible===false){X.push(null);return}const g=o.geometry;g.computeBoundingBox();const b=g.boundingBox.clone().applyMatrix4(o.matrixWorld);X.push([b.min.x,b.min.y,b.min.z,b.max.x,b.max.y,b.max.z].map(v=>+v.toFixed(4)))});
  const h=tq.holat(q,T),nd=v=>{const p=v.clone().project(S.cam);return[+p.x.toFixed(2),+p.y.toFixed(2)]};
  return{X,oq:h.oq.map(a=>[a.k,...a.a.toArray(),...a.b.toArray()].map(v=>typeof v==='number'?+v.toFixed(4):v)),nd:h.oq.map(a=>[a.k,...nd(a.a),...nd(a.b),a.n?1:0]),yoy:(h.yoy||[]).map(y=>[y.k,y.t]),cam:[...S.cam.position.toArray(),...S.ctl.target.toArray(),S.cam.near,S.cam.far,S.ctl.minDistance,S.ctl.maxDistance].map(v=>+v.toFixed(4)),w:S.Q.w}};
 const jonli=S=>{const t0=performance.now(),g=S.Q.g;S.qv=0;S.chiz();return[+(performance.now()-t0).toFixed(1),g!==S.Q.g,S.chiqdi===null]};"""
LAB=r"""async([H,t])=>{const S=F10LAB.S,B=document.querySelector('#sahna');S.toxta=true;const q0={...F10LAB.q};"""+IMZO+r"""
 const O=[],U=[0,.3,1];for(const[n,q,k]of H){const s={...q0,...q};F10LAB.qoy(s);S.kamera('umumiy',true);const j=jonli(S);O.push({n,q:s,oq:k,j,ko:[...S.oq],A:U.map(u=>imzo(S,S.q,u))})}
 for(const o of O){await S.och(B,'lab',t,{...o.q});S.toxta=true;S.korsat(o.ko,false);S.kamera('umumiy',true);o.B=U.map(u=>imzo(S,S.q,u))}
 return{O,mem:S.r.info.memory,prog:S.r.info.programs.length}}"""
KARTA=r"""async()=>{const O=[];"""+IMZO+r"""const U=[0,.3,1];
 for(const k of F10M.K){const s=[...k.el.querySelectorAll('[data-s]')];if(!s.length)continue;const id=k.p.id,t=k.p.sahna.t,q0={ga:90,...k.p.sahna.q};const r={id,t,q:q0,kor:[...new Set(k.p.shart.flatMap(x=>x[1].oq||[]))],O:[]};O.push(r);
  if(!await k.och()){r.xato='ochilmadi';continue}const S=F10M.S;S.toxta=true;if(!S.tj){r.xato='boshqa turdagi sahna';continue}r.ko=[...S.oq];S.kamera('umumiy',true);
  for(const e of s){const n=e.dataset.s,a=+e.min,b=+e.max;for(const v of[a,(a+b)/2,b]){S.ozgart({...q0,[n]:v});const j=jonli(S);r.O.push({n:n+'='+v,q:{...S.q},j,A:U.map(u=>imzo(S,S.q,u))})}}
  S.ozgart(q0);const j=jonli(S);r.O.push({n:'bosh',q:{...S.q},j,A:U.map(u=>imzo(S,S.q,u))});
  for(const o of r.O){await S.och(k.s3,id,t,{...o.q});S.toxta=true;S.korsat(r.ko,false);S.kamera('umumiy',true);o.B=U.map(u=>imzo(S,S.q,u))}}
 return O}"""
def farq(a,b):
    L=max(1e-9,b['w']*60); X,Y=a['X'],b['X']; f={}
    if len(X)!=len(Y): f['jism soni']=len(Y)-len(X)
    else:
        m=0;n=0
        for x,y in zip(X,Y):
            if (x is None)!=(y is None): n+=1; continue
            if x is None: continue
            d=max(abs(p-q) for p,q in zip(x,y))
            if d>L*.004: n+=1; m=max(m,d)
        if n: f['jism']=(n,round(m,3))
    P,Q=a['oq'],b['oq']
    if len(P)!=len(Q): f['strelka soni']=len(Q)-len(P)
    else:
        o={q[0]:round(max(abs(x-y) for x,y in zip(p[1:],q[1:])),3) for p,q in zip(P,Q) if max(abs(x-y) for x,y in zip(p[1:],q[1:]))>L*.004}
        if o: f['strelka']=o
    d=[round(x-y,3) for x,y in zip(a['cam'],b['cam'])]
    if max(map(abs,d))>L*.01: f['kamera']=d
    if a['yoy']!=b['yoy']: f['burchak']=(a['yoy'],b['yoy'])
    return f
async def main(tur,nom,TT):
    srv,port=server.start(R); fl=f's2/natija/qayta2-{nom}-{tur}.jsonl'; Z=set(); t0=time.time(); ch=float(os.environ.get('CHEGARA','100')); olch=tuple(map(int,os.environ.get('OLCHAM','1366x768').split('x')))
    if os.path.exists(fl): Z={json.loads(x)['t'] for x in open(fl,encoding='utf-8')}
    async with async_playwright() as pw:
        br=await bt.launch(pw); sm=asyncio.Semaphore(int(os.environ.get('PAR','3')))
        async def ish(t):
            async with sm:
                if time.time()-t0>ch: return
                c=await bt.ctx(br,*olch); p=await c.new_page(); log=[]; p.on('console',lambda m: log.append(m.text[:200]) if m.type in('error','warning') else None); p.on('pageerror',lambda e: log.append('XATO '+str(e)[:300])); t1=time.time()
                try:
                    await p.goto(f'http://127.0.0.1:{port}/10-Fizika/{tur}-{t}.html',wait_until='load',timeout=60000)
                    if tur=='lab':
                        d=yukla(f'{R}/js/l-{t}.js'); H=[['bosh',{},[]]]+[[f"{x['k']}={s}",{x['k']:v},[]] for x in d['par'] for s,v in(('min',x['a']),('orta',(x['a']+x['b'])/2),('max',x['b']))]; K=set()
                        for n,q,o in namoyish(d):
                            k=json.dumps([q,sorted(o)],sort_keys=True)
                            if k not in K: K.add(k); H.append([n,q,o])
                        for vi,v in enumerate((d.get('ish') or {}).get('var',[])):
                            for qv in d['ish']['qator']['v']: H.append([f"ish {vi+1}",{**v,d['ish']['qator']['k']:qv},d['ish'].get('oq') or []])
                        await p.wait_for_function("window.F10LAB&&F10LAB.S&&document.querySelector('#yuk').hidden",timeout=60000)
                        r={'t':t,'model':d['t'],**await p.evaluate(LAB,[H,d['t']])}
                    else:
                        await p.wait_for_function("window.F10M&&F10M.K&&F10M.K.length",timeout=60000); r={'t':t,'K':await p.evaluate(KARTA)}
                except Exception as e: r={'t':t,'XATO':repr(e)[:600]}
                r['log']=log; r['s']=round(time.time()-t1,1); await c.close()
                # saqlashdan oldin solishtirib, faqat kerakli qismini qoldirish
                def qis(o): o['F']=[farq(a,b) for a,b in zip(o['A'],o['B'])]; o['oqA']=[x['oq'] for x in o['A']]; o['nd']=[x['nd'] for x in o['A']]; o['yoy']=[x['yoy'] for x in o['A']]; del o['A'],o['B']
                for o in r.get('O',[]): qis(o)
                for k in r.get('K',[]):
                    for o in k['O']: qis(o)
                open(fl,'a',encoding='utf-8').write(json.dumps(r,ensure_ascii=False)+'\n')
        await asyncio.gather(*[ish(t) for t in TT if t not in Z]); await br.close()
    print(tur,sum(1 for _ in open(fl,encoding='utf-8')),round(time.time()-t0))
def tash(nd,keys):
    """kadrdan chiqqan strelkalar: ko'rsatiladigan kalitlar bo'yicha (|x|,|y| > 1)"""
    K={k.replace('?','') for z in keys for k in z.split(',')}; o={}
    for u,x in enumerate(nd):
        for k,ax,ay,bx,by,n in x:
            if k in K and max(abs(ax),abs(ay),abs(bx),abs(by))>1: o.setdefault(k,[]).append((u,ax,ay,bx,by))
    return o
def kor(tur,nom):
    N=int(os.environ.get('N','4')); J=[];yom=0;jami=0;q=0;chiq=0
    for w in(['lab'] if tur=='lab' else ['mashq','masala']):
        f=f's2/natija/qayta2-{nom}-{w}.jsonl'
        if not os.path.exists(f): continue
        for x in open(f,encoding='utf-8'):
            r=json.loads(x)
            if 'XATO' in r or r['log']: print('###',w,r['t'],r.get('XATO','')[:300],r['log'][:3])
            for k in([{'id':r['t'],'t':r.get('model'),'O':r['O'],'kor':[]}] if 'O' in r else r.get('K',[])):
                jami+=1
                if 'xato' in k: print('  xato',k['id'],k['t'],k['xato']); continue
                F=[(o['n'],next(z for z in o['F'] if z)) for o in k['O'] if any(o['F'])]; C=[(o['n'],c) for o in k['O'] for c in [tash(o['nd'],o.get('oq') or k['kor'])] if c]
                J+=[o['j'][0] for o in k['O'] if o['j'][1]]; q+=sum(o['j'][1] for o in k['O'])
                if F: yom+=1; print('##',k['id'],k['t'],len(F),'/',len(k['O']),*F[:N])
                if C: chiq+=1; print('   kadrdan tashqari',k['id'],k['t'],*C[:N])
    print('jami',jami,'farqli',yom,'kadrdan chiqqan',chiq,'| qayta qurish',q,'ta; eng uzog‘i',max(J or [0]),'ms, o‘rtacha',round(sum(J)/max(1,len(J)),1))
if __name__=='__main__':
    if sys.argv[1]=='kor': kor(sys.argv[2],sys.argv[3])
    else: asyncio.run(main(sys.argv[1],sys.argv[2],sys.argv[3:] or [t for t in T if t!='1-1']))
