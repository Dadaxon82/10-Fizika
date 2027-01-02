# Masala kartalarida shart qatori so'ragan strelkalar sahnada haqiqatan chiqadimi (F10-168).
#   python -m s2.qatoroq <nom> [eski] [mavzu…]      eski — tuzatishdan oldingi js/masala.js bilan
#   python -m s2.qatoroq kor <nom>
ILDIZ=__import__('os').environ.get('F10_ILDIZ') or __import__('os').path.abspath(__file__+'/../../../..').replace('\\','/')   # loyiha papkasi
VOSITA=__import__('os').path.abspath(__file__+'/../..').replace('\\','/')
import asyncio,json,os,sys,time
import server,bt
from playwright.async_api import async_playwright
R=ILDIZ; ESKI=(VOSITA+'/s2/dalil/parametr-oldin/masala.js')
KOD=r"""async()=>{const O=[];for(const k of F10M.K){const r={id:k.p.id,t:k.p.sahna.t,Q:[]};O.push(r);if(!await k.och()){r.xato='ochilmadi';continue}const S=F10M.S;S.toxta=true;
 const T=S.tj?(S.tj.vaqt?S.tj.vaqt(S.q):0):0;
 for(const[n,l]of k.p.shart.entries()){const so=l[1].oq??[];const ch=new Set,yo=new Set;let nan=0,ms=0;const tq=[],yq=[],BOR=new Set;S.kamera(l[1].k||'umumiy',true);const H=S.host.getBoundingClientRect(),OL=so.flatMap(x=>x.replace('?','').split(','));
  for(const u of(S.tj?[0,.35,1]:[1])){S.tt=T*u;const t0=performance.now();S.korsat(so,false);ms=Math.max(ms,performance.now()-t0);S.ko=1;S.t=1;S.kir=true;S.nk='';S.chiz();
   for(const s of S.S){if(s.g.visible)ch.add(s.el.textContent);const p=s.g.position;if(![p.x,p.y,p.z].every(Number.isFinite))nan++}
   for(const y of S.Y)yo.add(y.el.textContent);
   S.cam.updateMatrixWorld(true);{const h=S.Q.holat(S.q,1);for(const x of[...h.oq,...h.yoy])BOR.add(x.k)}for(const a of S.Q.holat(S.q,1).oq)if(OL.includes(a.k)&&a.a.distanceTo(a.b)>1e-6){const z=[a.a,a.b].flatMap(v=>{const p=v.clone().project(S.cam);return[+p.x.toFixed(2),+p.y.toFixed(2)]});if(Math.max(...z.map(Math.abs))>1)tq.push([a.k,u,...z])}
   for(const s of S.S)if(s.g.visible){const b=s.el.getBoundingClientRect();if(b.width&&(b.left<H.left-2||b.right>H.right+2||b.top<H.top-2||b.bottom>H.bottom+2))yq.push([s.el.textContent,u,Math.round(Math.max(H.left-b.left,b.right-H.right)),Math.round(Math.max(H.top-b.top,b.bottom-H.bottom))])}}
  const bor=[...BOR],ol=so.flatMap(x=>x.replace('?','').split(','));
  r.Q.push({n,so,yoq:ol.filter(x=>!bor.includes(x)),chiq:[...ch],yoy:[...yo],nan,ms:+ms.toFixed(1),kam:l[1].k||'umumiy',tq,yq})}}
 return O}"""
