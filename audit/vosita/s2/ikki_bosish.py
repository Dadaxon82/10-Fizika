# 3D sahna sekin ochilayotganda «Shartni tinglash» ikki marta bosilsa yoki boshqa masalaga o'tilsa: ovoz bitta bo'lishi, pauza yo'qolmasligi, oxirgi bosilgan masala yangrashi kerak.
# python -m s2.ikki_bosish <nom> [til…] [mashq|masala…] [mavzu…]   PAR, ESKI
ILDIZ=__import__('os').environ.get('F10_ILDIZ') or __import__('os').path.abspath(__file__+'/../../../..').replace('\\','/')   # loyiha papkasi
VOSITA=__import__('os').path.abspath(__file__+'/../..').replace('\\','/')
import asyncio,json,os,re,sys,time
from umumiy import *
from s2.ovoz_farq import T
SEKIN="()=>{const S=F10M.S,o=S.muhit.bind(S);S.muhit=async x=>{await new Promise(r=>setTimeout(r,1800));return o(x)}}"
V="()=>{const m=__media.map(m=>m.el).filter(e=>!e.paused);return [m.length,m[0]?+m[0].currentTime.toFixed(2):null]}"
OSADI="async()=>{const w=ms=>new Promise(r=>setTimeout(r,ms)),f=()=>__media.map(m=>m.el).filter(e=>!e.paused),t0=performance.now();while(performance.now()-t0<5000){const a=f();if(a.length>1)return [false,-1];if(a.length){const t=a[0].currentTime;await w(150);const b=f();if(b.length===1&&b[0]===a[0]&&b[0].currentTime>t)return [true,Math.round(performance.now()-t0)]}else await w(40)}return [false,5000]}"   # [yurdimi, necha ms da]; gaplar orasida 0,2 s jimlik bo'lishi mumkin
MAN="k=>F10_OVOZ.find(e=>e.t[k])?.t[k]"
async def bir(br,port,pg,t,l):
    t0=time.time(); c=await ctx(br); p=await c.new_page(); p.set_default_timeout(30000); log=watch(p); R={}; w=p.wait_for_timeout
    if os.environ.get('ESKI'): await p.route(re.compile(r'/js/masala\.js'),lambda q:q.fulfill(path=os.environ['ESKI']+'masala.js',content_type='text/javascript'))
    K=lambda i,o:p.locator('.mk').nth(i).locator(f'[data-o={o}]')
    async def yangi():
        await p.goto(url(port,l,f'{pg}-{t}'),wait_until='load'); await p.wait_for_function('window.F10M'); await K(2,'tingla').click(); await p.wait_for_function("()=>__media.some(m=>!m.el.paused)",timeout=20000); await K(2,'toxta').click(); await p.evaluate(SEKIN)      # 3D dvigatel tayyor, keyingi sahnalar 1,8 s kechikadi
    JOY="""async i=>{const k=F10M.K[i].p.id+'-',m=__media.map(m=>m.el).find(e=>!e.paused);if(!m)return null;const c=m.currentTime;for(const e of F10_OVOZ)for(const q in e.t)if(q.startsWith(k)&&/^\\d+$/.test(q.slice(k.length))&&c>=e.t[q][0]-.05&&c<=e.t[q][0]+e.t[q][1]+.05)return q;return 'boshqa'}"""
    async def ikki():
        await yangi(); b=K(0,'tingla'); await b.evaluate("async e=>{e.click();await new Promise(r=>setTimeout(r,120));e.click()}"); await p.wait_for_function("()=>__media.some(m=>!m.el.paused)",timeout=9000); a=await p.evaluate(V); j=await p.evaluate(JOY,0)
        await b.click(); await w(2600); z=await p.evaluate(V); n=(await b.inner_text()).strip(); d=await p.evaluate("()=>document.querySelectorAll('.mk')[0].querySelector('[data-o=toxta]').hidden"); await b.click(); y=await p.evaluate(OSADI); return [a[0]==1 and j and j.startswith(await p.evaluate('F10M.K[0].p.id')) and z[0]==0 and not d and y[0],a,j,z,n,y]
    async def boshqa():
        await yangi(); await p.evaluate("()=>{window.__q=[];window.__i=setInterval(()=>{const m=__media.map(m=>m.el).find(e=>!e.paused);__q.push(m?+m.currentTime.toFixed(2):0)},40)}"); await K(0,'tingla').click(); await w(150); await K(1,'tingla').evaluate('e=>e.click()'); await p.wait_for_function("()=>!document.querySelectorAll('.mk')[1].querySelector('[data-o=toxta]').hidden",timeout=12000); await w(900); j=await p.evaluate(JOY,1); a=await p.evaluate(V)
        o=await p.evaluate("()=>{clearInterval(__i);const k=F10M.K[0].p.id+'-';let n=0;for(const c of __q)if(c)for(const e of F10_OVOZ)for(const q in e.t)if(q.startsWith(k)&&/^\\d+$/.test(q.slice(k.length))&&c>=e.t[q][0]&&c<=e.t[q][0]+e.t[q][1])n++;return n}"); u=await K(0,'tingla').inner_text(); return [bool(a[0]==1 and j and j!='boshqa' and o==0),a,j,o,u.strip()]
    async def ochilmadi():   # birinchi masalaning modeli yuklanmay qoladi, shu orada ikkinchisi bosiladi
        await yangi(); await p.evaluate("()=>{const S=F10M.S,o=S.muhit;let n=0;S.muhit=async x=>{if(!n++){await new Promise(r=>setTimeout(r,1200));throw new Error('model yuklanmadi (sinov)')}await new Promise(r=>setTimeout(r,1200));return o(x)};window.__q=[];window.__i=setInterval(()=>{const m=__media.map(m=>m.el).find(e=>!e.paused);__q.push(m?+m.currentTime.toFixed(2):0)},40)}")
        await K(0,'tingla').click(); await w(150); await K(1,'tingla').evaluate('e=>e.click()'); await p.wait_for_function("()=>F10M.S.joriy===F10M.K[1].p.id&&!document.querySelectorAll('.mk')[1].querySelector('[data-o=toxta]').hidden",timeout=15000); await w(1200)
        o=await p.evaluate("()=>{clearInterval(__i);const k=F10M.K[0].p.id+'-';let n=0;for(const c of __q)if(c)for(const e of F10_OVOZ)for(const q in e.t)if(q.startsWith(k)&&/^\\d+$/.test(q.slice(k.length))&&c>=e.t[q][0]&&c<=e.t[q][0]+e.t[q][1])n++;return n}"); j=await p.evaluate(JOY,1); a=await p.evaluate(V)
        g=await p.evaluate("()=>{const S=F10M.S,b=F10M.K[1],i=[...b.el.querySelectorAll('.shart [data-g]')].findIndex(e=>e.classList.contains('on')),h=F10M.K[0].el.querySelector('.s3-och');return [[...S.oq].sort().join(),(b.p.shart[i]?.[1].oq??[]).flatMap(n=>n.replace('?','').split(',')).sort().join(),!h.hidden&&!h.disabled]}"); return [bool(o==0 and a[0]==1 and j and j!='boshqa' and g[0]==g[1] and g[2]),o,a,j,g]
    async def uchta():       # birinchi sahna ochiq turganda ikkinchi va uchinchisi ketma-ket ochiladi
        await yangi(); await p.evaluate("()=>F10M.K[0].och()"); await p.evaluate("async()=>{const b=i=>F10M.K[i].el.querySelector('.s3-och');b(1).click();await new Promise(r=>setTimeout(r,90));b(2).click()}"); await p.wait_for_function("()=>F10M.S.joriy===F10M.K[2].p.id",timeout=15000); await w(900)
        g=await p.evaluate("()=>F10M.K.slice(0,3).map(k=>{const b=k.el.querySelector('.s3-och');return [k.s3.classList.contains('on'),!!k.s3.querySelector('canvas'),!b.hidden&&!b.disabled]})"); return [g==[[False,False,True],[False,False,True],[True,True,False]],g]
    async def surgich():     # sahna ochilayotganda surgich ikki marta suriladi
        await yangi(); g=await p.evaluate("""async()=>{const w=ms=>new Promise(r=>setTimeout(r,ms)),k=F10M.K.find(k=>k.el.querySelector('[data-s]'));if(!k)return null;const e=k.el.querySelector('[data-s]'),s=e.dataset.s,q=x=>{e.value=+e.min+(e.max-e.min)*x;e.dispatchEvent(new Event('input',{bubbles:true}))};q(.9);await w(70);q(.65);const v=+e.value,t0=performance.now();while(performance.now()-t0<15000&&F10M.S.joriy!==k.p.id)await w(40);await w(600);return [k.p.id,s,v,+e.value,e.parentElement.querySelector('output').textContent,F10M.S.q[s==='ab'?'a':s]]}""")
        return [True,'surgich yo‘q'] if g is None else [g[2]==g[3]==g[5] and abs(float(g[4].replace(',','.').replace('−','-'))-g[2])<1e-9,g]
    async def qayta():       # sahnani qurishda xato bo'lsa xabar chiqadi, tugma qayta bosilganda sahna ochiladi
        await yangi(); g=await p.evaluate("""async()=>{const w=ms=>new Promise(r=>setTimeout(r,ms)),S=F10M.S,k=F10M.K[0],b=k.el.querySelector('.s3-och'),x=k.el.querySelector('.dvg'),eski=S.joyla;S.joyla=function(){delete S.joyla;throw new Error('sahna qurilmadi (sinov)')};b.click();const t0=performance.now();while(performance.now()-t0<9000&&!x.textContent)await w(40);const a=[!b.hidden&&!b.disabled,x.textContent,k.s3.classList.contains('on')];b.click();const t1=performance.now();while(performance.now()-t1<9000&&!k.s3.classList.contains('on'))await w(40);await w(300);return [a,[b.hidden,x.textContent,k.s3.classList.contains('on'),!!k.s3.querySelector('canvas'),!!S.sc]]}""")
        return [bool(g[0][0] and g[0][1] and not g[0][2] and g[1]==[True,'',True,True,True]),g]
    async def shartga():     # boshqa masalaning sahnasi yuklanayotganda (u keyin ochilmay qoladi) ochiq masalada «Shartdagi holatga qaytarish» bosiladi
        await yangi(); g=await p.evaluate("""async()=>{const w=ms=>new Promise(r=>setTimeout(r,ms)),S=F10M.S,K=F10M.K,a=K.find(k=>k.el.querySelector('[data-s]')),b=K.find(k=>k!==a);if(!a)return null;const e=a.el.querySelector('[data-s]'),s=e.dataset.s,q=()=>S.q[s==='ab'?'a':s];await a.och();e.value=+e.min+(e.max-e.min)*.85;e.dispatchEvent(new Event('input',{bubbles:true}));await w(80);const v=[+e.value,q()],o=S.muhit;S.muhit=async x=>{S.muhit=o;await w(700);throw new Error('model yuklanmadi (sinov)')};b.el.querySelector('.s3-och').click();await w(200);a.el.querySelector('[data-o=shartga]').click();const t0=performance.now();while(performance.now()-t0<6000&&!b.el.querySelector('.dvg').textContent)await w(40);await w(200);return [v,[+e.defaultValue,q()],a.s3.classList.contains('on'),S.joriy===a.p.id]}""")
        return [True,'surgich yo‘q'] if g is None else [bool(g[0][0]==g[0][1] and g[1][0]==g[1][1] and g[2] and g[3]),g]
    VAZ=[('ikki marta bosish, keyin pauza',ikki),('sahna ochilayotganda boshqa masala',boshqa),('birinchi sahna ochilmay qolsa',ochilmadi),('uch sahna ketma-ket',uchta),('sahna ochilayotganda surgich',surgich),('sahna xatosidan keyin qayta ochish',qayta),('boshqa sahna yuklanayotganda shartga qaytarish',shartga)]
    for k,f in [VAZ[int(x)-1] for x in os.environ.get('VAZ','1,2,3,4,5,6,7').split(',')]:
        try: R[k]=await f()
        except Exception as e: R[k]=[False,repr(e)[:250]]
    k=[x for x in log['console']+log['pageerror']+log['bad'] if '(sinov)' not in x]; R['konsol']=[not k,k[:3]]; await c.close()
    return {'mavzu':t,'sahifa':pg,'til':l,'R':R,'xato':[x for x,y in R.items() if not y[0]],'s':round(time.time()-t0,1)}
