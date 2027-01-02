# RU/EN sahifalarda (statik + bosilgandan keyin chiqadigan) matnlar: o'zbekcha qoldiq, noto'g'ri harfli birlik, kasr belgisi.  python -m s2.tilskan <nom> [ru en uz] [mavzu…]   PAR, QISM
ILDIZ=__import__('os').environ.get('F10_ILDIZ') or __import__('os').path.abspath(__file__+'/../../../..').replace('\\','/')   # loyiha papkasi
VOSITA=__import__('os').path.abspath(__file__+'/../..').replace('\\','/')
import os,sys,json,asyncio,time,re,glob,collections
from umumiy import *
from s2.ovoz_farq import T
SK="""()=>{const S=[];const t=document.createTreeWalker(document.body,NodeFilter.SHOW_TEXT);while(t.nextNode()){const n=t.currentNode,p=n.parentElement;if(!p||p.closest('script,style,.katex-mathml,textarea,.lang-switch,[hreflang]'))continue;const x=n.textContent.replace(/\\s+/g,' ').trim();if(x)S.push(x)}for(const e of document.querySelectorAll('[aria-label],[title],[placeholder],[aria-valuetext],[alt]'))for(const k of['aria-label','title','placeholder','aria-valuetext','alt']){const v=e.getAttribute(k);if(v&&!e.closest('.lang-switch,[hreflang]'))S.push('@'+k+' '+v)}return S}"""
MAVZU=r"""async(l)=>{const w=ms=>new Promise(r=>setTimeout(r,ms)),S=(e,v)=>{e.value=v;e.dispatchEvent(new Event('input',{bubbles:true}));e.dispatchEvent(new Event('change',{bubbles:true}))},D=[];const yig=()=>{D.push(...SKAN())};
 document.querySelectorAll('details').forEach(d=>d.open=true);yig();
 for(const v of['','abc','5','5 kg','-3 m/s','7,5 kPa','1e3 N']){for(const s of document.querySelectorAll('.sub')){const I=s.querySelectorAll('input[type=text],textarea');if(!I.length)continue;I.forEach(i=>S(i,v));s.querySelectorAll('button').forEach(b=>{if(!/reset|tozala/i.test(b.className+(b.dataset.b||'')))b.click()})}await w(20);yig()}
 for(const s of document.querySelectorAll('[data-ans]')){const A=JSON.parse(s.dataset.ans),I=[...s.querySelectorAll('.ans-row input[type=text]')];I.forEach((i,k)=>S(i,String(A[k][0]).replace('.',l==='en'?'.':',')+(A[k][1]?' '+(window.F7?F7.eb(A[k][1]):A[k][1]):'')));s.querySelector('[data-check-ans]')?.click()}await w(20);yig();
 for(const z of document.querySelectorAll('.quiz')){const c=z.querySelector('[data-check]'),r=z.querySelector('[data-reset-quiz]');c?.click();await w(5);yig();for(const d of[0,1]){r?.click();z.querySelectorAll('.q').forEach(q=>{const v=q.querySelectorAll('input'),a=+q.dataset.a;v[(a+d)%v.length]?.click()});c?.click();await w(5);yig()}}
 for(const b of document.querySelectorAll('button')){if(b.closest('.bayon,.site-header,.quiz,.sub')||b.dataset.b||/print|chop|theme|menu/i.test(b.outerHTML.slice(0,200))||!b.checkVisibility())continue;try{b.click()}catch{}await w(8)}yig();for(const e of document.querySelectorAll('input[type=range]')){S(e,e.max);await w(5)}yig();for(const e of document.querySelectorAll('textarea')){S(e,'test');}yig();
 document.querySelector('.voice-btn')?.click();await w(400);yig();document.querySelector('.bayon .main')?.click();await w(100);yig();document.querySelector('.bayon [data-b=yop]')?.click();return [...new Set(D)]}"""
