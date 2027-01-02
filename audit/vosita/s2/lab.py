# laboratoriya sahifalari sinovi: python -m s2.lab <nom> [til…] [mavzu…]   PAR, QISM=i/n, CHEGARA, ILDIZ;  tahlil: python -m s2.lab tahlil <nom>
ILDIZ=__import__('os').environ.get('F10_ILDIZ') or __import__('os').path.abspath(__file__+'/../../../..').replace('\\','/')   # loyiha papkasi
VOSITA=__import__('os').path.abspath(__file__+'/../..').replace('\\','/')
import asyncio,json,sys,os,math,re,time,glob
sys.path.insert(0,os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
import server,bt
from s2 import labfiz
from s2.ovoz_farq import yukla,T,kalitlar
from playwright.async_api import async_playwright
R=os.environ.get('ILDIZ',ILDIZ); PRE={'uz':'','ru':'ru-','en':'en-'}
RATE="(()=>{const B=Response.prototype.blob,C=URL.createObjectURL,W=window.__bm={};Response.prototype.blob=async function(){const b=await B.call(this);b.__u=this.url;return b};URL.createObjectURL=function(b){const u=C.call(URL,b);W[u]=b.__u||'?';return u};const P=HTMLMediaElement.prototype,o=P.play;window.__rate=1;P.play=function(){this.playbackRate=window.__rate;return o.apply(this,arguments)}})();"
JS=r"""
window.__L={num:s=>{s=s.replace(/[\u00a0\u202f]/g,' ').trim();if(s.startsWith('∞'))return Infinity;const m=s.match(/^([−-]?)(\d+(?:[.,]\d+)?)/);return m?(m[1]?-1:1)*parseFloat(m[2].replace(',','.')):NaN},
 asb:()=>[...document.querySelectorAll('#asb div')].map(d=>[d.querySelector('span').textContent,d.querySelector('b').textContent]),
 set:(k,v)=>{const e=document.querySelector(`[data-p="${k}"]`);if(!e)return false;e.value=String(v);e.dispatchEvent(new Event('input',{bubbles:true}));return Math.abs(+e.value-v)<1e-6},
 kad:()=>new Promise(r=>requestAnimationFrame(()=>requestAnimationFrame(r)))};
"""
def son(v,d,l): s=f'{v:.{d}f}'; return s if l=='en' else s.replace('.',',')
GR=r"""()=>{const g=document.querySelector('#graf'),T=[...g.querySelectorAll('text')].map(e=>[+e.getAttribute('x'),+e.getAttribute('y'),e.textContent,e.getAttribute('class')||'']);return {T,C:[...g.querySelectorAll('circle.nq')].map(e=>[+e.getAttribute('cx'),+e.getAttribute('cy')]),P:g.querySelector('path.eg')?.getAttribute('d')||''}}"""
async def grafik(p,d,I,t,l,v,labfiz,X):
    """o'quvchi ko'radigan grafik: o'q sonlaridan o'qilgan nuqta = jadvaldagi qiymat; nuqtalar nazariy chiziqda; o'q nomida kattalik va birlik bor"""
    g=await p.evaluate(GR); n=lambda s:float(s.replace('\u2212','-').replace('\u00a0','').replace(' ','').replace(',','.')); ax=sorted((x,n(q)) for x,y,q,c in g['T'] if y==216 and not c); ay=sorted(((y-4,n(q)) for x,y,q,c in g['T'] if x==46 and not c),reverse=True); nm=[q for x,y,q,c in g['T'] if c=='nm']; N=[]
    if len(ax)!=6 or len(ay)!=6: X(f'grafik o‘qlari {len(ax)} {len(ay)}'); return N
    for nomi,A in (('gorizontal',ax),('vertikal',ay)):
        if any(b[1]<=a[1] for a,b in zip(A,A[1:])): X(f'grafik: {nomi} o‘q sonlari takrorlangan yoki kamaygan {[a[1] for a in A]}')
        if A[0][1]!=0: X(f'grafik: {nomi} o‘q noldan boshlanmagan {A[0]}')
    kx=(ax[5][0]-ax[0][0])/(ax[5][1] or 1); ky=(ay[0][0]-ay[5][0])/(ay[5][1] or 1); dx=lambda A:10**-(len(re.split('[.,]',str(A))[1]) if re.search('[.,]',str(A)) else 0)*.5
    tx=[q for x,y,q,c in g['T'] if y==216 and not c][-1]; ty=[q for x,y,q,c in g['T'] if x==46 and not c][-1]; ex=dx(tx)/(ax[5][1] or 1); ey=dx(ty)/(ay[5][1] or 1)      # o'q sonining yaxlitlash ulushi
    i=I.get('graf',len(I['ustun'])-1); k=I['qator']['k']; par=next(x for x in d['par'] if x['k']==k); sx=par.get('x',1); L=[tuple(map(float,z.split())) for z in re.split('[ML]',g['P']) if z.strip()]
    for r,(vv,(cx,cy)) in enumerate(zip(I['qator']['v'],g['C'])):
        q={**d['q'],**I['var'][v],k:vv}; w=labfiz.ustun(t,q,labfiz.model(d['t'],q))[I['ustun'][i]['k']]; gx=(cx-ax[0][0])/kx; gy=(ay[0][0]-cy)/ky; N.append([round(vv*sx,6),round(gx,6),round(w,6),round(gy,6)])
        if abs(gx-vv*sx)>(ex+.004)*abs(vv*sx)+1e-9: X(f'grafik nuqtasi {r+1}: gorizontal {gx:.5g}, kerak {vv*sx:.5g}')
        if abs(gy-w)>(ey+.01)*abs(w)+.004*abs(ay[5][1]): X(f'grafik nuqtasi {r+1}: vertikal {gy:.5g}, kerak {w:.5g}')
        e=min(((abs(x-cx),y) for x,y in L),default=(0,cy)); z=[(a,b) for a,b in zip(L,L[1:]) if min(a[0],b[0])-.06<=cx<=max(a[0],b[0])+.06]; y=z[0][0][1]+(z[0][1][1]-z[0][0][1])*((cx-z[0][0][0])/((z[0][1][0]-z[0][0][0]) or 1)) if z else e[1]
        if abs(y-cy)>2.5: X(f'grafik nuqtasi {r+1} nazariy chiziqdan {abs(y-cy):.1f} px uzoqda')
    if len(nm)!=2 or any(not re.search(r', \S',q) for q in nm): N.append(['o‘q nomlari',nm])
    N.append(['o‘qlar',nm,[a[1] for a in ax],[a[1] for a in ay]]); return N
def qman(t,l):
    f=f'{R}/ovoz/q/{t}-{l}.js'
    if not os.path.exists(f): return {}
    z=open(f,encoding='utf-8').read(); return {k:v for m in re.finditer(r'"t":(\{[^{}]*\})',z) for k,v in json.loads(m.group(1)).items() if k.startswith('lab')}
async def bitta(br,port,t,l):
    d=yukla(f'{R}/js/l-{t}.js'); I=d['ish']; o=dict(t=t,l=l,xato=[],son=0,asb=0,var=0,oq=0,oqish=[],katak=[]); X=o['xato'].append
    c=await bt.ctx(br,1366,768); await c.add_init_script(RATE); p=await c.new_page(); log=bt.watch(p); t0=time.time()
    try:
        await p.goto(f'http://127.0.0.1:{port}/10-Fizika/{PRE[l]}lab-{t}.html',wait_until='load',timeout=60000)
        await p.wait_for_function("window.F10LAB&&F10LAB.S&&document.querySelector('#yuk').hidden",timeout=60000); await p.evaluate(JS); o['ochildi']=round(time.time()-t0,1)
        o['nom']=await p.evaluate("()=>[...document.querySelectorAll('#sahna canvas')].filter(c=>!c.hidden).map(c=>[c.getAttribute('role'),c.getAttribute('aria-label'),c.tabIndex]).concat([[document.querySelector('h1').textContent]])")
        if len(o['nom'])!=2 or o['nom'][0]!=['img',o['nom'][1][0],0]: X(f"sahna nomi {o['nom']}")
        # 1) model: boshlang'ich, eng kichik, o'rta, eng katta qiymatlar
        P=d['par']; H=[('bosh',{})]+[(f"{x['k']}={n}",{x['k']:v}) for x in P for n,v in(('min',x['a']),('orta',round(x['a']+round((x['b']-x['a'])/2/x['s'])*x['s'],6)),('max',x['b']))]+[('hammasi min',{x['k']:x['a'] for x in P}),('hammasi max',{x['k']:x['b'] for x in P})]
        for nom,dq in H:
            q={**d['q'],**dq}; r=await p.evaluate("async q=>{F10LAB.qoy(q);F10LAB.tt=1e6;await __L.kad();return [__L.asb(),F10LAB.q]}",q); m=labfiz.model(d['t'],q); o['son']+=1
            for (k,n,u,dc,*_),(nm,mt) in zip(d['olch'],r[0]):
                o['asb']+=1; z=await p.evaluate("s=>{const x=__L.num(s);return x===Infinity?'inf':x}",mt); z=math.inf if z=='inf' else z; w=m.get(k); o['oqish'].append([nom,k,mt,None if w is None else ('inf' if w==math.inf else round(w,9)),u[l] if isinstance(u,dict) else u])
                if nm!=n[l]: X(f'{nom}: asbob nomi {nm!r} != {n[l]!r}')
                if w is None: X(f'{nom}: {k} uchun mustaqil qiymat yo‘q'); continue
                if not(z==w or z is not None and abs(z-w)<=.51*10**-dc+abs(w)*(6e-4 if d['t']=='gaz' else 2e-4)): X(f'{nom}: {k} ekranda {mt!r}, mustaqil {w:.6g}')
            yo=[k for k,v in q.items() if k in r[1] and abs(r[1][k]-v)>1e-9]
            if yo: X(f'{nom}: parametr qabul qilinmadi {yo}')
        # 2) o'z tajribasi: to'rt variantning hamma katagi
        await p.click('[data-rejim=ozim]'); seen={}
        for _ in range(60):
            v=await p.evaluate("(id)=>JSON.parse(localStorage.getItem('f10:lab:'+id+':j')||'null')?.v",d['id'])
            if v is not None and v not in seen:
                seen[v]=1; o['var']+=1
                for r in range(len(I['qator']['v'])):
                    q=await p.evaluate('r=>F10LAB.shart(r)',r); kq={**d['q'],**I['var'][v],I['qator']['k']:I['qator']['v'][r]}
                    if q!=kq: X(f'variant {v} qator {r}: shart {q} != {kq}')
                    m=labfiz.model(d['t'],q); u=labfiz.ustun(t,q,m); g=await p.evaluate("async([q,n,r])=>{F10LAB.qoy(q);F10LAB.tt=1e6;await __L.kad();return [__L.asb(),Array.from({length:n},(_,c)=>F10LAB.togri(r,c))]}",[q,len(I['ustun']),r])
                    kor=[x for x in d['olch'] if len(x)<5 or x[4]!=0]; s={}
                    for x,(nm,mt) in zip(kor,g[0]): s[x[0]]=await p.evaluate('s=>__L.num(s)',mt)
                    try: oq=labfiz.oquvchi(t,q,s)
                    except Exception as e: oq={}; X(f'variant {v} qator {r}: ekrandagi {s} bilan hisoblab bo‘lmadi: {e!r}')
                    for c_,x in enumerate(I['ustun']):
                        o['oq']+=1; tg=g[1][c_]; w=u[x['k']]; lim=max(x.get('tol',.05)*abs(tg),x.get('abs') or 0); o['katak'].append([v,r,x['k'],round(tg,9),round(w,9),round(lim,9)])
                        if abs(tg-w)>max(1e-3*abs(w),1e-9): X(f"variant {v} qator {r} {x['k']}: kalit {tg:.6g}, mustaqil {w:.6g}")
                        y=oq.get(x['k'],s.get(x['k']))
                        if y is None and t in('3-1',): continue
                        if y is None: X(f"variant {v} qator {r} {x['k']}: o‘quvchi yo‘li yo‘q"); continue
                        o.setdefault('zaxira',[]).append(round(abs(y-tg)/lim,3))
                        if abs(y-tg)>lim: X(f"variant {v} qator {r} {x['k']}: ekrandagi sonlardan {y:.5g}, kalit {tg:.5g}, ruxsat ±{lim:.3g}")
            if len(seen)==len(I['var']): break
            await p.click('#o-yangi')
        if len(seen)<len(I['var']): X(f'variantlar {sorted(seen)}')
        # 3) tajribani surgichlar bilan to'liq bajarish
        i=d['i']; X_=lambda n: p.text_content(n)
        await p.click('#o-tek'); a=await X_('#o-x')
        if i['toldir'][l] not in a or not re.search(r'0\s*/\s*8',a): X(f'bo‘sh jadval xabari: {a!r}')
        v=await p.evaluate("(id)=>JSON.parse(localStorage.getItem('f10:lab:'+id+':j')).v",d['id'])
        await p.evaluate("()=>{const e=document.querySelector('#o-jad [data-r=\"0\"]');e.click()}")
        await p.evaluate("()=>{F10LAB.qoy({})}")
        # noto'g'ri surgich bilan yurgizish -> ogohlantirish
        pk=I['qator']['k']; bad=next(x for x in P if x['k']==pk); await p.evaluate("([k,v])=>__L.set(k,v)",[pk,bad['b'] if I['qator']['v'][0]!=bad['b'] else bad['a']])
        await p.click('#run'); await p.evaluate("()=>{F10LAB.tt=1e6}");
        # natija tayyor bo'lguncha kutiladi (band kompyuterda bitta kadr 120 ms dan uzoq cho'zilishi mumkin)
        try: await p.wait_for_function("z=>document.querySelector('#o-x').textContent.includes(z)",arg=i['boshqa'][l],timeout=8000)
        except Exception: pass
        a=await X_('#o-x')
        if i['boshqa'][l] not in a: X(f'mos bo‘lmagan surgich xabari: {a!r}')
        for r,vv in enumerate(I['qator']['v']):
            await p.click(f'#o-jad [data-r="{r}"]'); a=await X_('#o-x')
            if i['qatorga'][l] not in a: X(f'qator tanlash xabari: {a!r}')
            q={**I['var'][v],pk:vv}
            for x in P:
                if x['k'] in q and not await p.evaluate("([k,v])=>__L.set(k,v)",[x['k'],q[x['k']]]): X(f"surgich {x['k']} {q[x['k']]} ni qabul qilmadi")
            await p.click('#run'); b=await X_('#run')
            if b!=i['pauza'][l] and d['t'] not in('gravit','balka'): X(f'boshlash tugmasi: {b!r}')
            await p.evaluate("()=>{F10LAB.tt=1e6}"); await p.wait_for_function("t=>document.querySelector('#o-x').textContent.includes(t)",arg=i['otdi'][l],timeout=9000)
            u=labfiz.ustun(t,{**d['q'],**q},labfiz.model(d['t'],{**d['q'],**q}))
            for c_,x in enumerate(I['ustun']):
                w=u[x['k']]; dc=3 if abs(w)<1 else 3 if abs(w)<100 else 1; await p.fill(f'#o-jad input[data-rc="{r},{c_}"]',son(w,dc,l))
        await p.click('#o-tek'); a=await X_('#o-x')
        if i['xul'][l] not in a or not re.search(r'6\s*/\s*8',a): X(f'xulosasiz natija: {a!r}')
        ok=I['xulosa']['a']
        for k in range(len(I['xulosa']['v'])):
            if k==ok: continue
            await p.check(f'#o-xul input[value="{k}"]'); await p.click('#o-tek'); a=await X_('#o-x'); ex=I['xulosa']['x'][k]
            if not re.search(r'6\s*/\s*8',a) or not ex or re.sub(r'<[^>]+>','',ex[l]) not in a: X(f'noto‘g‘ri xulosa {k}: {a!r}')
        await p.check(f'#o-xul input[value="{ok}"]'); await p.click('#o-tek'); a=await X_('#o-x')
        if not re.search(r'8\s*/\s*8',a) or i['zor'][l] not in a: X(f'to‘liq to‘g‘ri natija: {a!r}')
        o['graf']=await p.evaluate("()=>[document.querySelectorAll('#graf circle').length,!!document.querySelector('#graf path.eg'),[...document.querySelectorAll('#graf text')].some(t=>/NaN|undefined|Infinity/.test(t.textContent))]")
        if o['graf']!=[len(I['qator']['v']),True,False]: X(f"grafik {o['graf']}")
        o['grafik']=await grafik(p,d,I,t,l,v,labfiz,X)
        await p.fill('#o-jad input[data-rc="0,0"]',son(abs(labfiz.ustun(t,{**d['q'],**I['var'][v],pk:I['qator']['v'][0]},labfiz.model(d['t'],{**d['q'],**I['var'][v],pk:I['qator']['v'][0]}))[I['ustun'][0]['k']])*3+50,2,l)); await p.click('#o-tek'); a=await X_('#o-x')
        if re.sub(r'<[^>]+>','',I['ustun'][0]['y'][l]) not in a or re.search(r'8\s*/\s*8',a): X(f'noto‘g‘ri o‘lchov xabari: {a!r}')
        await p.fill('#o-jad input[data-rc="0,0"]','abc'); await p.click('#o-tek'); a=await X_('#o-x')
        if i['toldir'][l] not in a: X(f'son bo‘lmagan javob: {a!r}')
        o['tortta']=1
        # 4) namoyish
        await p.click('[data-rejim=demo]'); K=[(s_,b_) for s_,s in enumerate(d['demo']) for b_ in range(len(s['b']))]; mv=json.load(open('s2/natija/lab-man.json',encoding='utf-8'))[f'{t}-{l}']; mv={k:(a,'t') for k,a in mv.items()}|{k:(a,'q') for k,a in qman(t,l).items()}
        st="()=>({p:document.querySelector('#d-play').textContent,s:document.querySelector('#d-stop').disabled,n:document.querySelector('#d-n').textContent,j:[...document.querySelectorAll('#d-matn span')].findIndex(e=>e.className==='hozir'),a:__media.map(m=>[!m.el.paused,+m.el.currentTime.toFixed(2)]),d:document.querySelector('#d-dv').textContent,tt:F10LAB.tt})"
        z=await p.evaluate(st)
        if z['p']!=i['namoyish'][l] or not z['s']: X(f'boshlang‘ich holat {z}')
        await p.click('#d-play'); await p.wait_for_function("()=>__media.some(m=>m.ev.some(e=>e[0]==='playing'))",timeout=20000); await p.wait_for_function("()=>__media.some(m=>!m.el.paused&&m.el.currentTime>.15)",timeout=20000); z=await p.evaluate(st)
        if z['p']!=i['pauza'][l] or z['s'] or not any(a[0] for a in z['a']): X(f'boshlash {z}')
        await p.click('#d-play'); z=await p.evaluate(st); await p.wait_for_timeout(500); y=await p.evaluate(st)
        if z['p']!=i['davom'][l] or any(a[0] for a in y['a']) or z['a']!=y['a'] or abs(z['tt']-y['tt'])>.05: X(f'pauza {z} {y}')
        await p.click('#d-play'); t2=max(a[1] for a in y['a'])
        try: await p.wait_for_function("t=>__media.some(m=>!m.el.paused&&m.el.currentTime>t+.1)",arg=t2,timeout=15000)
        except Exception: X('davom: 15 s da ovoz siljimadi')
        z=await p.evaluate(st)
        if z['p']!=i['pauza'][l] or not any(a[0] for a in z['a']) or max(a[1] for a in z['a'])<=t2: X(f'davom {y} {z}')
        await p.click('#d-stop'); await p.wait_for_timeout(200); z=await p.evaluate(st)
        if z['p']!=i['namoyish'][l] or not z['s'] or any(a[0] for a in z['a']) or z['n']!=f"1 / {len(d['demo'])}": X(f'to‘xtatish {z}')
        await p.evaluate("()=>{window.__rate=8;window.__iz=[];window.__nm={};const f=()=>{const n=document.querySelector('#d-n').textContent.split(' / ')[0]-1,j=[...document.querySelectorAll('#d-matn span')].findIndex(e=>e.className==='hozir'),k=n+'-'+j;if(__iz.at(-1)!==k)__iz.push(k);const mm=__media.find(m=>!m.el.paused);if(mm){const c=mm.el.currentTime,q=__nm[k]??={a:c,b:c,n:0,s:{}};q.a=Math.min(q.a,c);q.b=Math.max(q.b,c);q.n++;q.s[__bm[mm.el.src]||mm.el.src]=1}if(F10LAB.S&&document.querySelector('#d-stop').disabled===false&&F10LAB.tt>0&&F10LAB.tt<1e5&&window.__tez)F10LAB.tt=F10LAB.tt+.05;window.__f=requestAnimationFrame(f)};window.__tez=1;f();__media.forEach(m=>m.ev.length=0)}")
        await p.click('#d-play'); await p.wait_for_function("t=>document.querySelector('#d-play').textContent===t",arg=i['qaytadan'][l],timeout=120000)
        z=await p.evaluate("()=>{cancelAnimationFrame(__f);return {iz:__iz,nm:__nm,ev:__media.flatMap((m,i)=>m.ev.filter(e=>e[0]==='playing').map(e=>[e[1],e[2],i])).sort((a,b)=>a[0]-b[0]).map(e=>[e[1],e[2]]),dv:document.querySelector('#d-dv').textContent}}")
        kut=[f'{a}-{b}' for a,b in K]; iz=[x for x in z['iz'] if not x.endswith('--1')]
        it=iter(iz);
        if not all(k in it for k in kut): X(f'namoyish tartibi {iz} != {kut}')
        ich=0
        for a,b in K:      # har bo'lakda: to'g'ri fayldan, o'z oralig'ida yangraganmi (8x tezlikda oxiridan 0,6 s gacha o'tib to'xtashi mumkin)
            w=mv.get(f"lab{d['id']}-{a}-{b}")
            if w is None: X(f'ovoz kaliti yo‘q lab{d["id"]}-{a}-{b}'); continue
            (bs,dv),qayer=w[0],w[1]; r=z['nm'].get(f'{a}-{b}')
            if r is None: X(f'ovoz yangramadi {a}-{b}'); continue
            kech=(r['b']-bs-dv)/8     # 8x tezlikdagi kechikishning haqiqiy vaqti, s; 0,075 s dan katta bo'lsa 1x tezlikda alohida tekshiriladi (s2.demo1x)
            if kech>.075: o.setdefault('kech',[]).append([f'{a}-{b}',round(kech,2)])
            if r['a']<bs-.05 or kech>2: X(f"ovoz joyi {a}-{b}: {r['a']:.2f}–{r['b']:.2f}, kerak {bs}–{bs+dv:.2f}"); continue
            if len(r['s'])!=1 or f'/ovoz/{qayer}/{t}-{l}.mp3' not in next(iter(r['s'])): X(f"ovoz manbasi {a}-{b}: {list(r['s'])}, kerak {qayer}"); continue
            ich+=1
        o['namoyish']=[ich,len(K)]; o['q']=sum(mv.get(f"lab{d['id']}-{a}-{b}",(0,''))[1]=='q' for a,b in K)
        if z['dv']: X(f"namoyishda zaxira ovoz: {z['dv']!r}")
        await p.evaluate("()=>{window.__rate=1}"); await p.click('#d-play'); await p.wait_for_timeout(700); z=await p.evaluate(st)
        if z['p']!=i['pauza'][l] or not z['n'].startswith('1 /'): X(f'qayta ko‘rish {z}')
        await p.click('#d-key'); await p.wait_for_timeout(500); z=await p.evaluate(st)
        if len(d['demo'])>1 and not z['n'].startswith('2 /'): X(f'keyingi {z}')
        await p.click('#d-old'); await p.wait_for_timeout(300); z=await p.evaluate(st)
        if not z['n'].startswith('1 /'): X(f'oldingi {z}')
        await p.click('[data-rejim=ozim]'); await p.wait_for_timeout(200)
        if any(a[0] for a in (await p.evaluate(st))['a']): X('rejim almashganda ovoz to‘xtamadi')
        # 5) kamera tugmalari, sahna matnlari
        await p.click('[data-rejim=demo]'); o['kam']=await p.evaluate("()=>[...document.querySelectorAll('[data-kam]')].map(b=>{b.click();return b.dataset.kam+':'+b.getAttribute('aria-pressed')})")
        if any(x.endswith('false') for x in o['kam']): X(f"kamera {o['kam']}")
        o['yl']=await p.evaluate("async()=>{const r=new Set();for(const k of [...new Set(F10_L.demo.flatMap(s=>s.b.flatMap(b=>b.o??[])))]){F10LAB.korsat([k]);await __L.kad();document.querySelectorAll('.yl').forEach(e=>r.add(k+':'+e.textContent))}return [...r]}")
        bo=await p.evaluate("()=>{const t=document.body.innerText;return (t.match(/undefined|NaN|\\[object|\\{\\{/g)||[])}")
        if bo: X(f'matnda {bo}')
    except Exception as e: X('TO‘XTADI '+repr(e)[:300])
    for k in('console','pageerror','failed','bad'):
        z=[x for x in log[k] if not('ERR_ABORTED' in x and k=='failed')]
        if z: X(f'{k}: {z[:3]}')
    o['s']=round(time.time()-t0,1); z=o.pop('zaxira',[]); o['zaxira']=max(z) if z else None
    await c.close(); return o
async def main(nom,L,tt):
    f=f's2/natija/lab-{nom}.jsonl'; bor=set()
    if os.path.exists(f): bor={(json.loads(x)['t'],json.loads(x)['l']) for x in open(f,encoding='utf-8')}
    N=[(t,l) for t in tt for l in L if (t,l) not in bor]; a,b=map(int,os.environ.get('QISM','0/1').split('/')); N=N[a::b]; t0=time.time(); ch=float(os.environ.get('CHEGARA','540'))
    srv,port=server.start(R)
    async with async_playwright() as pw:
        br=await bt.launch(pw); ver=br.version; sem=asyncio.Semaphore(int(os.environ.get('PAR','4'))); qol=[]
        async def ish(t,l):
            async with sem:
                if time.time()-t0>ch: qol.append((t,l)); return
                r=await bitta(br,port,t,l); r['br']=ver; open(f,'a',encoding='utf-8').write(json.dumps(r,ensure_ascii=False)+'\n')
        await asyncio.gather(*[ish(*x) for x in N]); await br.close()
    print('qism',a,b,'navbatda',len(N),'qolgan',len(qol),round(time.time()-t0),'s')
def tahlil(nom):
    D=[json.loads(x) for x in open(f's2/natija/lab-{nom}.jsonl',encoding='utf-8')]; print('sahifa',len(D),'xatoli',sum(bool(d['xato']) for d in D),'holat',sum(d['son'] for d in D),'asbob ko‘rsatkichi',sum(d['asb'] for d in D),'variant',sum(d['var'] for d in D),'katak',sum(d['oq'] for d in D),'to‘liq tajriba',sum(d.get('tortta',0) for d in D),'namoyish bo‘lagi',sum((d.get('namoyish') or [0])[0] for d in D),'s',max(d['s'] for d in D),{d['br'] for d in D})
    for d in sorted(D,key=lambda d:(d['t'],d['l'])):
        for x in d['xato']: print(d['t'],d['l'],x[:330])
if __name__=='__main__':
    a=sys.argv[1:]
    if a[0]=='tahlil': tahlil(a[1])
    else:
        L=[x for x in a[1:] if x in PRE] or list(PRE); tt=[x for x in a[1:] if x in T] or [t for t in T if t!='1-1']; asyncio.run(main(a[0],L,tt))
