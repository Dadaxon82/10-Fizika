# Sahifadagi hamma skript chiqaradigan matnni qo'zg'atib, qolgan o'zbekcha so'z, RU da lotincha birlik, EN da vergulli o'nliklarni ro'yxatlash
from umumiy import *
import re
ACT="""async()=>{const w=ms=>new Promise(r=>setTimeout(r,ms)),S=new Set(),sk=()=>{const t=document.createTreeWalker(document.body,NodeFilter.SHOW_TEXT);while(t.nextNode()){const n=t.currentNode,p=n.parentElement;if(!p||p.closest('script,style,.katex-mathml,.bayon'))continue;const x=n.textContent.replace(/\\s+/g,' ').trim();if(x)S.add((p.closest('section')?.id||'-')+' | '+(p.className&&typeof p.className==='string'?p.className.split(' ')[0]:p.tagName)+' | '+x)}for(const e of document.querySelectorAll('[aria-label],[title],[placeholder],[aria-valuetext]'))for(const k of['aria-label','title','placeholder','aria-valuetext']){const v=e.getAttribute(k);if(v&&!e.closest('.bayon'))S.add('@'+k+' | '+e.tagName+' | '+v)}};
sk(); for(const r of document.querySelectorAll('input[type=range]')){for(const v of [r.min,r.max,(+r.min+ +r.max)/2]){r.value=v;r.dispatchEvent(new Event('input',{bubbles:true}));await w(5)}sk()}
for(const t of document.querySelectorAll('.reja [role=tab]')){t.click();await w(5)}
for(const b of document.querySelectorAll('[data-save-tx]')){const p=b.closest('.step-pane');p.querySelector('input')?.click();b.click();await w(10)} sk();
for(const b of document.querySelectorAll('.step-pane button')){b.click();await w(5)} sk();
const F=[['','bosh'],['12 xyz','birlik'],['999999 N','katta'],['0,0001 N','kichik'],['5 kg','boshqa']];
for(const row of document.querySelectorAll('.ans-row')){const i=row.querySelector('input[type=text]'),b=row.querySelector('[data-check-ans]');if(!i||!b)continue;for(const [v] of F){i.value=v;b.click();await w(4);sk()} const a=(row.closest('[data-ans]')||row.querySelector('[data-ans]'));if(a){i.value=a.dataset.ans.replace('.',',');b.click();await w(4);sk()}}
for(const b of document.querySelectorAll('main button:not([data-tour]):not(.lab-yop)')){if(b.closest('.hero-tools,.lab-wrap')||b.dataset.copy)continue;try{b.click()}catch(e){}await w(4)} sk();
for(const q of document.querySelectorAll('.quiz')){q.querySelectorAll('.q').forEach(x=>x.querySelector('input')?.click());q.querySelector('[data-check]')?.click()} await w(50); sk(); return [...S]}"""
async def one(br,port,l):
    c=await ctx(br); p=await c.new_page(); log=watch(p); await p.goto(url(port,l),wait_until='load'); await p.wait_for_timeout(600); r=await p.evaluate(ACT); await c.close(); return r,log
async def main():
    s,port=server.start(ROOT)
    async with async_playwright() as pw:
        br=await launch(pw); R=await gather(3,[one(br,port,l) for l in PRE]); await br.close()
    D={l:(r[0] if not isinstance(r,Exception) else print(l,repr(r)[:500]) or []) for l,r in zip(PRE,R)}; uz=set(x.split(' | ',1)[1] for x in D['uz'])
    for l,r in zip(PRE,R):
        if not isinstance(r,Exception): print(l,'matnlar',len(D[l]),{k:v for k,v in r[1].items() if v})
    q=r"[oOgG]‘|\b(bilan|uchun|emas|yoki|bir|kuch\w*|burchak\w*|qanday|javob\w*|kerak|to‘g‘ri)\b"
    for l in('ru','en'):
        print('=====',l)
        for x in D[l]:
            sec,cl,t=x.split(' | ',2)
            if sec=='adabiyot' or 'https' in t: continue
            b=[]
            if re.search(q,t,re.I): b.append('UZ?')
            if l=='ru' and re.search(r'\d\s?(N|kN|MN|kg|g|cm|m|km|s|m/s)\b(?![/²])',t): b.append('birlik')
            if l=='en' and re.search(r'\d,\d{1,2}(?!\d)',t): b.append('vergul')
            if b: print('  ',b,sec,cl,'|',t[:170])
asyncio.run(main())
