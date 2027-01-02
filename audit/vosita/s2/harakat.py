# 3D sahnadagi harakat, strelka va ekran yozuvlarini sonli model bilan solishtirish uchun ma'lumot: python -m s2.harakat <nom> [mavzu…]
# (js/lab4.js ga faqat sinov brauzerida M:_a qo'shib o'qiladi, loyiha fayli o'zgarmaydi)
ILDIZ=__import__('os').environ.get('F10_ILDIZ') or __import__('os').path.abspath(__file__+'/../../../..').replace('\\','/')   # loyiha papkasi
VOSITA=__import__('os').path.abspath(__file__+'/../..').replace('\\','/')
import asyncio,json,os,sys
import server,bt
import numpy as np
from s2.ovoz_farq import T,yukla
from playwright.async_api import async_playwright
R=ILDIZ
JS=r"""async([par,N,DM])=>{const S=F10LAB.S,M=F10LAB.M,tq=S.tq,q0={...F10LAB.q},O={q0,H:[]};S.toxta=true;
 const ms=[];S.sc.traverse(o=>{if(o.isMesh||o.isLine||o.isPoints||o.isSprite)ms.push(o)});
 const P=CanvasRenderingContext2D.prototype,ft=P.fillText;let tx=[];P.fillText=function(s,...a){tx.push(String(s));return ft.call(this,s,...a)};
 const vec=o=>JSON.parse(JSON.stringify(o,(k,v)=>v&&v.isVector3?[+v.x.toFixed(4),+v.y.toFixed(4),+v.z.toFixed(4)]:v));
 const olch=(yangi,nom,oq)=>{F10LAB.qoy(yangi);const q=S.q,T=M.vaqt?M.vaqt(q):0,Q=[],K=[];for(let i=0;i<=N;i++){const t=T*i/N;tx=[];tq.yur?.(q,t);S.sc.updateMatrixWorld(true);K.push(ms.map(o=>o.visible===false?null:Array.from(o.matrixWorld.elements,v=>+v.toFixed(5))))
   if(i===0||i===N/2||i===N)Q.push({t,tx:[...new Set(tx)].slice(0,14),h:vec(tq.holat(q,t)),olch:M.olch(q,t)})}
  const har=ms.map((o,j)=>[j,o]).filter(([j])=>K.some(k=>JSON.stringify(k[j])!==JSON.stringify(K[0][j]))).map(([j,o])=>({j,g:o.geometry.type,n:o.name,K:K.map(k=>k[j])}));O.H.push({nom,q:{...q},T,Q,har,oq})};
 olch(q0,'bosh');for(const x of par)for(const[v,s]of[[x.a,'min'],[(x.a+x.b)/2,'orta'],[x.b,'max']])olch({...q0,[x.k]:v},x.k+'='+s);for(const[n,q,o]of DM)olch({...q0,...q},n,o);P.fillText=ft;O.jami=ms.length;return O}"""
def tahlil_mesh(h,N):
    """mesh harakatlarini guruhlash: siljish yo'nalishi va vaqt qonuni, burilish burchagi"""
    G={}; T=h['T']; t=np.linspace(0,T,N+1)
    for m in h['har']:
        if any(k is None for k in m['K']): G.setdefault(('ko‘rinish o‘zgaradi',),[]).append(m['j']); continue
        A=np.array(m['K']).reshape(N+1,4,4).transpose(0,2,1); p=A[:,:3,3]; d=p-p[0]; L=np.abs(d).max()
        if L>2e-3:
            i=np.argmax(np.linalg.norm(d,axis=1)); u=d[i]/np.linalg.norm(d[i]); s=d@u; tashqi=np.linalg.norm(d-np.outer(s,u),axis=1).max(); qon=[]
            for nm,B in(('t',[t]),('t²',[t*t]),('t,t²',[t,t*t])):
                if T<=0: break
                X=np.stack(B,1); c,*_=np.linalg.lstsq(X,s,rcond=None); e=np.abs(X@c-s).max()/max(np.abs(s).max(),1e-9)
                if e<.01: qon.append(f"{nm} [{' '.join(f'{v:.3g}' for v in c)}]"); break
            key=('siljish',tuple(np.round(d[-1],2)),round(float(s.max()),2),round(float(s.min()),2),round(float(tashqi),2),(qon or ['—'])[0])
            G.setdefault(key,[]).append(m['j'])
        else:
            M=A[:,:3,:3]; sc=np.linalg.norm(M,axis=1); r=M/np.maximum(sc[:,None,:],1e-9); ds=np.abs(sc-sc[0]).max()
            if ds>1e-3: G.setdefault(('cho‘zilish',tuple(np.round(sc[0],2)),tuple(np.round(sc[-1],2))),[]).append(m['j'])
            else:
                an=0; ax=None
                for a,b in zip(r[:-1],r[1:]):
                    Q=b@a.T; c=np.clip((np.trace(Q)-1)/2,-1,1); w=np.array([Q[2,1]-Q[1,2],Q[0,2]-Q[2,0],Q[1,0]-Q[0,1]]); n=np.linalg.norm(w)
                    if n>1e-6:
                        w/=n;
                        if ax is None: ax=w
                        an+=np.degrees(np.arccos(c))*np.sign(w@ax)
                G.setdefault(('burilish',tuple(np.round(ax if ax is not None else [0,0,0],1)),round(float(an))),[]).append(m['j'])
    return sorted(((k,len(v)) for k,v in G.items()),key=lambda x:-x[1])
