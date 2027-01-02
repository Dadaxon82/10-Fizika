# 1.1 «Kuchlar stoli» laboratoriyasining to'liq sinovi (umumiy s2.lab uni qamramaydi):  python -m s2.lab11 <nom>   natija: s2/natija/lab-<nom>.jsonl ga 1-1 qatorlari
# mustaqil model: F = m*9,8; muvozanat |F1+F2+F3| <= 0,02 N; halqa o'rni -- iplar potensial energiyasining |r| <= 9,2 mm doiradagi minimumi (scipy)
ILDIZ=__import__('os').environ.get('F10_ILDIZ') or __import__('os').path.abspath(__file__+'/../../../..').replace('\\','/')   # loyiha papkasi
VOSITA=__import__('os').path.abspath(__file__+'/../..').replace('\\','/')
import asyncio,json,sys,os,math,re,time,itertools
sys.path.insert(0,os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
import numpy as np, server, bt
from scipy.optimize import minimize
from playwright.async_api import async_playwright
R=os.environ.get('ILDIZ',ILDIZ); PRE={'uz':'','ru':'ru-','en':'en-'}; G=9.8; RP=.23; DL=.0092; IQ=.02
def kuch(m,a): F=G*np.array(m)/1000; A=np.radians(a); return F,np.array([np.cos(A),np.sin(A)])
def natija(m,a): F,U=kuch(m,a); return U@F
def halqa(m,a):
    v=natija(m,a)
    if np.hypot(*v)<=IQ: return 0.,0.
    F,U=kuch(m,a); P=RP*U.T; f=lambda r: float((F*np.hypot(P[:,0]-r[0],P[:,1]-r[1])).sum())*1e3
    r0=v/np.hypot(*v)*DL*.7; z=minimize(f,r0,method='SLSQP',constraints=[{'type':'ineq','fun':lambda r: (DL*DL-r[0]**2-r[1]**2)*1e4}],options=dict(ftol=1e-14,maxiter=400)); return tuple(z.x)
_M=np.arange(50,401,5); _T=np.arange(360); _X=np.outer(G*_M/1000,np.cos(np.radians(_T))); _Y=np.outer(G*_M/1000,np.sin(np.radians(_T)))
def tenglash(m1,m2,al):      # 3-ip uchun 5 g / 1 gradus to'rida yechim: hamma 71*360 holat
    v=natija([m1,m2],[0,al]); Q=np.hypot(_X+v[0],_Y+v[1]); i,j=np.unravel_index(Q.argmin(),Q.shape); return (float(Q[i,j]),int(_M[i]),int(_T[j])),int((Q<=IQ).sum())
JS=r"""window.__S={kad:n=>new Promise(r=>{let i=n||2;const f=()=>--i?requestAnimationFrame(f):r();requestAnimationFrame(f)}),
 set:(id,v)=>{const e=document.getElementById(id);e.value=String(v);e.dispatchEvent(new Event('input',{bubbles:true}))},
 qoy:(m,a)=>{const cur=()=>F10LAB.holat().a;for(let k=0;k<6&&cur().some((x,i)=>x!==a[i]);k++)for(const i of [2,1,0])__S.set('a'+i,a[i]);for(let i=0;i<3;i++)__S.set('m'+i,m[i]);return cur()},
 oqi:()=>{const S=F10LAB.stol(),h=F10LAB.holat();return {h,mo:[0,1,2].map(i=>document.getElementById('mo'+i).textContent),ao:[0,1,2].map(i=>document.getElementById('ao'+i).textContent),t:document.querySelector('#holat').textContent,k:document.querySelector('#holat').className,
  q:S.q.map(g=>g.rotation.y*180/Math.PI),y:S.uy.map((g,i)=>g.visible&&S.il[i].visible?g.children.map(c=>c.userData.name||c.name):[]),il:S.il.map(g=>g.visible),o:S.oq.map(a=>[a.g.visible,Math.hypot(a.uch.x-S.halqa.position.x,a.uch.z-S.halqa.position.z)]),hal:[S.halqa.position.x,-S.halqa.position.z],sh:S.shtift.visible}},
 px:(i,b)=>{const S=F10LAB.stol(),c=S.r.domElement.getBoundingClientRect();S.cam.updateMatrixWorld(true);S.q[i].updateWorldMatrix(true,true);let v;const V=S.halqa.position.clone();if(b===undefined){const m=S.q[i].children.find(x=>x.name==='Qisqich_bosh');m.geometry.computeBoundingSphere();v=V.copy(m.geometry.boundingSphere.center).applyMatrix4(m.matrixWorld)}else v=V.set(.3*Math.cos(b*Math.PI/180),.3,-.3*Math.sin(b*Math.PI/180));v.project(S.cam);return [c.left+(v.x+1)/2*c.width,c.top+(1-v.y)/2*c.height]}};"""
RATE="(()=>{const P=HTMLMediaElement.prototype,o=P.play;window.__rate=1;P.play=function(){this.playbackRate=window.__rate;return o.apply(this,arguments)}})();"
def fmt(v,d,l): s=f'{v:.{d}f}'; return s if l=='en' else s.replace('.',',')
def til_ok(s,l): return bool(s.strip()) and ((l=='uz' and not re.search('[А-Яа-я]',s)) or (l=='ru' and re.search('[А-Яа-я]',s) and not re.search('[oOgG]‘',s)) or (l=='en' and not re.search('[А-Яа-я]|[oOgG]‘',s)))
HOLAT=[('bosh',[0,0,0],[0,90,200]),('faqat 1-ip',[200,0,0],[0,90,200]),('min',[50,50,50],[0,120,240]),('orta 3-4-5',[150,200,250],[0,90,233]),('orta 200',[200,200,200],[0,120,240]),('max',[400,400,400],[0,120,240]),('+5 g',[150,200,255],[0,90,233]),('+1°',[150,200,250],[0,90,234]),('−2°',[150,200,250],[0,90,231]),('katta farq',[400,400,50],[0,30,180]),('qarama-qarshi',[200,200,50],[0,180,90]),('kichik burchak',[150,200,345],[0,20,191]),('180° chegara',[200,120,80],[0,180,192])]
async def bitta(br,port,l,VAR):
    o=dict(t='1-1',l=l,xato=[],son=0,asb=0,var=0,oq=0,oqish=[],katak=[],xabar=[]); X=o['xato'].append; t0=time.time()
    c=await bt.ctx(br,1366,768); await c.add_init_script(RATE); p=await c.new_page(); log=bt.watch(p)
    def xb(nom,s,ok=True):
        o['xabar'].append([nom,s[:160]])
        if not ok or not til_ok(s,l): X(f'{nom}: {s[:200]!r}')
    try:
        await p.goto(f'http://127.0.0.1:{port}/10-Fizika/{PRE[l]}lab-1-1.html',wait_until='load',timeout=60000); await p.wait_for_function("window.F10LAB&&F10LAB.stol()&&F10LAB.stol().tayyor&&document.querySelector('#yuk').hidden",timeout=60000); await p.evaluate(JS); o['ochildi']=round(time.time()-t0,1)
        o['nom']=await p.evaluate("()=>[...document.querySelectorAll('#sahna canvas')].filter(c=>!c.hidden).map(c=>[c.getAttribute('role'),c.getAttribute('aria-label'),c.tabIndex]).concat([[document.querySelector('h1').textContent]])")
        if len(o['nom'])!=2 or o['nom'][0]!=['img',o['nom'][1][0],0]: X(f"sahna nomi {o['nom']}")
        T=lambda s: p.text_content(s)
        # 1) namoyish: boshlash, pauza, davom, to'xtatish, keyin boshidan oxirigacha (8x)
        st="()=>({p:document.querySelector('#d-play').textContent,s:document.querySelector('#d-stop').disabled,n:document.querySelector('#d-n').textContent,a:__media.map(m=>[!m.el.paused,+m.el.currentTime.toFixed(2)]),d:document.querySelector('#d-dv').textContent,h:F10LAB.demo()})"
        z=await p.evaluate(st); b0=z['p']; xb('namoyish tugmasi',b0,z['s'])
        await p.click('#d-play'); await p.wait_for_function("()=>__media.some(m=>m.ev.some(e=>e[0]==='playing'))",timeout=20000); await p.wait_for_timeout(500); z=await p.evaluate(st); xb('pauza tugmasi',z['p'],z['h']['h']=='ijro' and not z['s'] and any(a[0] for a in z['a']))
        await p.click('#d-play'); z=await p.evaluate(st); await p.wait_for_timeout(500); y=await p.evaluate(st); xb('davom tugmasi',y['p'],y['h']['h']=='pauza' and z['a']==y['a'] and not any(a[0] for a in y['a']))
        await p.click('#d-play'); await p.wait_for_timeout(500); z=await p.evaluate(st)
        if z['h']['h']!='ijro' or z['a'][0][1]<=y['a'][0][1]: X(f'davom ettirish {y} {z}')
        await p.click('#d-stop'); await p.wait_for_timeout(250); z=await p.evaluate(st)
        if z['p']!=b0 or not z['s'] or any(a[0] for a in z['a']) or not z['n'].startswith('1 /'): X(f'to‘xtatish {z}')
        await p.evaluate("()=>{window.__rate=8;window.__iz=[];const f=()=>{const d=F10LAB.demo(),k=d.di+'-'+d.bi;if(d.h==='ijro'&&__iz.at(-1)?.[0]!==k){const r=[k,null];__iz.push(r);setTimeout(()=>{const h=F10LAB.holat();r[1]={m:h.m,a:h.a,n:h.nishon,q:h.markazda,s:h.shtift}},0)}window.__f=requestAnimationFrame(f)};f();__media.forEach(m=>m.ev.length=0)}")
        await p.click('#d-play'); await p.wait_for_function("()=>F10LAB.demo().h==='tugadi'",timeout=150000)
        z=await p.evaluate("()=>{cancelAnimationFrame(__f);return {iz:__iz,ev:__media.flatMap(m=>m.ev.filter(e=>e[0]==='playing').map(e=>[e[1],e[2]])).sort((a,b)=>a[0]-b[0]).map(e=>e[1]),dv:document.querySelector('#d-dv').textContent,n:document.querySelectorAll('#d-nuq button').length,O:Object.fromEntries(F10_OVOZ.flatMap(m=>Object.entries(m.t)).filter(([k])=>k.startsWith('lab-'))),p:document.querySelector('#d-play').textContent}}")
        K=sorted(z['O'],key=lambda k:tuple(map(int,k.split('-')[1:]))); kut=[k[4:] for k in K]; iz=[x[0] for x in z['iz']]
        if [x for x in iz if x in kut]!=kut: X(f'namoyish tartibi {iz} != {kut}')
        if z['n']!=len({k.split('-')[0] for k in kut}): X(f"sahna tugmalari {z['n']}")
        ev=z['ev']; ich=0; j=0
        for k in K:
            s,d=z['O'][k]; n=0
            while j<len(ev) and s-.05<=ev[j]<=s+d+.05: j+=1; n+=1
            if n: ich+=1
            else: X(f'ovoz joyi {k}: {ev[j:j+2]} kerak {[s,d]}')
        if j<len(ev): X(f'ortiqcha ovoz {ev[j:]}')
        o['namoyish']=[ich,len(K)]; xb('qayta ko‘rish tugmasi',z['p'],not z['dv'])
        for k,h in z['iz']:                                  # namoyishdagi har holat fizikasi
            if not h: X(f'namoyish holati o‘qilmadi {k}'); continue
            o['son']+=1; v=natija(h['m'],h['a']); teng=all(h['m']) and np.hypot(*v)<=IQ; o['oqish'].append([f'namoyish {k}: m={h["m"]} a={h["a"]}','muvozanat',str(h['q']),int(bool(teng)),'']); o['asb']+=1
            if bool(h['q'])!=bool(teng): X(f'namoyish {k}: muvozanat {h}')
        await p.evaluate("()=>{window.__rate=1}"); await p.click('#d-play'); await p.wait_for_timeout(600); await p.click('#d-key'); await p.wait_for_timeout(400); z=await p.evaluate(st)
        if not z['n'].startswith('2 /'): X(f'keyingi {z}')
        await p.click('#d-old'); await p.wait_for_timeout(300); z=await p.evaluate(st)
        if not z['n'].startswith('1 /'): X(f'oldingi {z}')
        await p.click('.rejim [data-rejim=ozim]'); await p.wait_for_timeout(300)
        if any(a[0] for a in (await p.evaluate(st))['a']): X('rejim almashganda ovoz to‘xtamadi')
        # 2) model: belgilangan holatlar
        await p.check('#matnli')
        for nom,m,a in HOLAT:
            y=await p.evaluate("([m,a])=>__S.qoy(m,a)",[m,a]); await p.wait_for_function("()=>{const h=F10LAB.holat(),S=F10LAB.stol();return Math.abs(h.x-h.nishon.x)<1e-9&&Math.abs(h.y-h.nishon.y)<1e-9&&S.q.every((g,i)=>Math.abs(((g.rotation.y*180/Math.PI-h.a[i])%360+540)%360-180)<.05)}",timeout=15000); await p.evaluate("()=>__S.kad(3)"); z=await p.evaluate("()=>__S.oqi()"); h=z['h']; o['son']+=1
            if h['a']!=a or h['m']!=m: X(f'{nom}: qo‘yilmadi {h}'); continue
            for i in range(3):
                n=sum(map(int,re.findall(r'\d+',z['mo'][i]))); o['asb']+=1; o['oqish'].append([nom,f'm{i+1}',z['mo'][i],m[i],'g'])
                if n!=m[i]: X(f"{nom}: {i+1}-ip yuki {z['mo'][i]!r}, kerak {m[i]}")
                g=int(re.match(r'\d+',z['ao'][i]).group()); o['asb']+=1; o['oqish'].append([nom,f'θ{i+1}',z['ao'][i],a[i],'°'])
                if g!=a[i]: X(f"{nom}: {i+1}-burchak {z['ao'][i]!r}")
                y3=(50 if z['il'][i] else 0)+sum(int(re.search(r'\d+',x).group()) for x in z['y'][i]); o['asb']+=1; o['oqish'].append([nom,f'3D yuklar {i+1}',f"{z['il'][i]} {z['y'][i]}",m[i],'g'])
                if y3!=m[i]: X(f"{nom}: 3D sahnadagi yuk {z['il'][i]} {z['y'][i]}, kerak {m[i]}")
                d=((z['q'][i]-a[i])%360+540)%360-180; o['asb']+=1; o['oqish'].append([nom,f'3D qisqich {i+1}',f"{z['q'][i]:.2f}",a[i],'°'])
                if abs(d)>.06: X(f"{nom}: qisqich burchagi {z['q'][i]}")
                L=.0135+.058*G*m[i]/1000 if m[i] else 0; o['asb']+=1; o['oqish'].append([nom,f'strelka {i+1}',f"{z['o'][i][1]:.4f}" if z['o'][i][0] else 'yo‘q',round(L,6),'m'])
                if bool(z['o'][i][0])!=bool(m[i]) or m[i] and abs(z['o'][i][1]-L)>5e-4: X(f"{nom}: strelka {z['o'][i]}, kerak {L:.4f}")
            v=natija(m,a); teng=all(m) and np.hypot(*v)<=IQ; w=halqa(m,a) if any(m) else (0,0); o['asb']+=2; e=math.hypot(h['x']-w[0],h['y']-w[1]); o['oqish']+=[[nom,'muvozanat',str(h['markazda']),int(bool(teng)),''],[nom,'halqa siljishi',f"{1000*math.hypot(h['x'],h['y']):.2f}",round(1000*math.hypot(*w),3),'mm']]
            if bool(h['markazda'])!=bool(teng) or ('ok' in z['k'].split())!=bool(teng): X(f"{nom}: muvozanat {h['markazda']} {z['k']}, |F|={np.hypot(*v):.4f}")
            if e>4e-4: X(f"{nom}: halqa {h['x']*1000:.2f},{h['y']*1000:.2f} mm, mustaqil {w[0]*1000:.2f},{w[1]*1000:.2f}")
            if math.hypot(z['hal'][0]-h['x'],z['hal'][1]-h['y'])>1e-6: X(f"{nom}: 3D halqa {z['hal']} {h['x'],h['y']}")
            xb('holat '+nom,z['t'])
        # 3) noto'g'ri amallar
        await p.evaluate("()=>__S.qoy([150,200,300],[0,90,200])"); await p.click('#sht'); xb('muvozanatsiz shtift',await T('#b-xb'),'no' in await p.get_attribute('#b-xb','class'))
        await p.evaluate("()=>__S.set('a2',95)"); xb('12° dan yaqin',await T('#b-xb'),(await p.evaluate("()=>F10LAB.holat().a[2]"))==200)
        await p.click('#q-tek'); xb('bo‘sh jadval',await T('#q-xb')); await p.click('#j-tek'); s=await T('#j-xb'); xb('jihoz tanlanmagan',s,'no' in await p.get_attribute('#j-xb','class'))
        for i in range(4): await p.check(f'#j{i}')
        await p.click('#j-tek'); xb('jihoz to‘g‘ri',await T('#j-xb'),'ok' in await p.get_attribute('#j-xb','class'))
        # 4) variantlar: kalit va mustaqil yechim, 5 g / 1° to'rida bajarilishi
        seen={}; JF=[(150,200),(200,150),(100,180),(180,100),(140,200),(200,140),(120,200),(200,240)]; AL=[40,45,50,55,60,80,85,90,95,100,120,125,130,135,140]
        def tek(m1,m2,al,n):
            v=natija([m1,m2],[0,al]); F=float(np.hypot(*v)); th=(math.degrees(math.atan2(v[1],v[0]))+180)%360; b,nn=VAR(m1,m2,al); o['oq']+=2; o['katak']+=[[f'{m1} va {m2}',al,'F',round(n['F'],9),round(F,9),round(.02*F,9)],[f'{m1} va {m2}',al,'theta3',round(n['a'],9),round(th,9),1.01]]
            if abs(n['F']-F)>1e-9 or abs((n['a']-th+540)%360-180)>1e-7: X(f'kalit {m1},{m2} α={al}: {n} mustaqil {F:.6f} {th:.4f}')
            o.setdefault('bajariladi',[0,0])[0 if nn else 1]+=1     # dastur (Zd) faqat bajariladigan variantni taklif qiladi — pastda taklif etilganlari tekshiriladi
        for _ in range(40):                                  # «Yangi urinish» tugmasi: variantlar ro'yxatdan va har uch guruhdan bittadan
            u=await p.evaluate("()=>{const u=F10LAB.urinish();return [u.m1,u.m2,u.q.map((q,i)=>[q.al,F10LAB.nazariy(i)])]}"); seen[(u[0],u[1],*[x[0] for x in u[2]])]=1
            if (u[0],u[1]) not in JF or [AL.index(x[0])//5 for x in u[2]]!=[0,1,2]: X(f'kutilmagan variant {u}')
            for al,n in u[2]:
                v=natija([u[0],u[1]],[0,al])
                if abs(n['F']-np.hypot(*v))>1e-9: X(f'variant {u}')
                b,nn=VAR(u[0],u[1],al); o['taklif']=o.get('taklif',0)+1
                if not nn: X(f'taklif etilgan variantda muvozanat topilmaydi {u[0]},{u[1]} α={al}: eng yaqini {b}')
            await p.click('#yangi')
        if len(seen)<6: X(f'«Yangi urinish» variantni almashtirmayapti {list(seen)}')
        N=await p.evaluate("([J,A])=>{const u=F10LAB.urinish(),e=JSON.stringify(u),R=[];for(const[a,b]of J)for(const al of A){u.m1=a;u.m2=b;u.q[0].al=al;R.push([a,b,al,F10LAB.nazariy(0)])}const k=JSON.parse(e);u.m1=k.m1;u.m2=k.m2;u.q[0].al=k.q[0].al;return R}",[JF,AL])      # hamma 8*15 variant
        for m1,m2,al,n in N: tek(m1,m2,al,n)
        o['var']=len(N); xb('yangi urinish',await T('#q-xb'))
        # 5) to'liq tajriba: surgich, ±, shtift, qayd, jadval, grafik, baho
        u=await p.evaluate("()=>{const u=F10LAB.urinish();return [u.m1,u.m2,u.q.map(q=>q.al)]}"); await p.evaluate("()=>__S.qoy([50,50,50],[0,120,240])"); await p.click('#qayd'); xb('shart bajarilmagan',await T('#b-xb'),'no' in await p.get_attribute('#b-xb','class'))
        Y=[]
        for r,al in enumerate(u[2]):
            await p.click(f'#jt [data-q="{r}"]'); (_,m3,a3),nn=VAR(u[0],u[1],al); await p.evaluate("([m,a])=>__S.qoy(m,a)",[[u[0],u[1],m3+5 if m3<400 else m3-5],[0,al,(a3+1)%360]])
            await p.click('#qayd'); xb(f'{r+1}-qator: markazda emas',await T('#b-xb'),'no' in await p.get_attribute('#b-xb','class'))
            await p.click(f'[data-y="2"][data-d="{-5 if m3<400 else 5}"]'); await p.click('[data-b="2"][data-d="-1"]'); h=await p.evaluate("()=>F10LAB.holat()")
            if h['m']!=[u[0],u[1],m3] or h['a']!=[0,al,a3] or not h['markazda']: X(f'{r+1}-qator: ± tugmalari {h} kerak {m3} {a3}')
            await p.click('#qayd'); xb(f'{r+1}-qator: shtift olinmagan',await T('#b-xb'),'no' in await p.get_attribute('#b-xb','class')); await p.click('#sht'); h=await p.evaluate("()=>F10LAB.holat()")
            if h['shtift'] or not h['markazda']: X(f'{r+1}-qator: shtift olinmadi {h}')
            await p.click('#qayd'); xb(f'{r+1}-qator: qayd etildi',await T('#b-xb'),'ok' in await p.get_attribute('#b-xb','class')); F=float(np.hypot(*natija([u[0],u[1]],[0,al]))); Y.append((m3,a3,G*m3/1000,F))
        for r,y in enumerate(Y):
            for k,v,d in zip(('m3','a3','F3','Fh'),(y[0]+20,(y[1]+7)%360,y[2]*1.4,y[3]*.93),(0,0,3,3)): await p.fill(f'#t{r}{k}',fmt(v,d,l))
        await p.click('#q-tek'); s=await T('#q-xb'); n=await p.evaluate("()=>[document.querySelectorAll('#jt td.no').length,document.querySelectorAll('#jt td.ok').length]"); xb('noto‘g‘ri jadval',s,n==[12,0])
        qt=await p.evaluate("()=>document.querySelector('#q-xb').innerHTML.split(/<br[^>]*>/)"); o['maslahat']=qt; NQ={'uz':r'^\d-qator\. (?!.*qator)','ru':r'^Строка \d\. (?!.*Строка)','en':r'^Row \d\. (?!.*Row)'}[l]
        if len(qt)!=12 or not all(re.match(NQ,re.sub('<[^>]+>','',x)) for x in qt): X(f'maslahat qatorlari {qt[:4]}')
        for nom,qq in (('harf yozilgan','abc'),('bo‘sh qoldirilgan',''),('manfiy son','-5')):
            await p.evaluate("()=>{document.querySelector('#q-xb').textContent=''}"); await p.fill('#t0m3',qq); await p.click('#q-tek'); n=await p.evaluate("()=>document.querySelector('#t0m3').parentElement.className"); xb('m₃: '+nom,await T('#q-xb'),n=='no')
        for r,y in enumerate(Y):
            for k,v,d in zip(('m3','a3','F3','Fh'),y,(0,0,3,3)): await p.fill(f'#t{r}{k}',fmt(v,d,l))
        await p.click('#q-tek'); n=await p.evaluate("()=>[document.querySelectorAll('#jt td.no').length,document.querySelectorAll('#jt td.ok').length]"); xb('to‘g‘ri jadval',await T('#q-xb'),n==[0,12]); o['oq']+=12
        o['graf']=await p.evaluate("()=>[document.querySelectorAll('#graf circle').length,!!document.querySelector('#graf path.eg'),[...document.querySelectorAll('#graf text')].some(t=>/NaN|undefined/.test(t.textContent))]")
        if o['graf']!=[3,True,False]: X(f"grafik {o['graf']}")
        # grafik nuqtalari: F3(alfa) piksel o'rnidan qaytarib hisoblanadi
        g=await p.evaluate("()=>{const L=[...document.querySelectorAll('#graf line.to')].filter(e=>e.getAttribute('y1')===e.getAttribute('y2')).map(e=>+e.getAttribute('y1'));return {k:[...document.querySelectorAll('#graf circle')].map(e=>[+e.getAttribute('cx'),+e.getAttribute('cy')]),L}}"); bir=g['L'][0]-g['L'][1]
        for (cx,cy),al,y in zip(g['k'],u[2],Y):
            A=(cx-48)/356*180; F3=(g['L'][0]-cy)/bir; o['asb']+=2; o['oqish']+=[['grafik','α',f'{A:.1f}',al,'°'],['grafik','F3',f'{F3:.3f}',round(y[2],3),'N']]
            if abs(A-al)>.2 or abs(F3-y[2])>.02: X(f'grafik nuqtasi {A:.1f},{F3:.3f} kerak {al},{y[2]:.3f}')
        await p.fill('#faraz',{'uz':'Agar burchak kattalashsa, kuch kamayadi, chunki kuchlar bir-birini so‘ndiradi','ru':'Если угол растёт, сила уменьшается, потому что силы частично гасят друг друга','en':'If the angle grows, the force falls because the forces partly cancel'}[l]); await p.fill('#xulosa',{'uz':'Faraz tasdiqlandi: burchak kattalashganda F₃ kamaydi. Noaniqlik sababi blokdagi ishqalanish','ru':'Гипотеза подтвердилась: при росте угла F₃ уменьшилась. Причина погрешности — трение в блоке','en':'The hypothesis holds: F₃ fell as the angle grew. The uncertainty comes from pulley friction'}[l])
        await p.check('#oz02'); await p.check('#oz12'); b=await p.evaluate("()=>[...document.querySelectorAll('#ball li b')].map(e=>e.textContent.trim())"); xb('ball',await T('#ball'),[re.sub(r'\s','',x) for x in b]==['2/2']*4+['8/8']); await p.click('#saqla'); xb('saqlash',await T('#s-xb'),'8/8' in re.sub(r'\s','',await T('#tarix'))); o['tortta']=1
        # 6) qisqichni sudrash, kameralar, 2D, matnlar
        await p.evaluate("()=>__S.qoy([150,200,250],[0,90,200])"); await p.click('[data-kam=tepa]'); await p.wait_for_timeout(1300); a=await p.evaluate("()=>__S.px(2)"); d=await p.evaluate("()=>__S.px(2,300)"); await p.mouse.move(*a); await p.mouse.down(); await p.mouse.move((a[0]+d[0])/2,(a[1]+d[1])/2,steps=4); await p.mouse.move(*d,steps=4); await p.mouse.up(); h=await p.evaluate("()=>F10LAB.holat().a"); o['sudrash']=h
        if abs(h[2]-300)>1 or h[:2]!=[0,90]: X(f'sudrash: {h}, kerak 300°')
        o['kam']=await p.evaluate("()=>[...document.querySelectorAll('[data-kam]')].map(b=>{b.click();return b.dataset.kam+':'+b.getAttribute('aria-pressed')})")
        if any(x.endswith('false') for x in o['kam']): X(f"kamera {o['kam']}")
        o['yl']=await p.evaluate("()=>[...document.querySelectorAll('#yorliq .yl')].map(e=>e.textContent)"); await p.click('#k2'); await p.evaluate("()=>__S.kad(3)"); z=await p.evaluate("()=>{const c=document.querySelector('#c2d'),x=c.getContext('2d').getImageData(0,0,c.width,c.height).data,s=new Set();for(let i=0;i<x.length;i+=4*97)s.add(x[i]+','+x[i+1]+','+x[i+2]+','+x[i+3]);return [!c.hidden,s.size]}")
        if not z[0] or z[1]<6: X(f'2D ko‘rinish {z}')
        await p.click('#k2'); await p.click('#qaytar'); h=await p.evaluate("()=>F10LAB.holat()")
        if h['m']!=[0,0,0]: X(f'yuklarni olish {h}')
        bo=await p.evaluate("()=>(document.body.innerText.match(/undefined|NaN|\\[object/g)||[])")
        if bo: X(f'matnda {bo}')
    except Exception as e: X('TO‘XTADI '+repr(e)[:400])
    for k in('console','pageerror','failed','bad'):
        z=[x for x in log[k] if not('ERR_ABORTED' in x and k=='failed')]
        if z: X(f'{k}: {z[:3]}')
    o['q']=0; o['zaxira']=None; o['s']=round(time.time()-t0,1); await c.close(); return o
async def main(nom):
    import functools; VAR=functools.lru_cache(None)(tenglash); srv,port=server.start(R); f=f's2/natija/lab-{nom}.jsonl'; L=sys.argv[2:] or list(PRE)
    async with async_playwright() as pw:
        br=await bt.launch(pw); Z=await asyncio.gather(*[bitta(br,port,l,VAR) for l in L])
        E=[x for x in open(f,encoding='utf-8')] if os.path.exists(f) else []; E=[x for x in E if not(json.loads(x)['t']=='1-1' and json.loads(x)['l'] in L)]
        for z in Z: z['br']=br.version; E.append(json.dumps(z,ensure_ascii=False)+'\n')
        open(f,'w',encoding='utf-8').writelines(E); await br.close()
    for z in Z: print(z['l'],'xato',len(z['xato']),'holat',z['son'],'ko‘rsatkich',z['asb'],'variant',z['var'],'katak',z['oq'],'namoyish',z.get('namoyish'),'xabar',len(z['xabar']),z['s'],'s'); [print('   ',x[:420]) for x in z['xato'][:14]]
if __name__=='__main__': asyncio.run(main(sys.argv[1]))
