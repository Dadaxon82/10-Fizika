# Mashq, masala va laboratoriya ovozining chekka vaziyatlari: sekin yuklanish, tez bosish, yo'q fayl, uzilgan aloqa, qayta urinish, yashirin oyna, sahifadan chiqish, gaplar orasidagi pauza.
# python -m s2.chekka_ovoz <nom> [til…] [mashq|masala|lab…] [mavzu…]   PAR, ESKI (eski js papkasi)
ILDIZ=__import__('os').environ.get('F10_ILDIZ') or __import__('os').path.abspath(__file__+'/../../../..').replace('\\','/')   # loyiha papkasi
VOSITA=__import__('os').path.abspath(__file__+'/../..').replace('\\','/')
import asyncio,json,os,re,sys,time
from umumiy import *
from s2.ovoz_farq import T
KECH=1.2; NAMUNA=['1-1','2-3','4-6','5-7','7-2','8-4']
JIM="(()=>{const S=window.speechSynthesis;if(S){const o=S.speak.bind(S);S.speak=u=>{u.volume=0;o(u)}}})()"   # qurilma ovozi haqiqiy dvigatelda, lekin kompyuterda eshitilmaydigan qilib sinaladi
V="()=>{const m=__media.map(m=>m.el).filter(e=>!e.paused);return [m.length,m[0]?+m[0].currentTime.toFixed(2):null]}"
QULF=asyncio.Lock(); BR2=[]
async def bir(br,port,pg,t,l,zax=False):
    t0=time.time(); c=await ctx(br); await c.add_init_script(JIM); p=await c.new_page(); p.set_default_timeout(40000); log=watch(p); R={}; rej={'m':'ok'}; lab=pg=='lab'
    async def yol(q):
        m=rej['m']
        try:
            if m=='sekin': await asyncio.sleep(KECH); await q.continue_()
            elif m=='404': await q.fulfill(status=404,body='')
            elif m=='uzilgan': await q.abort('internetdisconnected')
            else: await q.continue_()
        except Exception: pass
    await p.route(re.compile(r'/ovoz/.*\.mp3'),yol)
    if os.environ.get('ESKI'): await p.route(re.compile(r'/js/(masala|lab4|lab)\.js'),lambda q:q.fulfill(path=os.environ['ESKI']+re.search(r'/js/(\w+\.js)',q.request.url)[1],content_type='text/javascript'))
    K=lambda i:p.locator('.mk').nth(i); b=p.locator('#d-play') if lab else K(0).locator('[data-o=tingla]'); s=p.locator('#d-stop') if lab else K(0).locator('[data-o=toxta]')
    nom=lambda e=b:e.inner_text(); w=p.wait_for_timeout
    async def yangi(m='ok'):
        rej['m']='ok'; await p.goto(url(port,l,f'{pg}-{t}'),wait_until='load')
        if lab: await p.wait_for_function("window.F10LAB&&document.querySelector('#yuk').hidden",timeout=60000)
        else: await p.wait_for_function('window.F10M'); await p.evaluate("()=>{for(const k of F10M.K)k.och=async()=>true}")
        rej['m']=m
    async def chal(): await p.wait_for_function("()=>{const m=__media.filter(m=>!m.el.paused);return m.length===1&&m[0].el.currentTime>0}",timeout=9000)
    async def osadi():      # ovoz haqiqatan yurayotgani: 5 soniya ichida vaqt o'sadi va faqat bitta ovoz bor (band kompyuterda dekodlash kechikishi, gaplar orasida 0,2 s jimlik bo'lishi mumkin)
        return await p.evaluate("async()=>{const w=ms=>new Promise(r=>setTimeout(r,ms)),f=()=>__media.map(m=>m.el).filter(e=>!e.paused),t0=performance.now();while(performance.now()-t0<5000){const a=f();if(a.length>1)return false;if(a.length){const t=a[0].currentTime;await w(150);const b=f();if(b.length===1&&b[0]===a[0]&&b[0].currentTime>t)return true}else await w(40)}return false}")
    async def hol(k,f):
        try: R[k]=await f()
        except Exception as e: R[k]=[False,repr(e)[:200]]
    MAN="k=>{const f=k=>F10_OVOZ.find(e=>e.t[k])?.t[k];return f(k)||Object.assign({},...F10_OVOZ.map(e=>e.t))[Object.keys(Object.assign({},...F10_OVOZ.map(e=>e.t))).find(x=>x.startsWith('lab')&&x.endsWith(k))]}"
    N={}
    async def oddiy():
        await yangi(); N['0']=await nom(); await b.click(); await chal(); N['1']=await nom(); await b.click(); await w(150); N['2']=await nom(); z=await p.evaluate(V); return [z[0]==0 and len(set(N.values()))==3,list(N.values())]
    async def klaviatura():
        await yangi(); await b.focus(); K0=p.keyboard; await K0.press('Enter'); await chal(); n1=await nom(); f1=await b.evaluate("e=>document.activeElement===e"); await K0.press('Space'); await w(200); z=await p.evaluate(V); n2=await nom(); await K0.press('Enter'); await chal(); o=await osadi(); await p.keyboard.press('Tab')
        q=await p.evaluate("()=>{const e=document.activeElement;return [e.tagName,(e.id||e.dataset.o||''),getComputedStyle(e).outlineStyle]}"); await s.focus(); await K0.press('Enter'); await w(250); y=await p.evaluate(V); n3=await nom(); return [n1==N['1'] and f1 and z[0]==0 and n2==N['2'] and o and y[0]==0 and n3==N['0'] and q[2]!='none',n1,n2,n3,q]
    async def sekin_pauza():
        await yangi('sekin'); await b.click(); await w(300); await b.click(); await w(int(KECH*1000)+1300); z=await p.evaluate(V); n=await nom(); ok=z[0]==0 and n==N['2']
        if ok: await b.click(); await chal(); ok=await osadi() and await nom()==N['1']
        return [ok,z,n]
    async def sekin_toxta():
        await yangi('sekin'); await b.click(); await w(300); await s.click(); await w(int(KECH*1000)+900); z=await p.evaluate(V); n=await nom(); return [z[0]==0 and n==N['0'],z,n]
    async def tez():
        await yangi(); await b.click(); await chal(); await b.evaluate("async e=>{for(let i=0;i<7;i++){e.click();await new Promise(r=>setTimeout(r,35))}}"); await w(500); z=await p.evaluate(V); n=await nom(); ok=z[0]==0 and n==N['2']; await b.click(); await chal(); return [ok and await osadi() and await nom()==N['1'],z,n]
    async def tez_boshida():
        await yangi('sekin'); await b.evaluate("async e=>{for(let i=0;i<5;i++){e.click();await new Promise(r=>setTimeout(r,35))}}"); await w(int(KECH*1000)+900); z=await p.evaluate(V); n=await nom(); return [z[0]==1 and n==N['1'] and await osadi(),z,n]
    async def boshqa():
        await yangi('sekin'); await b.click(); await w(250)
        if lab: await p.click('#d-key'); q='1-0'
        else: await K(1).locator('[data-o=tingla]').click(); q=await p.evaluate("()=>F10M.K[1].p.id+'-0'")
        await w(int(KECH*1000)+900); z=await p.evaluate(V); m=await p.evaluate(MAN,q); n=(await p.locator('#d-n').inner_text()) if lab else await nom(); return [bool(z[0]==1 and m and m[0]-.02<=z[1]<=m[0]+m[1]+.1 and (n.startswith('2 /') if lab else n==N['0'])),z,m,n]
    async def zaxira(m):
        await yangi(m); await b.click(); await w(1500); x=(await (p.locator('#d-dv') if lab else K(0).locator('.dvg')).inner_text()).strip(); n=await nom(); J="()=>"+("[...document.querySelectorAll('#d-matn span')].findIndex(e=>e.className==='hozir')+10*(document.querySelector('#d-n').textContent.split(' / ')[0])" if lab else "[...document.querySelectorAll('.mk')[0].querySelectorAll('.shart [data-g]')].findIndex(e=>e.classList.contains('on'))")
        z=await p.evaluate(V); await b.click(); await w(200); a=await p.evaluate(J); await w(7500); y=await p.evaluate(J); n2=await nom(); await b.click()
        try: await p.wait_for_function(f"a=>({J})()!==a",arg=a,timeout=30000); yur=True
        except Exception: yur=False
        if await s.is_visible() and await s.is_enabled(): await s.click()      # oxirgi gap tugagan bo'lsa, to'xtatish tugmasi allaqachon yo'q
        rej['m']='ok'; await b.click(); await chal(); qayta=await osadi(); return [z[0]==0 and n==N['1'] and len(x)>10 and a==y and n2==N['2'] and yur and qayta,x,n,a,y,n2,yur,qayta]
    async def yashirin():
        await yangi(); await b.click(); await chal(); await p.evaluate("()=>{Object.defineProperty(document,'hidden',{configurable:true,get:()=>true});document.dispatchEvent(new Event('visibilitychange'))}"); await w(300); z=await p.evaluate(V); n=await nom(); await p.evaluate("()=>{delete document.hidden;document.dispatchEvent(new Event('visibilitychange'))}"); await w(200); y=await p.evaluate(V); await b.click(); await chal(); return [z[0]==0 and y[0]==0 and n==N['2'] and await osadi(),z,n]
    async def chiqish():
        await yangi(); await b.click(); await chal(); await p.evaluate("()=>dispatchEvent(new PageTransitionEvent('pagehide',{persisted:true}))"); await w(200); z=await p.evaluate(V); return [z[0]==0,z]
    async def oraliq():
        # 1-bosqichning oxirgi gapi tugab, 2-bosqich boshlanishidan oldingi 0,35 s da pauza bosiladi
        await yangi(); q=await p.evaluate("""async()=>{const w=ms=>new Promise(r=>setTimeout(r,ms)),M={};F10_OVOZ.forEach(e=>{for(const k in e.t)if(k.startsWith('lab'))M[k.replace(/^lab[\\d.]*-/,'')]??=e.t[k]});const el=()=>__media.map(m=>m.el).filter(e=>!e.paused),P=document.querySelector('#d-play'),joy=()=>(document.querySelector('#d-n').textContent.split(' / ')[0]-1)+'-'+[...document.querySelectorAll('#d-matn span')].findIndex(e=>e.className==='hozir'),kut=async(f,t)=>{const a=performance.now();while(performance.now()-a<t){if(f())return true;await w(4)}return false};
 const tz=setInterval(()=>{try{if(F10LAB.tt>0&&F10LAB.tt<1e5)F10LAB.tt+=.2}catch{}},16);P.click();const n=document.querySelectorAll('#d-matn span').length;
 for(let j=0;j<n;j++){const k='0-'+j;if(!await kut(()=>joy()===k&&el().length===1&&el()[0].currentTime>=M[k][0]-.02&&el()[0].currentTime<M[k][0]+M[k][1],20000)){clearInterval(tz);return['yurmadi',k]}el()[0].currentTime=M[k][0]+M[k][1]-.06}
 await kut(()=>!el().length,3000);await w(TAN);const o=[joy(),el().length];P.click();const n1=P.textContent;await w(1500);const a=[joy(),el().length,P.textContent];clearInterval(tz);P.click();const d=await kut(()=>joy()==='1-0'&&el().length===1,6000);return[o,n1,a,d,P.textContent]}""".replace("TAN","90" if t=="1-1" else "260")); return [isinstance(q[0],list) and q[0][1]==0 and q[1]==N['2'] and q[2][1]==0 and q[2][2]==N['2'] and q[3] and q[4]==N['1'],q]
    await hol('oddiy',oddiy)
    if R['oddiy'][0]:
        if zax: X=[('fayl yo‘q',lambda:zaxira('404')),('aloqa uzilgan',lambda:zaxira('uzilgan'))]
        else: X=[('klaviatura',klaviatura),('sekin: pauza',sekin_pauza),('sekin: to‘xtatish',sekin_toxta),('sekin: boshqasiga o‘tish',boshqa),('sekin: tez bosish',tez_boshida),('ijroda tez bosish',tez),('sahifadan chiqish',chiqish)]+([('yashirin oyna',yashirin),('bosqichlar orasida pauza',oraliq)] if lab else [])
        for k,f in X: await hol(k,f)
    k=[x for x in log['console'] if not re.search(r'Failed to load resource|ERR_INTERNET|404',x)]+log['pageerror']
    R['konsol']=[not k,k[:3]]; await c.close()
    if zax: return R
    async with QULF: z=await bir(BR2[0],port,pg,t,l,True)      # qurilma ovozi navbati butun brauzerda bitta: zaxira holatlari alohida brauzerda, bittadan sinaladi
    R.update({k:v for k,v in z.items() if k in('fayl yo‘q','aloqa uzilgan')}); R['konsol']=[R['konsol'][0] and z['konsol'][0],R['konsol'][1]+z['konsol'][1]]
    if not z['oddiy'][0]: R['zaxira brauzeri']=z['oddiy']
    return {'mavzu':t,'sahifa':pg,'til':l,'R':R,'xato':[x for x,y in R.items() if not y[0]],'s':round(time.time()-t0,1),'brauzer':br.version}
