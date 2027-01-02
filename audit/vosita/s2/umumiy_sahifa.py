# 12 umumiy sahifa (bosh, haqida, natijalarim, o'qituvchi × 3 til): 4 ko'rinish, til almashtirish, menyu va rang rejimi, ochiladigan bo'limlar; natijalarim: haqiqiy ishlangan natija ko'rsatilishi va o'chirish.
# python -m s2.umumiy_sahifa <nom> [korinish|boshqa|natija]
ILDIZ=__import__('os').environ.get('F10_ILDIZ') or __import__('os').path.abspath(__file__+'/../../../..').replace('\\','/')   # loyiha papkasi
VOSITA=__import__('os').path.abspath(__file__+'/../..').replace('\\','/')
import sys,json,asyncio,time,re
from bt import *
from s2.korinish import JS as KJS,FOK,PRE
from s2 import dars,masq,lab,labfiz
from s2.ovoz_farq import T
PG=('index','haqida','natijalarim','oqituvchi')
KJ=KJS.replace("H.has(`${pre[q]}${tur}-${t}.html`)","H.has(`${pre[q]}${tur}.html`)"); assert KJ!=KJS
async def korinish(br,port,pg,l,w,h,th):
    c=await ctx(br,w,h,th); p=await c.new_page(); log=watch(p); r=dict(q='korinish',sahifa=pg,til=l,olcham=f'{w}x{h}',rejim=th,x=[])
    try:
        q=await p.goto(f'http://127.0.0.1:{port}/10-Fizika/{PRE[l]}{pg}.html',wait_until='load',timeout=60000); r['http']=q.status; await p.wait_for_timeout(300)
        if pg=='oqituvchi':
            d=await p.evaluate("()=>{const D=[...document.querySelectorAll('details')],a=D.filter(d=>!d.open).length;let n=0;for(const x of D){const o=x.open;x.querySelector('summary').click();n+=x.open!==o}D.forEach(x=>x.open=true);return [D.length,a,n]}"); r['details']=d
            if d[0]!=50 or d[2]!=d[0]: r['x'].append(['ochiladigan bo‘limlar',d])
        r.update(await asyncio.wait_for(p.evaluate(KJ,['',pg,l,th]),90)); F=[]
        for _ in range(7): await p.keyboard.press('Tab'); F.append(await p.evaluate(FOK))
        F=[x for x in F if x and x[2]]
        if any(not x[1] for x in F): r['x'].append(['fokus ko‘rinmaydi',[x[0] for x in F if not x[1]][:3]])
    except Exception as e: r['x'].append(['SINOV',repr(e)[:300]])
    r['log']={k:v[:4] for k,v in log.items() if v}
    if r['log']: r['x'].append(['konsol yoki tarmoq',r['log']])
    await c.close(); return r
async def boshqa(br,port,pg,l):
    c=await ctx(br,390,844); p=await c.new_page(); log=watch(p); r=dict(q='boshqa',sahifa=pg,til=l,x=[],n={}); u=lambda x:f'http://127.0.0.1:{port}/10-Fizika/{PRE[x]}{pg}.html'
    def n(k,v,s=''):
        r['n'][k]=r['n'].get(k,0)+1
        if not v: r['x'].append([k,str(s)[:200]])
    try:
        await p.goto(u(l),wait_until='load',timeout=60000); await p.wait_for_timeout(250); nv="()=>{const n=document.querySelector('.nav-links');return n.classList.contains('open')&&n.getClientRects().length>0}"; m=p.locator('.menu-toggle')
        await m.click(timeout=8000); n('telefon menyusi',await p.evaluate(nv),'ochilmadi'); tb=p.locator('.theme-btn').first
        if not await tb.is_visible(): n('kun/tun tugmasi',False,'ko‘rinmaydi')
        a=await p.evaluate("()=>document.documentElement.dataset.theme"); await tb.click(timeout=8000); b=await p.evaluate("()=>document.documentElement.dataset.theme"); await p.reload(wait_until='load'); d=await p.evaluate("()=>document.documentElement.dataset.theme"); n('kun/tun tugmasi',a!=b==d,f'{a} {b} {d}')
        for q in ('uz','ru','en'):
            if q==l: continue
            await p.goto(u(l),wait_until='load',timeout=60000); await p.wait_for_timeout(150); a=p.locator(f'a[hreflang={q}]').first
            if not await a.is_visible(): await m.click(timeout=8000)
            await a.click(timeout=8000); await p.wait_for_load_state('load'); n('til almashtirish',p.url.split('?')[0].split('#')[0]==u(q) and (await p.evaluate("()=>document.documentElement.lang")).startswith(q),p.url)
        if pg in('index','oqituvchi'):   # mavzu havolalarining har turi bo'yicha bittadan haqiqiy bosish
            await p.goto(u(l),wait_until='load',timeout=60000); H=await p.evaluate("()=>[...new Set([...document.querySelectorAll('a[href]')].map(a=>a.getAttribute('href')))]");
            for k in('mavzu','mashq','masala','lab'):
                z=[h for h in H if re.fullmatch(rf'(ru-|en-)?{k}-\d-\d\.html([#?].*)?',h)]; r['n'][k+' havolasi']=len(z)
                if pg=='index' and k!='lab' and len({re.search(r'\d-\d',h)[0] for h in z})!=51 and z: r['x'].append([k+' havolalari',len(z)])
    except Exception as e: r['x'].append(['SINOV',repr(e)[:300]])
    r['log']={k:v[:4] for k,v in log.items() if v and not all('ERR_ABORTED' in z for z in v)}
    if r['log']: r['x'].append(['konsol yoki tarmoq',r['log']])
    await c.close(); return r
