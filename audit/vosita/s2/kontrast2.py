# Gradient (bir necha rangli) fon ustidagi matn kontrasti: eng yomon rang nuqtasi bo'yicha. s2.korinish faqat tekis fonni o'lchaydi. Yashirin matnlar ham tekshiriladi; rasm ustidagi matnlar alohida sanaladi.
# Shubhali joylar piksel bo'yicha qayta o'lchanadi: matn shaffof qilinib, uning o'rnidagi fon suratga olinadi (sahifa fonidagi keng gradientning boshqa joyidagi rangi hisobga olinmasin).
#   python -m s2.kontrast2 <nom> [til…] [mavzu…] | tahlil <nom>      (PAR, QISM, TUR, ILDIZ)
#   BOS=1: tugmalar bosilgandan keyingi holatlar (javob, izoh, yechim, 3D paneli) s2.tilskan yurishi bilan, WebGL yoqilgan;  EN=390: telefon kengligi.  Surat yonidagi sarlavha bloki (hero) har doim piksel bo'yicha o'lchanadi
ILDIZ=__import__('os').environ.get('F10_ILDIZ') or __import__('os').path.abspath(__file__+'/../../../..').replace('\\','/')   # loyiha papkasi
VOSITA=__import__('os').path.abspath(__file__+'/../..').replace('\\','/')
import asyncio,collections,io,json,os,sys,time
import numpy as np
from PIL import Image
from bt import *
from s2.ovoz_farq import T
PRE={'uz':'','ru':'ru-','en':'en-'}; R=os.environ.get('ILDIZ',ROOT); UM=('index','haqida','natijalarim','oqituvchi')
JS=r"""(TANA=true)=>{const D=document,RASMLI=!!D.querySelector('.hero-photo,[class*=hero] img,[class*=hero] canvas'),O={hero:[],n:0,tekis:0,grad:0,rasm:{},x:{}};
 const rg=s=>{const m=s.match(/-?[\d.]+(?:e-?\d+)?/g).map(Number);if(/^color\(srgb/.test(s))return [m[0]*255,m[1]*255,m[2]*255,m[3]??1];return [m[0],m[1],m[2],m[3]??1]},lu=c=>{const f=c.slice(0,3).map(v=>{v/=255;return v<=.03928?v/12.92:((v+.055)/1.055)**2.4});return .2126*f[0]+.7152*f[1]+.0722*f[2]},ar=(a,b)=>[0,1,2].map(i=>a[i]*a[3]+b[i]*(1-a[3])).concat(1);
 const nom=e=>{let s='';for(let p=e,i=0;p&&p!==D.body&&i<4;p=p.parentElement,i++)s=p.tagName.toLowerCase()+(typeof p.className==='string'&&p.className?'.'+p.className.trim().split(/\s+/).slice(0,2).join('.'):'')+(s?'>'+s:'');return s};
 // har element uchun mumkin bo'lgan fon ranglari (gradient bo'lsa bir nechta), yurish davomida eslab qolinadi. TANA: sahifaning o'z foni — true bo'lsa hamma nuqtasi, false bo'lsa oxirgi rangi
 const KE=new Map(),KO=new Map(),fon=e=>{if(!e||e===D)return {c:[[255,255,255,1]]};let r=KE.get(e);if(r)return r;const s=getComputedStyle(e),bi=s.backgroundImage,bg=rg(s.backgroundColor);if(/url\(/.test(bi)||/^(CANVAS|IMG|VIDEO|PICTURE)$/.test(e.tagName))r={rasm:nom(e)};else{let g=bi!=='none'?(bi.match(/(?:rgba?|color)\([^()]*\)/g)||[]).map(rg):[];if(e===D.body&&g.length>1){const t=Math.min(1,(.1*D.documentElement.scrollHeight+60)/(38*16)),a=g[0],b=g.at(-1);g=TANA&&t<1?[a.map((v,i)=>v+(b[i]-v)*t),b]:[b]}const ot=bg[3]===1||g.length&&g.every(z=>z[3]===1)?{c:[[255,255,255,1]]}:fon(e.parentElement);if(ot.rasm)r=ot;else{const A=bg[3]>0?ot.c.map(b=>ar(bg,b)):ot.c;r=g.length?{c:A.flatMap(b=>g.map(z=>ar(z,b))).slice(0,64),g:true}:{c:A,g:ot.g&&bg[3]<1}}}KE.set(e,r);return r},ops=e=>{if(!e)return 1;let r=KO.get(e);if(r===undefined){const o=+getComputedStyle(e).opacity;r=(o>.05?o:1)*ops(e.parentElement);KO.set(e,r)}return r},ranglar=f=>f.c;
 const tw=D.createTreeWalker(window.__ILDIZ||D.body,NodeFilter.SHOW_TEXT);let n;while(n=tw.nextNode()){const e=n.parentElement;if(!n.textContent.trim()||e.closest('script,style,.katex-mathml,.sr,svg,textarea,option,[aria-disabled=true],:disabled,noscript'))continue;O.n++;const s=getComputedStyle(e),f=fon(e);if(f.rasm){O.rasm[f.rasm]=(O.rasm[f.rasm]||0)+1;continue}if(f.g)O.grad++;else O.tekis++;const op=ops(e);
  let c=rg(s.webkitTextFillColor||s.color);c[3]*=op;let k=99,bb;if(c[3]===0&&/text/.test(s.webkitBackgroundClip||s.backgroundClip)){const q=fon(e.parentElement);if(q.rasm)continue;for(const t of(s.backgroundImage.match(/(?:rgba?|color)\([^()]*\)/g)||[]).map(rg))for(const b of ranglar(q)){const a=lu(ar(t,b)),d=lu(b),v=(Math.max(a,d)+.05)/(Math.min(a,d)+.05);if(v<k){k=v;bb=b;c=t}}}else for(const b of ranglar(f)){const g=ar(c,b),a=lu(g),d=lu(b),v=(Math.max(a,d)+.05)/(Math.min(a,d)+.05);if(v<k){k=v;bb=b}}
  const px=parseFloat(s.fontSize),kat=px>=24||px>=18.66&&+s.fontWeight>=700;const hr=TANA&&RASMLI&&!/text/.test(s.webkitBackgroundClip||s.backgroundClip)&&e.closest('[class*=hero]')&&e.checkVisibility({visibilityProperty:true});if(hr&&c[3]>0&&k>=(kat?3:4.5)-.005)O.hero.push([(window.__H=window.__H||[]).push(n)-1,'rgba('+c.map(v=>+v.toFixed(3)).join(',')+')',kat?3:4.5,nom(e),n.textContent.trim().slice(0,40)]);if(k<(kat?3:4.5)-.005){const z=nom(e);const kr=e.checkVisibility({visibilityProperty:true});if(!O.x[z]||kr&&!O.x[z][4]||O.x[z][0]>k&&kr===O.x[z][4]){O.x[z]=[+k.toFixed(2),'rgba('+c.map(v=>+v.toFixed(3)).join(',')+')',bb.slice(0,3).map(Math.round).join(','),f.g?'gradient':'tekis',kr,Math.round(px),n.textContent.trim().slice(0,40),kat?3:4.5];(window.__K??={})[z]=n}}}
 return O}"""
