# 3D sahnada jism harakati va strelka yo'nalishi mosmi: har strelka boshi vaqt bo'yicha qayerga siljiyotgani (1- va 2-hosila) strelkaning o'zi bilan solishtiriladi.
#   python -m s2.yonalish <nom> [lab|mashq|masala] [mavzu…]    PAR, ESKI=<papka/>        python -m s2.yonalish tahlil <nom>
ILDIZ=__import__('os').environ.get('F10_ILDIZ') or __import__('os').path.abspath(__file__+'/../../../..').replace('\\','/')   # loyiha papkasi
VOSITA=__import__('os').path.abspath(__file__+'/../..').replace('\\','/')
import asyncio,collections,json,os,re,sys,time
from umumiy import *
from s2.ovoz_farq import T,yukla
OL=r"""const N=160,olch=(S,Q)=>{const R=[];for(const[n,q]of Q){if(n!=='bosh'){S.ozgart({...q});S.qv=0}S.chiz();const T=S.tj?.vaqt?S.tj.vaqt(S.q):0;if(!(T>0)){R.push({n,q:{...S.q},T:0,A:{}});continue}const H=[],dt=T/N;for(let i=0;i<=N;i++){S.tq.yur?.(S.q,T*i/N);S.sc.updateMatrixWorld(true);const M={},c={};for(const e of S.tq.holat(S.q,T*i/N).oq){const j=(c[e.k]=(c[e.k]||0)+1),k=e.k+(j>1?'#'+j:'');M[k]={a:e.a.toArray(),v:e.b.clone().sub(e.a).toArray(),r:e.r,t:e.t}}H.push(M)}
 const A={};for(const k of new Set(H.flatMap(m=>Object.keys(m)))){const P=H.map(m=>m[k]),L=v=>Math.hypot(...v),sub=(a,b)=>a.map((x,i)=>x-b[i]),dot=(a,b)=>a.reduce((s,x,i)=>s+x*b[i],0);const X=[],Y=[];let V=0;for(const p of P)if(p)V=Math.max(V,L(p.v));
  for(let i=1;i<N;i++){const a=P[i-1],b=P[i],c=P[i+1];if(!a||!b||!c)continue;const d=sub(c.a,a.a).map(x=>x/2/dt),dd=c.a.map((x,j)=>(x-2*b.a[j]+a.a[j])/dt/dt);X.push([L(d),L(b.v),L(d)*L(b.v)?dot(d,b.v)/L(d)/L(b.v):0]);Y.push([L(dd),L(b.v),L(dd)*L(b.v)?dot(dd,b.v)/L(dd)/L(b.v):0])}
  if(/^v[xy]$/.test(k))for(let i=0;i<X.length;i++)X[i]=[Math.abs(X[i][0]*X[i][2]),X[i][1],Math.sign(X[i][2])];const S1=Math.max(0,...X.map(x=>x[0])),S2=Math.max(0,...Y.map(x=>x[0]).sort((a,b)=>a-b).slice(0,-6)),f=(Z,m)=>{const z=Z.filter(x=>x[0]>.05*m&&x[0]<=m*1.0001&&x[1]>.03*V).map(x=>[x[2],x[0]/x[1]]),s=(j,p)=>{const w=z.map(x=>x[j]).sort((a,b)=>a-b);return w.length?+w[Math.min(w.length-1,Math.floor(p*w.length))].toPrecision(4):null};return{n:z.length,m:+m.toPrecision(4),c:[s(0,.02),s(0,.5),s(0,.98)],u:[s(1,.05),s(1,.5),s(1,.95)]}};
  const e=P.find(x=>x);const pa=P.filter(x=>x).map(x=>x.a);A[k]={yo:+pa.slice(1).reduce((z,x,i)=>z+L(sub(x,pa[i])),0).toPrecision(5),dy:+(pa[pa.length-1][1]-pa[0][1]).toPrecision(5),r:e.r,t:e.t,V:+V.toPrecision(4),bor:P.filter(x=>x).length,d1:f(X,S1),d2:f(Y,S2)}}
 R.push({n,q:{...S.q},T,A})}return R};"""
