# Sahifa o'zi qulab tushadimi: har safar yangi oyna, kompyuter ekrani, 4 s kuzatish va laboratoriyagacha siljitish; bir vaqtda 1 ta sahifa
from umumiy import *
import sys,time,ctypes
class M(ctypes.Structure): _fields_=[('n',ctypes.c_ulong),('yuk',ctypes.c_ulong)]+[(k,ctypes.c_ulonglong) for k in('jami','bosh','vjami','vbosh','a','b','c')]
def bosh():
    m=M(); m.n=ctypes.sizeof(M); ctypes.windll.kernel32.GlobalMemoryStatusEx(ctypes.byref(m)); return '%.1f/%.1f GB'%(m.bosh/2**30,m.vbosh/2**30)
async def main():
    s,port=server.start(ROOT); q=[]
    async with async_playwright() as pw:
        br=await launch(pw)
        for k in range(int(sys.argv[2])):
            for l in sys.argv[1].split(','):
                t=time.time(); c=await ctx(br); p=await c.new_page(); hol={'q':False}; p.on('crash',lambda *_:hol.update(q=True)); x=''
                try:
                    await p.goto(url(port,l),wait_until='load',timeout=25000); await p.wait_for_function('window.F10B',timeout=8000)
                    await p.evaluate("()=>{const f=document.querySelector('.lab-wrap iframe');scrollTo({top:f.getBoundingClientRect().top+scrollY-200,behavior:'instant'})}"); await p.wait_for_timeout(4000)
                    j=await p.evaluate('Math.round(performance.memory.usedJSHeapSize/1048576)'); x=f'JS xotira {j} MB'
                except Exception as e: x=repr(e)[:140]
                q.append(hol['q'] or 'Error' in x); print(l,k+1,'QULADI' if hol['q'] else 'ok',x,'%.1f s'%(time.time()-t),'bo‘sh xotira',bosh(),flush=True)
                try: await c.close()
                except Exception: pass
        await br.close()
    print('jami',len(q),'xato',sum(q))
asyncio.run(main())
