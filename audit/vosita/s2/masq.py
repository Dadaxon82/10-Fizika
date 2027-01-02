# Mashq/masala sahifalaridagi 918 masala x 3 til: bo'sh, xato, birliksiz, to'g'ri (mustaqil yechim), yordam, yechim, yangi variant, qayta.
# python -m s2.masq <mashq|masala> [nom] [mavzular...]   ILDIZ=<papka> — boshqa nusxani sinash
ILDIZ=__import__('os').environ.get('F10_ILDIZ') or __import__('os').path.abspath(__file__+'/../../../..').replace('\\','/')   # loyiha papkasi
VOSITA=__import__('os').path.abspath(__file__+'/../..').replace('\\','/')
import sys,json,re,math
from bt import *
from s2.tuz import T,PRE
from s2.birlik import koef,kalit
RU={k:v for k,v in (x.split('=') for x in 'm=м s=с kg=кг g=г mg=мг μg=мкг t=т N=Н kN=кН MN=МН mN=мН μN=мкН nN=нН J=Дж kJ=кДж MJ=МДж mJ=мДж μJ=мкДж nJ=нДж W=Вт kW=кВт MW=МВт mW=мВт Pa=Па kPa=кПа MPa=МПа GPa=ГПа V=В kV=кВ MV=МВ mV=мВ A=А mA=мА μA=мкА C=Кл mC=мКл μC=мкКл nC=нКл pC=пКл F=Ф mF=мФ μF=мкФ nF=нФ pF=пФ Ω=Ом mΩ=мОм kΩ=кОм Hz=Гц kHz=кГц MHz=МГц K=К l=л ml=мл mol=моль mmol=ммоль h=ч min=мин ms=мс ns=нс km=км cm=см mm=мм μm=мкм nm=нм rad=рад eV=эВ keV=кэВ MeV=МэВ'.split())}
MAX={'kW·h':'J','A·h':'C','Ω·mm²/m':'Ω·m','%':'','°':'°','g/m':'kg/m','l/min':'m³/s','l/s':'m³/s','km/h':'m/s'}
def siu(u):
    if u in MAX: return MAX[u]
    def b(m):
        x=m[0]
        if x in('g','mg','μg','t','kg'): return 'kg'
        if x in('l','ml'): return 'm³'
        if x in('h','min','ms','ns','s'): return 's'
        if x in('eV','keV','MeV'): return 'J'
        for a in('Pa','Hz','mol','rad','N','J','W','V','A','C','F','Ω','K','m'):
            if x==a or (x.endswith(a) and len(x)==len(a)+1): return a
        raise KeyError(u)
    return re.sub(r'[A-Za-zμΩ]+',b,u)
P={}
for t in T:
    if t=='1-1': d=json.load(open('fiz/1-1-masala.json',encoding='utf-8'))
    else:
        d={}
        for pg in('mashq','masala'):
            s=open((os.environ.get('ILDIZ') or ROOT)+f'/js/p-{t}-{pg}.js',encoding='utf-8').read(); d[pg]=json.loads(s[s.index('=')+1:].strip().rstrip(';'))
    N={(r['sahifa'],r['id'][-3:]):r for r in json.load(open(f'fiz/natija/{t}.json',encoding='utf-8')) if r['tur']=='masala'}
    for pg in('mashq','masala'):
        for p in d[pg]:
            m=p['m']; n=N[(pg,p['id'][-3:])]; _,q=kalit(m); top=m['top']
            P[(t,pg,p['id'])]={'J':[n['kutilgan'],n['birlik'] or ''],'q':q,'kerak':any(abs(koef(b['u'])-1)>1e-15 and not b.get('erkin') for b in m['ber']),
             'SI':{b['s']:[b['v']*koef(b['u']),siu(b['u'])] for b in m['ber'] if abs(koef(b['u'])-1)>1e-15 and not b.get('erkin')},
             'H':[n['kutilgan']*koef(n['birlik'] or ''),siu(top.get('u',''))],'Y':[[kalit(m,v)[0],top.get('u','')] for v in m['yangi']]}
