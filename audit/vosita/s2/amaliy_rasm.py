# F10-159 / F10-166 dalil rasmlari: python -m s2.amaliy_rasm <oldin|keyin>   -> s2/dalil/amaliy-<nom>/*.png
ILDIZ=__import__('os').environ.get('F10_ILDIZ') or __import__('os').path.abspath(__file__+'/../../../..').replace('\\','/')   # loyiha papkasi
VOSITA=__import__('os').path.abspath(__file__+'/../..').replace('\\','/')
import sys,asyncio
from bt import *
J=[('mavzu-3-1.html','#noaniqlik','uz'),('ru-mavzu-4-4.html','#noaniqlik','ru'),('en-mavzu-7-6.html','#noaniqlik','en'),('haqida.html','#ishga','uz'),('ru-haqida.html','#ishga','ru'),('en-haqida.html','#ishga','en')]
async def main(nom):
    s_root=os.environ.get('ILDIZ') or ROOT; s,port=server.start(s_root); out=f's2/dalil/amaliy-{nom}'; os.makedirs(out,exist_ok=True)
    async with async_playwright() as pw:
        br=await launch(pw)
        for w,h in((1366,768),(390,844)):
            for th in('light','dark'):
                c=await ctx(br,w,h,th)
                async def bir(f,q,l):
                    p=await c.new_page(); log=watch(p); await p.goto(f'http://localhost:{port}/10-Fizika/{f}',wait_until='load'); await p.wait_for_timeout(600); e=p.locator(q); await e.scroll_into_view_if_needed(); await p.wait_for_timeout(300)
                    await e.screenshot(path=f'{out}/{f[:-5]}-{w}-{th}.png'); o=await p.evaluate('document.documentElement.scrollWidth-innerWidth'); await p.close(); return f,w,th,o,{k:v for k,v in log.items() if v}
                for j in J:   # bittadan: yonma-yon olinganda tor ekran rasmlari bo'laklanib chiqdi
                    if os.path.exists(f'{s_root}/{j[0]}'): print(*await bir(*j))
                await c.close()
        await br.close()
asyncio.run(main(sys.argv[1]))
