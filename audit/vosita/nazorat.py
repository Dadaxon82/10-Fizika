# Nazorat sahifalari: boshqa mavzularda umumiy skriptlarning asl (oldin) va hozirgi (keyin) nusxasi bilan sahifa bir xil ishlashini solishtirish
# python nazorat.py <qism 0|1> <natija.json>
from umumiy import *
import re,sys,json,hashlib
src=open('dinamik2.py',encoding='utf-8').read(); ACT=re.search(r'ACT="""(.*?)"""',src,re.S).group(1).encode().decode('unicode_escape') if False else eval('"""'+re.search(r'ACT="""(.*?)"""',src,re.S).group(1)+'"""')
UM=['js/f10.js','js/vektor2d.js','js/til-ru.js']
HOL="""()=>({pleyer:document.querySelectorAll('.bayon').length,ov:document.querySelectorAll('[data-ov]').length,ovoz_tugma:document.querySelectorAll('.voice-btn').length,til:typeof window.YAF_ALIF,f10b:typeof window.F10B,katex:document.querySelectorAll('.katex').length,kxato:document.querySelectorAll('.katex-error').length,ov_manifest:(window.F10_OVOZ||[]).filter(x=>x.tur==='bayon').length,html:document.body.innerHTML.length})"""
async def bir(br,port,f,oldin):
    c=await ctx(br); c.set_default_timeout(15000); p=await c.new_page(); log=watch(p)
    if oldin:
        async def h(rt): await rt.fulfill(body=open('asl/'+rt.request.url.split('/10-Fizika/')[1].split('?')[0],'rb').read(),content_type='text/javascript; charset=utf-8')
        for u in UM: await p.route('**/'+u,h)
    r=await p.goto(f'http://localhost:{port}/10-Fizika/{f}',wait_until='load'); await p.wait_for_timeout(500); h0=await p.evaluate(HOL); t=await p.evaluate(ACT); await c.close()
    return {'status':r.status,'hol':h0,'matn':sorted(t),'log':{k:v for k,v in log.items() if v and k!='failed'},'yuk_xato':[x for x in log['failed'] if 'ERR_ABORTED' not in x]}
async def main():
    q=int(sys.argv[1]); M=['1-2','2-1','3-1','4-1','5-1','6-1','7-1','8-1']; F=[f'{x}mavzu-{m}.html' for m in M for x in PRE.values()]+[f'{x}{t}-{m}.html' for t,m in(('mashq','1-2'),('masala','2-1'),('mashq','5-1')) for x in PRE.values()]; F=F[q::2]
    s,port=server.start(ROOT)
    async with async_playwright() as pw:
        br=await launch(pw); R=await gather(3,[one for f in F for one in(bir(br,port,f,True),bir(br,port,f,False))]); await br.close()
    Z=[]
    for i,f in enumerate(F):
        a,b=R[2*i],R[2*i+1]
        if isinstance(a,Exception) or isinstance(b,Exception): print('XATO',f,repr(a)[:200],repr(b)[:200]); Z.append({'sahifa':f,'holat':'FAIL'}); continue
        A,B=set(a['matn']),set(b['matn']); ok=A==B and a['hol']==b['hol'] and a['status']==b['status']==200 and a['log']==b['log']=={} and not b['yuk_xato'] and b['hol']['pleyer']==b['hol']['ov']==b['hol']['ov_manifest']==0 and b['hol']['f10b']=='undefined'
        Z.append({'sahifa':f,'holat':'PASS' if ok else 'FAIL','matnlar':len(B),'hol':b['hol'],'farq':[sorted(A-B)[:5],sorted(B-A)[:5]],'xatolar':b['log']}); print(Z[-1]['holat'],f,len(B),b['hol'],'' if ok else (Z[-1]['farq'],a['hol'],a['log'],b['log'],b['yuk_xato']))
    json.dump(Z,open(sys.argv[2],'w',encoding='utf-8'),ensure_ascii=False,indent=1)
asyncio.run(main())
