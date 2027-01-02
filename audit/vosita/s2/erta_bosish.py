# Laboratoriya: 3D sahna hali yuklanayotganda (eng birinchi imkon bo'lganda) tugma bosilsa: namoyish uzilmasligi, belgilangan gap ovozga mos bo'lishi, tanlangan rejim saqlanishi kerak.
# python -m s2.erta_bosish <nom> [til…] [mavzu…]   PAR, KECH (3D model fayllari necha soniya kechiksin)
ILDIZ=__import__('os').environ.get('F10_ILDIZ') or __import__('os').path.abspath(__file__+'/../../../..').replace('\\','/')   # loyiha papkasi
VOSITA=__import__('os').path.abspath(__file__+'/../..').replace('\\','/')
import asyncio,json,os,re,sys,time
from umumiy import *
from s2.ovoz_farq import T
KECH=float(os.environ.get('KECH','2.5'))
# haqiqiy sichqoncha bosishi: brauzer ovozni faqat foydalanuvchi bosgandan keyin boshlaydi, skript orqali e.click() bunga kirmaydi
BOS="(()=>{const q=%s;document.addEventListener('click',e=>{if(e.target.closest?.(q))window.__erta??=[document.querySelector('#yuk').hidden,Math.round(performance.now()),e.isTrusted]},true)})()"
async def bir(br,port,t,l):
    t0=time.time(); R={}
    async def och(sel):
        c=await ctx(br); await c.add_init_script(BOS%json.dumps(sel)); await c.add_init_script("(()=>{const f=window.fetch;window.fetch=(u,...a)=>String(u).startsWith('blob:')?new Promise(r=>setTimeout(r,%d)).then(()=>f(u,...a)):f(u,...a)})()"%(KECH*1000));      # 1.1 modeli blob manzildan, boshqalarida muhit fayli tarmoqdan keladi
        p=await c.new_page(); log=watch(p); M=[]
        async def k(q): M.append(re.search(r'[^/]+$',q.request.url.split('?')[0])[0]); await asyncio.sleep(KECH); await q.continue_()
        await p.route(re.compile(r'\.(glb|gltf|bin)(\?|$)|/js/m-\w+\.js'),k);
        if os.environ.get('ESKI'): await p.route(re.compile(r'/js/(lab4|lab)\.js'),lambda q:q.fulfill(path=os.environ['ESKI']+re.search(r'/js/(\w+\.js)',q.request.url)[1],content_type='text/javascript'))
        await p.goto(url(port,l,f'lab-{t}'),wait_until='commit'); return c,p,log,M
    JOY="""()=>{const n=+document.querySelector('#d-n').textContent.split(' / ')[0]-1,j=[...document.querySelectorAll('#d-matn span')].findIndex(e=>e.className==='hozir'),m=__media.map(m=>m.el).find(e=>!e.paused);let a=null;if(m){const ich=(e,q)=>e&&e===F10_OVOZ.find(x=>x.t[q])&&m.currentTime>=e.t[q][0]-.05&&m.currentTime<=e.t[q][0]+e.t[q][1]+.05,nom=q=>q.replace(/^lab[\\d.]*-/,''),H=F10_OVOZ.flatMap(e=>Object.keys(e.t).filter(q=>/^lab/.test(q)).map(q=>[e,q]));for(const [e,q] of H)if(nom(q)===n+'-'+j&&ich(e,q))a=nom(q);if(a===null)for(const [e,q] of H)if(ich(e,q))a??=nom(q)}return {korsatilgan:n+'-'+j,ovoz:a,tugma:document.querySelector('#d-play').textContent.trim(),yuk:document.querySelector('#yuk').hidden,oq:window.F10LAB?.S?.sc?[[...F10LAB.S.oq].sort().join(),F10LAB.oqlar().map(x=>x.replace('?','')).sort().join()]:null,kam:window.F10LAB?.S?.sc?[F10LAB.S.kn,document.querySelector('[data-kam][aria-pressed=true]')?.dataset.kam]:null,demo:!document.querySelector('#demo').hidden,ozim:!document.querySelector('#ozim').hidden}}"""
    for nom,sel in(('namoyish','#d-play'),('o‘zim rejimi','[data-rejim=ozim]')):
        c,p,log,M=await och(sel)
        try:
            await p.wait_for_function("q=>{const b=document.querySelector(q);return !!(b&&b.onclick)}",arg=sel,timeout=30000,polling=20); await p.click(sel,timeout=30000); e=await p.evaluate('__erta'); Z=[]
            if sel=='#d-play' and t=='1-1':      # birinchi gapning oxiriga o'tkaziladi: sahna ikkinchi gap o'qilayotganda yuklanib bo'ladi
                await p.evaluate("async()=>{const w=ms=>new Promise(r=>setTimeout(r,ms));for(let i=0;i<300;i++){const m=__media.map(m=>m.el).find(e=>!e.paused);if(m&&m.currentTime>0){for(const e of F10_OVOZ)for(const q in e.t)if(q==='lab-0-0'||/^lab1\\.1-0-0$/.test(q))m.currentTime=e.t[q][0]+e.t[q][1]-.25;return}await w(20)}}")
            await p.wait_for_function("document.querySelector('#yuk').hidden",timeout=60000); tay=await p.evaluate('Math.round(performance.now())')
            for ms in (500,1300): await p.wait_for_timeout(ms); Z.append(await p.evaluate(JOY))
            k=log['pageerror']+log['console']; mos=all((z['oq'] is None or z['oq'][0]==z['oq'][1]) and (z['kam'] is None or z['kam'][0]==z['kam'][1]) for z in Z)
            if sel=='#d-play': ok=all(z['ovoz'] in(None,z['korsatilgan']) for z in Z) and any(z['ovoz'] for z in Z) and Z[0]['tugma'].startswith('❚❚') and mos and not k
            else: ok=all(z['ozim'] and not z['demo'] for z in Z) and mos and not k
            R[nom]=[ok and e[2],{'sahna_tayyor_edi':e[0],'bosildi_ms':e[1],'tayyor_ms':tay,'model':sorted(set(M))+(['blob'] if t=='1-1' else [])},Z,k[:2]]
        except Exception as x: R[nom]=[False,repr(x)[:250]]
        await c.close()
    return {'mavzu':t,'til':l,'R':R,'xato':[x for x,y in R.items() if not y[0]],'s':round(time.time()-t0,1)}