JS=r"""async(D)=>{const w=ms=>new Promise(r=>setTimeout(r,ms)),l=D.til,out=[],XB={};
const son=v=>{let s=String(+(+v).toPrecision(9));if(/e/.test(s)){const[a,b]=s.split('e');s=a+'·10^'+(+b)}return l==='en'?s:s.replace('.',',')};
const bir=u=>l==='ru'?u.replace(/[A-Za-zμΩ]+/g,x=>D.RU[x]??x):l==='uz'?u.replace('km/h','km/soat'):u;
const yoz=(v,u)=>son(v)+(u?(u==='°'?'':' ')+bir(u):'');
const boshqa=u=>/^(kg|g|mg|μg|t)$/.test(u)?'s':'kg';
for(const k of F10M.K){const p=k.p,m=k.m,f=k.f,id=p.id,d=D.P[id],r={id,xato:[],n:0};out.push(r);
 const F=n=>[...f.querySelectorAll('[data-f]')].find(e=>e.dataset.f===n),R=(n,v)=>[...f.querySelectorAll('input[type=radio]')].find(e=>e.name===n&&e.value===String(v));
 const inp=(n,v)=>{const e=F(n);if(!e){r.xato.push(['maydon yo‘q',n]);return}e.value=v;e.dispatchEvent(new Event('input',{bubbles:true}))},rad=(n,v)=>{const e=R(n,v);if(!e){r.xato.push(['radio yo‘q',n,v]);return}e.click()};
 const tug=o=>k.el.querySelector(`[data-o="${o}"]`).click();
 const qsub=()=>m.ifoda.replace(/[A-Za-zα-ωΑ-Ω][A-Za-zα-ωΑ-Ω0-9]*/g,x=>x in d.q?'('+son(d.q[x])+')':x);
 const S={};for(const b of m.ber)S['ber-'+b.s]=yoz(b.v,b.u);for(const s in d.SI)S['si-'+s]=yoz(d.SI[s][0],d.SI[s][1]);S.formula=m.top.s+'='+m.ifoda;S.ifoda=m.ifoda;S.qoy=qsub();S.hisob=yoz(d.H[0],d.H[1]);S.javob=yoz(d.J[0],d.J[1]);
 const RR={['top']:m.top.s,['si']:d.kerak?'ha':'yoq',['t-xulosa']:m.xulosa.a};for(const o of m.oldin??[])RR['t-'+o.k]=o.a;
 const toldir=(o={},rr={})=>{for(const[n,v]of Object.entries({...RR,...rr}))rad(id+'-'+n,v);for(const[n,v]of Object.entries({...S,...o}))inp(n,v)};
 const yub=()=>{f.requestSubmit();r.n++;const h=f.querySelector('.tsh'),b={};f.querySelectorAll('[data-b]').forEach(e=>{const q=e.querySelector('.qx');b[e.dataset.b]=[e.classList.contains('ok')?'ok':e.classList.contains('xato')?'xato':e.classList.contains('bogliq')?'bogliq':'',q&&!q.hidden?q.textContent.trim():'']});const m=h.firstChild?h.textContent.trim():'';return{c:h.hidden?null:h.className.replace('tsh','').trim(),m,b}};
 const xb=x=>{for(const v of Object.values(x.b))if(v[1])XB[v[1]]=(XB[v[1]]??id);XB[x.m.replace(/\d+ \/ \d+.*$/,'')]??=id};
 // 1) yechim urinishsiz ochilmaydi, bo'sh yuborish
 tug('qayta');tug('yechim');{const h=f.querySelector('.tsh'),y=f.querySelector('.ych');if(!(h.className==='tsh info'&&!h.hidden&&y.hidden))r.xato.push(['yechim urinishsiz',h.className,y.hidden]);XB[h.textContent.trim()]??=id}
 let x=yub();xb(x);if(x.c!=='info'||Object.values(x.b).some(b=>b[0]==='ok'&&b!==x.b.si)&&Object.entries(x.b).some(([n,b])=>b[0]==='ok'))r.xato.push(['bosh',x.c,x.m.slice(0,90)]);
 // 2) to'g'ri
 toldir();x=yub();r.togri=[S.javob,x.c];if(x.c!=='ok'||Object.values(x.b).some(b=>b[0]!=='ok'))r.xato.push(['TOGRI',x.c,x.m.slice(0,160),Object.entries(x.b).filter(([n,b])=>b[0]!=='ok').map(([n,b])=>n+':'+b.join('/')).join(' ; '),S.formula,S.qoy,S.hisob,S.javob]);xb(x);
 const st=k.el.querySelector('.mk-st');if(!st.classList.contains('ok')||!st.textContent.includes('✓'))r.xato.push(['holat',st.className,st.textContent]);
 // 3) yechim
 tug('yechim');{const y=f.querySelector('.ych'),L=[...y.querySelectorAll('li')],t=y.textContent,j=[...y.querySelectorAll('li')].at(-2)?.textContent??'';if(y.hidden||L.length!==(m.oldin?10:9)||y.querySelector('.katex-error')||/undefined|NaN|\bnull\b|\\/.test(L.map(e=>{const c=e.cloneNode(true);c.querySelectorAll('.katex').forEach(q=>q.remove());return c.textContent}).join(' ')))r.xato.push(['yechim',L.length,t.slice(0,200)]);r.yechim=j.slice(0,60);r.formula=L[(m.oldin?1:0)+3]?.textContent.slice(0,120)}
 // 4) yangi variantlar
 for(let i=0;i<m.yangi.length;i++){const y=f.querySelector('.yng'),nom=k.yi%m.yangi.length,Y=d.Y[nom],yj=f.querySelector(`[id="${id}-yj"]`);if(y.hidden||!yj){r.xato.push(['yangi yo‘q',i]);break}const yb=y.querySelector('.yb').textContent;if(/undefined|NaN/.test(yb))r.xato.push(['yb',yb]);
  const T=v=>{yj.value=v;tug('ytek');r.n++;const e=f.querySelector('.yx');XB[e.textContent.trim()]??=id;return e.className};
  const a=[T(''),T(yoz(Y[0]*1.5+(Y[0]===0?1:0),Y[1])),Y[1]?T(son(Y[0])):'yx tsh no',Y[1]?T(son(Y[0])+' '+bir(boshqa(Y[1]))):'yx tsh no'],b=T(yoz(Y[0],Y[1]));if(a.some(c=>c!=='yx tsh no')||b!=='yx tsh ok')r.xato.push(['yangi'+nom,a.join('|'),b,yoz(Y[0],Y[1]),yb]);(r.yangi??=[]).push([nom,yb.slice(0,140),yoz(+Y[0].toPrecision(4),Y[1])]);
  const rf=[...f.querySelectorAll('[data-o=ref]')];if(rf.length<2||rf[0].closest('.rf').hidden)r.xato.push(['ref',rf.length]);else{rf[1].click();if([...f.querySelectorAll('[data-o=ref]')][1].getAttribute('aria-pressed')!=='true')r.xato.push(['ref bosilmadi'])}
  tug('qayta');if([...f.querySelectorAll('[data-f]')].some(e=>e.value&&e.dataset.f!=='qoralama')||f.querySelector('input[type=radio]:checked')||!f.querySelector('.tsh').hidden||!f.querySelector('.ych').hidden||!f.querySelector('.yng').hidden)r.xato.push(['qayta tozalanmadi']);toldir();x=yub();if(x.c!=='ok')r.xato.push(['qayta keyin',x.c,x.m.slice(0,100)])}
 // 5) xatolar: har biri to'g'ri holatdan bitta farq
 const N=(nom,b,o,rr,kut)=>{toldir(o,rr);const x=yub();xb(x);const h=x.b[b]?.[0];if(x.c==='ok'||x.c===null||!(kut??['xato','bosh','bogliq','']).includes(h)&&h==='ok')r.xato.push(['RAD ETILMADI '+nom,x.c,h,JSON.stringify(o??rr).slice(0,140)]);return x};
 const b0=m.ber[0];N('ber son','ber',{['ber-'+b0.s]:yoz(b0.erkin?b0.erkin[1]*5:b0.v*1.5+(b0.v===0?1:0),b0.u)});N('ber bosh','ber',{['ber-'+b0.s]:''});if(b0.u){N('ber birliksiz','ber',{['ber-'+b0.s]:son(b0.v)});N('ber birlik','ber',{['ber-'+b0.s]:son(b0.v)+' '+bir(boshqa(b0.u))})}
 for(const e of f.querySelectorAll('input[type=radio]'))if(e.name===id+'-top'&&e.value!==m.top.s)N('top '+e.value,'top',{},{top:e.value});
 N('si','si',{},{si:d.kerak?'yoq':'ha'});for(const s in d.SI){N('si son','si',{['si-'+s]:yoz(d.SI[s][0]*10,d.SI[s][1])});break}
 N('ayniyat','formula',{formula:m.top.s+'='+m.top.s});N('sintaksis','formula',{formula:m.top.s+'=('+m.ifoda});N('notanish','formula',{formula:m.top.s+'=ZQ*2'});
 r.xf=[];for(const z of m.xato){const x=N('xato formula '+z.i,'formula',{formula:m.top.s+'='+z.i,ifoda:z.i});r.xf.push([z.i,z.m,x.b.formula?.[0],(x.b.formula?.[1]??'').slice(0,90)])}
 N('ifoda','ifoda',{ifoda:m.ifoda+'*3'});N('ifoda nomalum','ifoda',{ifoda:m.top.s});N('qoy','qoy',{qoy:'('+S.qoy+')*3'});N('hisob','hisob',{hisob:yoz(d.H[0]*1.5,d.H[1])});N('javob','javob',{javob:yoz(d.J[0]*1.5+(d.J[0]===0?1:0),d.J[1])});N('javob bosh','javob',{javob:''});if(d.J[1]){N('javob birliksiz','javob',{javob:son(d.J[0])});N('javob birlik','javob',{javob:son(d.J[0])+' '+bir(boshqa(d.J[1]))})}
 m.xulosa.v.forEach((v,i)=>{if(i!==m.xulosa.a){const x=N('xulosa '+i,'xulosa',{},{'t-xulosa':i});const kut=(m.xulosa.x[i]??m.xulosa.q)[l];if(!x.b.xulosa?.[1])r.xato.push(['xulosa izohsiz',i])}});
 for(const o of m.oldin??[])o.v.forEach((v,i)=>{if(i!==o.a)N('oldin '+i,'oldin',{},{['t-'+o.k]:i})});
 // 6) yordamlar + formula yordamdan
 tug('qayta');for(let i=0;i<p.yor.length+1;i++)tug('yordam');{const L=[...f.querySelectorAll('.yor li')];if(L.length!==p.yor.length||L.some(e=>!e.textContent.trim()||/undefined|\$|\\/.test(e.textContent)))r.xato.push(['yordam',L.length,p.yor.length]);r.yor=L.map(e=>e.textContent.slice(0,120))}
 {const y=k.fm();const e=F('formula');toldir({formula:y.trim().replace(/\.$/,'')});const x=yub();r.fm=[y,x.b.formula?.[0],x.b.formula?.[1]]}
 r.shart=[...k.el.querySelectorAll('.shart [data-g]')].map(e=>e.textContent.trim()).join(' ');tug('qayta');await w(0)}
return {out,XB,ov:localStorage.getItem('f10:ovozli')}}"""
SAQ=r"""()=>{const k=F10M.K[0],e=[...k.f.querySelectorAll('[data-f]')][0];return[e.dataset.f,e.value]}"""
async def bir(br,port,pg,l,t):
    t0=time.time(); c=await ctx(br); await c.add_init_script("try{localStorage.setItem('f10:ovozli','false')}catch{}"); p=await c.new_page(); log=watch(p)
    try:
        await p.goto(f'http://localhost:{port}/10-Fizika/{PRE[l]}{pg}-{t}.html',wait_until='load',timeout=45000); a=time.time()-t0; await p.wait_for_function('window.F10M&&window.katex',timeout=15000)
        D={'til':l,'RU':RU,'P':{k[2]:v for k,v in P.items() if k[:2]==(t,pg)}}; r=await p.evaluate(JS,D); b=time.time()-t0-a
        if l=='uz':   # saqlanish: yozib, sahifani qayta ochish
            await p.evaluate("()=>{const k=F10M.K[0],e=[...k.f.querySelectorAll('[data-f]')][0];e.value='12,5 kg';e.dispatchEvent(new Event('input',{bubbles:true}))}"); await p.reload(wait_until='load'); await p.wait_for_function('window.F10M'); r['saq']=await p.evaluate(SAQ)
        r['vaqt']=[round(a,1),round(b,1)]
    finally: await c.close()
    log['console']=[x for x in log['console'] if 'ERR_FAILED' not in x]; return pg,l,t,r,{k:v for k,v in log.items() if v}
