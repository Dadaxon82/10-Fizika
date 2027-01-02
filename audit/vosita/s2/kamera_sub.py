# Kamera strelkalarga moslanganda (F10-175) sahna tuzuvchisi belgilagan kadr yo'qolmaydimi; o'qish tugmalari (Shkala, 1-shkala, Grafik, Tarozi, Molekula) o'z joyini ko'rsatadimi.
#   python -m s2.kamera_sub <nom> [uz…] [lab|mashq|masala] [mavzu…]   PAR, ESKI=<papka/>, OLCHAM=1366x768, CHEGARA=sekund       python -m s2.kamera_sub tahlil <nom>
# Har karta va tajribada: bosqichning o'z kamerasi + strelkalari; har kamera tugmasi × har bosqich strelkalari; oxirida har tugma haqiqiy bosish bilan.
ILDIZ=__import__('os').environ.get('F10_ILDIZ') or __import__('os').path.abspath(__file__+'/../../../..').replace('\\','/')   # loyiha papkasi
VOSITA=__import__('os').path.abspath(__file__+'/../..').replace('\\','/')
import asyncio,collections,json,os,re,sys,time
from umumiy import *
from s2.ovoz_farq import T,yukla
OL=r"""const OQI=/^(d\d|shkala|pV|tarozi|molekula)$/;
const olch=(S,k)=>{S.chiz();S.cam.updateMatrixWorld(true);const[a,b]=S.Q.kam[k](S.q),L0=a.distanceTo(b),f=b.clone().sub(a).normalize(),r=f.clone().cross(S.cam.up).normalize(),u=r.clone().cross(f),w=Math.tan(S.cam.fov*Math.PI/360)*L0,pr=v=>{const p=v.clone().project(S.cam);return[+p.x.toFixed(2),+p.y.toFixed(2)]};
  const K=Math.max(...[[0,0],[.8,0],[-.8,0],[0,.8],[0,-.8]].flatMap(([x,y])=>pr(b.clone().addScaledVector(r,x*w*S.cam.aspect).addScaledVector(u,y*w)).map(Math.abs)));
  const T=S.tj?.vaqt?S.tj.vaqt(S.q):0,Z=T>0?12:0;let A=0;for(let i=0;i<=Z;i++){const x=Z?T*i/Z:S.tt;S.tj&&S.tq.yur?.(S.q,x);const h=S.tj?S.tq.holat(S.q,x):S.Q.holat(S.q,1);for(const o of h.oq)if(S.oq.has(o.k)&&o.a.distanceToSquared(o.b)>0)for(const v of[o.a,o.b])A=Math.max(A,...pr(v).map(Math.abs))}S.tj&&S.tq.yur?.(S.q,S.vt());S.nk='';S.kir=true;
  const c=S.cam.position,d=S.ctl.target;return[+(c.distanceTo(d)/L0).toFixed(3),+(d.distanceTo(b)/L0).toFixed(3),+K.toFixed(2),+A.toFixed(2)]};"""
LAB=r"""async D=>{"""+OL+r"""const S=F10LAB.S;S.toxta=true;const R=[],B=[...document.querySelectorAll('[data-kam]')],q0={...F10LAB.q};let kam='umumiy';for(const[n,q,o,k]of D){F10LAB.qoy({...F10LAB.q,...q});S.qv=0;S.chiz();kam=k||kam;S.kamera(kam,true);S.korsat(o,false);R.push([n,o.join(),kam,'bosqich',...olch(S,kam)]);for(const b of B){b.click();R.push([n,o.join(),b.dataset.kam,'tugma',...olch(S,b.dataset.kam)])}}F10LAB.qoy(q0);return[{id:'lab',R}]}"""
KARTA=r"""async()=>{"""+OL+r"""const O=[];for(const k of F10M.K){const p=k.p;if(!await k.och()){O.push({id:p.id,xato:'ochilmadi'});continue}const S=F10M.S;S.toxta=true;const R=[],B=[...k.el.querySelectorAll('[data-kam]')];
  for(const[i,x]of p.shart.entries()){const o=x[1].oq??[],n=i+1+'-bosqich',c=x[1].k||'umumiy';k.kam(c);S.korsat(o,false);R.push([n,o.join(),c,'bosqich',...olch(S,c)]);for(const b of B){k.kam(b.dataset.kam,1);S.korsat(o,false);R.push([n,o.join(),b.dataset.kam,'tugma',...olch(S,b.dataset.kam)])}}
  for(const b of B){b.click();await new Promise(r=>setTimeout(r,0));await 0;R.push(['bosildi',[...S.oq].join(),b.dataset.kam,'bosish',...olch(S,b.dataset.kam),b.getAttribute('aria-pressed'),S.kn])}O.push({id:p.id,t:p.sahna.t,R})}return O}"""
def namoyish(d):
    q={};o=[];X=[]
    for i,e in enumerate(d['demo']):
        for j,b in enumerate(e['b']): q.update(b.get('q') or {}); o=b['o'] if b.get('o') is not None else o; X.append([f'namoyish {i+1}-{j+1}',dict(q),list(o),b.get('k')])
    return X
