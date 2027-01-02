# Masala kartalari: surgichning boshlang'ich qiymati, yonidagi son va 3D sahna qiymati birday; gap so'ragan kamera kartada bor; surgichli karta qayta ochilganda sahna surgichga mos.
# python -m s2.surgich <nom> [til…] [mashq|masala] [mavzu…]   PAR, ESKI=<papka/>
ILDIZ=__import__('os').environ.get('F10_ILDIZ') or __import__('os').path.abspath(__file__+'/../../../..').replace('\\','/')   # loyiha papkasi
VOSITA=__import__('os').path.abspath(__file__+'/../..').replace('\\','/')
import asyncio,json,os,re,sys,time
from umumiy import *
from s2.ovoz_farq import T
JS=r"""async()=>{const X=[],K=F10M.K,w=ms=>new Promise(r=>setTimeout(r,ms)),q=(k,s)=>k.el.querySelector(s),sur=k=>[...k.el.querySelectorAll('[data-s]')];let n=0,g=0,q2=0;
 let yp=0,oraliq=0;
 for(const k of K){const kam=[...k.el.querySelectorAll('[data-kam]')].map(e=>e.dataset.kam);for(const[i,s]of k.p.shart.entries()){g++;if(s[1].k&&!kam.includes(s[1].k))X.push(['kamera kartada yo‘q',k.p.id,i,s[1].k,kam])}
  for(const e of sur(k)){n++;const s=e.dataset.s,v=k.p.sahna.q?.[s==='ab'?'a':s],o=e.parentElement.querySelector('output').textContent.replace(',','.').replace('−','-').replace(/\s/g,'');if(v!==undefined&&Math.abs(v-e.defaultValue)>1e-9)X.push(['surgich va sahna ma’lumoti',k.p.id,s,+e.defaultValue,v]);const y='yop' in e.dataset,ar=e.getAttribute('aria-valuetext'),m=e.value!==e.defaultValue;if(y?o!=='?'||ar!=='?':Math.abs(parseFloat(o)-e.defaultValue)>1e-9||(m?ar!==e.parentElement.querySelector('output').textContent:ar!==null))X.push(['yozuvdagi son',k.p.id,s,o,+e.defaultValue,+e.value,ar]);y?yp++:m&&oraliq++;if(Math.abs(e.value-e.defaultValue)>e.step/2+1e-9)X.push(['surgich o‘rni',k.p.id,s,+e.value,+e.defaultValue,+e.step])}}
 // haqiqiy holat: kartani ochish, surgichni surish, boshqa kartani ochish, birinchisiga qaytish
 const L=K.filter(k=>sur(k).length).slice(0,2);if(L.length){const a=L[0],b=K.find(k=>k!==a),e=sur(a)[0],s=e.dataset.s,t=()=>F10M.S.q[s==='ab'?'a':s],ish=k=>k.p.sahna.q?.[s==='ab'?'a':s];if(await a.och()){if(ish(a)!==undefined&&Math.abs(t()-ish(a))>1e-9)X.push(['ochilganda sahna shartdagidan boshqa',a.p.id,s,ish(a),t()]);const v=+e.min+(e.max-e.min)*.8;e.value=v;e.dispatchEvent(new Event('input',{bubbles:true}));await w(60);const v1=+e.value,s1=t();await b.och();await a.och();await w(60);q2++;if(Math.abs(s1-v1)>1e-9)X.push(['surilganda sahna ergashmadi',a.p.id,s,v1,s1]);if(Math.abs(t()-(e.hasAttribute('aria-valuetext')?e.defaultValue:e.value))>1e-9)X.push(['qayta ochilganda surgich va sahna har xil',a.p.id,s,+e.value,t()])}else X.push(['sahna ochilmadi',a.p.id])}
 return{karta:K.length,surgich:n,yopiq:yp,oraliq,gap:g,qayta:q2,X}}"""
async def main(nom,LL,PP,TT):
    f=f's2/natija/surgich-{nom}.jsonl'; bor={(o['sahifa'],o['mavzu'],o['til']) for o in map(json.loads,open(f,encoding='utf-8'))} if os.path.exists(f) else set()
    J=[(pg,t,l) for t in TT for pg in PP for l in LL if (pg,t,l) not in bor]; s,port=server.start(ROOT); t0=time.time(); E=os.environ.get('ESKI')
    async with async_playwright() as pw:
        br=await launch(pw); sem=asyncio.Semaphore(int(os.environ.get('PAR','3')))
        async def ish(pg,t,l):
            async with sem:
                c=await ctx(br); p=await c.new_page(); p.set_default_timeout(60000); log=watch(p)
                if E: await p.route(re.compile(r'/js/masala\.js'),lambda q:q.fulfill(path=E+'masala.js',content_type='text/javascript'))
                try: await p.goto(url(port,l,f'{pg}-{t}'),wait_until='load'); await p.wait_for_function('window.F10M'); o=await asyncio.wait_for(p.evaluate(JS),90)
                except Exception as e: o={'karta':0,'surgich':0,'yopiq':0,'oraliq':0,'gap':0,'qayta':0,'X':[['SINOV',repr(e)[:200]]]}
                k=log['console']+log['pageerror']
                o['log']=k
                if k: o['X'].append(['konsol',k[:3]])
                await c.close(); open(f,'a',encoding='utf-8').write(json.dumps({'sahifa':pg,'mavzu':t,'til':l,**o},ensure_ascii=False)+'\n')
        await asyncio.gather(*[ish(*j) for j in J]); await br.close()
    O=[json.loads(x) for x in open(f,encoding='utf-8')]; print('sahifa',len(O),'karta',sum(o['karta'] for o in O),'surgich',sum(o['surgich'] for o in O),'yashirin',sum(o['yopiq'] for o in O),'qadamlar orasida',sum(o['oraliq'] for o in O),'gap',sum(o['gap'] for o in O),'qayta ochish',sum(o['qayta'] for o in O),'xatoli',sum(bool(o['X']) for o in O),round(time.time()-t0),'s')
    for o in [o for o in O if o['X']][:12]: print(' ',o['sahifa'],o['mavzu'],o['til'],json.dumps(o['X'][:3],ensure_ascii=False)[:500])
if __name__=='__main__':
    a=sys.argv[1:]; PG=('mashq','masala'); asyncio.run(main(a[0],[x for x in a[1:] if x in PRE] or list(PRE),[x for x in a[1:] if x in PG] or list(PG),[x for x in a[1:] if x in T] or T))