OQI=r"""()=>{const q=s=>[...document.querySelectorAll(s)],t=e=>e.textContent.replace(/\s+/g,' ').trim();return {umum:q('#natija>p.muted').length?q('#natija>p.muted').map(t):[...q('#natija>.tw')[0].querySelectorAll('tbody tr')].map(t),sel:document.querySelector('#mv-t').value,bol:[...q('#natija>.tw').at(-1).querySelectorAll('tbody tr')].map(r=>[...r.children].map(t)),h:[...q('#natija>.tw').at(-1).querySelectorAll('a')].map(a=>a.getAttribute('href')),kon:q('#konikma .tw:first-of-type tbody tr').map(r=>[...r.children].map(t)),top:q('#konikma table.keng6 tbody tr').map(r=>[...r.children].map(t).concat(r.querySelector('.chip').className.replace('chip','').trim())),xato:q('#konikma .tw').length,xm:document.querySelector('#konikma').textContent.match(/undefined|NaN/)}}"""
KISM=masq.JS[:masq.JS.index(' // 1) yechim')]+r'''
 const i=F10M.K.indexOf(k);if(i===5)continue;                                              // 6-mashq ochilmagan
 if(i===3){toldir({javob:yoz(d.J[0]*1.5+1,d.J[1])});yub();continue}                        // 4-mashq: faqat xato javob
 if(i===2){toldir({javob:''});yub();tug('yechim')}                                         // 3-mashq: yechimni ko'rib, keyin to'g'ri
 if(i===1)tug('yordam');toldir();yub();                                                    // 2-mashq: bitta yordam bilan
 if(i===0){const yj=f.querySelector(`[id="${id}-yj"]`),Y=d.Y[k.yi%m.yangi.length];yj.value=yoz(Y[0],Y[1]);tug('ytek')}}   // 1-mashq: mustaqil + yangi variant
return F10M.K.map(k=>[k.p.id,k.y])}'''
async def natija(br,port,t,l):
    """bir o'quvchi ishi: dars (reja 4-qadam, topshiriqlarning bir qismi, testda 7 ta to'g'ri), 6 mashq, laboratoriya -> natijalarim -> o'chirish"""
    c=await ctx(br); p=await c.new_page(); log=watch(p); r=dict(q='natija',mavzu=t,til=l,x=[],n={}); u=lambda f:f'http://127.0.0.1:{port}/10-Fizika/{PRE[l]}{f}.html'
    def n(k,v,s=''):
        r['n'][k]=r['n'].get(k,0)+1
        if not v: r['x'].append([k,str(s)[:300]])
    try:
        await p.goto(u('natijalarim'),wait_until='load'); await p.wait_for_function("()=>document.querySelector('#mv-t')"); z=await p.evaluate(OQI); n('bo‘sh holat',len(z['umum'])==1 and all(re.match(r'0 / \d+$',b[1]) for b in z['bol'][:-1]) and len(z['bol'])==7 and not z['xm'],z)
        await p.goto(u('mavzu-'+t),wait_until='load'); await p.wait_for_timeout(300)
        k=await p.evaluate(r"""async l=>{const eb=window.F7?.eb||(u=>u),son=v=>l==='en'?String(v):String(v).replace('.',','),w=ms=>new Promise(r=>setTimeout(r,ms));const R=[...document.querySelectorAll('.reja')];R[0].querySelectorAll('[role=tab]')[3].click();
          const S=[...document.querySelectorAll('.mcard .sub')];let ok=0;for(let i=0;i<S.length;i++){const s=S[i],tg=i%3!==1;if(s.dataset.ans){const A=JSON.parse(s.dataset.ans),I=[...s.querySelectorAll('.ans-row input[type=text]')];I.forEach((e,j)=>{const[v,u]=A[j];e.value=son(tg?v:+(v*3+7).toPrecision(4))+(u?(u==='°'||u==='%'?u:' '+eb(u)):'')});s.querySelector('[data-check-ans]').click()}else{const b=s.querySelector(`[data-self="${tg?'ok':'no'}"]`);if(!b)continue;b.click()}ok+=tg;await w(0)}
          const z=[...document.querySelectorAll('.quiz[data-tid]')].find(q=>q.querySelectorAll('.q').length===10),Q=[...z.querySelectorAll('.q')];Q.forEach((q,i)=>{const v=[...q.querySelectorAll('input')],a=+q.dataset.a;v[i<7?a:(a+1)%v.length].click()});z.querySelector('[data-check]').click();await w(20);return {reja:R.length,ok,jami:S.length,qiz:Q.length,qn:z.querySelector('.quiz-result')?.textContent.trim()}}""",l)
        await p.goto(u('mashq-'+t),wait_until='load'); await p.wait_for_function('window.F10M&&window.katex',timeout=20000); D={'til':l,'RU':masq.RU,'P':{q[2]:v for q,v in masq.P.items() if q[:2]==(t,'mashq')}}; y=await p.evaluate(KISM,D); r['holat']=[[a,b.get('ur'),b.get('tugadi'),b.get('yangi')] for a,b in y]
        lb=0
        if t!='1-1':
            d=lab.yukla(f'{lab.R}/js/l-{t}.js'); I=d['ish']; await p.goto(u('lab-'+t)+'?rejim=ozim',wait_until='load'); await p.wait_for_function("()=>window.F10LAB&&document.querySelector('#yuk').hidden",timeout=60000); await p.evaluate(lab.JS); v=await p.evaluate("(id)=>{document.querySelector('#o-tek').click();return JSON.parse(localStorage.getItem('f10:lab:'+id+':j')).v}",d['id']); await p.fill('#o-faraz',{'uz':'faraz','ru':'гипотеза','en':'hypothesis'}[l]) if await p.query_selector('#o-faraz') else None
            for i,vv in enumerate(I['qator']['v']):
                await p.click(f'#o-jad [data-r="{i}"]'); q={**I['var'][v],I['qator']['k']:vv}
                for x in d['par']:
                    if x['k'] in q: await p.evaluate("([k,v])=>__L.set(k,v)",[x['k'],q[x['k']]])
                await p.click('#run'); await p.evaluate("()=>{F10LAB.tt=1e6}"); await p.wait_for_function("t=>document.querySelector('#o-x').textContent.includes(t)",arg=d['i']['otdi'][l],timeout=9000); um=labfiz.ustun(t,{**d['q'],**q},labfiz.model(d['t'],{**d['q'],**q}))
                for j,x in enumerate(I['ustun']): w=um[x['k']]; await p.fill(f'#o-jad input[data-rc="{i},{j}"]',lab.son(w,3 if abs(w)<100 else 1,l))
            await p.check(f'#o-xul input[value="{I["xulosa"]["a"]}"]'); await p.click('#o-tek'); a=await p.text_content('#o-x'); lb=int(re.search(r'(\d)\s*/\s*8',a)[1]); n('laboratoriya tugadi',lb==8,a)
        await p.goto(u('natijalarim'),wait_until='load'); await p.wait_for_function("()=>document.querySelector('#mv-t')"); z=await p.evaluate(OQI); B=[b[1] for b in z['bol'][:-1]]; ty=sum(1 for a,b in y if b.get('tugadi')); K=[f"4 / {7*k['reja']}",'7 / 10',f"{k['ok']} / {k['jami']}",f'{lb} / 8',f'{ty} / 6','0 / 12']; r['kutilgan']=K
        n('bo‘limlar natijasi',B==K,f'{B} kutilgan {K}'); fo=round(100*sum(eval(x) for x in K)/6); n('umumiy foiz',len(z['umum'])==1 and f'{fo} %' in z['umum'][0].replace('\u00a0',' ') and t.replace('-','.') in z['umum'][0],f"{z['umum']} {fo}")
        n('havolalar',z['h']==[f'{PRE[l]}{q}' for q in(f'mavzu-{t}.html#reja',f'mavzu-{t}.html#test',f'mavzu-{t}.html#masalalar',f'lab-{t}.html?rejim=ozim',f'mashq-{t}.html',f'masala-{t}.html')],z['h']); n('topshiriqlar jadvali',len(z['top'])==18 and not z['xm'],len(z['top']))
        for (a,b),q in zip(y,z['top']): n('topshiriq satri',q[0].startswith(a.split('M' if 'M' in a else 'P')[0][-0:] and re.sub(r'^T\d_\d','',a)) and q[3]==str(b.get('ur',0)) and q[4].startswith(str(b.get('yo',0))),[a,b,q])
        KU=[(1,0,1,'g'),(1,1,1,'g'),(2,0,1,'a'),(1,0,0,'c'),(1,0,1,'g'),(0,0,0,'')]; n('olti holat',[(b['ur'],b['yo'],int(b['tugadi'])) for a,b in y]==[q[:3] for q in KU] and [q[-1] for q in z['top'][:6]]==[q[3] for q in KU] and ty==4 and z['top'][0][1]!=z['top'][1][1],[y,z['top'][:6]]); n('ko‘nikmalar',len(z['kon'])>=3 and all(q[1] and re.match(r'\d+ / \d+$',q[2]) for q in z['kon']),z['kon'])
        for h in z['h']:   # havolani bosib o'tish
            await p.click(f'#natija a[href="{h}"]'); await p.wait_for_load_state('load'); n('havola ochildi',h.split('/')[-1] in p.url and (('#' not in h) or await p.evaluate("()=>!!document.querySelector(location.hash)")),p.url); await p.go_back(wait_until='load'); await p.wait_for_function("()=>document.querySelector('#mv-t')")
        await p.select_option('#mv-t','20'); z2=await p.evaluate(OQI); n('mavzu tanlash',z2['sel']=='20' and all(re.match(r'0 / ',b[1]) for b in z2['bol'][:-1]) and z2['h']!=z['h'],z2['bol'])
        tx="()=>document.querySelector('#ochir').textContent.trim()"; a=await p.evaluate(tx); await p.click('#ochir'); b=await p.evaluate(tx); n('o‘chirish tasdiq so‘raydi',a!=b and await p.evaluate("()=>Object.keys(localStorage).some(k=>k.startsWith('f10:'))"),[a,b]); await p.wait_for_timeout(5300); n('tasdiq bekor bo‘ladi',await p.evaluate(tx)==a,'')
        await p.click('#ochir'); await p.click('#ochir'); await p.wait_for_load_state('load'); await p.wait_for_function("()=>document.querySelector('#mv-t')"); z=await p.evaluate(OQI); n('o‘chirildi',len(z['umum'])==1 and all(re.match(r'0 / ',b[1]) for b in z['bol'][:-1]) and await p.evaluate("()=>!!localStorage.getItem('yaf-theme')"),z['umum'])
    except Exception as e: r['x'].append(['SINOV',repr(e)[:400]])
    r['log']={k:v[:4] for k,v in log.items() if v and not all('ERR_ABORTED' in z for z in v)}
    if r['log']: r['x'].append(['konsol yoki tarmoq',r['log']])
    await c.close(); return r
