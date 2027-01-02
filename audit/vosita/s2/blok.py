# Laboratoriya namoyishining har bir blokida so'ralgan strelkalar tanlangan kamera kadriga sig'adimi (harakatning butun davrida).
#   python -m s2.blok <nom> [mavzu…]   (env PAR, OLCHAM, CHEGARA)      python -m s2.blok kor <nom>
ILDIZ=__import__('os').environ.get('F10_ILDIZ') or __import__('os').path.abspath(__file__+'/../../../..').replace('\\','/')   # loyiha papkasi
VOSITA=__import__('os').path.abspath(__file__+'/../..').replace('\\','/')
import asyncio,json,os,sys,time
import server,bt
from playwright.async_api import async_playwright
R=ILDIZ
KOD=r"""async()=>{const O=[],L=window.F10_L||window.F10L,F=F10LAB,S=F.S;S.toxta=true;const q0={...L.q};let q={...q0},so=[],kam='umumiy';
 for(const[i,d]of L.demo.entries())for(const[j,b]of d.b.entries()){Object.assign(q,b.q??{});if(b.k)kam=b.k;if(b.o)so=b.o;F.qoy({...q});if(b.k)S.kamera(b.k,true);if(b.o)S.korsat(b.o,false);
  if(S.tw){S.cam.position.copy(S.tw.b);S.ctl.target.copy(S.tw.d);S.tw=null;S.ctl.update()}
  const T=S.tj.vaqt?S.tj.vaqt(S.q):0,OL=so.map(x=>x.replace('?','')),tq=[];let nan=0,ch=new Set,BOR=new Set;
  for(const u of(T?[0,.2,.35,.6,1]:[0])){S.tt=T*u;S.kir=true;S.nk='';S.t=1;S.ko=1;S.chiz();S.cam.updateMatrixWorld(true);const h=S.Q.holat(S.q,1);for(const x of[...h.oq,...h.yoy])BOR.add(x.k);
   for(const a of h.oq)if(OL.includes(a.k)&&a.a.distanceTo(a.b)>1e-6){const z=[a.a,a.b].flatMap(v=>{const p=v.clone().project(S.cam);return[+p.x.toFixed(2),+p.y.toFixed(2)]});if(!z.every(Number.isFinite))nan++;ch.add(a.k);if(Math.max(...z.map(Math.abs))>1)tq.push([a.k,u,...z])}}
  const n=S.cam.position,b0=(S.Q.kam[kam]??S.Q.kam.umumiy)(S.q);O.push({i,j,kam,so:OL,tq,nan,yoq:OL.filter(x=>!BOR.has(x)),bosh:OL.filter(x=>!ch.has(x)),uz:+(n.distanceTo(S.ctl.target)/b0[0].distanceTo(b0[1])).toFixed(3),y:+n.y.toFixed(3),y0:+b0[0].y.toFixed(3)})}
 return O}"""
async def main(nom,TT):
    srv,port=server.start(R); fl=f's2/natija/blok-{nom}.jsonl'; Z=set(); t0=time.time()
    if os.path.exists(fl): Z={json.loads(x)['t'] for x in open(fl,encoding='utf-8')}
    async with async_playwright() as pw:
        br=await bt.launch(pw); sm=asyncio.Semaphore(int(os.environ.get('PAR','4')))
        async def ish(t):
            async with sm:
                if time.time()-t0>float(os.environ.get('CHEGARA','100')): return
                c=await bt.ctx(br,*map(int,os.environ.get('OLCHAM','1366x768').split('x'))); p=await c.new_page(); log=[]; p.on('pageerror',lambda e: log.append(str(e)[:200])); p.on('console',lambda m: log.append(m.text[:200]) if m.type=='error' else None)
                if os.environ.get('ESKI'): await p.route('**/js/lab4.js*',lambda q: q.fulfill(path=os.environ['ESKI'],content_type='text/javascript; charset=utf-8'))
                try:
                    await p.goto(f'http://127.0.0.1:{port}/10-Fizika/lab-{t}.html',wait_until='load',timeout=60000); await p.wait_for_function("window.F10LAB&&F10LAB.S&&F10LAB.S.sc",timeout=60000); r={'t':t,'B':await p.evaluate(KOD)}
                except Exception as e: r={'t':t,'XATO':repr(e)[:400]}
                r['log']=log; await c.close(); open(fl,'a',encoding='utf-8').write(json.dumps(r,ensure_ascii=False)+'\n')
        await asyncio.gather(*[ish(t) for t in TT if t not in Z]); await br.close()
    print(nom,sum(1 for _ in open(fl,encoding='utf-8')),round(time.time()-t0))
def kor(nom):
    R_=[json.loads(x) for x in open(f's2/natija/blok-{nom}.jsonl',encoding='utf-8')]; n=so=0; K=[]; Y=[]; L=[]; U=[]
    for r in R_:
        if r.get('XATO') or r['log']: L.append((r['t'],r.get('XATO'),r['log'][:2]))
        for b in r.get('B',[]):
            n+=1; so+=bool(b['so'])
            if b['tq']: K.append((r['t'],b['i']+1,b['j']+1,b['kam'],b['tq'][:4]))
            if b['yoq'] or b['nan']: Y.append((r['t'],b['i']+1,b['j']+1,b['yoq'],b['nan']))
            if b['uz']>1.001: U.append((r['t'],b['i']+1,b['j']+1,b['kam'],b['uz'],b['y0'],b['y']))
    print(len(R_),'lab',n,'blok, strelkali',so,'| strelka kadrdan tashqari:',len(K),'blok',len({k[0] for k in K}),'lab | kaliti yo‘q/NaN:',len(Y),'| kamera surilgan:',len(U),'blok',len({u[0] for u in U}),'lab | xato',len(L))
    for a,X in(('kadr',K),('kalit',Y),('surilgan',U),('log',L)):
        for x in X[:int(os.environ.get('N','40'))]: print('  ',a,x)
if __name__=='__main__':
    a=sys.argv[1:]
    if a[0]=='kor': kor(a[1])
    else:
        from s2.ovoz_farq import T
        asyncio.run(main(a[0],[t for t in(a[1:] or T[1:])]))
