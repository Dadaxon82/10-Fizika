# Tungi rejimdagi to'rt joy: oldin (eski nusxa) va keyin, yonma-yon.  python -m s2.rasm_kontrast <eski nusxa papkasi>
ILDIZ=__import__('os').environ.get('F10_ILDIZ') or __import__('os').path.abspath(__file__+'/../../../..').replace('\\','/')   # loyiha papkasi
VOSITA=__import__('os').path.abspath(__file__+'/../..').replace('\\','/')
import asyncio,io,sys
from PIL import Image,ImageDraw
from umumiy import *
async def main(E):
    W={}
    async with async_playwright() as pw:
        br=await launch(pw)
        for i,root in enumerate((E,ROOT)):
            s,port=server.start(root); c=await ctx(br,820,900,'dark'); p=await c.new_page(); L=[]
            async def ol(q): await q.evaluate("e=>e.scrollIntoView({block:'center',behavior:'instant'})"); await p.wait_for_timeout(250); L.append(Image.open(io.BytesIO(await q.screenshot())).convert('RGB'))
            await p.goto(url(port,'uz','masala-2-5'),wait_until='load',timeout=60000); await p.wait_for_function('window.F10M'); k=p.locator('.mk').first
            for _ in range(3): await k.locator('[data-o="yordam"]').first.click(); await p.wait_for_timeout(120)
            await ol(k.locator('ol.yor'))
            await p.goto(url(port,'uz','mashq-2-5'),wait_until='load',timeout=60000); await ol(p.locator('a.btn.primary').first)
            await p.goto(url(port,'uz','mavzu-2-5'),wait_until='load',timeout=60000); await p.wait_for_timeout(300); await ol(p.locator('.steps7').first); await ol(p.locator('.doc-sec > h2').nth(2)); W[i]=L; await c.close()
        await br.close()
    w=max(x.width for L in W.values() for x in L); R=Image.new('RGB',(2*w+30,sum(max(a.height,b.height)+16 for a,b in zip(W[0],W[1]))+40),'#0b1220'); d=ImageDraw.Draw(R); d.text((12,10),'OLDIN',fill='white'); d.text((w+22,10),'KEYIN',fill='white'); y=34
    for a,b in zip(W[0],W[1]): R.paste(a,(10,y)); R.paste(b,(w+20,y)); y+=max(a.height,b.height)+16
    R.save('s2/varaq/skrin-yangi/kontrast-tungi.jpg',quality=84); print(R.size)
asyncio.run(main(sys.argv[1]))
