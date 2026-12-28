# 1.1 ning RU/EN mashq, masala, lab sahifalarida skript matnlari: hozirgi holat va til.js ulangan holat (sahifa fayli o'zgarmaydi, tarmoq orqali qo'shiladi)
from umumiy import *
import re,sys,json
SK="""()=>{const S=[];const t=document.createTreeWalker(document.body,NodeFilter.SHOW_TEXT);while(t.nextNode()){const n=t.currentNode,p=n.parentElement;if(!p||p.closest('script,style,.katex-mathml'))continue;const x=n.textContent.replace(/\\s+/g,' ').trim();if(x)S.push((p.closest('[id]')?.id||'-')+' | '+x)}for(const e of document.querySelectorAll('[aria-label],[title],[placeholder],[aria-valuetext]'))for(const k of['aria-label','title','placeholder','aria-valuetext']){const v=e.getAttribute(k);if(v)S.push('@'+k+' | '+v)}return S}"""
async def daftar(p,add):
    await p.evaluate("""async()=>{const w=ms=>new Promise(r=>setTimeout(r,ms));for(const k of document.querySelectorAll('.mk')){const c=q=>k.querySelector(`[data-o="${q}"]`);c('tekshir')?.click();await w(5);for(const i of k.querySelectorAll('input[type=text]')){i.value='1 kg';i.dispatchEvent(new Event('input',{bubbles:true}))}k.querySelectorAll('input[type=radio],input[type=checkbox]').forEach(i=>i.click());c('tekshir')?.click();await w(5);for(let i=0;i<5;i++){c('yordam')?.click();await w(5)}}}"""); await p.wait_for_timeout(300); add(await p.evaluate(SK))
    await p.evaluate("()=>{for(const q of document.querySelectorAll('.quiz'))q.querySelector('[data-check]')?.click()}"); await p.wait_for_timeout(100); add(await p.evaluate(SK))
    await p.evaluate("()=>{for(const q of document.querySelectorAll('.quiz')){q.querySelectorAll('.q').forEach(x=>x.querySelector('input')?.click());q.querySelector('[data-check]')?.click()}}"); await p.wait_for_timeout(100); add(await p.evaluate(SK))
    await p.evaluate("""async()=>{const w=ms=>new Promise(r=>setTimeout(r,ms));for(const k of document.querySelectorAll('.mk')){for(const i of k.querySelectorAll('input[type=text]')){i.value='2 N';i.dispatchEvent(new Event('input',{bubbles:true}))}k.querySelector('[data-o="tekshir"]')?.click();await w(5);k.querySelector('[data-o="yechim"]')?.click();await w(20)}}"""); await p.wait_for_timeout(500); add(await p.evaluate(SK))
async def lab(p,add):
    await p.wait_for_function('window.F10LAB'); await p.wait_for_timeout(900); add(await p.evaluate(SK))
    await p.locator('#d-play').click(); await p.wait_for_timeout(900); add(await p.evaluate(SK))
    for _ in range(11): await p.evaluate("document.getElementById('d-key').click()"); await p.wait_for_timeout(260); add(await p.evaluate(SK))
    await p.evaluate("document.getElementById('d-stop')?.click()"); await p.evaluate("document.querySelector('.rejim [data-rejim=ozim]').click()"); await p.wait_for_timeout(500); add(await p.evaluate(SK))
    await p.evaluate("document.getElementById('q-tek').click()"); await p.wait_for_timeout(200); add(await p.evaluate(SK))
    await p.evaluate("""async()=>{const w=ms=>new Promise(r=>setTimeout(r,ms));for(const b of document.querySelectorAll('#ozim button')){if(/tozala|reset|yangi/i.test(b.id))continue;b.click();await w(60)}}"""); await p.wait_for_timeout(600); add(await p.evaluate(SK))
    await p.evaluate("()=>{const u=F10LAB.urinish();const s=(id,v)=>{const e=document.getElementById(id);if(!e)return;e.value=v;e.dispatchEvent(new Event('input',{bubbles:true}))};s('m0',u.m1);s('m1',u.m2);s('a0',0);s('a1',u.q[0]);const n=F10LAB.nazariy(0);s('m2',Math.round(n.m/5)*5);s('a2',Math.round(n.a))}"); await p.wait_for_timeout(700); add(await p.evaluate(SK))
async def one(br,port,l,t,inj):
    c=await ctx(br); c.set_default_timeout(9000); p=await c.new_page(); log=watch(p)
    if inj:
        async def h(rt):
            q=rt.request.url.split('/10-Fizika/')[1].split('?')[0]; await rt.fulfill(body=open(('asl/' if __import__('os').path.exists('asl/'+q) else ROOT+'/')+q,'rb').read(),content_type='text/html; charset=utf-8' if q.endswith('.html') else 'text/javascript; charset=utf-8')
        await p.route(f'**/{PRE[l]}{t}-1-1.html',h); await p.route('**/js/lab.js',h)
    await p.goto(url(port,l,t+'-1-1'),wait_until='load'); await p.wait_for_timeout(500); D=dict(); 
    def add(x):
        for q in x: D.setdefault(q,1)
    await (lab if t=='lab' else daftar)(p,add); await c.close(); return list(D),log
Q=r"[oOgG]‘|’[a-z]|\b(bilan|uchun|emas|yoki|bir|kuch\w*|burchak\w*|qanday|javob\w*|kerak|yuk\w*|halqa\w*|ip\w*|tajriba\w*|qator\w*|massa\w*|yechim|yordam|bosqich|qadam)\b"
def shubha(l,D):
    o=[]
    for x in D:
        i,t=x.split(' | ',1)
        if 'http' in t: continue
        b=[]
        if re.search(Q,t,re.I) and not (l=='en' and re.fullmatch(r'.*\b(ip)\b.*',t)): b.append('UZ')
        if l=='ru' and re.search(r'\d\s?(N|kN|MN|kg|g|cm|km|m|s)\b(?![/²])',t): b.append('birlik')
        if l=='en' and re.search(r'\d,\d{1,3}(?!\d)',t): b.append('vergul')
        if b: o.append(('+'.join(b),i,t))
    return o
async def main():
    # python qoshni_til.py <oldin|keyin> <mashq,masala,lab> <natija.json>;  oldin = asl/ dagi sahifalar va lab.js qo'yiladi
    hol,turlar,out=sys.argv[1],sys.argv[2].split(','),sys.argv[3]; s,port=server.start(ROOT); J=[(l,t) for t in turlar for l in('ru','en')]
    async with async_playwright() as pw:
        br=await launch(pw); R=await gather(3,[one(br,port,l,t,hol=='oldin') for l,t in J]); await br.close()
    Z=[]
    for j,r in zip(J,R):
        if isinstance(r,Exception): print(j,'XATO',repr(r)[:500]); Z.append({'sahifa':f'{j[0]}-{j[1]}-1-1','xato':repr(r)[:300]}); continue
        o=shubha(j[0],r[0]); n={k:sum(1 for x in o if k in x[0]) for k in('UZ','birlik','vergul')}; Z.append({'sahifa':f'{j[0]}-{j[1]}-1-1','matnlar':len(r[0]),'shubhali':n,'royxat':o,'xatolar':{k:v for k,v in r[1].items() if v and k!='failed'}})
        print(hol,j[0],j[1],'matnlar',len(r[0]),n,Z[-1]['xatolar'])
        for x in o[:14]: print('      ',x[0],x[1],'|',x[2][:120])
    json.dump(Z,open(out,'w',encoding='utf-8'),ensure_ascii=False,indent=1)
asyncio.run(main())