async def main(nom,LL,TT):
    f=f's2/natija/erta-bosish-{nom}.jsonl'; bor={(o['mavzu'],o['til']) for o in map(json.loads,open(f,encoding='utf-8'))} if os.path.exists(f) else set()
    J=[(t,l) for t in TT for l in LL if (t,l) not in bor]; s,port=server.start(ROOT); t0=time.time()
    async with async_playwright() as pw:
        br=await launch(pw); sem=asyncio.Semaphore(int(os.environ.get('PAR','3')))
        async def ish(j):
            async with sem: r=await bir(br,port,*j); open(f,'a',encoding='utf-8').write(json.dumps(r,ensure_ascii=False)+'\n')
        await asyncio.gather(*[ish(j) for j in J]); await br.close()
    O=[json.loads(x) for x in open(f,encoding='utf-8')]; print('sahifa',len(O),'xato',sum(len(o['xato']) for o in O),'o‘rtacha s',round(sum(o['s'] for o in O)/max(1,len(O)),1),round(time.time()-t0),'s')
    V=[(o['mavzu'],o['til'],v[1]) for o in O for v in o['R'].values() if isinstance(v[1],dict)]; print('sahnadan oldin bosilgan',sum(not v[2]['sahna_tayyor_edi'] for v in V),'| modelsiz (sahna tugma bilan birga tayyor)',sum(v[2]['sahna_tayyor_edi'] and not v[2]['model'] for v in V),'| kech qolgan',[v[:2] for v in V if v[2]['sahna_tayyor_edi'] and v[2]['model']])
    for o in [o for o in O if o['xato']][:12]: print(' ',o['mavzu'],o['til'],json.dumps({k:o['R'][k] for k in o['xato']},ensure_ascii=False)[:900])
if __name__=='__main__':
    a=sys.argv[1:]; asyncio.run(main(a[0],[x for x in a[1:] if x in PRE] or list(PRE),[x for x in a[1:] if x in T] or T))
