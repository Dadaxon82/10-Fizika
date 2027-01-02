# 1.5 «7 qadam» savolining variantlari: oldin (eski nusxa) va keyin, uch tilda bitta rasm.  python -m s2.rasm15 <eski nusxa papkasi>
ILDIZ=__import__('os').environ.get('F10_ILDIZ') or __import__('os').path.abspath(__file__+'/../../../..').replace('\\','/')   # loyiha papkasi
VOSITA=__import__('os').path.abspath(__file__+'/../..').replace('\\','/')
import asyncio,sys,io
from PIL import Image,ImageDraw
from umumiy import *
async def main(E):
    W=[]
    async with async_playwright() as pw:
        br=await launch(pw)
        for root in(E,ROOT):
            K=type('K',(),{}); s,port=server.start(root)
            for l in('uz','ru','en'):
                c=await ctx(br,760,900,'light'); p=await c.new_page(); await p.goto(url(port,l,'mavzu-1-5'),wait_until='load',timeout=60000); await p.wait_for_timeout(400)
                await p.evaluate("document.querySelector('#F10-B01-M05-R1-t1').click()"); await p.wait_for_timeout(300); e=p.locator('#F10-B01-M05-R1-p1'); await e.scroll_into_view_if_needed(); t=await e.locator('.opt-list span').all_inner_texts(); W.append((root==ROOT,l,t,Image.open(io.BytesIO(await e.screenshot())).convert('RGB'))); await c.close()
        await br.close()
    w=max(i.width for *_,i in W); h=max(i.height for *_,i in W); R=Image.new('RGB',(3*w+40,2*(h+34)+10),'white'); d=ImageDraw.Draw(R)
    for k,(y,l,t,i) in enumerate(W): x=10+(k%3)*(w+10); q=5+(k//3)*(h+34); d.text((x,q+8),('KEYIN ' if y else 'OLDIN ')+l,fill='black'); R.paste(i,(x,q+30))
    R.save('s2/varaq/skrin-yangi/1-5-variantlar.jpg',quality=82); print(R.size,[(y,l,t) for y,l,t,_ in W])
asyncio.run(main(sys.argv[1]))
