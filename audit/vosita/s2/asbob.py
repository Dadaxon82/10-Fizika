# 3D sahnadagi raqamli asboblar (ekranlar) ko'rsatgan son mustaqil hisobga mosmi: har karta va tajriba, surgichlarning eng kichik, o'rta, eng katta holatida.
#   python -m s2.asbob <nom> [uz…] [lab|mashq|masala] [mavzu…]   PAR, ESKI=<papka/>        python -m s2.asbob tahlil <nom>
ILDIZ=__import__('os').environ.get('F10_ILDIZ') or __import__('os').path.abspath(__file__+'/../../../..').replace('\\','/')   # loyiha papkasi
VOSITA=__import__('os').path.abspath(__file__+'/../..').replace('\\','/')
import asyncio,collections,json,math,os,re,sys,time
from umumiy import *
from s2.ovoz_farq import T,yukla
from s2.shkala import INIT
OL=r"""const Y=new Set,olch=(S,Q)=>{const R=[];for(const[n,q]of Q){if(n!=='bosh'){S.ozgart({...q});S.qv=0}S.chiz();const T=S.tj?.vaqt?S.tj.vaqt(S.q):0,o={n,q:{...S.q},T,E:[]};for(const f of T?[0,.37,1]:[1]){S.tq?.yur?.(S.q,T*f);const E=[];S.sc.traverse(e=>{const c=e.material?.map?.image;if(c?.getContext&&__sh.has(c)){let v=true;for(let p=e;p;p=p.parent)v=v&&p.visible;const t=__sh.get(c).t.map(x=>x[0]);if(v&&t.length===1&&/\d|\?/.test(t[0]))E.push(t[0])}});S.sc.traverse(e=>{const c=e.material?.map?.image;if(c?.getContext&&__sh.has(c))for(const x of __sh.get(c).t)Y.add(x[0])});o.E.push([f,E,S.tj?.olch?Object.fromEntries(Object.entries(S.tj.olch(S.q,T*f)).filter(([k,x])=>typeof x==='number').map(([k,x])=>[k,+x.toPrecision(7)])):{}])}R.push(o)}return R};"""
LAB=r"""async par=>{"""+OL+r"""const S=F10LAB.S,q0={...F10LAB.q},Q=[['bosh',q0]];S.toxta=true;for(const x of par)for(const v of[x.a,x.o,x.b])Q.push([x.k+'='+v,{...q0,[x.k]:v}]);F10LAB.qoy(q0);const R=olch(S,Q);return[{id:'lab',R,Y:[...Y]}]}"""
KARTA=r"""async()=>{"""+OL+r"""const O=[];for(const k of F10M.K){const p=k.p,q0={...p.sahna.q};if(!await k.och()){O.push({id:p.id,xato:'ochilmadi'});continue}const S=F10M.S;S.toxta=true;const q1={...S.q},Q=[['bosh',q1]];for(const i of k.el.querySelectorAll('[data-s]')){const a=+i.min,b=+i.max,s=+i.step||1,o=a+Math.round((b-a)/2/s)*s;for(const v of[a,o,b])Q.push([i.dataset.s+'='+v,{...q1,[i.dataset.s]:v}])}Y.clear();const R=olch(S,Q);O.push({id:p.id,t:p.sahna.t,R,Y:[...Y]})}return O}"""
async def main(nom,LL,PP,TT):
    f=f's2/natija/asbob-{nom}.jsonl'; bor={(o['mavzu'],o['sahifa'],o['til']) for o in map(json.loads,open(f,encoding='utf-8'))} if os.path.exists(f) else set(); E=os.environ.get('ESKI')
    J=[(t,pg,l) for t in TT for pg in PP for l in LL if not(t=='1-1' and pg=='lab') and (t,pg,l) not in bor]; s,port=server.start(ROOT); t0=time.time()
    async with async_playwright() as pw:
        br=await launch(pw); sem=asyncio.Semaphore(int(os.environ.get('PAR','4')))
        async def ish(t,pg,l):
            async with sem:
                if time.time()-t0>float(os.environ.get('CHEGARA','100000')): return
                c=await ctx(br); await c.add_init_script(INIT); p=await c.new_page(); p.set_default_timeout(90000); log=[]; p.on('pageerror',lambda e:log.append(str(e)[:200]))
                if E: await p.route(re.compile(r'/js/(masala|lab4)\.js'),lambda q:q.fulfill(path=E+('masala.js' if 'masala' in q.request.url else 'lab4.js'),content_type='text/javascript'))
                try:
                    await p.goto(url(port,l,f'{pg}-{t}'),wait_until='load')
                    if pg=='lab':
                        d=yukla(f'{ROOT}/js/l-{t}.js'.replace('\\','/')); await p.wait_for_function("window.F10LAB&&F10LAB.S&&F10LAB.S.tq&&document.querySelector('#yuk').hidden"); O=await p.evaluate(LAB,[{'k':x['k'],'a':x['a'],'b':x['b'],'o':x['a']+round((x['b']-x['a'])/2/(x.get('s') or 1e-9))*(x.get('s') or 1e-9)} for x in d['par']]); O[0]['t']=d['t']
                    else: await p.wait_for_function('window.F10M'); O=await p.evaluate(KARTA)
                except Exception as e: O=[{'id':'SAHIFA','xato':repr(e)[:300]}]
                await c.close(); open(f,'a',encoding='utf-8').write(json.dumps({'mavzu':t,'sahifa':pg,'til':l,'K':O,'log':log},ensure_ascii=False)+'\n')
        await asyncio.gather(*[ish(*j) for j in J]); await br.close()
    print('sahifa',len(J),round(time.time()-t0),'s'); tahlil(nom)
