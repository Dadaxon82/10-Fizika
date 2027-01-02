# Masala kartasi ochilganda 3D sahnada hozir ko'rinib turgan sonlar (asbob, yorliq) va ularning masala shartidagi sonlarga mosligi.
# python -m s2.ekran_son <nom> [mashq|masala] [mavzu…]   PAR, ESKI=<papka/>        python -m s2.ekran_son tahlil <nom>
ILDIZ=__import__('os').environ.get('F10_ILDIZ') or __import__('os').path.abspath(__file__+'/../../../..').replace('\\','/')   # loyiha papkasi
VOSITA=__import__('os').path.abspath(__file__+'/../..').replace('\\','/')
import asyncio,collections,json,os,re,sys,time
from umumiy import *
from s2.ovoz_farq import T
INIT="""(()=>{const M=window.__cv=new WeakMap(),p=CanvasRenderingContext2D.prototype,f=p.fillText,c=p.clearRect,r=p.fillRect;
p.fillText=function(s){const e=this.canvas;if(!M.has(e))M.set(e,[]);M.get(e).push(String(s));return f.apply(this,arguments)};
const toza=function(x,y,w,h){const e=this.canvas;if(x<=1&&y<=1&&w>=e.width*.9&&h>=e.height*.9)M.set(e,[])};
p.clearRect=function(...a){toza.apply(this,a);return c.apply(this,a)};p.fillRect=function(...a){toza.apply(this,a);return r.apply(this,a)}})();"""
JS=r"""async i=>{const k=F10M.K[i],w=ms=>new Promise(r=>setTimeout(r,ms)),kd=()=>new Promise(r=>requestAnimationFrame(()=>requestAnimationFrame(r)));
 k.el.querySelector('.s3').scrollIntoView({block:'center',behavior:'instant'});await kd();if(!await k.och())return{id:k.p.id,och:false};const S=F10M.S;await w(350);await kd();
 const oq=()=>{const X=new Set();S.sc.traverseVisible(o=>{for(const m of [].concat(o.material||[]))for(const t of [m.map,m.emissiveMap]){const c=t&&t.image;if(c&&c.getContext&&__cv.has(c))__cv.get(c).forEach(s=>X.add(s))}});k.el.querySelectorAll('.yl').forEach(e=>{if(!e.hidden&&e.textContent)X.add(e.textContent)});return[...X].filter(s=>/\d/.test(s)&&!/^[\d.,\s−-]+$/.test(s))};
 const o={id:k.p.id,t:k.p.sahna.t,q:k.p.sahna.q,och:true,ochiq:oq(),J:[]},tq=S.tj;o.vaqt=null;
 if(tq&&tq.vaqt){S.soat=false;const v=tq.vaqt(S.q);o.vaqt=v;for(const f of [0,.5,1,1.2]){S.tt=v*f;S.yk='';S.nk='';S.kor=true;S.kir=true;S.yurit?.();await kd();await kd();o.J.push(oq())}S.soat=true}
 o.shart=k.p.shart.map(s=>s[0].uz).join(' ');o.ber=k.m.ber.map(b=>[b.s,b.v,b.u]);o.top=[k.m.top.s,k.m.top.u];o.sur=[...k.el.querySelectorAll('[data-s]')].map(e=>[e.dataset.s,+e.defaultValue,+e.min,+e.max,e.closest('label').childNodes[0].textContent.trim(),e.hasAttribute('data-yop'),e.parentElement.querySelector('output').textContent]);o.small=[...k.el.querySelectorAll('.s3-sur small')].map(e=>e.textContent);return o}"""
async def main(nom,PP,TT):
    f=f's2/natija/ekran-son-{nom}.jsonl'; bor={(o['mavzu'],o['sahifa']) for o in map(json.loads,open(f,encoding='utf-8'))} if os.path.exists(f) else set(); E=os.environ.get('ESKI')
    J=[(t,pg) for t in TT for pg in PP if (t,pg) not in bor]; s,port=server.start(ROOT); t0=time.time()
    async with async_playwright() as pw:
        br=await launch(pw); sem=asyncio.Semaphore(int(os.environ.get('PAR','4')))
        async def ish(t,pg):
            async with sem:
                c=await ctx(br); await c.add_init_script(INIT); p=await c.new_page(); p.set_default_timeout(60000); O=[]
                if E: await p.route(re.compile(r'/js/masala\.js'),lambda q:q.fulfill(path=E+'masala.js',content_type='text/javascript'))
                await p.goto(url(port,'uz',f'{pg}-{t}'),wait_until='load'); await p.wait_for_function('window.F10M')
                for i in range(await p.evaluate('F10M.K.length')):
                    try: o=await asyncio.wait_for(p.evaluate(JS,i),60)
                    except Exception as e: o={'id':f'#{i}','och':False,'xato':repr(e)[:200]}
                    O.append({**o,'mavzu':t,'sahifa':pg})
                await c.close(); open(f,'a',encoding='utf-8').write(''.join(json.dumps(o,ensure_ascii=False)+'\n' for o in O))
        await asyncio.gather(*[ish(*j) for j in J]); await br.close()
    O=[json.loads(x) for x in open(f,encoding='utf-8')]; print('karta',len(O),'ochilmadi',[o['id'] for o in O if not o['och']],round(time.time()-t0),'s')
