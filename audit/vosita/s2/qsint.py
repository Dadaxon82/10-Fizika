# Mashq/lab nutqlarini yakka so'rovlar bilan yozish: python -m s2.qsint <til> <parallel> <chegara s>
ILDIZ=__import__('os').environ.get('F10_ILDIZ') or __import__('os').path.abspath(__file__+'/../../../..').replace('\\','/')   # loyiha papkasi
VOSITA=__import__('os').path.abspath(__file__+'/../..').replace('\\','/')
import asyncio,sys,json,os,time
from sintez import one,path
async def main(l,conc,lim):
    J=list(dict.fromkeys(o[4] for o in json.load(open('s2/nq_hammasi.json',encoding='utf-8')) if o[2]==l)); q=[x for x in J if not os.path.exists(path(l,x)+'.json')]; T0=time.time(); sem=asyncio.Semaphore(conc); R={}
    async def w(x):
        async with sem:
            if time.time()-T0>lim: R[x]='vaqt'; return
            R[x]=await one(l,x,12)
    await asyncio.gather(*[w(x) for x in q]); b=[x for x,r in R.items() if isinstance(r,str)]; print(l,'xil',len(J),'yangi',len(q),'qolgan',len(b),round(time.time()-T0),'s',[ (x[:50],R[x]) for x in b[:2]])
asyncio.run(main(sys.argv[1],int(sys.argv[2]),float(sys.argv[3])))