PIK=r"""async z=>{const n=typeof z==='number'?window.__H[z]:window.__K[z],e=n.parentElement;e.scrollIntoView({block:'center',behavior:'instant'});await new Promise(r=>setTimeout(r,60));const q=D=>{const g=document.createRange();g.selectNodeContents(n);return g.getClientRects()[0]};const r=q();if(!r||r.width<2)return null;e.dataset.ks=e.getAttribute('style')||'';e.style.setProperty('color','transparent','important');e.style.setProperty('-webkit-text-fill-color','transparent','important');e.style.setProperty('transition','none','important');e.style.setProperty('animation','none','important');await new Promise(r=>requestAnimationFrame(()=>requestAnimationFrame(r)));return {x:Math.max(0,r.x),y:Math.max(0,r.y),width:Math.min(r.width,innerWidth-Math.max(0,r.x)),height:r.height}}"""
QAYT=r"""z=>{const e=(typeof z==='number'?window.__H[z]:window.__K[z]).parentElement;e.setAttribute('style',e.dataset.ks);delete e.dataset.ks}"""
def lum(a): a=a/255; f=np.where(a<=.03928,a/12.92,((a+.055)/1.055)**2.4); return f@np.array([.2126,.7152,.0722])
async def piksel(p,z,rang):
    b=await p.evaluate(PIK,z)
    if not b or b['width']<2 or b['height']<2: await p.evaluate(QAYT,z); return None
    im=np.asarray(Image.open(io.BytesIO(await p.screenshot(clip=b))).convert('RGB')).reshape(-1,3).astype(float); await p.evaluate(QAYT,z); c=[float(x) for x in rang[5:-1].split(',')]; t=np.array(c[:3])*c[3]+im*(1-c[3]); a,d=lum(t),lum(im); return round(float(np.percentile((np.maximum(a,d)+.05)/(np.minimum(a,d)+.05),2)),2)      # eng yomon 2 %