def tahlil(pg,nom,kerak=None):
    """jsonl natijalarini yig'ish"""
    f=f's2/natija/masq-{pg}-{nom}.jsonl'; Z={}
    for q in open(f,encoding='utf-8'):
        z=json.loads(q); Z[(z['mavzu'],z['til'])]=z
    Z=[Z[k] for k in sorted(Z,key=lambda k:(T.index(k[0]),k[1]))]; aj=0
    for d in Z:
        t,l=d['mavzu'],d['til']
        if d['log']: print(t,l,'LOG',json.dumps(d['log'],ensure_ascii=False)[:300])
        if l=='uz' and d.get('saq',[0,''])[1]!='12,5 kg': print(t,l,'SAQLANMADI',d.get('saq'))
        for o in d['out']:
            for x in o['xato']: aj+=1; print(t,l,o['id'],*[str(y)[:230] for y in x],sep=' | ')
    print(pg,'sahifa',len(Z),'og‘ish',aj,'masala',sum(len(z['out']) for z in Z),'yuborish',sum(o['n'] for z in Z for o in z['out']),'to‘g‘ri qabul',sum(o['togri'][1]=='ok' for z in Z for o in z['out']),'brauzer',{z['brauzer'] for z in Z}); return Z
async def main(pg,nom,TT):
    """natija har sahifadan keyin yoziladi; tugaganlari qayta yurmaydi; QISM=i/n — ro'yxatning bir bo'lagi; CHEGARA — sekund"""
    f=f's2/natija/masq-{pg}-{nom}.jsonl'; bor=set()
    if os.path.exists(f): bor={(z['mavzu'],z['til']) for z in map(json.loads,open(f,encoding='utf-8'))}
    i,n=map(int,(os.environ.get('QISM') or '0/1').split('/')); J=[(t,l) for t in TT for l in PRE][i::n]; J=[j for j in J if j not in bor]; T0=time.time(); lim=float(os.environ.get('CHEGARA') or 1e9)
    s,port=server.start(os.environ.get('ILDIZ') or ROOT); xt=[]
    async with async_playwright() as pw:
        br=await pw.chromium.launch(channel='msedge',headless=True,args=['--blink-settings=imagesEnabled=false']); v=br.version
        async def yur(t,l):
            if time.time()-T0>lim: xt.append((t,l,'vaqt')); return
            for u in range(2):
                try:
                    pg_,l_,t_,d,log=await bir(br,port,pg,l,t); break
                except Exception as e:
                    if u: xt.append((t,l,repr(e)[:200])); return
            with open(f,'a',encoding='utf-8') as h: h.write(json.dumps({'sahifa':pg,'til':l,'mavzu':t,**d,'log':log,'brauzer':v},ensure_ascii=False)+'\n')
        await gather(int(os.environ.get('PAR') or 5),[yur(t,l) for t,l in J]); await br.close()
    print(pg,'qism',i,n,'navbatda',len(J),'bajarilmadi',len(xt),xt[:4],round(time.time()-T0),'s')
if __name__=='__main__': tahlil(sys.argv[2],sys.argv[3]) if sys.argv[1]=='tahlil' else asyncio.run(main(sys.argv[1],sys.argv[2] if len(sys.argv)>2 else 'a',sys.argv[3:] or T))
