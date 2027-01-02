# Mashq/masala sahifalaridagi har ovoz kaliti: qaysi fayldan, qaysi joydan boshlanadi; qayta yozilganlar ovoz/q dan yangrashi kerak.  python -m s2.qsinov <nom> [til…] [mavzu…]   HAMMA=1 -> barcha kalitlar
ILDIZ=__import__('os').environ.get('F10_ILDIZ') or __import__('os').path.abspath(__file__+'/../../../..').replace('\\','/')   # loyiha papkasi
VOSITA=__import__('os').path.abspath(__file__+'/../..').replace('\\','/')
import os,sys,json,asyncio,time
from umumiy import *
from s2.ovoz_farq import T
JS=r"""async hamma=>{const w=ms=>new Promise(r=>setTimeout(r,ms)),O={jami:0,q:0,yangradi:0,xato:[]},M=F10M.ovoz,F=[];const of=window.fetch;window.fetch=function(u){F.push(String(u));return of.apply(this,arguments)};
 const Q=F10_OVOZ.filter(e=>!e.tur&&/ovoz\/q\//.test(e.src)),id=new Set(F10M.K.map(k=>k.p.id));const K=[];
 for(const e of(hamma?F10_OVOZ.filter(e=>!e.tur):Q))for(const k in e.t){const m=k.match(/^(?:x-)?((?:T\d_\d)?[MP]\d\d)/);if(m?id.has(m[1]):k.startsWith('x-'))if(!K.includes(k))K.push(k)}
 for(const k of K){O.jami++;const b=F10_OVOZ.find(e=>e.t[k]),inq=Q.some(e=>e.t[k]);if(inq){O.q++;if(!/ovoz\/q\//.test(b.src)){O.xato.push([k,'eski yozuv',b.src]);continue}}
  const[t,d]=b.t[k];M.ayt([{k,t:'x'}]);let ok=false;const t0=performance.now();while(performance.now()-t0<8000){if(M.dvigatel!=='mp3'&&M.faol&&performance.now()-t0>300){break}if(M.dvigatel==='mp3'&&M.vaqt>=t+.05&&M.vaqt<t+d+.1){ok=true;break}await w(10)}
  if(ok)O.yangradi++;else O.xato.push([k,'yangramadi',M.dvigatel,M.vaqt,t,d]);M.toxta()}
 window.fetch=of;O.kalit=K;O.fayl=[...new Set(F)].filter(u=>/mp3/.test(u));return O}"""
async def one(br,port,t,pg,l):
    c=await ctx(br); p=await c.new_page(); p.set_default_timeout(200000); log=watch(p); r={'mavzu':t,'sahifa':pg,'til':l}; t0=time.time()
    try: await p.goto(url(port,l,f'{pg}-{t}'),wait_until='load'); await p.wait_for_function('window.F10M'); await p.mouse.click(5,300); r.update(await p.evaluate(JS,bool(os.environ.get('HAMMA'))))
    except Exception as e: r['xato']=[['SINOV',repr(e)[:300]]]
    k=log['console']+log['pageerror']+log['bad']
    if k: r['xato'].append(['konsol',k[:3]])
    r['s']=round(time.time()-t0,1); await c.close(); return r
async def main(nom,LL,TT):
    f=f's2/natija/qov-{nom}.jsonl'; bor=set()
    if os.path.exists(f): bor={(o['mavzu'],o['sahifa'],o['til']) for o in map(json.loads,open(f,encoding='utf-8'))}
    J=[(t,pg,l) for t in TT for pg in('mashq','masala') for l in LL if (t,pg,l) not in bor and (os.environ.get('HAMMA') or 'ovoz/q/' in open(f'{ROOT}/{PRE[l]}{pg}-{t}.html',encoding='utf-8').read())]; a,b=map(int,os.environ.get('QISM','0/1').split('/')); J=J[a::b]; s,port=server.start(ROOT); t0=time.time(); ch=float(os.environ.get('CHEGARA','540')); q=[0]
    async with async_playwright() as pw:
        br=await pw.chromium.launch(channel='msedge',headless=True,args=['--autoplay-policy=no-user-gesture-required']); sem=asyncio.Semaphore(int(os.environ.get('PAR','3')))
        async def ish(j):
            async with sem:
                if time.time()-t0>ch: q[0]+=1; return
                r=await one(br,port,*j); open(f,'a',encoding='utf-8').write(json.dumps(r,ensure_ascii=False)+'\n')
        await asyncio.gather(*[ish(j) for j in J]); await br.close()
    print('qism',a,'navbatda',len(J),'qolgan',q[0],round(time.time()-t0),'s')
def tahlil(nom):
    O=[json.loads(x) for x in open(f's2/natija/qov-{nom}.jsonl',encoding='utf-8')]; g=lambda k:sum(o.get(k,0) for o in O); y=[(o['mavzu'],o['sahifa'],o['til'],x) for o in O for x in o['xato']]
    print('sahifa',len(O),'kalit',g('jami'),'shundan ovoz/q',g('q'),'yangradi',g('yangradi'),'xato',len(y),'eng uzun',max(o['s'] for o in O),'s'); [print('  ',str(x)[:260]) for x in y[:15]]
if __name__=='__main__':
    a=sys.argv[1:]
    if a[0]=='tahlil': tahlil(a[1])
    else: asyncio.run(main(a[0],[x for x in a[1:] if x in PRE] or list(PRE),[x for x in a[1:] if x in T] or T))
