# Bayon va mashq sahifalaridagi javob maydonlari + testlar, 51 mavzu x 3 til.  python -m s2.dars <mavzu|mashq> [nom] [mavzular...]
ILDIZ=__import__('os').environ.get('F10_ILDIZ') or __import__('os').path.abspath(__file__+'/../../../..').replace('\\','/')   # loyiha papkasi
VOSITA=__import__('os').path.abspath(__file__+'/../..').replace('\\','/')
import sys,json,re
from bt import *
from s2.tuz import T,PRE
JS=r"""async(l)=>{const w=ms=>new Promise(r=>setTimeout(r,ms)),O=[];const eb=window.F7?window.F7.eb:(u=>u);
for(const s of document.querySelectorAll('[data-ans]')){const A=JSON.parse(s.dataset.ans),row=s.querySelector('.ans-row');if(!row){O.push({javob:A,maydon:-1});continue}const I=[...row.querySelectorAll('input[type=text]')],b=row.querySelector('[data-check-ans]'),f=s.querySelector('.fbk');
 const son=v=>l==='en'?String(v):String(v).replace('.',',');
 const T=async v=>{I.forEach((i,k)=>{i.value=v[k]??''});b.click();await w(0);return [f.hidden?null:f.className.replace('fbk','').trim(),f.textContent.trim().slice(0,160)]};
 const bl=u=>u?(u==='°'||u==='%'?u:' '+eb(u)):'',boshqa=u=>['kg','kun'][+(window.F7.sameDim?0:(u==='kg'||u==='g'||u==='mg'||u==='t'))]||'kg';
 const uu=window.F7&&A.map(([v,u])=>u?!!window.F7.parseUnit(u):true);
 O.push({javob:A,sahifa_birlik:A.map(([v,u])=>eb(u)),placeholder:I.map(i=>i.placeholder),maydon:I.length,birlik_bor:uu,bosh:await T(A.map(()=>'')),togri:await T(A.map(([v,u])=>son(v)+bl(u))),xato:await T(A.map(([v,u])=>son(+(v*3+7).toPrecision(4))+bl(u))),
  birliksiz:A.some(a=>a[1]&&a[1]!=='%')?await T(A.map(([v])=>son(v))):null,boshqa:A[0][1]?await T(A.map(([v,u])=>son(v)+' '+eb(/^(kg|g|mg|t)$/.test(u)?'s':'kg'))):null})}
const Q=[];for(const z of document.querySelectorAll('.quiz')){const qs=[...z.querySelectorAll('.q')],R=()=>z.querySelector('.quiz-result')?.textContent.trim()??'';const c=z.querySelector('[data-check]'),r=z.querySelector('[data-reset-quiz]');
 c.click();await w(5);const b0=R(),iz0=qs.filter(q=>[...q.querySelectorAll('.fb')].some(e=>e.getClientRects().length)).length;r?.click();await w(5);
 const bos=async d=>{qs.forEach(q=>{const v=[...q.querySelectorAll('input')],a=+q.dataset.a;v[d?(a+1)%v.length:a].click()});c.click();await w(5)};await bos(0);const t=R(),har=qs.map(q=>q.classList.contains('right')?1:0),ok=qs.filter(q=>q.classList.contains('right')).length;r?.click();await w(5);const rs=qs.every(q=>!q.querySelector('input:checked'));await bos(1);const x=R(),hx=qs.map(q=>q.classList.contains('right')?1:0),nok=qs.filter(q=>q.classList.contains('right')).length,iz=qs.filter(q=>[...q.querySelectorAll('.fb')].some(e=>e.getClientRects().length)).length;
 const harf=qs.filter(q=>{const v=[...q.querySelectorAll('label')],a=+q.dataset.a,m=(q.querySelector('.fb b')?.textContent||'').trim();return m!==('ABCDE'[a])}).length;
 Q.push({tid:z.dataset.tid,savol:qs.length,bosh:b0,bosh_izoh:iz0,togri:ok,natija:t,qayta:rs,xatoda:x,xatoda_togri:nok,izoh_korindi:iz,harf_farq:harf,har,hx,variant:[...new Set(qs.map(q=>q.querySelectorAll('input[type=radio]').length))]})}
return {O,Q}}"""
async def bir(br,port,pg,l,t):
    t0=time.time(); c=await ctx(br); p=await c.new_page(); log=watch(p)
    try:
        await p.goto(f'http://localhost:{port}/10-Fizika/{PRE[l]}{pg}-{t}.html',wait_until='load',timeout=45000); a=time.time()-t0; await p.wait_for_timeout(350); r=await p.evaluate(JS,l); r['vaqt']=[round(a,1),round(time.time()-t0-a,1)]
    finally: await c.close()
    log['console']=[x for x in log['console'] if 'ERR_FAILED' not in x]; return pg,l,t,r,{k:v for k,v in log.items() if v}
async def main(pg,nom,TT):
    s,port=server.start(os.environ.get('ILDIZ') or ROOT)
    async with async_playwright() as pw:
        br=await pw.chromium.launch(channel='msedge',headless=True,args=['--blink-settings=imagesEnabled=false']); R=await gather(6,[bir(br,port,pg,l,t) for t in TT for l in PRE]); v=br.version; await br.close()
    Z=[]; ajr=0
    for r in R:
        if isinstance(r,BaseException): print('!!',repr(r)[:300]); ajr+=1; continue
        pg,l,t,d,log=r; Z.append({'sahifa':pg,'til':l,'mavzu':t,**d,'log':log})
        if log: print(t,l,'LOG',json.dumps(log,ensure_ascii=False)[:300])
        for i,o in enumerate(d['O']):
            if o['maydon']<0: print(t,l,i,'maydonsiz',o['javob']); continue
            k=[]
            if o['togri'][0]!='ok': k.append(('togri',o['togri']))
            if o['bosh'][0]!='no': k.append(('bosh',o['bosh']))
            if o['xato'][0]!='no': k.append(('xato',o['xato']))
            if o['birliksiz'] and o['birliksiz'][0]!='no': k.append(('birliksiz',o['birliksiz']))
            if o['boshqa'] and o['boshqa'][0]!='no': k.append(('boshqa',o['boshqa']))
            if o['birlik_bor'] and not all(o['birlik_bor']): k.append(('birlik jadvalda yo‘q',o['javob']))
            for x in k: print(t,l,i,o['javob'],*x)
        for q in d['Q']:
            if q['togri']!=q['savol'] or q['xatoda_togri'] or not q['qayta'] or q['izoh_korindi']!=q['savol'] or q['harf_farq'] or len(q['variant'])!=1: print(t,l,'TEST',q)
    print('vaqt eng katta',sorted(((z['vaqt'],z['mavzu'],z['til']) for z in Z),key=lambda x:-sum(x[0]))[:5])
    n=sum(len(z['O']) for z in Z); m=sum(q['savol'] for z in Z for q in z['Q'])
    print(pg,'sahifa',len(Z),'xato',ajr,'javob maydoni',n,'test savoli',m,'brauzer',v)
    json.dump({'brauzer':v,'Z':Z},open(f's2/natija/dars-{pg}-{nom}.json','w',encoding='utf-8'),ensure_ascii=False)
if __name__=='__main__': asyncio.run(main(sys.argv[1],sys.argv[2] if len(sys.argv)>2 else 'a',sys.argv[3:] or T))
