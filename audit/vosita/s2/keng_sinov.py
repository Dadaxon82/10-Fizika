# To'liq ekran interfeysi yo'q brauzer (iPhone Safari kabi) taqlidi: «⛶» va «To'liq ekran» tugmalari ochiladimi va yopiladimi.  python -m s2.keng_sinov <nom> [sahifa…]
ILDIZ=__import__('os').environ.get('F10_ILDIZ') or __import__('os').path.abspath(__file__+'/../../../..').replace('\\','/')   # loyiha papkasi
VOSITA=__import__('os').path.abspath(__file__+'/../..').replace('\\','/')
import asyncio,sys,json
from bt import *
YOQ="for(const P of [Element.prototype,HTMLElement.prototype,Document.prototype])for(const k of ['requestFullscreen','webkitRequestFullscreen','webkitRequestFullScreen','exitFullscreen','webkitExitFullscreen'])delete P[k];"
HIT="s=>{const b=document.querySelector(s),r=b.getBoundingClientRect(),e=document.elementFromPoint(r.x+r.width/2,r.y+r.height/2);return [Math.round(r.x),Math.round(r.y),r.width,r.height,e===b||b.contains(e),e&&(e.tagName+'.'+e.className)]}"
async def bir(br,port,pg,w,h,nom):
    c=await ctx(br,w,h); await c.add_init_script(YOQ); p=await c.new_page(); log=watch(p); o=dict(sahifa=pg,ekran=f'{w}x{h}'); await p.goto(f'http://localhost:{port}/10-Fizika/{pg}.html',wait_until='load',timeout=60000)
    try:
        if 'lab-' in pg:
            await p.wait_for_function("()=>window.F10LAB&&document.querySelector('#yuk').hidden",timeout=60000); o['tugma_korinadi']=await p.locator('#toliq').is_visible()
            if o['tugma_korinadi']: a=await p.evaluate("()=>document.documentElement.outerHTML.length+'|'+innerHeight"); await p.locator('#toliq').click(timeout=5000); await p.wait_for_timeout(400); o['bosilganda']='o‘zgarish yo‘q' if a==await p.evaluate("()=>document.documentElement.outerHTML.length+'|'+innerHeight") else 'o‘zgardi'
        elif 'mavzu-' in pg:
            await p.evaluate("()=>document.querySelector('.lab-wrap').scrollIntoView({block:'center',behavior:'instant'})"); f=await (await p.query_selector('.lab-wrap iframe')).content_frame(); await f.wait_for_function("()=>window.F10LAB&&document.querySelector('#yuk')?.hidden",timeout=60000)
            await f.locator('#toliq').click(timeout=5000); await p.wait_for_timeout(400); K="()=>{const w=document.querySelector('.lab-wrap'),r=w.getBoundingClientRect();return [w.classList.contains('keng'),Math.round(r.x),Math.round(r.y),r.width,r.height]}"; o['ochildi']=await p.evaluate(K)
            if o['ochildi'][0]: await p.locator('.lab-yop').click(timeout=5000); await p.wait_for_timeout(300); o['yopildi']=not (await p.evaluate(K))[0]
        else:
            await p.wait_for_function('()=>window.F10M&&F10M.K.length'); S='.mk .s3-t[data-o=toliq]'; await p.locator(S).first.scroll_into_view_if_needed(); await p.locator(S).first.click(timeout=5000); await p.wait_for_timeout(1500); o['ochildi']=await p.evaluate("()=>{const s=document.querySelector('.mk .s3'),r=s.getBoundingClientRect();return [s.classList.contains('keng'),r.x,r.y,r.width,r.height]}"); o['tugma']=await p.evaluate(HIT,S)
            await p.screenshot(path=f's2/varaq/keng-{nom}-{pg}-{w}.png')
            try: await p.locator(S).first.click(timeout=3000); await p.wait_for_timeout(300)
            except Exception as e: o['yopish']=str(e).split('\n')[0]
            o['yopildi']=not await p.evaluate("()=>document.querySelector('.mk .s3').classList.contains('keng')")
    except Exception as e: o['xato']=str(e).split('\n')[0][:200]
    o['log']={k:v for k,v in log.items() if v}; await c.close(); return o
async def main(nom,P):
    s,port=server.start(ROOT)
    async with async_playwright() as pw:
        br=await launch(pw); R=await gather(4,[bir(br,port,q,w,h,nom) for q in P for w,h in((390,844),(1366,768))]); await br.close()
    [print(json.dumps(r,ensure_ascii=False) if isinstance(r,dict) else repr(r)[:300]) for r in R]; json.dump([r for r in R if isinstance(r,dict)],open(f's2/natija/keng-{nom}.json','w',encoding='utf-8'),ensure_ascii=False,indent=0)
if __name__=='__main__': asyncio.run(main(sys.argv[1],sys.argv[2:] or ['mashq-7-3','masala-7-3','mavzu-7-3','mavzu-1-1','lab-7-3']))
