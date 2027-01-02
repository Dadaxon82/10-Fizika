# 612 sahifa × 2 ekran × 2 rejim = 2448 ko'rinish.  python -m s2.korinish <nom> [til…] [mavzu…]   PAR, QISM, CHEGARA, ILDIZ
ILDIZ=__import__('os').environ.get('F10_ILDIZ') or __import__('os').path.abspath(__file__+'/../../../..').replace('\\','/')   # loyiha papkasi
VOSITA=__import__('os').path.abspath(__file__+'/../..').replace('\\','/')
import os,sys,json,asyncio,time
from bt import *
from s2.ovoz_farq import T
PRE={'uz':'','ru':'ru-','en':'en-'}; TUR=('mavzu','mashq','masala','lab'); R=os.environ.get('ILDIZ',ROOT)
JS=r"""async([mv,tur,l,th])=>{const w=ms=>new Promise(r=>setTimeout(r,ms)),D=document,W=innerWidth,O={x:[]},X=(k,v)=>O.x.push([k,v]);
 const vis=e=>{if(!e.checkVisibility({visibilityProperty:true}))return false;const r=e.getBoundingClientRect(),s=getComputedStyle(e);return r.width>1&&r.height>1&&s.visibility!=='hidden'&&s.display!=='none'&&+s.opacity>.05},nom=e=>(e.tagName.toLowerCase()+(e.id?'#'+e.id:'')+(typeof e.className==='string'&&e.className?'.'+e.className.trim().split(/\s+/).slice(0,2).join('.'):'')),mt=e=>(e.textContent||'').replace(/\s+/g,' ').trim().slice(0,60);
 // sahifani oxirigacha aylantirib, kechikib yuklanadigan rasmlarni chaqirish
 for(let y=0,H=()=>D.documentElement.scrollHeight;y<H();y+=innerHeight*.9){scrollTo({top:y,behavior:'instant'});await w(12)}scrollTo({top:0,behavior:'instant'});
 for(let i=0;i<60&&[...D.images].some(m=>!m.complete&&m.getClientRects().length);i++)await w(50);
 O.lang=D.documentElement.lang;if(!O.lang.startsWith(l))X('til',O.lang);O.th=D.documentElement.dataset.theme;if(O.th!==th)X('rejim',O.th);
 const h1=D.querySelector('h1');O.h1=h1?mt(h1):'';if(!h1||!(D.title+' '+D.body.textContent.slice(0,3000)).includes(mv))X('mavzu raqami',O.h1);if(D.querySelectorAll('h1').length!==1)X('h1 soni',D.querySelectorAll('h1').length);
 O.en=[D.documentElement.scrollWidth,W];if(D.documentElement.scrollWidth>W+1){const q=[...D.body.querySelectorAll('*')].filter(e=>vis(e)&&e.getBoundingClientRect().right>W+1&&!e.closest('.katex-mathml')).slice(0,4).map(nom);X('gorizontal ortiqcha',[D.documentElement.scrollWidth,q])}
 const S=e=>{for(let p=e;p&&p!==D.documentElement;p=p.parentElement){const s=getComputedStyle(p);if(/(auto|scroll)/.test(s.overflowX+s.overflowY))return p}return null};
 // kesilgan matn: overflow:hidden bo'lgan qutida matn sig'magan
 const kes=[];for(const e of D.body.querySelectorAll('*')){if(e.closest('.katex,svg,script,style,canvas,.sr'))continue;const s=getComputedStyle(e);if((s.overflowX==='hidden'||s.overflowX==='clip'||s.overflowY==='hidden'||s.overflowY==='clip')&&vis(e)&&e.textContent.trim()&&e.clientWidth>4){if(e.scrollWidth>e.clientWidth+2&&s.overflowX!=='visible'||e.scrollHeight>e.clientHeight+3&&s.overflowY!=='visible'){const r=e.getBoundingClientRect(),z=[...e.querySelectorAll('*')].filter(c=>vis(c)&&[...c.childNodes].some(n=>n.nodeType===3&&n.textContent.trim())&&!c.closest('.sr,.katex')).filter(c=>{const q=c.getBoundingClientRect();return q.right>r.right+2||q.bottom>r.bottom+3||q.left<r.left-2||q.top<r.top-3});if(z.length)kes.push([nom(e),nom(z[0]),mt(z[0])])}}}if(kes.length)X('kesilgan matn',kes.slice(0,4));
 O.katex=[D.querySelectorAll('.katex').length,D.querySelectorAll('.katex-error').length];if(O.katex[1])X('formula xatosi',[...D.querySelectorAll('.katex-error')].slice(0,3).map(mt));
 const xom=[],tw=D.createTreeWalker(D.body,NodeFilter.SHOW_TEXT);let n;while(n=tw.nextNode()){if(n.parentElement.closest('script,style,.katex,textarea'))continue;if(/\\\(|\\\)|\$\$|\\d?frac|\\text|undefined|NaN|\[object/.test(n.textContent))xom.push(n.textContent.trim().slice(0,80))}if(xom.length)X('xom formula yoki matn',xom.slice(0,3));
 const im=[...D.images];O.rasm=[im.length,im.filter(m=>m.complete&&!m.naturalWidth&&m.getAttribute('src')).length];if(O.rasm[1])X('singan rasm',im.filter(m=>m.complete&&!m.naturalWidth).slice(0,3).map(m=>m.getAttribute('src')));const al=im.filter(m=>!m.hasAttribute('alt')).length;if(al)X('alt yo‘q',al);
 const cz=im.filter(m=>m.naturalWidth&&vis(m)&&!/cover|contain|none|scale-down/.test(getComputedStyle(m).objectFit)).filter(m=>{const r=m.getBoundingClientRect();return Math.abs(r.width/r.height/(m.naturalWidth/m.naturalHeight)-1)>.03});if(cz.length)X('cho‘zilgan rasm',cz.slice(0,3).map(m=>m.getAttribute('src')));
 // kontrast (tekis fon ustidagi matn)
 const rg=s=>{const m=s.match(/[\d.]+/g).map(Number);if(/^color\(srgb/.test(s))return [m[0]*255,m[1]*255,m[2]*255,m[3]??1];return [m[0],m[1],m[2],m[3]??1]},lu=c=>{const f=c.slice(0,3).map(v=>{v/=255;return v<=.03928?v/12.92:((v+.055)/1.055)**2.4});return .2126*f[0]+.7152*f[1]+.0722*f[2]},ar=(a,b)=>[0,1,2].map(i=>a[i]*a[3]+b[i]*(1-a[3])).concat(1);
 const fon=e=>{const st=[];for(let p=e;p;p=p.parentElement){const s=getComputedStyle(p);if(s.backgroundImage!=='none')return null;const c=rg(s.backgroundColor);if(c[3]>0){st.push(c);if(c[3]===1)break}if(/^(CANVAS|IMG|VIDEO)$/.test(p.tagName))return null}let b=st.length&&st.at(-1)[3]===1?st.pop():[255,255,255,1];while(st.length)b=ar(st.pop(),b);return b};
 const kon=new Map();let kn=0;const t2=D.createTreeWalker(D.body,NodeFilter.SHOW_TEXT);while(n=t2.nextNode()){const e=n.parentElement;if(!n.textContent.trim()||e.closest('script,style,.katex-mathml,.sr,svg,textarea,option,[aria-disabled=true],:disabled')||!vis(e))continue;const r=e.getBoundingClientRect();const s=getComputedStyle(e);let op=1;for(let p=e;p;p=p.parentElement)op*=+getComputedStyle(p).opacity;const f=fon(e);if(!f)continue;const c=rg(s.color);c[3]*=op;const g=ar(c,f),a=lu(g),b=lu(f),k=(Math.max(a,b)+.05)/(Math.min(a,b)+.05),px=parseFloat(s.fontSize),kat=px>=24||px>=18.66&&+s.fontWeight>=700;kn++;if(k<(kat?3:4.5)-.005){const z=nom(e);if(!kon.has(z))kon.set(z,[+k.toFixed(2),mt(e).slice(0,30)])}}O.kontrast=kn;if(kon.size)X('kontrast',[...kon].slice(0,6));
 // boshqaruv elementlari: o'lcham, ustma-ust tushish, nomi
 const B=[...D.querySelectorAll('button,a[href],input:not([type=hidden]),select,textarea,summary')].filter(e=>vis(e)&&!e.closest('.sr'));O.tugma=B.length;const nomsiz=B.filter(e=>!(e.getAttribute('aria-label')||e.getAttribute('aria-labelledby')||e.title||e.textContent.trim()||e.labels?.length||e.querySelector('img[alt]:not([alt=""])')||e.placeholder));if(nomsiz.length)X('nomsiz tugma',nomsiz.slice(0,4).map(nom));
 const kich=B.filter(e=>/^(BUTTON|SELECT|SUMMARY)$/.test(e.tagName)||e.tagName==='INPUT'&&!/radio|checkbox|range/.test(e.type)).filter(e=>{const r=e.getBoundingClientRect();return r.width<24||r.height<24});if(kich.length)X('24 px dan kichik tugma',kich.slice(0,4).map(e=>[nom(e),Math.round(e.getBoundingClientRect().width),Math.round(e.getBoundingClientRect().height)]));
 const Rr=B.filter(e=>{for(let p=e;p&&p!==D.body;p=p.parentElement)if(/fixed|sticky/.test(getComputedStyle(p).position))return false;return !S(e)||S(e)===D.body||tur==='lab'}).map(e=>[e,e.getBoundingClientRect()]).sort((a,b)=>a[1].top-b[1].top),us=[];for(let i=0;i<Rr.length;i++)for(let j=i+1;j<Rr.length&&Rr[j][1].top<Rr[i][1].bottom-1;j++){const[a,p]=Rr[i],[b,q]=Rr[j];if(a.contains(b)||b.contains(a)||a.closest('label')&&a.closest('label')===b.closest('label'))continue;let hit=0;for(const p of a.getClientRects())for(const q of b.getClientRects()){const x=Math.min(p.right,q.right)-Math.max(p.left,q.left),y=Math.min(p.bottom,q.bottom)-Math.max(p.top,q.top);if(x>3&&y>3&&x*y>.15*Math.min(p.width*p.height,q.width*q.height))hit=1}if(hit)us.push([nom(a),nom(b)])}if(us.length)X('ustma-ust tugma',us.slice(0,4));
 // til havolalari
 const pre={uz:'',ru:'ru-',en:'en-'},H=new Set([...D.querySelectorAll('a[href]')].map(a=>a.getAttribute('href').split(/[?#]/)[0])),t=mv.replace('.','-');for(const q of['uz','ru','en'])if(q!==l&&!H.has(`${pre[q]}${tur}-${t}.html`))X('til havolasi yo‘q',q);O.havola=H.size;
 O.id=[...D.querySelectorAll('[id]')].map(e=>e.id).filter((v,i,a)=>a.indexOf(v)!==i).slice(0,3);if(O.id.length)X('takror id',O.id);return O}"""
