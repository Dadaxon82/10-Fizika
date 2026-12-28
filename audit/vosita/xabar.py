# Xato xabari bilan panel o'lchami: ikki ekran, uch til, eng uzun xabar; matn kesilmasligi va gorizontal siljish yo'qligi
from umumiy import *
async def bir(br,port,l,w,h):
    c=await ctx(br,w,h); p=await c.new_page(); await p.route('**/ovoz/b/1-1/*teng*',lambda r:r.fulfill(status=404,body='')); await p.goto(url(port,l),wait_until='load'); await p.wait_for_timeout(400)
    b=p.locator('.voice-btn'); await b.click(); await hol(p,'ijro'); e0=await p.evaluate("document.querySelector('.bayon').getBoundingClientRect().width"); await p.locator('[data-s=bolim]').select_option('2'); await hol(p,'xato'); await p.wait_for_timeout(300)
    r=await p.evaluate("(()=>{const q=document.querySelector('.bayon'),m=q.querySelector('.hol'),b=q.getBoundingClientRect(),n=m.getBoundingClientRect();return {en:Math.round(b.width),boy:Math.round(b.height),chap:Math.round(b.left),ong:Math.round(innerWidth-b.right),xabar_en:Math.round(n.width),qator:Math.round(n.height/parseFloat(getComputedStyle(m).lineHeight)),kesik:m.scrollWidth>m.clientWidth,siljish:document.documentElement.scrollWidth-innerWidth}})()")
    await p.screenshot(path=f'natija/skrin/xato-{l}-{w}x{h}.png'); await c.close(); return l,w,round(e0),r
async def main():
    s,port=server.start(ROOT)
    async with async_playwright() as pw:
        br=await launch(pw)
        for r in await gather(3,[bir(br,port,l,w,h) for l in PRE for w,h in((1366,768),(390,844))]): print(r)
        await br.close()
asyncio.run(main())
