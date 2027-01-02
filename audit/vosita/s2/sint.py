# Ko'p mavzuning nutq bo'laklarini sintez qilish: python -m s2.sint <til> <parallel> <chegara s> mavzu...   (kesh umumiy, takror matn bir marta)
ILDIZ=__import__('os').environ.get('F10_ILDIZ') or __import__('os').path.abspath(__file__+'/../../../..').replace('\\','/')   # loyiha papkasi
VOSITA=__import__('os').path.abspath(__file__+'/../..').replace('\\','/')
import asyncio,sys,time,os
from sintez import one,path
from s2.nut import load
async def main(l,conc,limit,TT):
    T0=time.time(); sem=asyncio.Semaphore(conc); J={}
    for t in TT:
        for s in load(t):
            for g in s['segs']: J.setdefault(g['t'][l],f"{t} {g['id']}")
    qol={x:i for x,i in J.items() if not os.path.exists(path(l,x)+'.json')}; res={}
    async def w(x,i):
        async with sem:
            if time.time()-T0>limit: res[i]='vaqt'; return
            res[i]=await one(l,x)
    await asyncio.gather(*[w(x,i) for x,i in qol.items()])
    bad={i:r for i,r in res.items() if isinstance(r,str)}; tr=[r for r in res.values() if isinstance(r,int) and r>1]
    print(l,TT[0],'..',TT[-1],'xil matn',len(J),'yangi',len(qol),'qolgan',len(bad),'qayta urinishli',len(tr),'eng ko‘p urinish',max(tr or [1]),round(time.time()-T0,1),'s',dict(list(bad.items())[:3]))
if __name__=='__main__': asyncio.run(main(sys.argv[1],int(sys.argv[2]),float(sys.argv[3]),sys.argv[4:]))