async def main(nom,LL,TT,PP):
    f=f's2/natija/ikki-bosish-{nom}.jsonl'; bor={(o['mavzu'],o['sahifa'],o['til']) for o in map(json.loads,open(f,encoding='utf-8'))} if os.path.exists(f) else set()
    J=[(pg,t,l) for t in TT for pg in PP for l in LL if (t,pg,l) not in bor]; s,port=server.start(ROOT); t0=time.time()
    async with async_playwright() as pw:
        br=await launch(pw); sem=asyncio.Semaphore(int(os.environ.get('PAR','3')))
        async def ish(j):
            async with sem: r=await bir(br,port,*j); open(f,'a',encoding='utf-8').write(json.dumps(r,ensure_ascii=False)+'\n')
        await asyncio.gather(*[ish(j) for j in J]); await br.close()
    O=[json.loads(x) for x in open(f,encoding='utf-8')]; print('sahifa',len(O),'vaziyat',sum(len(o['R']) for o in O),'xato',sum(len(o['xato']) for o in O),'o‘rtacha s',round(sum(o['s'] for o in O)/max(1,len(O)),1),round(time.time()-t0),'s')
    for o in [o for o in O if o['xato']][:12]: print(' ',o['mavzu'],o['sahifa'],o['til'],json.dumps({k:o['R'][k] for k in o['xato']},ensure_ascii=False)[:600])
if __name__=='__main__':
    a=sys.argv[1:]; P=[x for x in a[1:] if x in('mashq','masala')] or ['mashq','masala']; asyncio.run(main(a[0],[x for x in a[1:] if x in PRE] or list(PRE),[x for x in a[1:] if x in T] or ['1-1','2-3','4-6','5-7','7-2','8-4'],P))
