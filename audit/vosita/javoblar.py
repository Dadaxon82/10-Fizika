# 1.1 bayoni, uch til: har bir javob maydoni (bo'sh, to'g'ri, noto'g'ri, birliksiz) va har bir test savoli (to'g'ri / noto'g'ri variant, izoh)
from umumiy import *
import json
KIR={'N':'Н','km':'км','m':'м','kN':'кН','g':'г','kg':'кг','cm':'см'}
async def bir(br,port,l):
    c=await ctx(br); p=await c.new_page(); log=watch(p); await p.goto(url(port,l),wait_until='load'); await p.wait_for_timeout(700)
    r=await p.evaluate("""async([l,KIR])=>{const w=ms=>new Promise(r=>setTimeout(r,ms)),O=[];
    for(const s of document.querySelectorAll('[data-ans]')){const A=JSON.parse(s.dataset.ans),row=s.querySelector('.ans-row');if(!row)continue;const I=[...row.querySelectorAll('input[type=text]')],b=row.querySelector('[data-check-ans]'),f=s.querySelector('.fbk');const son=v=>l==='en'?String(v):String(v).replace('.',','),br=u=>l==='ru'?(KIR[u]||u):u,yoz=v=>{I.forEach((i,k)=>{i.value=v[k]??v[0]});};
      const T=async v=>{yoz(v);b.click();await w(20);return [f.hidden?null:f.className.replace('fbk','').trim(),f.textContent.trim().slice(0,90)]};const birl=u=>u?(u==='°'||u==='%'?u:' '+br(u)):'';
      O.push({javob:A,maydon:I.length,bosh:await T(A.map(()=>'')),togri:await T(A.map(([v,u])=>son(v)+birl(u))),xato:await T(A.map(([v,u])=>son(+(v*3+7).toFixed(2))+birl(u))),birliksiz:A[0][1]?await T(A.map(([v])=>son(v))):null})}
    const Q=[];for(const z of document.querySelectorAll('.quiz')){const qs=[...z.querySelectorAll('.q')],R=()=>z.querySelector('.quiz-result').textContent.trim();const bos=d=>{qs.forEach(q=>{const v=[...q.querySelectorAll('input')],a=+q.dataset.a;v[d?(a+1)%v.length:a].click()});z.querySelector('[data-check]').click()};bos(0);await w(20);const t=R(),ok=qs.filter(q=>q.classList.contains('right')).length;z.querySelector('[data-reset-quiz]')?.click();await w(20);const rs=qs.every(q=>!q.querySelector('input:checked'));bos(1);await w(20);const iz=qs.filter(q=>[...q.querySelectorAll('.fb')].some(e=>e.getClientRects().length)).length,nm=qs.filter(q=>q.querySelectorAll('input[type=radio]').length!==4).length;Q.push({savol:qs.length,togri:ok,natija:t,qayta:rs,xatoda:R(),izoh_korindi:iz,variant4emas:nm})}
    return {O,Q}}""",[l,KIR]); await c.close(); return l,r,log
async def main():
    s,port=server.start(ROOT)
    async with async_playwright() as pw:
        br=await launch(pw); R=await gather(3,[bir(br,port,l) for l in PRE]); await br.close()
    Z={}
    for r in R:
        if isinstance(r,Exception): print(repr(r)[:600]); continue
        l,d,log=r; Z[l]=d; O=d['O']; print(l,'javob maydonlari',len(O),'konsol',{k:v for k,v in log.items() if v and k!='failed'}); print('   holatlar',{k:sorted({str(o[k][0]) if o[k] else '-' for o in O}) for k in('bosh','togri','xato','birliksiz')}); [print('   ? ',o) for o in O if o['togri'][0]!=O[0]['togri'][0] or o['xato'][0]==o['togri'][0]]; print('   namuna:',O[0]); print('   test:',d['Q'])
    json.dump(Z,open('natija/javoblar.json','w',encoding='utf-8'),ensure_ascii=False,indent=1)
asyncio.run(main())