FOK=r"""()=>{const e=document.activeElement;if(!e||e===document.body)return null;const s=getComputedStyle(e),r=e.getBoundingClientRect();return [e.tagName.toLowerCase()+'.'+(typeof e.className==='string'?e.className:''),(s.outlineStyle!=='none'&&parseFloat(s.outlineWidth)>0)||s.boxShadow!=='none',r.width>0&&r.height>0]}"""
async def one(br,port,t,tur,l,w,h,th):
    t0=time.time(); c=await ctx(br,w,h,th); p=await c.new_page(); log=watch(p); r={'mavzu':t,'sahifa':tur,'til':l,'olcham':f'{w}x{h}','rejim':th,'x':[]}; f=f'{PRE[l]}{tur}-{t}.html'
    try:
        q=await p.goto(f'http://127.0.0.1:{port}/10-Fizika/{f}',wait_until='load',timeout=60000); r['http']=q.status; await p.wait_for_timeout(250); r.update(await asyncio.wait_for(p.evaluate(JS,[t.replace('-','.'),tur,l,th]),60)); F=[]
        for _ in range(7): await p.keyboard.press('Tab'); F.append(await p.evaluate(FOK))
        F=[x for x in F if x and x[2]]; r['fokus']=[len(F),sum(x[1] for x in F)]
        if any(not x[1] for x in F): r['x'].append(['fokus ko‘rinmaydi',[x[0] for x in F if not x[1]][:3]])
        if os.environ.get('RASM'): os.makedirs('s2/rasmkor',exist_ok=True); await p.evaluate("scrollTo({top:0,behavior:'instant'})"); await p.screenshot(path=f's2/rasmkor/{f[:-5]}-{w}-{th}.jpg',type='jpeg',quality=45)
    except Exception as e: r['x'].append(['SINOV',repr(e)[:300]])
    r['log']={k:v[:4] for k,v in log.items() if v and not all('ERR_ABORTED' in z for z in v)}
    if r['log']: r['x'].append(['konsol yoki tarmoq',r['log']])
    await c.close(); r['s']=round(time.time()-t0,1); return r
