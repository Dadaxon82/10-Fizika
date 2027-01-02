# Laboratoriya namoyishini odatiy (1x) tezlikda boshidan oxirigacha tinglatish: har bo'lak o'z joyida boshlanib, keyingi bo'lak yozuviga o'tib ketmasdan to'xtashi.  python -m s2.demo1x <nom>   PAR, CHEGARA
ILDIZ=__import__('os').environ.get('F10_ILDIZ') or __import__('os').path.abspath(__file__+'/../../../..').replace('\\','/')   # loyiha papkasi
VOSITA=__import__('os').path.abspath(__file__+'/../..').replace('\\','/')
import asyncio,json,os,sys,time
import server,bt
from s2.lab import qman,PRE,R,JS

from s2.ovoz_farq import T,yukla
from playwright.async_api import async_playwright
KECH=[('1-2','en'),('1-2','ru'),('1-2','uz'),('2-4','uz'),('2-6','ru'),('4-7','en'),('4-7','uz'),('5-5','uz'),('5-6','en'),('5-6','ru'),('5-6','uz'),('7-2','uz'),('7-3','en'),('7-3','ru'),('7-5','uz')]
def tanlov(nom):
    # tezlashtirilgan s2.lab sinovida biror bo'lak kech to'xtagan sahifalar albatta haqiqiy tezlikda ham tinglatiladi
    f=f's2/natija/lab-{nom}.jsonl'; o=list(KECH)+[(x['t'],x['l']) for x in (json.loads(y) for y in open(f,encoding='utf-8')) if x.get('kech') and (x['t'],x['l']) not in KECH] if os.path.exists(f) else list(KECH)
    for b in range(1,9):
        B=[t for t in T if t[0]==str(b) and t!='1-1'];
        for l,t in zip(('uz','ru','en'),(B[0],B[len(B)//2],B[-1])):
            if (t,l) not in o: o.append((t,l))
    return o
# play() chaqirilgan paytdagi joy alohida yoziladi: sahifa band bo'lsa, 20 ms lik kuzatuv ovoz boshini kech ko'radi.
KUZ="()=>{window.__nm={};window.__iz=[];window.__pl=[];const P=HTMLMediaElement.prototype,pl=P.play;P.play=function(){__pl.push(this.currentTime);return pl.call(this)};const f=()=>{const n=document.querySelector('#d-n').textContent.split(' / ')[0]-1,j=[...document.querySelectorAll('#d-matn span')].findIndex(e=>e.className==='hozir'),k=n+'-'+j,m=__media.find(m=>!m.el.paused);if(__iz.at(-1)?.[0]!==k)__iz.push([k,Math.round(performance.now())]);if(m){const c=m.el.currentTime,q=__nm[k]??={a:c,b:c,n:0};q.a=Math.min(q.a,c);q.b=Math.max(q.b,c);q.n++}};window.__t=setInterval(f,20)}"
async def bir(br,port,t,l):
    d=yukla(f'{R}/js/l-{t}.js'); i=d['i']; t0=time.time(); r=dict(t=t,l=l,xato=[]); mv=json.load(open('s2/natija/lab-man.json',encoding='utf-8'))[f'{t}-{l}']; q=qman(t,l); c=await bt.ctx(br,900,700); p=await c.new_page(); log=bt.watch(p)
    try:
        await p.goto(f'http://127.0.0.1:{port}/10-Fizika/{PRE[l]}lab-{t}.html',wait_until='load',timeout=60000); await p.wait_for_function("window.F10LAB&&document.querySelector('#yuk').hidden",timeout=60000); await p.evaluate(KUZ); await p.click('#d-play'); await p.wait_for_function("t=>document.querySelector('#d-play').textContent===t",arg=i['qaytadan'][l],timeout=300000,polling=300)
        z=await p.evaluate("()=>{clearInterval(__t);return {nm:__nm,iz:__iz,pl:__pl,dv:document.querySelector('#d-dv').textContent}}"); B=[]; bosh=sorted(a[0] for a in {**mv}.values())
        for a,s in enumerate(d['demo']):
            for b in range(len(s['b'])):
                k=f"lab{d['id']}-{a}-{b}"; m=z['nm'].get(f'{a}-{b}'); man=q if k in q else mv
                if not m: r['xato'].append(f'{a}-{b} yangramadi'); continue
                (bs,dv)=man[k][:2]; m['a']=min([m['a'],*[x for x in z['pl'] if abs(x-bs)<.06]]); key=min([v[0] for v in man.values() if v[0]>bs+.01],default=bs+dv+9); kech=m['b']-bs-dv; B.append([f'{a}-{b}',round(m['a']-bs,3),round(kech,3),round(key-bs-dv,3)])
                if m['a']<bs-.05 or m['a']>bs+.45 or kech<-.25 or m['b']>key+.02: r['xato'].append(f"{a}-{b}: {m['a']:.2f}–{m['b']:.2f}, kerak {bs:.2f}–{bs+dv:.2f}, keyingisi {key:.2f}")
        r['bolak']=B; r['zaxira']=z['dv']
        if z['dv']: r['xato'].append('zaxira ovoz: '+z['dv'])
    except Exception as e: r['xato'].append('SINOV '+repr(e)[:250])
    r['log']={k:v[:3] for k,v in log.items() if v}; r['s']=round(time.time()-t0,1); await c.close(); return r
async def main(nom):
    f=f's2/natija/demo1x-{nom}.jsonl'; bor={(json.loads(x)['t'],json.loads(x)['l']) for x in open(f,encoding='utf-8')} if os.path.exists(f) else set(); N=[x for x in tanlov(nom) if x not in bor]; srv,port=server.start(R); t0=time.time()
    async with async_playwright() as pw:
        br=await bt.launch(pw); v=br.version; sm=asyncio.Semaphore(int(os.environ.get('PAR','5')))
        async def ish(x):
            async with sm:
                if time.time()-t0>float(os.environ.get('CHEGARA','900')): return
                r=await bir(br,port,*x); r['brauzer']=v; open(f,'a',encoding='utf-8').write(json.dumps(r,ensure_ascii=False)+'\n')
        await asyncio.gather(*[ish(x) for x in N]); await br.close()
    O=[json.loads(x) for x in open(f,encoding='utf-8')]; B=[b for o in O for b in o.get('bolak',[])]; print(len(O),'namoyish',len(B),'bo‘lak, xatoli',sum(bool(o['xato']) for o in O),'to‘xtash kechikishi o‘rtacha',round(sum(b[2] for b in B)/len(B),3),'eng katta',max(b[2] for b in B),'keyingisigacha eng kichik oraliq',min(b[3] for b in B),round(time.time()-t0),'s')
    for o in O:
        if o['xato'] or o['log']: print(o['t'],o['l'],o['xato'][:4],o['log'])
if __name__=='__main__': asyncio.run(main(sys.argv[1]))