EN=int(os.environ.get('EN','1366')); BOS=os.environ.get('BOS')
TINCH="const q=()=>{const e=document.createElement('style');e.textContent='*,*::before,*::after{transition:none!important;animation:none!important}';(document.head||document.documentElement).append(e)};document.head?q():addEventListener('DOMContentLoaded',q)"
async def sahifa(br,th):
    c=await ctx(br,EN,844 if EN<768 else 768,th); await c.add_init_script(TINCH)      # rang o'tish animatsiyasining o'rtasi o'lchanib qolmasin
    if not BOS: await c.add_init_script("const g=HTMLCanvasElement.prototype.getContext;HTMLCanvasElement.prototype.getContext=function(t,...a){return /webgl/.test(t)?null:g.call(this,t,...a)}")
    p=await c.new_page(); p.on('dialog',lambda d: asyncio.ensure_future(d.dismiss())); return c,p
async def one(br,port,f,th,p=None):
    t0=time.time(); c=None; r={'f':f,'rejim':th,'en':EN}
    if p is None: c,p=await sahifa(br,th)
    try:
        await p.goto(f'http://127.0.0.1:{port}/10-Fizika/{f}',wait_until='load',timeout=60000); await p.wait_for_timeout(200 if BOS else 60)
        if BOS:
            from s2.tilskan import MAVZU,MASHQ,LAB
            pg=f.split('.')[0].replace('ru-','').replace('en-','').split('-')[0]; await p.wait_for_function({'mavzu':'window.F7','mashq':'window.F10M','masala':'window.F10M','lab':'window.F10LAB'}[pg],timeout=30000); await p.evaluate('()=>{window.__KX={};window.__KN=0;const f='+JS+';window.SKAN=()=>{const r=f(false);for(const[k,v]of Object.entries(r.x))if(!__KX[k]||__KX[k][0]>v[0])__KX[k]=v;__KN+=r.n;return []}}')
            await asyncio.wait_for(p.evaluate({'mavzu':MAVZU,'lab':LAB}.get(pg,MASHQ),'ru' if f.startswith('ru-') else 'en' if f.startswith('en-') else 'uz'),120); r['x'],r['n']=await p.evaluate('()=>[__KX,__KN]')
            for v in r['x'].values(): v[4]=False
        else: r.update(await asyncio.wait_for(p.evaluate(JS,True),60))
        r['th']=await p.evaluate('document.documentElement.dataset.theme')
        for z,v in r['x'].items(): v.append(await piksel(p,z,v[1]) if v[4] else None)
        H=[]
        for i,rang,tal,z,m in r.pop('hero',[]):
            k=await piksel(p,i,rang); H.append(k)
            if k is not None and k<tal-.005: r['x']['HERO '+z]=[k,rang,'rasm','hero',True,0,m,tal,k]
        r['hero']=[len(H),min([h for h in H if h is not None],default=None)]
    except Exception as e: r['xato']=repr(e)[:200]
    if c: await c.close()
    r['s']=round(time.time()-t0,1); return r