RUS={'кг':'kg','г':'g','т':'t','с':'s','Н':'N','Н·м':'N·m','Гц':'Hz','кПа':'kPa','К':'K','л':'l','мм':'mm','мН':'mN','мкН':'μN','В':'V','кВ':'kV','кВ/м':'kV/m','нФ':'nF','пФ':'pF','мкФ':'μF','мА':'mA','А':'A','г/моль':'g/mol'}
RUXSAT={'p','V','T','U','C','A','E','r','R','σ','ε','φ','E, r','+','−'}   # kattalik belgilari hamma tilda bir xil
g=9.8; ke=9e9; R_=8.31; e0=8.85e-12
def kut(t,q,f,m):
    """→ birlik -> mustaqil hisoblangan son(lar); f — harakat ulushi (1 — oxiri)"""
    r=math.radians; s=math.sqrt
    if t=='batC':
        C=q['C1']+q['C2'] if not q.get('tur') else q['C1']*q['C2']/(q['C1']+q['C2']); C+=q.get('C3',0); return {'μF':[q['C1'],q['C2'],q.get('C3',C),C],'V':[q['U']]}
    if t=='choz' and f==1: return {'mm':[q['F']*q['l']/(q['E']*1e9*q['S']*1e-6)*1000]}
    if t=='exolot': return {'s':[2*q['h']/q['v']*f]}
    if t=='gaz' and f==1:
        V,T=q['V'],q['T']; j=q.get('jar',0); n=q.get('nu',q.get('p',0)*q['V']/R_/q['T'] if q.get('p') else 0)
        if j in(1,2,4) and q.get('V2'): V=q['V2']
        if j==2: T=q['T']*V/q['V']
        if j==3 and q.get('T2'): T=q['T2']
        if j==4: T=q['T']*(q['V']/V)**(2/q.get('i',3))
        return {'l':[V],'K':[T],'kPa':[n*R_*T/V]}
    if t=='kal' and f==1:
        if q.get('tur')==1: return {'K':[min(373 if 'qayn' in q else 1e9,q['T1']+q['P']*q['tt']/(4200*q['m1']))]}      # qaynayotgan suvda harorat oshmaydi
        return {'K':[(4200*q['m1']*q['T1']+q['c2']*q['m2']*q['T2'])/(4200*q['m1']+q['c2']*q['m2'])]}
    if t=='kalit': return {'N·m':[q['F']*q['l']*math.sin(r(q['al']))]}
    if t=='kond':
        C=e0*q['eps']*q['S']*1e-4/(q['d']*1e-3); U=q['U']
        if q.get('uz'): U=q['U']*(e0*q.get('e0',q['eps'])*q['S']*1e-4/(q.get('d0',q['d'])*1e-3))/C
        return {'pF':[C*1e12],'nF':[C*1e9],'V':[U],'kV':[U/1000]}
    if t=='kulon': F=ke*abs(q['q1']*q['q2'])*1e-18/(q['r']/100)**2/q.get('eps',1); F=abs(ke*q['q1']*q['q3']*1e-18/(q['x3']/100)**2-ke*q['q2']*q['q3']*1e-18/((q['r']-q['x3'])/100)**2*(1 if q['x3']<q['r'] else -1)) if q.get('q3') else F; return {'mN':[F*1e3],'μN':[F*1e6],'N':[F]}
    if t=='lift': return {'N':[q['m']*(g+q['a'])],'kg':[q['m']]}
    if t=='mash': return {'K':[q['T1'],q['T2']]}
    if t=='mayatnik': return {'s':[4*2*math.pi*s(q['l']/q.get('gp',g))*f]}
    if t=='aylana': return {'s':[q['T']*f]}
    if t=='maydon':
        ex=ey=ph=0
        for Q,d in((q['q1'],0),(q.get('q2',0),q.get('d',0))):
            x,y=q['x']-d,q.get('y',0); h=math.hypot(x,y)/100
            if Q: E=ke*Q*1e-9/h**2; ex+=E*x/100/h; ey+=E*y/100/h; ph+=ke*Q*1e-9/h
        e=q.get('eps',1); return {'kV/m':[math.hypot(ex,ey)/1000/e],'V':[ph/e]}
    if t=='mol': return {'g':[q['m']],'g/mol':[q['M']]}
    if t=='panjara': return {'°C':[q['T']-273]}
    if t=='plast':
        E=q['U']/(q['d']/100)/1000; y=q['U']*(q.get('L',0)/100)**2/(4*q['d']/100*q.get('Uk',1e99))*1000
        return {'V':[q['U']],'kV':[q['U']/1000],'kV/m':[E],'mm':[y]}
    if t=='prujina': return {'s':[4*2*math.pi*s(q['m']/q['k'])*f]}
    if t=='rezonans': return {'Hz':[q['nu']]}
    if t=='shar' and f==1:
        E=0 if q['r']<q['R'] else ke*abs(q['q'])*1e-9/(q['r']/100)**2/1000; return {'kV/m':[E],'V':[ke*q['q']*1e-9/(max(q['r'],q['R'])/100)]}
    if t=='sim':
        Rr=q['ro']*1e-8*q['l']/(q['S']*1e-6)*(1+q.get('al',0)*(q['T']-293)); I=q['U']/Rr; return {'K':[q['T']],'mA':[I*1000],'A':[I],'V':[q['U']]}
    if t=='tolqin': return {'s':[4/q['nu']*f]}
    if t=='tomchi' and f==1: m1=2*math.pi*q['r']/1000*q['sig']/1000/g*1000; return {'g':[m1*n for n in(15,50,1)]}
    if t=='toqnash': return {'kg':[q['m1'],q['m2']],'t':[q['m1']/1000,q['m2']/1000],'g':[q['m1']*1000,q['m2']*1000]}
    if t=='tortish':
        a=r(q.get('al',0)); N=max(0,q['m']*g-q['F']*math.sin(a)); Fx=q['F']*math.cos(a)-q.get('F2',0); fr=q['mu']*N; A=(Fx-fr)/q['m'] if Fx>fr else 0; T=min(8,s(4/A)) if A>1e-9 else None; return {'kg':[q['m']],'s':[T*f] if T and f in(0,1) else None}   # oraliqda soat marraga yetgach to'xtaydi; qo'zg'almasa vaqt solishtirilmaydi
    if t=='turgun':
        if 'mu' in q and 'F' in q: return {'Hz':[q['n']/2/q['L']*s(q['F']/(q['mu']/1000))]}
        return {'Hz':[q['n']*q['v']/2/q['L'] if q.get('tur')!=1 else (2*q['n']-1)*q['v']/4/q['L'], q['n']*q['v']/4/q['L']]}
    if t=='zanjir':
        I=0 if q.get('uz') else q['E']/(q['R']+q['r']); J=[I]+[0]*(f<1); return {'A':J,'V':[0 if q.get('vr') and not i else q['E']-i*q['r'] for i in J],'mA':[i*1000 for i in J]}   # boshida kalit hali ulanmagan
    return None