async def main(nom,LL,PP,TT):
    f=f's2/natija/kamera-sub-{nom}.jsonl'; bor={(o['mavzu'],o['sahifa'],o['til']) for o in map(json.loads,open(f,encoding='utf-8'))} if os.path.exists(f) else set(); E=os.environ.get('ESKI')
    J=[(t,pg,l) for t in TT for pg in PP for l in LL if not(t=='1-1' and pg=='lab') and (t,pg,l) not in bor]; s,port=server.start(ROOT); t0=time.time(); W=tuple(map(int,os.environ.get('OLCHAM','1366x768').split('x')))
    async with async_playwright() as pw:
        br=await launch(pw); sem=asyncio.Semaphore(int(os.environ.get('PAR','4')))
        async def ish(t,pg,l):
            async with sem:
                if time.time()-t0>float(os.environ.get('CHEGARA','100000')): return
                import bt
                c=await bt.ctx(br,*W,reduced_motion='reduce'); p=await c.new_page(); p.set_default_timeout(90000); log=[]; p.on('pageerror',lambda e:log.append(str(e)[:200]))
                if E: await p.route(re.compile(r'/js/(masala|lab4)\.js'),lambda q:q.fulfill(path=E+('masala.js' if 'masala' in q.request.url else 'lab4.js'),content_type='text/javascript'))
                try:
                    await p.goto(url(port,l,f'{pg}-{t}'),wait_until='load')
                    if pg=='lab':
                        d=yukla(f'{ROOT}/js/l-{t}.js'.replace('\\','/')); await p.wait_for_function("window.F10LAB&&F10LAB.S&&F10LAB.S.tq&&document.querySelector('#yuk').hidden"); O=await p.evaluate(LAB,namoyish(d)); O[0]['t']=d['t']
                    else: await p.wait_for_function('window.F10M'); O=await p.evaluate(KARTA)
                except Exception as e: O=[{'id':'SAHIFA','xato':repr(e)[:300]}]
                await c.close(); open(f,'a',encoding='utf-8').write(json.dumps({'mavzu':t,'sahifa':pg,'til':l,'K':O,'log':log},ensure_ascii=False)+'\n')
        await asyncio.gather(*[ish(*j) for j in J]); await br.close()
    print('sahifa',len(J),round(time.time()-t0),'s'); tahlil(nom)
OQISH={'shkala','pV','tarozi','molekula','d1','d2'}
def tahlil(nom):
    L=[json.loads(x) for x in open(f's2/natija/kamera-sub-{nom}.jsonl',encoding='utf-8')]; C=collections.Counter(); Z=collections.defaultdict(list)
    for x in L:
        for e in x.get('log',[]): Z['JS xato'].append((x['til'],x['mavzu'],x['sahifa'],e))
        for k in x['K']:
            if 'xato' in k: Z['XATO'].append((x['til'],x['mavzu'],x['sahifa'],k['id'],k['xato'])); continue
            C['sahna']+=1
            for n,so,kam,tur,z,d,K,A,*q in k['R']:
                C[tur]+=1; i=(x['til'],x['mavzu'],x['sahifa'],k['id'],k['t'],n,so,kam,tur,z,d,K,A)
                if tur!='bosqich' and kam in OQISH:
                    C['o‘qish tugmasi']+=1
                    if K>1: Z['o‘qish tugmasi o‘z joyini ko‘rsatmaydi'].append(i)
                elif K>1.001: Z['belgilangan kadr kesilgan'].append(i)
                elif A>1.001: Z['strelka kadrdan chiqqan'].append(i)
                if q and (q[0]!='true' or q[1] not in(kam,None)): Z['tugma holati noto‘g‘ri'].append(i+tuple(q))
    J={'sahifa':len(L),**C,'topildi':{a:len(b) for a,b in Z.items()},'sahna_topildi':{a:len({v[:4] for v in b}) for a,b in Z.items()},'xato_sahifa':sorted({'|'.join((v[1],v[2],v[0])) for b in Z.values() for v in b}),'misol':{a:b[:12] for a,b in Z.items()}}
    json.dump(J,open(f's2/natija/kamera-sub-{nom}.json','w',encoding='utf-8'),ensure_ascii=False,indent=1); print(json.dumps({k:v for k,v in J.items() if k!='misol'},ensure_ascii=False))
    for a,b in Z.items(): print(' ',a,len(b)); [print('     ',v) for v in b[:int(os.environ.get('N','8'))]]
if __name__=='__main__':
    a=sys.argv[1:]; PG=('lab','mashq','masala')
    if a[0]=='tahlil': tahlil(a[1])
    else: asyncio.run(main(a[0],[x for x in a[1:] if x in('uz','ru','en')] or ['uz'],[x for x in a[1:] if x in PG] or list(PG),[x for x in a[1:] if x in T] or T))