def namoyish(d):
    """namoyishning har xil holatlari: (nomi, qiymatlar, ko'rsatilayotgan strelkalar)"""
    q={}; o=[]; X=[]; K=set()
    for i,e in enumerate(d['demo']):
        for j,b in enumerate(e['b']):
            q.update(b.get('q') or {}); o=b['o'] if b.get('o') is not None else o; k=json.dumps([q,sorted(o)],sort_keys=True)
            if k not in K: K.add(k); X.append([f'demo {i+1}-{j}',dict(q),list(o)])
    return X
async def main(nom,TT):
    srv,port=server.start(R); src=open(R+'/js/lab4.js',encoding='utf-8').read(); a='Tf.F10LAB={get S(){return ln},'; assert src.count(a)==1; src=src.replace(a,'Tf.F10LAB={get M(){return _a},get S(){return ln},'); N=16; Z={}; fl=f's2/natija/harakat-{nom}.jsonl'
    if os.path.exists(fl): Z={k:v for k,v in (json.loads(x) for x in open(fl,encoding='utf-8'))}
    async with async_playwright() as pw:
        br=await bt.launch(pw); sm=asyncio.Semaphore(int(os.environ.get('PAR','3')))
        async def ish(t):
            async with sm:
                c=await bt.ctx(br,500,400); p=await c.new_page(); await p.route('**/js/lab4.js*',lambda r: r.fulfill(body=src,content_type='text/javascript; charset=utf-8'))
                try:
                    d=yukla(f'{R}/js/l-{t}.js'); await p.goto(f'http://127.0.0.1:{port}/10-Fizika/lab-{t}.html',wait_until='load',timeout=60000); await p.wait_for_function("window.F10LAB&&F10LAB.S&&document.querySelector('#yuk').hidden",timeout=60000); o=await p.evaluate(JS,[[{k:x[k] for k in('k','a','b')} for x in d['par']],N,namoyish(d)]); o['model']=d['t']; o['olch']=[(q[0],q[1]['uz'],q[2] if isinstance(q[2],str) else q[2]['uz']) for q in d['olch']]
                    for h in o['H']: h['guruh']=tahlil_mesh(h,N); del h['har']
                    Z[t]=o
                except Exception as e: Z[t]={'XATO':repr(e)[:300]}
                await c.close(); open(fl,'a',encoding='utf-8').write(json.dumps([t,Z[t]],ensure_ascii=False,default=str)+'\n')
        await asyncio.gather(*[ish(t) for t in TT if t not in Z]); await br.close()
    json.dump({t:Z[t] for t in TT},open(f's2/natija/harakat-{nom}.json','w',encoding='utf-8'),ensure_ascii=False,default=str); print(len(Z),[t for t in Z if 'XATO' in Z[t]],[Z[t]['XATO'] for t in Z if 'XATO' in Z[t]][:2])
def ko_r(nom,TT):
    Z={k:v for k,v in (json.loads(x) for x in open(f's2/natija/harakat-{nom}.jsonl',encoding='utf-8'))}; f=lambda v:float(f'{v:.3g}') if isinstance(v,float) else v
    for t in TT:
        o=Z.get(t)
        if o is None: print(t,'hali yo‘q'); continue
        if 'XATO' in o: print(t,o); continue
        print(f"### {t} {o['model']} olch={[(a,b[:22],c) for a,b,c in o['olch']]}")
        for h in o['H'][:int(os.environ.get('HOLAT','1'))]:
            print(' ',h['nom'],{k:f(v) for k,v in h['q'].items()},'T=',f(h['T']))
            for q in h['Q'][2:]: print('    t=',f(q['t']),'olch',{k:f(v) for k,v in q['olch'].items() if not isinstance(v,(list,dict))},'| ekran',q['tx'])
            H=h['Q'][1]['h']; print('    strelka',' · '.join(f"{a['t']}({' '.join(f'{y-x:.2f}' for x,y in zip(a['a'],a['b']))})" for a in H['oq'])); print('    burchak',[y.get('t') for y in H.get('yoy',[])]) if H.get('yoy') else None
            for k,n in h['guruh'][:7]: print('    harakat',n,k)
if __name__=='__main__':
    if sys.argv[1]=='kor': ko_r(sys.argv[2],sys.argv[3:] or [t for t in T if t!='1-1'])
    else: asyncio.run(main(sys.argv[1],sys.argv[2:] or [t for t in T if t!='1-1']))
