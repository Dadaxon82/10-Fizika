# Sahnadagi barcha yozuvli yuzalar (shkala, siferblat, ekran, yorliq) ro'yxati: har sahna turidan bitta karta.  python -m s2.yozuvlar
ILDIZ=__import__('os').environ.get('F10_ILDIZ') or __import__('os').path.abspath(__file__+'/../../../..').replace('\\','/')   # loyiha papkasi
VOSITA=__import__('os').path.abspath(__file__+'/../..').replace('\\','/')
import asyncio,collections,json,re
from umumiy import *
INIT="""(()=>{const W=window.__yz=new WeakMap(),p=CanvasRenderingContext2D.prototype,f=p.fillText;p.fillText=function(s,x,y){let o=W.get(this.canvas);o||W.set(this.canvas,o=[]);o.push(String(s));o.length>60&&o.shift();return f.apply(this,arguments)}})()"""
KOD=r"""async ids=>{const O=[];for(const k of F10M.K){if(!ids.includes(k.p.id))continue;if(!await k.och()){O.push([k.p.id,'ochilmadi']);continue}const S=F10M.S;S.toxta=true;const T=S.tj?.vaqt?S.tj.vaqt(S.q):0;S.tt=T;S.nk='';S.kir=true;S.chiz();const B=new Map();S.sc.traverse(e=>{for(const m of[].concat(e.material||[])){const c=m?.map?.image;if(c?.getContext&&__yz.has(c)){const t=[...new Set(__yz.get(c))].join(' ');B.set(t,[(B.get(t)?.[0]||0)+1,c.width+'x'+c.height])}}});O.push([k.p.id,S.Q?k.p.sahna.t:'',JSON.stringify(k.p.sahna.q),[...B].map(([t,[n,w]])=>[t,n,w])])}return O}"""
async def main():
    d=json.load(open('s2/natija/karta-sahna.json',encoding='utf-8')); T={}
    for i,x in d.items(): T.setdefault(x[0]['t'],[]).append(i)
    for i in [f'M0{n}' for n in range(1,7)]+[f'P{n:02}' for n in range(1,13)]: T['1.1 '+i]=[i]
    J=collections.defaultdict(list)
    for t,I in T.items():
        for i in (I[0],I[len(I)//2]) if len(I)>1 else I:
            s=('mashq-1-1' if i[0]=='M' else 'masala-1-1') if re.fullmatch(r'[MP]\d\d',i) else f"{'mashq' if i[4]=='M' else 'masala'}-{i[1]}-{i[3]}"; J[s].append(i)
    s,port=server.start(ROOT); O=[]
    async with async_playwright() as pw:
        br=await launch(pw); sem=asyncio.Semaphore(4)
        async def ish(sah,I):
            async with sem:
                c=await ctx(br); await c.add_init_script(INIT); p=await c.new_page(); p.set_default_timeout(90000); await p.goto(url(port,'uz',sah),wait_until='load'); await p.wait_for_function('window.F10M'); O.extend(await p.evaluate(KOD,I)); await c.close()
        await asyncio.gather(*[ish(*x) for x in J.items()]); await br.close()
    json.dump(sorted(O,key=lambda x:(x[1],x[0])),open('s2/natija/yozuvlar.json','w',encoding='utf-8'),ensure_ascii=False,indent=0)
    for o in sorted(O,key=lambda x:(x[1],x[0])): print(o[1],o[0],o[2] if len(o)>2 else ''); [print('      ',n,w,t[:150]) for t,n,w in (o[3] if len(o)>3 else [])]
asyncio.run(main())
