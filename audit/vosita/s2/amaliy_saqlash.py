# F10-159: saqlangan belgilar sinovi. Eski saytda (ESKI papka) yechilgan savollarning ✓ belgisi yangi sahifada o'sha savolda qoladimi, yangi topshiriq o'z kaliti bilan alohida saqlanadimi.
#   ESKI=<eski nusxa papkasi> python -m s2.amaliy_saqlash [mavzu…]        -> s2/natija/amaliy-saqlash.json
ILDIZ=__import__('os').environ.get('F10_ILDIZ') or __import__('os').path.abspath(__file__+'/../../../..').replace('\\','/')   # loyiha papkasi
VOSITA=__import__('os').path.abspath(__file__+'/../..').replace('\\','/')
import sys,json,re
from bt import *
from s2.tuz import T,PRE
Q=r"""()=>[...document.querySelectorAll('.sub[data-ans]')].filter(x=>!x.closest('.mcard,.reja')).map(s=>({b:s.closest('section')?.id,a:s.dataset.ans,q:s.querySelector('p').textContent.trim().slice(0,60),key:s.dataset.key||'',ok:s.classList.contains('done'),belgi:getComputedStyle(s.querySelector('p'),'::after').content}))"""
YECH=r"""(l)=>{for(const s of [...document.querySelectorAll('.sub[data-ans]')].filter(x=>!x.closest('.mcard,.reja'))){const A=JSON.parse(s.dataset.ans),I=[...s.querySelectorAll('.ans-row input[type=text]')];A.forEach(([v,u],k)=>{I[k].value=(l==='en'?String(v):String(v).replace('.',','))+(u?' '+window.F7.eb(u):'')});s.querySelector('[data-check-ans]').click()}}"""
KL="()=>Object.fromEntries(Object.keys(localStorage).filter(k=>/x:/.test(k)).map(k=>[k,localStorage.getItem(k)]))"
async def bir(br,pe,py,l,t):
    f=f'{PRE[l]}mavzu-{t}.html'; c=await ctx(br); p=await c.new_page(); log=watch(p); X=[]
    try:
        # 1) eski sahifada hamma savol yechiladi, saqlangan qiymatlar olinadi
        await p.goto(f'http://localhost:{pe}/10-Fizika/{f}',wait_until='load'); await p.wait_for_timeout(250); await p.evaluate(YECH,l); e=await p.evaluate(Q); ke=await p.evaluate(KL)
        if not all(z['ok'] for z in e): X.append(('eski sahifada yechilmadi',e))
        # 2) shu saqlangan qiymatlar bilan yangi sahifa ochiladi (boshqa port = boshqa xotira, shuning uchun ko'chiriladi)
        await p.goto(f'http://localhost:{py}/10-Fizika/{f}',wait_until='load'); await p.evaluate("o=>{for(const k in o)localStorage.setItem(k,o[k])}",ke); await p.reload(wait_until='load'); await p.wait_for_timeout(250); y=await p.evaluate(Q)
        ek={(z['b'],z['a'],z['q'][:30]) for z in e}
        for z in y:
            eski=(z['b'],z['a'],z['q'][:30]) in ek
            if eski and not(z['ok'] and '✓' in z['belgi']): X.append(('eski savolning belgisi yo‘qoldi',z))
            if not eski and z['key']!='amaliy': X.append(('kalitsiz yangi savol',z))
            if z['key']=='amaliy' and z['ok']: X.append(('yechilmagan yangi topshiriqda ✓ bor',z))
        # 3) yangi topshiriq yechiladi, sahifa qayta ochiladi: belgisi saqlanadi, boshqalariga ta'sir qilmaydi
        n=[z for z in y if z['key']=='amaliy']
        if n:
            await p.evaluate(YECH,l); await p.reload(wait_until='load'); await p.wait_for_timeout(250); y2=await p.evaluate(Q)
            if not all(z['ok'] for z in y2): X.append(('qayta ochilganda belgi yo‘q',[z for z in y2 if not z['ok']]))
        ky=await p.evaluate(KL); yo=[k for k in ke if k not in ky]; X+= [('kalit yo‘qoldi',yo)] if yo else []
        r={'mavzu':t,'til':l,'eski_savol':len(e),'yangi_savol':len(y),'amaliy':len(n),'yangi_kalit':sorted(set(ky)-set(ke)),'xato':X,'log':{k:v for k,v in log.items() if v}}
    finally: await c.close()
    return r
async def main(TT):
    import threading
    class HE(server.H): root=os.path.abspath(os.environ['ESKI'])      # ikki server ikki papkani beradi: papka nomi sinf maydonida turadi
    s1=server.S(('127.0.0.1',0),HE); threading.Thread(target=s1.serve_forever,daemon=True).start(); pe=s1.server_address[1]; s2_,py=server.start(ROOT)
    async with async_playwright() as pw:
        br=await pw.chromium.launch(channel='msedge',headless=True,args=['--blink-settings=imagesEnabled=false']); Z=await gather(int(os.environ.get('PAR','5')),[bir(br,pe,py,l,t) for t in TT for l in PRE]); await br.close()
    B=[z for z in Z if isinstance(z,BaseException)]; Z=[z for z in Z if not isinstance(z,BaseException)]
    for b in B: print('!!',repr(b)[:300])
    for z in Z:
        if z['xato'] or z['log']: print(z['mavzu'],z['til'],json.dumps(z['xato'],ensure_ascii=False)[:500],z['log'])
    json.dump(Z,open('s2/natija/amaliy-saqlash.json','w',encoding='utf-8'),ensure_ascii=False,indent=0)
    print('sahifa',len(Z),'uzilgan',len(B),'eski savol',sum(z['eski_savol'] for z in Z),'yangi sahifadagi savol',sum(z['yangi_savol'] for z in Z),'amaliy',sum(z['amaliy'] for z in Z),'kamchilikli sahifa',sum(bool(z['xato']) for z in Z),{k for z in Z for k in z['yangi_kalit'] if 'amaliy' not in k})
asyncio.run(main(sys.argv[1:] or T))
