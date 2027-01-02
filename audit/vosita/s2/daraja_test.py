# Bayondagi javob maydoni: «4,2·10⁻³» ko'rinishidagi daraja va uzun chiziqcha bilan yozilgan minus (F10-205).
# 1) eski (42dfbf1) va hozirgi tekshirgich bir xil kirishlarda solishtiriladi; 2) 153 sahifaning hamma maydoniga yozib, «Tekshirish» bosiladi.  python -m s2.daraja_test
ILDIZ=__import__('os').environ.get('F10_ILDIZ') or __import__('os').path.abspath(__file__+'/../../../..').replace('\\','/')   # loyiha papkasi
VOSITA=__import__('os').path.abspath(__file__+'/../..').replace('\\','/')
import sys,json,re,subprocess
from bt import *
from s2.tuz import T,PRE
ESKI=subprocess.run(['git','-C',ROOT,'show','42dfbf1:js/darslik7.js'],capture_output=True).stdout.decode('utf-8')
SUP="const sup=n=>[...String(n)].map(c=>c==='-'?'⁻':'⁰¹²³⁴⁵⁶⁷⁸⁹'[+c]).join(''),dar=v=>{const[a,b]=v.toExponential().split('e');return[a,+b]};"
# A) bitta sahifada F7.check: [kirish, javob, aniqlik, qat'iy] -> [ok, xabar]
TEK="L=>L.map(([s,e,t,q])=>{const r=F7.check(s,e,t,q);return[!!r.ok,r.msg]})"
# B) sahifadagi hamma maydon
JS="async l=>{"+SUP+r"""const O=[],w=()=>new Promise(r=>setTimeout(r,0));
for(const s of document.querySelectorAll('.sub[data-ans]')){const A=JSON.parse(s.dataset.ans),I=[...s.querySelectorAll('.ans-row input[type=text]')],b=s.querySelector('[data-check-ans]'),f=s.querySelector('.fbk'),u=x=>x?(x==='°'||x==='%'?x:' '+F7.eb(x)):'';
 const T=async F=>{I.forEach((i,k)=>{i.value=F(...A[k])});b.click();await w();return[f.hidden?'':f.className.replace('fbk','').trim(),I.map(i=>i.value).join(' | '),f.textContent.trim().slice(0,140)]},v=x=>l==='en'?x:x.replace('.',',');
 O.push({J:A,togri:[await T((x,y)=>{const[a,n]=dar(x);return v(a)+'·10'+sup(n)+u(y)}),await T((x,y)=>{const[a,n]=dar(x);return v(a).replace('-','–')+' × 10 '+sup(n)+u(y)})],xato:!x0(A)?[]:[await T((x,y)=>{const[a,n]=dar(x);return v(a)+'·10'+sup(n+1)+u(y)}),await T((x,y)=>{const[a,n]=dar(x);return v(a)+'·10'+sup(n-2)+u(y)}),await T((x,y)=>{const[a,n]=dar(x);return(a[0]==='-'?v(a).slice(1):'–'+v(a))+'·10'+sup(n)+u(y)})]})}
function x0(A){return A.some(a=>a[0]!==0)}
return O}"""
async def main():
    s,port=server.start(ROOT); U=f'http://localhost:{port}/10-Fizika/'
    async with async_playwright() as pw:
        br=await pw.chromium.launch(channel='msedge',headless=True,args=['--blink-settings=imagesEnabled=false'])
        async def bir(l,t):
            c=await ctx(br); p=await c.new_page(); log=watch(p)
            try: await p.goto(f'{U}{PRE[l]}mavzu-{t}.html',wait_until='load',timeout=45000); await p.wait_for_function('!!window.F7'); await p.wait_for_timeout(200); r=await p.evaluate(JS,l)
            finally: await c.close()
            return l,t,r,{k:v for k,v in log.items() if v}
        R=await gather(6,[bir(l,t) for t in T for l in PRE]); Z=[r for r in R if not isinstance(r,BaseException)]; ajr=[repr(r)[:200] for r in R if isinstance(r,BaseException)]
        # A) kirishlar: shu maydonlarning javoblari + tasodifiy yozuvlar
        import random; random.seed(205); E=[]; seen=set()
        for l,t,O,_ in Z:
            for o in O:
                for v,u in o['J']:
                    if (v,u) in seen: continue
                    seen.add((v,u)); m,n=f'{v:e}'.split('e'); n=int(n)
                    for q in(f'{v} {u}',f'{v}'.replace('.',',')+f' {u}',f'{m}·10^{n} {u}',f'{m} × 10^{n} {u}',f'{m}*10^{n} {u}',f'{m}e{n} {u}',f'{v*3+7:.4g} {u}',f'{-v} {u}',f'{v*10} {u}',f'{v}',f'{v} kg',f'{v} {u} {u}',f'10 {u}',f'10 m²',f'{v}²'): E.append([q,[v,u],.02,False]); E.append([q,[v,u],0,True])
        A='0123456789,.-−–·×xe*^ ²³⁻¹⁰⁵ kgmsNJPa/°%';
        for _ in range(20000): E.append([''.join(random.choice(A) for _ in range(random.randint(1,12))),[random.choice([5,-3,.002,1200]),random.choice(['m','N','kg/m³','%',''])],.02,False])
        N={}
        for nom in('eski','yangi'):
            c=await ctx(br); p=await c.new_page()
            if nom=='eski': await p.route('**/js/darslik7.js*',lambda r:r.fulfill(status=200,content_type='text/javascript; charset=utf-8',body=ESKI))
            await p.goto(U+'mavzu-1-1.html',wait_until='load'); await p.wait_for_function('!!window.F7'); N[nom]=await p.evaluate(TEK,E); N[nom+'2']=await p.evaluate('()=>'+json.dumps(['4,2·10⁻³ J','–5 m','-5 m'])+'.map((s,i)=>F7.check(s,i?[-5,"m"]:[.0042,"J"],.02).ok)'); await c.close()
        v=br.version; await br.close()
    yangi=lambda s:bool(re.search(r'10\s*[⁻⁺⁰¹²³⁴⁵⁶⁷⁸⁹]',s)) or '–' in s
    farq=[(e[0],a,b) for e,a,b in zip(E,N['eski'],N['yangi']) if a!=b]; kutilmagan=[x for x in farq if not yangi(x[0])]; yoqolgan=[x for x in farq if x[1][0] and not x[2][0]]
    X=[]
    n=0
    for l,t,O,log in Z:
        if log: X.append([t,l,'log',log])
        for i,o in enumerate(O):
            for g in o['togri']:
                n+=1
                if g[0]!='ok': X.append([t,l,i,'to‘g‘ri rad etildi',g])
            for g in o['xato']:
                if g is None: continue
                n+=1
                if g[0]!='no': X.append([t,l,i,'xato qabul qilindi',g])
    d={'brauzer':v,'sahifa':len(Z),'maydon':sum(len(o) for _,_,o,_ in Z),'yozish':n,'xato':X,'ajralgan':ajr,'solishtirish':len(E),'farq':len(farq),'kutilmagan_farq':kutilmagan[:20],'endi_rad_etilgan':yoqolgan[:20],'namuna_eski':N['eski2'],'namuna_yangi':N['yangi2']}
    json.dump(d,open('s2/natija/daraja-test.json','w',encoding='utf-8'),ensure_ascii=False,indent=1); print({k:(len(v) if k in('xato','ajralgan','kutilmagan_farq','endi_rad_etilgan') else v) for k,v in d.items()})
    for x in X[:10]+kutilmagan[:5]+yoqolgan[:5]+ajr[:3]: print('  ',str(x)[:330])
if __name__=='__main__': asyncio.run(main())