MASHQ=r"""async(l)=>{const w=ms=>new Promise(r=>setTimeout(r,ms)),S=(e,v)=>{e.value=v;e.dispatchEvent(new Event('input',{bubbles:true}));e.dispatchEvent(new Event('change',{bubbles:true}))},D=[];const yig=()=>{D.push(...SKAN())};F10M.ovoz.ayt=async()=>{};
 document.querySelectorAll('details').forEach(d=>d.open=true);yig();
 const K=[...document.querySelectorAll('.mk')];const hammasi=f=>{for(const k of K)f(k)};
 hammasi(k=>k.querySelector('[data-o="ytek"],[data-o="tekshir"],button.primary')?.click());await w(40);yig();
 for(const v of['abc','5','3 kg','2,5 N']){hammasi(k=>{k.querySelectorAll('input[type=text],textarea').forEach(i=>S(i,v));k.querySelectorAll('input[type=radio]').forEach((i,n)=>{if(n%2)i.click()});k.querySelector('[data-o="ytek"],[data-o="tekshir"],button.primary')?.click()});await w(40);yig()}
 for(let i=0;i<4;i++){hammasi(k=>k.querySelector('[data-o="yordam"]')?.click());await w(20);yig()}
 hammasi(k=>k.querySelector('[data-o="toliq"]')?.click());await w(20);yig();hammasi(k=>k.querySelector('[data-o="yechim"]')?.click());await w(60);yig();hammasi(k=>k.querySelector('[data-o="ref"]')?.click());await w(20);yig();hammasi(k=>k.querySelector('[data-o="qayta"]')?.click());await w(40);yig();
 for(const z of document.querySelectorAll('.quiz')){const c=z.querySelector('[data-check]'),r=z.querySelector('[data-reset-quiz]');c?.click();await w(5);yig();for(const d of[0,1]){r?.click();z.querySelectorAll('.q').forEach(q=>{const v=q.querySelectorAll('input'),a=+q.dataset.a;v[(a+d)%v.length]?.click()});c?.click();await w(5);yig()}}
 for(const k of K.slice(0,2)){k.el;const q=F10M.K[K.indexOf(k)];try{await q.och();await w(200);yig()}catch{}}return [...new Set(D)]}"""
LAB=r"""async(l)=>{const w=ms=>new Promise(r=>setTimeout(r,ms)),D=[];const yig=()=>{D.push(...SKAN())},g=i=>document.getElementById(i),S=(e,v)=>{e.value=v;e.dispatchEvent(new Event('input',{bubbles:true}));e.dispatchEvent(new Event('change',{bubbles:true}))};await w(300);yig();
 g('d-play')?.click();await w(500);yig();for(let i=0;i<12;i++){g('d-key')?.click();await w(70);yig()}g('d-stop')?.click();await w(60);yig();
 for(const e of document.querySelectorAll('#sur input[type=range]')){S(e,e.min);await w(30);yig();S(e,e.max);await w(30);yig()}g('run')?.click();await w(100);yig();g('nol')?.click();await w(50);
 document.querySelector('.rejim [data-rejim=ozim],.rejim button:last-child')?.click();await w(200);yig();g('q-tek')?.click();await w(60);yig();document.querySelectorAll('#ozim input[type=text],#ozim input[inputmode]').forEach(i=>S(i,'1'));g('q-tek')?.click();await w(60);yig();
 for(const b of document.querySelectorAll('#ozim button')){if(/yukla|nusxa/.test(b.id))continue;b.click();await w(25)}yig();return [...new Set(D)]}"""
async def one(br,port,t,pg,l):
    c=await ctx(br); p=await c.new_page(); p.set_default_timeout(120000); log=watch(p); r={'mavzu':t,'sahifa':pg,'til':l,'matn':[]}; t0=time.time(); p.on('dialog',lambda d: asyncio.ensure_future(d.dismiss()))
    try:
        await p.goto(url(port,l,f'{pg}-{t}'),wait_until='load'); await p.wait_for_function({'mavzu':'window.F7','mashq':'window.F10M','masala':'window.F10M','lab':'window.F10LAB'}[pg],timeout=30000); await p.wait_for_timeout(200); await p.evaluate('()=>{window.SKAN='+SK+'}'); r['matn']=await p.evaluate({'mavzu':MAVZU,'lab':LAB}.get(pg,MASHQ),l)
    except Exception as e: r['xato']=repr(e)[:300]
    r['log']={k:v[:3] for k,v in log.items() if v and k!='failed'}; r['s']=round(time.time()-t0,1); await c.close(); return r