LAB=r"""async par=>{"""+OL+r"""const S=F10LAB.S,q0={...F10LAB.q},Q=[['bosh',q0]];S.toxta=true;for(const x of par)for(const v of[x.a,x.o,x.b])Q.push([x.k+'='+v,{...q0,[x.k]:v}]);F10LAB.qoy(q0);return[{id:'lab',R:olch(S,Q)}]}"""
KARTA=r"""async()=>{"""+OL+r"""const O=[];for(const k of F10M.K){const p=k.p;if(!await k.och()){O.push({id:p.id,xato:'ochilmadi'});continue}const S=F10M.S;S.toxta=true;const q1={...S.q},Q=[['bosh',q1]];for(const i of k.el.querySelectorAll('[data-s]')){const a=+i.min,b=+i.max,s=+i.step||1,o=a+Math.round((b-a)/2/s)*s;for(const v of[a,o,b])Q.push([i.dataset.s+'='+v,{...q1,[i.dataset.s]:v}])}O.push({id:p.id,t:p.sahna.t,R:olch(S,Q)})}return O}"""
async def main(nom,PP,TT):
    f=f's2/natija/yonalish-{nom}.jsonl'; bor={(o['mavzu'],o['sahifa']) for o in map(json.loads,open(f,encoding='utf-8'))} if os.path.exists(f) else set(); E=os.environ.get('ESKI')
    J=[(t,pg) for t in TT for pg in PP if not(t=='1-1' and pg=='lab') and (t,pg) not in bor]; s,port=server.start(ROOT); t0=time.time()
    async with async_playwright() as pw:
        br=await launch(pw); sem=asyncio.Semaphore(int(os.environ.get('PAR','3')))
        async def ish(t,pg):
            async with sem:
                c=await ctx(br); p=await c.new_page(); p.set_default_timeout(90000); log=[]; p.on('pageerror',lambda e:log.append(str(e)[:200]))
                if E: await p.route(re.compile(r'/js/(masala|lab4)\.js'),lambda q:q.fulfill(path=E+('masala.js' if 'masala' in q.request.url else 'lab4.js'),content_type='text/javascript'))
                try:
                    await p.goto(url(port,'uz',f'{pg}-{t}'),wait_until='load')
                    if pg=='lab':
                        d=yukla(f'{ROOT}/js/l-{t}.js'.replace('\\','/')); await p.wait_for_function("window.F10LAB&&F10LAB.S&&F10LAB.S.tq&&document.querySelector('#yuk').hidden"); O=await p.evaluate(LAB,[{'k':x['k'],'a':x['a'],'b':x['b'],'o':x['a']+round((x['b']-x['a'])/2/(x.get('s') or 1e-9))*(x.get('s') or 1e-9)} for x in d['par']]); O[0]['t']=d['t']
                    else: await p.wait_for_function('window.F10M'); O=await p.evaluate(KARTA)
                except Exception as e: O=[{'id':'SAHIFA','xato':repr(e)[:300]}]
                await c.close(); open(f,'a',encoding='utf-8').write(json.dumps({'mavzu':t,'sahifa':pg,'K':O,'log':log},ensure_ascii=False)+'\n')
        await asyncio.gather(*[ish(*j) for j in J]); await br.close()
    print('sahifa',len(J),round(time.time()-t0),'s'); tahlil(nom)
QOY='tashqi kuch, jismga boshqa kuchlar ham ta’sir qiladi: harakat yo‘nalishi bitta kuchga teng bo‘lishi shart emas'
TUSH={('agar','a'):'asos o‘lchami, tezlanish emas',('panjara','a'):'panjara davri, tezlanish emas',('bloklar','F'):QOY,('chigir','F'):QOY,('kalit','F'):QOY,('choz','F'):QOY,('qiya','F'):QOY,('qiya','Fn'):'«F = ?» belgisi',('tortish','F'):QOY,('kapil','F'):QOY,
 ('muvoz','F'):'muvozanat nuqtasi yonida kuch nolga yaqin, so‘nish ham bor',('gaz','v'):'strelka molekula tezligining ekran tekisligidagi qismi, uzunligi o‘rtacha tezlikka mos',('orbita','F'):'cho‘zilgan ellipsda yaqin nuqtada strelka qisqartirilgan (kartada bu strelka ko‘rsatilmaydi)',('plast','F'):'tomchi og‘irlik kuchi ham bor (tur 2)',('tik','v'):'eng yuqori nuqtada tezlik juda kichik (0,5 m/s), sahna kutib qolmasligi uchun tezroq o‘tadi'}
