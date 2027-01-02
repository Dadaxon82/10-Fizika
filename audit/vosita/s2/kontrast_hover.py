# Sichqoncha ustiga kelganda va fokusda tugma/havola matnining kontrasti (har bir turdagi elementdan bittadan).  python -m s2.kontrast_hover <nom> [sahifa…]   (ILDIZ)
ILDIZ=__import__('os').environ.get('F10_ILDIZ') or __import__('os').path.abspath(__file__+'/../../../..').replace('\\','/')   # loyiha papkasi
VOSITA=__import__('os').path.abspath(__file__+'/../..').replace('\\','/')
import asyncio,json,os,sys
from bt import *
from s2 import kontrast2 as K
R=os.environ.get('ILDIZ',ROOT)
TUR="""()=>{const M=new Map();for(const e of document.querySelectorAll('a[href],button,summary,label,select')){if(!e.checkVisibility({visibilityProperty:true,opacityProperty:true})||!e.textContent.trim()&&!e.querySelector('svg')||e.closest('.sr'))continue;const r=e.getBoundingClientRect();if(r.width<3||r.height<3)continue;const k=e.tagName+'.'+(typeof e.className==='string'?e.className:'')+'|'+(e.parentElement.className||'')+'|'+['aria-pressed','aria-selected','aria-current'].map(a=>e.getAttribute(a)).join();if(!M.has(k))M.set(k,e)}window.__T=[...M.values()];return [...M.keys()]}"""
IKON=r"""i=>{const e=__T[i];if(e.textContent.trim()||!e.querySelector('svg'))return null;const rg=s=>{const m=s.match(/-?[\d.]+/g).map(Number);return [m[0],m[1],m[2],m[3]??1]},lu=c=>{const f=c.slice(0,3).map(v=>{v/=255;return v<=.03928?v/12.92:((v+.055)/1.055)**2.4});return .2126*f[0]+.7152*f[1]+.0722*f[2]},ar=(a,b)=>[0,1,2].map(k=>a[k]*a[3]+b[k]*(1-a[3])).concat(1);const qat=[];for(let p=e;p;p=p.parentElement){const s=getComputedStyle(p),g=(s.backgroundImage.match(/rgba?\([^()]*\)/g)||[]).map(rg),b=rg(s.backgroundColor);if(g.length)qat.push(g);if(b[3]>0)qat.push([b]);if(b[3]===1||g.length&&g.every(z=>z[3]===1))break}let B=[[255,255,255,1]];for(const q of qat.reverse())B=B.flatMap(b=>q.map(c=>ar(c,b))).slice(0,32);const sv=getComputedStyle(e.querySelector('svg')),el=getComputedStyle(e),c=rg(sv.stroke!=='none'&&/^rgb/.test(sv.stroke)?sv.stroke:/^rgb/.test(sv.fill)&&sv.fill!=='none'&&sv.fill!=='rgb(0, 0, 0)'?sv.fill:el.color);let k=99,bb;for(const b of B){const a=lu(ar(c,b)),d=lu(b),v=(Math.max(a,d)+.05)/(Math.min(a,d)+.05);if(v<k){k=v;bb=b}}return [+k.toFixed(2),'rgba('+c.join(',')+')',bb.slice(0,3).map(Math.round).join(',')]}"""
async def main(nom,S):
    O=[]; s,port=server.start(R); f='('+K.JS+')(false).x'
    async with async_playwright() as pw:
        br=await launch(pw); sem=asyncio.Semaphore(4)
        async def ish(fa,th):
            async with sem:
                c=await ctx(br,1366,768,th); await c.add_init_script(K.TINCH); p=await c.new_page(); await p.goto(f'http://127.0.0.1:{port}/10-Fizika/{fa}',wait_until='load',timeout=60000); await p.wait_for_timeout(300)
                if 'mavzu-' in fa: await p.evaluate("document.querySelector('.voice-btn')?.click()"); await p.wait_for_timeout(500)
                L=await p.evaluate(TUR); x={}; n=0
                for i,k in enumerate(L):
                    b=await p.evaluate("i=>{const e=__T[i];e.scrollIntoView({block:'center',behavior:'instant'});const r=e.getBoundingClientRect();return [r.x+Math.min(r.width/2,60),r.y+r.height/2]}",i); await p.mouse.move(b[0],b[1]); await p.wait_for_timeout(15)
                    h=await p.evaluate("i=>{window.__ILDIZ=__T[i];return __T[i].matches(':hover')}",i); n+=h
                    ik=await p.evaluate(IKON,i)
                    if ik and ik[0]<3-.005: x['IKON '+L[i][:60]]=[*ik,L[i][:80],'ikonka']
                    for z,v in (await p.evaluate(f)).items():
                        if z not in x or x[z][0]>v[0]: x[z]=[*v[:3],k[:80],v[6]]
                O.append({'f':fa,'rejim':th,'element':len(L),'hover':n,'x':x}); await c.close()
        await asyncio.gather(*[ish(a,th) for a in S for th in('light','dark')]); await br.close()
    json.dump(O,open(f's2/natija/kontrast-hover-{nom}.json','w',encoding='utf-8'),ensure_ascii=False); print('ko‘rinish',len(O),'element',sum(o['element'] for o in O),'hover bo‘ldi',sum(o['hover'] for o in O))
    for o in O:
        for z,v in o['x'].items(): print(v[0],o['rejim'],o['f'],z[-90:],v[1:4],v[4])
asyncio.run(main(sys.argv[1],sys.argv[2:] or ['mavzu-2-5.html','mashq-2-5.html','masala-2-5.html','lab-2-5.html','lab-1-1.html','haqida.html','natijalarim.html','oqituvchi.html']))