async def main(nom,LL,TT):
    f=f's2/natija/til-{nom}.jsonl'; bor=set()
    if os.path.exists(f): bor={(o['mavzu'],o['sahifa'],o['til']) for o in map(json.loads,open(f,encoding='utf-8'))}
    TU=os.environ.get('TUR','mavzu,mashq,masala,lab').split(','); J=[(t,pg,l) for t in TT for pg in TU for l in LL if (t,pg,l) not in bor]; a,b=map(int,os.environ.get('QISM','0/1').split('/')); J=J[a::b]; s,port=server.start(ROOT); t0=time.time(); ch=float(os.environ.get('CHEGARA','540')); q=[0]
    async with async_playwright() as pw:
        br=await launch(pw); sem=asyncio.Semaphore(int(os.environ.get('PAR','3')))
        async def ish(j):
            async with sem:
                if time.time()-t0>ch: q[0]+=1; return
                r=await one(br,port,*j); open(f,'a',encoding='utf-8').write(json.dumps(r,ensure_ascii=False)+'\n')
        await asyncio.gather(*[ish(j) for j in J]); await br.close()
    print('qism',a,'navbatda',len(J),'qolgan',q[0],round(time.time()-t0),'s')
def tahlil(nom):
    O=[json.loads(x) for x in open(f's2/natija/til-{nom}.jsonl',encoding='utf-8')]; W=lambda s:re.findall(r"[^\W\d_]+(?:[‘’'][^\W\d_]+)*",s)
    LUG={'uz':collections.Counter(),'ru':collections.Counter(),'en':collections.Counter()}   # lug'at: sahifalarning tarjima qilingan statik matnidan
    from bs4 import BeautifulSoup
    for l,pr in PRE.items():
        for t in T[::3]:
            for pg in('mavzu','mashq','masala'):
                so=BeautifulSoup(open(f'{ROOT}/{pr}{pg}-{t}.html',encoding='utf-8').read(),'lxml'); [x.decompose() for x in so(['script','style'])]; LUG[l].update(w.lower() for w in W(so.get_text(' ')))
    J=collections.defaultdict(set); n=0
    for o in O:
        l=o['til']
        for x in o['matn']:
            n+=1; b=[]
            if '\\' in x: continue
            ws=[w.lower() for w in W(x)]
            if l!='uz':
                uz=[w for w in ws if len(w)>=3 and re.fullmatch(r"[a-z‘’']+",w) and LUG['uz'][w] and not LUG[l][w]]
                if uz or re.search(r"[OoGg]‘",x): b.append('UZ:'+','.join(uz[:4]))
            if l!='ru' and re.search(r'[А-Яа-яЁё]',x): b.append('KIR')
            if l=='ru' and re.search(r'\d\s?(N|kN|MN|kg|g|cm|km|mm|m|s|h|J|kJ|W|kW|Pa|kPa|V|kV|A|mA|K|Hz|l|mol)(?![A-Za-zА-Яа-я²³/·=])',x): b.append('birlik')
            if l=='en' and re.search(r'(?<![\d,])\d+,\d{1,2}(?!\d)|(?<![\d,])0,\d',x): b.append('vergul')
            if l in('ru','uz') and re.search(r'(?<![\d.])\d+\.\d+(?![\d.])',x) and not re.search(r'\b\d\.\d\b',x): b.append('nuqta')
            for z in b: J[(l,z)].add((o['sahifa'],o['mavzu'],x[:150]))
    print('sahifa',len(O),'xil matn',n,'xato',[(o['mavzu'],o['sahifa'],o['til'],o.get('xato') or o['log']) for o in O if o.get('xato') or o['log']][:6],'eng uzun',max(o['s'] for o in O)); print('shubhali turlar',len(J))
    for k,v in sorted(J.items(),key=lambda x:-len(x[1]))[:40]: print(k,len(v),sorted(v)[0])
if __name__=='__main__':
    a=sys.argv[1:]
    if a[0]=='tahlil': tahlil(a[1])
    else: asyncio.run(main(a[0],[x for x in a[1:] if x in PRE] or ['ru','en'],[x for x in a[1:] if x in T] or T))