async def main(nom,LL,TT,PP):
    f=f's2/natija/chekka-ovoz-{nom}.jsonl'; bor=set()
    if os.path.exists(f): bor={(o['mavzu'],o['sahifa'],o['til']) for o in map(json.loads,open(f,encoding='utf-8'))}
    J=[(pg,t,l) for t in TT for pg in PP for l in LL if (t,pg,l) not in bor]; s,port=server.start(ROOT); t0=time.time()
    async with async_playwright() as pw:
        br=await launch(pw); BR2.append(await launch(pw)); sem=asyncio.Semaphore(int(os.environ.get('PAR','3')))
        async def ish(j):
            async with sem: r=await bir(br,port,*j); open(f,'a',encoding='utf-8').write(json.dumps(r,ensure_ascii=False)+'\n')
        await asyncio.gather(*[ish(j) for j in J]); await BR2[0].close(); await br.close()
    O=[json.loads(x) for x in open(f,encoding='utf-8')]; n=sum(len(o['R']) for o in O); print('sahifa',len(O),'vaziyat',n,'xato',sum(len(o['xato']) for o in O),'o‘rtacha s',round(sum(o['s'] for o in O)/max(1,len(O)),1),round(time.time()-t0),'s')
    for o in [o for o in O if o['xato']][:12]: print(' ',o['mavzu'],o['sahifa'],o['til'],json.dumps({k:o['R'][k] for k in o['xato']},ensure_ascii=False)[:700])
if __name__=='__main__':
    a=sys.argv[1:]; P=[x for x in a[1:] if x in('lab','mashq','masala')] or ['mashq','masala','lab']; asyncio.run(main(a[0],[x for x in a[1:] if x in PRE] or list(PRE),[x for x in a[1:] if x in T] or NAMUNA,P))