async def main(nom,LL,TT):
    fl=f's2/natija/kontrast2-{nom}.jsonl'; bor={(o['f'],o['rejim']) for o in map(json.loads,open(fl,encoding='utf-8'))} if os.path.exists(fl) else set(); TU=os.environ.get('TUR','mavzu,mashq,masala,lab').split(',')
    F=([] if BOS else [f'{PRE[l]}{u}.html' for l in LL for u in UM])+[f'{PRE[l]}{u}-{t}.html' for t in TT for u in TU for l in LL]; J=[(f,th) for f in F for th in('light','dark') if (f,th) not in bor and os.path.exists(os.path.join(R,f))]; a,b=map(int,os.environ.get('QISM','0/1').split('/')); J=J[a::b]; s,port=server.start(R); t0=time.time()
    async with async_playwright() as pw:
        br=await pw.chromium.launch(channel='msedge',headless=True,args=[] if BOS or os.environ.get('RASMLI') else ['--blink-settings=imagesEnabled=false']); Q={th:[f for f,x in J if x==th] for th in('light','dark')}
        async def ishchi(th):      # bitta ishchi bitta sahifani qayta ishlatadi; bosish sinovida har sahifa yangi kontekstda
            c,p=(None,None) if BOS else await sahifa(br,th)
            while Q[th]:
                r=await one(br,port,Q[th].pop(0),th,p); open(fl,'a',encoding='utf-8').write(json.dumps(r,ensure_ascii=False)+'\n')
            if c: await c.close()
        await asyncio.gather(*[ishchi(th) for th in('light','dark') for _ in range(max(1,int(os.environ.get('PAR','4'))//2))]); await br.close()
    print('qism',a,'ko‘rinish',len(J),round(time.time()-t0),'s')
def tahlil(nom):
    O=[json.loads(x) for x in open(f's2/natija/kontrast2-{nom}.jsonl',encoding='utf-8')]; C=collections.defaultdict(list); G=collections.Counter(); PS=collections.Counter()
    for o in O:
        for k,v in o.get('x',{}).items():
            if v[8] is not None and v[8]>=v[7]-.005: PS[k,o['rejim']]+=1; continue      # piksel bo'yicha yetarli
            C[k,o['rejim'],v[3]].append((v[8] if v[8] is not None else v[0],o['f'],v))
        for k,v in o.get('rasm',{}).items(): G[k]+=v
    print('ko‘rinish',len(O),'xato',[o for o in O if o.get('xato')][:3],'rejim mos',all(o.get('th')==o['rejim'] for o in O if 'th' in o),'matn',sum(o.get('n',0) for o in O),'gradient ustida',sum(o.get('grad',0) for o in O),'rasm ustida',sum(G.values()))
    for (k,r,t),v in sorted(C.items(),key=lambda z:min(z[1])[0]): m=min(v); print(f'{m[0]:5} {r:5} {t:8} {len(v):4} sahifa | {k} | {m[1]} {m[2][1]} / {m[2][2]} ko‘rinadi={m[2][4]} {m[2][5]}px «{m[2][6]}»')
    print('hero matni',sum(o.get('hero',[0])[0] for o in O),'eng past',min([o['hero'][1] for o in O if o.get('hero') and o['hero'][1] is not None],default=None)); print('kamchilik turi',len(C),'sahifa×rejim',sum(map(len,C.values())),'; piksel bo‘yicha yetarli chiqqan',sum(PS.values()),[k[0][-60:] for k in list(PS)[:6]]); print('rasm ustidagi:',G.most_common(8))
def qosh(bos,st):      # bosish sinovida eng yomon rang bilan hisoblangan joy tinch holatda piksel bo'yicha o'lchangan bo'lsa (matn va fon o'sha), o'sha natija yoziladi
    S={(o['f'],o['rejim'],k):v for o in map(json.loads,open(f's2/natija/kontrast2-{st}.jsonl',encoding='utf-8')) for k,v in o['x'].items() if v[8] is not None}; p=f's2/natija/kontrast2-{bos}.jsonl'; O=[json.loads(x) for x in open(p,encoding='utf-8')]; n=0
    for o in O:
        for k,v in o['x'].items():
            z=S.get((o['f'],o['rejim'],k))
            if z and z[1:3]==v[1:3] and z[6]==v[6]: v[8]=z[8]; n+=1
    open(p,'w',encoding='utf-8',newline='\n').write(''.join(json.dumps(o,ensure_ascii=False)+'\n' for o in O)); print('piksel natijasi qo‘shildi',n)
if __name__=='__main__':
    if sys.argv[1]=='qosh': qosh(*sys.argv[2:4]); sys.exit()
    if sys.argv[1]=='tahlil': tahlil(sys.argv[2])
    else: A=sys.argv[2:]; asyncio.run(main(sys.argv[1],[a for a in A if a in PRE] or list(PRE),[a for a in A if a not in PRE] or T))