async def main(nom,qism):
    srv,port=server.start(ROOT); t0=time.time()
    async with async_playwright() as pw:
        br=await launch(pw); J=[]
        if 'korinish' in qism: J+=[korinish(br,port,pg,l,w,h,th) for pg in PG for l in PRE for w,h in VIEWS for th in('light','dark')]
        if 'boshqa' in qism: J+=[boshqa(br,port,pg,l) for pg in PG for l in PRE]
        if 'natija' in qism: J+=[natija(br,port,t,l) for t,l in(('7-3','uz'),('2-4','ru'),('8-4','en'),('1-1','uz'))]
        sm=asyncio.Semaphore(5)
        async def b(j):
            async with sm: return await j
        Z=await asyncio.gather(*[b(j) for j in J]); v=br.version; await br.close()
    json.dump({'brauzer':'Microsoft Edge '+v,'Z':Z},open(f's2/natija/umum-{nom}.json','w',encoding='utf-8'),ensure_ascii=False); print(len(Z),'sinov, xatoli',sum(bool(z['x']) for z in Z),round(time.time()-t0),'s')
    for z in Z:
        if z['x']: print(z.get('sahifa') or z.get('mavzu'),z['til'],z.get('olcham',''),z.get('rejim',''),str(z['x'])[:900])
if __name__=='__main__': asyncio.run(main(sys.argv[1],sys.argv[2:] or ['korinish','boshqa','natija']))
