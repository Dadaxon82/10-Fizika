# Daftar nazorati: 3D va ovozga tegmasdan (ular vaqtga bog'liq) - yuklangandan keyingi HTML va test natijalari eski/yangi skriptda bir xilmi
from umumiy import *
import sys,json,hashlib,re
UM=['js/f10.js','js/vektor2d.js','js/til-ru.js']
async def bir(br,port,f,oldin):
    c=await ctx(br); c.set_default_timeout(15000); p=await c.new_page(); log=watch(p)
    if oldin:
        async def h(rt): await rt.fulfill(body=open('asl/'+rt.request.url.split('/10-Fizika/')[1].split('?')[0],'rb').read(),content_type='text/javascript; charset=utf-8')
        for u in UM: await p.route('**/'+u,h)
    r=await p.goto(f'http://localhost:{port}/10-Fizika/{f}',wait_until='load'); await p.wait_for_timeout(900)
    a=await p.evaluate("()=>document.querySelector('main').innerHTML")
    q=await p.evaluate("()=>{const O=[];for(const z of document.querySelectorAll('.quiz')){const b=z.querySelector('[data-check]');b?.click();O.push(z.querySelector('.quiz-result')?.textContent);z.querySelectorAll('.q').forEach(x=>x.querySelector('input')?.click());b?.click();O.push(z.querySelector('.quiz-result')?.textContent,z.innerText.length)}return O}")
    u=await p.evaluate("()=>[document.querySelectorAll('.bayon,[data-ov],.voice-btn').length,typeof window.YAF_ALIF,document.querySelectorAll('.v2').length]"); await c.close()
    return dict(status=r.status,html=hashlib.sha256(a.encode()).hexdigest()[:16],uz=len(a),test=q,yangi=u,xato={k:v for k,v in log.items() if v and k!='failed'})
async def main():
    F=[f'{x}{t}-{m}.html' for t,m in(('mashq','1-2'),('masala','1-2'),('masala','2-1'),('mashq','5-1'),('lab','1-2')) for x in PRE.values()]; s,port=server.start(ROOT)
    async with async_playwright() as pw:
        br=await launch(pw); F2=[f for f in F if not f.split('-')[-3].endswith('lab')]; R=await gather(3,[bir(br,port,f,o) for f in F2 for o in(True,False)]); await br.close()
    Z=[]
    for i,f in enumerate(F2):
        a,b=R[2*i],R[2*i+1]; ok=not isinstance(a,Exception) and a==b and b['xato']=={} and b['yangi'][:2]==[0,'undefined']; Z.append({'sahifa':f,'holat':'PASS' if ok else 'FAIL','natija':b if ok else [repr(a)[:300],repr(b)[:300]]}); print(Z[-1]['holat'],f,Z[-1]['natija'])
    json.dump(Z,open('natija/nazorat-daftar.json','w',encoding='utf-8'),ensure_ascii=False,indent=1)
asyncio.run(main())