def tahlil(nom):
    C=collections.Counter(); G=collections.defaultdict(list); XS=set(); sah=lambda i:(i[3:],'lab') if i.startswith('lab') else (i[1:4].replace('_','-'),'mashq' if i[4]=='M' else 'masala')
    for x in map(json.loads,open(f's2/natija/yonalish-{nom}.jsonl',encoding='utf-8')):
        C['sahifa']+=1; C['js xato']+=len(x['log']); XS|={(x['mavzu'],x['sahifa'])} if x['log'] else set()
        for k in x['K']:
            if 'xato' in k: C['ochilmadi']+=1; G['XATO',k['id']].append((x['mavzu'],x['sahifa'],k['xato'][:90])); continue
            C['sahna']+=1; C['harakatsiz sahna']+=all(not r['T'] for r in k['R'])
            for r in k['R']:
                C['holat']+=1
                A_=r['A']; q=r['q']
                # oddiy mexanizmlar: arqon uchi yukdan n marta, dasta R/r marta ko'p yo'l yuradi
                if k['t']=='bloklar' and r['T']: n_=-A_['F']['dy']/A_['mg']['dy']; C['polispast holati']+=1; abs(n_/q['n']-1)>.01 and G['XATO','polispast'].append((x['mavzu'],x['sahifa'],f"{k['id']} {r['n']}: arqon/yuk yo‘li {n_:.3f}, kerak {q['n']}"))
                if k['t']=='chigir' and r['T']: n_=A_['F']['yo']/A_['mg']['yo']; C['chig‘iriq holati']+=1; abs(n_/(q['R']/q['r'])-1)>.01 and G['XATO','chig‘iriq'].append((x['mavzu'],x['sahifa'],f"{k['id']} {r['n']}: dasta/yuk yo‘li {n_:.3f}, kerak {q['R']/q['r']:.3f}"))
                for n,a in A_.items():
                    tez=re.match(r'[vu]',a['t'] or '') is not None; tzl=(a['t'] or '') in('a','F') ; n0=n.split('#')[0]
                    if tez and a['d1']['n']>8 and a['d1']['m']>1e-3: C['tezlik strelkasi (harakatda)']+=1; G[k['t'],r['q'].get('tur','-'),n0,'tezlik'].append((a['d1']['c'],a['d1']['u'],k['id'] if k['id']!='lab' else 'lab'+x['mavzu'],r['n']))
                    if tzl and a['d2']['n']>8 and a['d1']['m']>1e-3: C['tezlanish/kuch strelkasi (harakatda)']+=1; G[k['t'],r['q'].get('tur','-'),n0,'tezlanish'].append((a['d2']['c'],a['d2']['u'],k['id'] if k['id']!='lab' else 'lab'+x['mavzu'],r['n']))
    print(json.dumps(C,ensure_ascii=False))
    for k,v in sorted(G.items(),key=lambda z:(z[0][0],str(z[0]))):
        if k[0]=='XATO': print('  XATO',v[:3]); XS|={z[:2] for z in v}; continue
        mn=min(v,key=lambda z:z[0][0]); r=[z[1][1] for z in v if z[1][1]]; ch=max((z[1][2]/z[1][0] if z[1][0] else 9) for z in v); yomon=sum(z[0][1]<.95 for z in v)
        if mn[0][0]>.95 and ch<1.06: C['mos guruh']+=1; continue
        iz=TUSH.get((k[0],k[2])) if not(k[0]=='plast' and k[1]!=2) else None; C['izohlangan guruh' if iz else 'XATO guruh']+=1; XS|=set() if iz else {sah(z[2]) for z in v if z[0][0]<=.95 or (z[1][0] and z[1][2]/z[1][0]>=1.06)}
        print(f"  {'izoh: '+iz if iz else 'XATO'} | {k[0]}:{k[1]} {k[2]} {k[3]} holat {len(v)} | kosinus eng kichik {mn[0]} ({mn[2]} {mn[3]}) | mediana<.95: {yomon} | tezlik/uzunlik o‘zgarishi ≤ {ch:.2f}")
    C['mexanizm xatosi']=sum(len(v) for k,v in G.items() if k[0]=='XATO'); print({k:C[k] for k in('mos guruh','izohlangan guruh','XATO guruh','mexanizm xatosi')}); json.dump({'sanoq':C,'xato_sahifa':sorted('|'.join((*z,'uz')) for z in XS),'guruh':[[list(map(str,k)),len(v)] for k,v in G.items()]},open(f's2/natija/yonalish-{nom}.json','w',encoding='utf-8'),ensure_ascii=False)
if __name__=='__main__':
    a=sys.argv[1:]
    if a[0]=='tahlil': tahlil(a[1])
    else: asyncio.run(main(a[0],[x for x in a[1:] if x in('lab','mashq','masala')] or ['lab','mashq','masala'],[x for x in a[1:] if x in T] or list(T)))