def javoblar():
    N={}
    for t in T:
        g=f'fiz/natija/{t}.json'
        if os.path.exists(g):
            for r in json.load(open(g,encoding='utf-8')):
                if r['tur']=='masala' or r.get('sahifa') in('mashq','masala'): N[t,re.sub(r'^T\d_\d+?(?=[MP])','',r['id']).split('_')[-1]]=r['kutilgan']
    return N
def solishtir(o,jav):
    """karta → [(o'lcham, sahnadagi begona sonlar, sahnada topilmagan berilganlar, javobdan boshqa son)]"""
    from s2.sahna_shart import qiym,G
    B=collections.defaultdict(list)
    for s,v,u in o['ber']:
        if u in G: k,z=G[u]; B[k].append((v*z,f'{s} = {v:g} {u}'))
    SH=collections.defaultdict(list)
    for k,v,d,z,a in qiym(o['shart']): SH[k].append(v)
    A=None
    if jav is not None and o['top'][1] in G: k,z=G[o['top'][1]]; A=(k,jav*z,f"{o['top'][0]} = {jav:.4g} {o['top'][1]}")
    for D in(B,SH):
        for a,b,c in(('T','tC',273.15),('tC','T',-273.15)):
            if b in D and a not in D: D[a]=[(x[0]+c,x[1]) if isinstance(x,tuple) else x+c for x in D[b]]
    S=collections.defaultdict(dict)
    SU=[f"{x[6]} {x[4].rsplit(',',1)[1].strip()}" for x in o['sur'] if not x[5] and ',' in x[4]]     # surgich yonidagi son ham ekranda ko'rinadi
    for i,X in enumerate([o['ochiq']+SU,*o['J']]):
        for x in X:
            for k,v,d,z,a in qiym(x):
                if k!='t' and v: S[k].setdefault(a,(abs(v),.51*10**-d*z,i))
    teng=lambda v,e,b: abs(v-abs(b))<=max(e,.006*abs(b)); out=[]
    for k,L in S.items():
        g=B.get(k,[]); h=[*[b for b,_ in g],*SH.get(k,[]),*([A[1]] if A and A[0]==k else [])]
        if not h: continue
        beg=[a for a,(v,e,i) in L.items() if i==0 and not any(teng(v,e,b) for b in h)]; yoq=[n for b,n in g if not any(teng(v,e,b) for v,e,i in L.values())]
        if beg and yoq: out.append((k,'berilgan',beg,yoq))
        elif beg and not g and A and A[0]==k: out.append((k,'javob',beg,[A[2]]))
        elif beg: out.append((k,'ortiqcha',beg,[n for _,n in g]))
    return out
def tahlil(nom):
    N=javoblar(); O=[json.loads(x) for x in open(f's2/natija/ekran-son-{nom}.jsonl',encoding='utf-8')]; R=[]
    for o in O:
        if not o['och']: continue
        k=re.sub(r'^T\d_\d','',o['id']); R.append((o,solishtir(o,N.get((o['mavzu'],k)))))
    return R
def tekshir(nom):
    """Izoh bor kartalar = sahnasidagi son shartdagidan farq qiladigan kartalar; uch tilda bir xil; tugma yozuvi izohga mos."""
    from s2.namuna_izoh import farqli,TUG,IZ,PRE,R
    F=set(farqli(nom)); J={'karta':0,'farqli':len(F),'xato':[]}
    for l in PRE:
        bor=set(); n=0
        for t in T:
            for pg in('mashq','masala'):
                for a in re.split(r'(?=<article class="mk)',open(f'{R}{PRE[l]}{pg}-{t}.html',encoding='utf-8').read())[1:]:
                    i=re.match(r'<article class="mk[^>]*data-mid="([^"]+)"',a)[1]; n+=1; iz=IZ[l][1] in a; bor|={(t,i)} if iz else set(); x=a.count(TUG[l][0]),a.count(TUG[l][1])
                    if iz and x[0] or not iz and x[1] or a.count(IZ[l][1])>1: J['xato'].append(f'{l} {t} {i}: tugma yozuvi izohga mos emas {x}')
        for t,i in {(t,i) for t,i in bor if i not in F}: J['xato'].append(f'{l} {t} {i}: izoh ortiqcha')
        for i in F-{i for t,i in bor}: J['xato'].append(f'{l} {i}: izoh yo‘q')
        J['karta']+=n; J['izohli '+l]=len(bor)
    json.dump(J,open(f's2/natija/ekran-son-{nom}.json','w',encoding='utf-8'),ensure_ascii=False,indent=1); print({**J,'xato':len(J['xato'])},J['xato'][:8])
if __name__=='__main__':
    a=sys.argv[1:]
    if a[0]=='tekshir': tekshir(a[1]); sys.exit()
    if a[0]=='tahlil':
        R=tahlil(a[1]); C=collections.Counter(t for o,z in R for t in {x[1] for x in z}); print(len(R),C,'farqli karta',sum(any(x[1]!='ortiqcha' for x in z) for o,z in R))
        for o,z in R:
            if z: print(o['id'],o['t'],' ;; '.join(f"{t} {k}: {b[:4]} ↔ {y}" for k,t,b,y in z),json.dumps(o['q'],ensure_ascii=False),'| sur',[x[:2] for x in o['sur']])
    else: PG=('mashq','masala'); asyncio.run(main(a[0],[x for x in a[1:] if x in PG] or list(PG),[x for x in a[1:] if x in T] or T))