def tahlil(nom):
    L=[json.loads(x) for x in open(f's2/natija/asbob-{nom}.jsonl',encoding='utf-8')]; C=collections.Counter(); Z=collections.defaultdict(list); TT=collections.Counter(); YZ=collections.Counter()
    for x in L:
        for e in x.get('log',[]): Z['JS xato'].append((x['til'],x['mavzu'],x['sahifa'],e))
        for k in x['K']:
            if 'xato' in k: Z['XATO'].append((x['til'],x['mavzu'],x['sahifa'],k['id'],k['xato'])); continue
            C['sahna']+=1
            for e in k.get('Y',[]):
                C['yozuv']+=1; YZ[x['til'],re.sub(r'\d+([.,]\d+)?',lambda z:'0'+('' if not z[1] else z[1][0]+'0'),e)]+=1
                if x['til']=='ru' and re.search(r'[A-Za-zμ]',e) and e not in RUXSAT and not re.fullmatch(r'M = \S+ г/моль|y = [−\d,]+ мм|[−\d,]+ °C|([A-Z][a-z]?[₀-₉]*)+',e): Z['ruscha sahifada lotincha yozuv'].append((x['til'],x['mavzu'],x['sahifa'],k['id'],k['t'],e))
                if x['til']=='en' and re.search(r'KITOB|[А-Яа-яЎўҚқҒғҲҳ]|[oOgG][‘ʻ]',e): Z['inglizcha sahifada boshqa til'].append((x['til'],x['mavzu'],x['sahifa'],k['id'],k['t'],e))
                if re.search(r'\d,\d' if x['til']=='en' else r'\d\.\d',e): Z['o‘nli belgi tilga mos emas'].append((x['til'],x['mavzu'],x['sahifa'],k['id'],k['t'],e))
            for o in k['R']:
                C['holat']+=1
                for f,E,m in o['E']:
                    K=kut(k['t'],o['q'],f,m)
                    for e in E:
                        y=re.fullmatch(r'(?:[a-zA-Zφ]\w* = |\w+ M = )?([−-]?\d[\d  ]*(?:[.,]\d+)?) ?(\S+)',e); i=(x['til'],x['mavzu'],x['sahifa'],k['id'],k['t'],o['n'],f,e)
                        if '?' in e: C['yopiq ekran']+=1; continue
                        if not y: Z['o‘qilmagan yozuv'].append(i); continue
                        v=float(re.sub(r'[  ]','',y[1]).replace(',','.').replace('−','-')); b=RUS.get(y[2],y[2]) if x['til']=='ru' else y[2].replace('µ','μ');
                        if x['til']=='ru' and y[2] not in RUS and y[2]!='°C': Z['birlik tili'].append(i)
                        if k['t']=='kal' and b=='K' and v>373.05: Z['suv 373 K dan issiq'].append(i)
                        if K is None: C['harakat o‘rtasi yoki shkala soni']+=1; (f==1 and TT.update([k['t']+' '+b])); continue
                        if b not in K: Z['kutilmagan birlik'].append(i+(list(K),)); continue
                        if K[b] is None: C['harakat o‘rtasi yoki shkala soni']+=1; continue
                        if v<0: C['manfiy son']+=1; Z['manfiy son: '+k['t']].append(i) if min(K[b])>=0 and b!='°C' else 0
                        d=len(re.split('[.,]',y[1])[1]) if re.search('[.,]',y[1]) else 0; C['solishtirildi']+=1
                        if not any(abs(abs(v)-abs(w))<=.5001*10**-d+2e-3*abs(w) for w in K[b]): Z['son mos emas'].append(i+([round(w,4) for w in K[b]],o['q']))
    json.dump([[*a,n] for a,n in sorted(YZ.items())],open(f's2/natija/asbob-{nom}-yozuv.json','w',encoding='utf-8'),ensure_ascii=False,indent=0)
    J={'sahifa':len(L),**C,'topildi':{a:len(b) for a,b in Z.items()},'sahna_topildi':{a:len({v[:4] for v in b}) for a,b in Z.items()},'xato_sahifa':sorted({'|'.join((v[1],v[2],v[0])) for b in Z.values() for v in b}),'misol':{a:b[:12] for a,b in Z.items()},'solishtirilmagan (oxirgi holat)':dict(TT)}
    json.dump(J,open(f's2/natija/asbob-{nom}.json','w',encoding='utf-8'),ensure_ascii=False,indent=1); print(json.dumps({k:v for k,v in J.items() if k!='misol'},ensure_ascii=False))
    for a,b in Z.items():
        print(' ',a,len(b)); bo=collections.Counter()
        for v in b:
            bo[v[4] if len(v)>4 else '']+=1
            if bo[v[4] if len(v)>4 else '']<=int(os.environ.get('N','4')): print('     ',v)
if __name__=='__main__':
    a=sys.argv[1:]; PG=('lab','mashq','masala')
    if a[0]=='tahlil': tahlil(a[1])
    else: asyncio.run(main(a[0],[x for x in a[1:] if x in('uz','ru','en')] or ['uz'],[x for x in a[1:] if x in PG] or list(PG),[x for x in a[1:] if x in T] or T))