async def main(nom,LL,TT):
    fl=f's2/natija/kor-{nom}.jsonl'; bor=set(); K=lambda o:(o['mavzu'],o['sahifa'],o['til'],o['olcham'],o['rejim'])
    if os.path.exists(fl): bor={K(o) for o in map(json.loads,open(fl,encoding='utf-8'))}
    TU=os.environ.get('TUR','mavzu,mashq,masala,lab').split(','); J=[(t,u,l,w,h,th) for t in TT for u in TU for l in LL for w,h in VIEWS for th in('light','dark') if (t,u,l,f'{w}x{h}',th) not in bor]; a,b=map(int,os.environ.get('QISM','0/1').split('/')); J=J[a::b]; s,port=server.start(R); t0=time.time(); ch=float(os.environ.get('CHEGARA','540')); q=[0]
    async with async_playwright() as pw:
        br=await launch(pw); v=br.version; sem=asyncio.Semaphore(int(os.environ.get('PAR','3')))
        async def ish(j):
            async with sem:
                if time.time()-t0>ch: q[0]+=1; return
                r=await one(br,port,*j); r['brauzer']=v; open(fl,'a',encoding='utf-8').write(json.dumps(r,ensure_ascii=False)+'\n')
        await asyncio.gather(*[ish(j) for j in J]); await br.close()
    print('qism',a,'navbatda',len(J),'qolgan',q[0],round(time.time()-t0),'s')
def tahlil(nom):
    import collections
    O=[json.loads(x) for x in open(f's2/natija/kor-{nom}.jsonl',encoding='utf-8')]; C=collections.defaultdict(list)
    for o in O:
        for k,v in o['x']: C[k].append((o['sahifa'],o['mavzu'],o['til'],o['olcham'],o['rejim'],v))
    print('ko‘rinish',len(O),'toza',sum(not o['x'] for o in O),'vaqt o‘rtacha',round(sum(o['s'] for o in O)/len(O),1),'s; matn kontrasti',sum(o.get('kontrast',0) for o in O))
    for k,v in sorted(C.items(),key=lambda x:-len(x[1])): print(f'## {k}: {len(v)}'); [print('   ',str(z)[:330]) for z in ({(z[0],str(z[5])[:60]):z for z in v}.values().__iter__().__next__(),)]; U=collections.Counter((z[0],str(z[5])[:150]) for z in v); [print('     ',n,x[0],x[1]) for x,n in U.most_common(6)]
if __name__=='__main__':
    a=sys.argv[1:]
    if a[0]=='tahlil': tahlil(a[1])
    else: asyncio.run(main(a[0],[x for x in a[1:] if x in PRE] or list(PRE),[x for x in a[1:] if x in T] or T))