async def main(nom,eski,TT):
    srv,port=server.start(R); fl=f's2/natija/qatoroq-{nom}.jsonl'; Z=set(); t0=time.time()
    if os.path.exists(fl): Z={json.loads(x)['s'] for x in open(fl,encoding='utf-8')}
    async with async_playwright() as pw:
        br=await bt.launch(pw); sm=asyncio.Semaphore(int(os.environ.get('PAR','4')))
        async def ish(s):
            async with sm:
                if time.time()-t0>float(os.environ.get('CHEGARA','100')): return
                c=await bt.ctx(br,*map(int,os.environ.get('OLCHAM','1366x768').split('x'))); p=await c.new_page(); log=[]; p.on('pageerror',lambda e: log.append(str(e)[:200])); p.on('console',lambda m: log.append(m.text[:200]) if m.type=='error' else None)
                if eski: await p.route('**/js/masala.js*',lambda q: q.fulfill(path=ESKI,content_type='text/javascript; charset=utf-8'))
                try:
                    await p.goto(f'http://127.0.0.1:{port}/10-Fizika/{s}.html',wait_until='load',timeout=60000); await p.wait_for_function("window.F10M&&F10M.K&&F10M.K.length",timeout=60000); r={'s':s,'K':await p.evaluate(KOD)}
                except Exception as e: r={'s':s,'XATO':repr(e)[:400]}
                r['log']=log; await c.close(); open(fl,'a',encoding='utf-8').write(json.dumps(r,ensure_ascii=False)+'\n')
        await asyncio.gather(*[ish(s) for s in TT if s not in Z]); await br.close()
    print(nom,sum(1 for _ in open(fl,encoding='utf-8')),round(time.time()-t0))
def kor(nom):
    R_=[json.loads(x) for x in open(f's2/natija/qatoroq-{nom}.jsonl',encoding='utf-8')]; q=k=so=0; yoq=[];bosh=[];log=[]
    for r in R_:
        if r.get('XATO') or r['log']: log.append((r['s'],r.get('XATO'),r['log'][:2]))
        for c in r.get('K',[]):
            k+=1
            if c.get('xato'): log.append((c['id'],c['xato']))
            for x in c['Q']:
                q+=1; so+=bool(x['so'])
                if x['yoq']: yoq.append((c['id'],c['t'],x['n'],x['so'],x['yoq']))
                if x['so'] and not x['chiq'] and not x['yoy']: bosh.append((c['id'],c['t'],x['n'],x['so']))
                if x['nan']: log.append((c['id'],'NaN',x['nan']))
    print(len(R_),'sahifa',k,'karta',q,'qator, strelka so‘ralgan',so,'| sahnada yo‘q kalit:',len(yoq),'| strelka so‘ralgan, hech narsa chiqmagan:',len(bosh),'karta',len({b[0] for b in bosh}),'| xato',len(log))
    TQ=[(c['id'],c['t'],x['n'],x['kam'],x['tq']) for r in R_ for c in r.get('K',[]) for x in c['Q'] if x.get('tq')]; YQ=[(c['id'],c['t'],x['n'],x['kam'],x['yq']) for r in R_ for c in r.get('K',[]) for x in c['Q'] if x.get('yq')]
    print('strelka uchi kadrdan tashqari:',len(TQ),'qator',len({x[0] for x in TQ}),'karta | yorlig‘i chetdan chiqqan:',len(YQ),'qator',len({x[0] for x in YQ}),'karta')
    J=sorted(((x.get('ms') or 0,c['id'],c['t']) for r in R_ for c in r.get('K',[]) for x in c['Q'] if x['so']),reverse=True); print('korsat() vaqti, ms: eng ko‘pi',J[:3],'| o‘rtacha',round(sum(j[0] for j in J)/max(1,len(J)),2))
    for x in TQ[:int(os.environ.get('N','60'))]: print('  kadr:',x)
    for x in YQ[:int(os.environ.get('N','60'))]: print('  yorliq:',x)
    for x in yoq: print('  yo‘q:',x)
    for x in bosh: print('  bo‘sh:',x)
    for x in log: print('  log:',x)
if __name__=='__main__':
    a=sys.argv[1:]
    if a[0]=='kor': kor(a[1])
    else:
        e='eski' in a; M=[x for x in a[1:] if x!='eski']
        from s2.ovoz_farq import T
        TT=[f'{s}-{t}' for t in T for s in('mashq','masala') if not M or t in M]
        asyncio.run(main(a[0],e,TT))
