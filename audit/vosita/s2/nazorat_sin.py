# Nazorat o'qilishlari: eski formula yozuvlarining to'liq matni o'sha ovozda qayta o'qiladi (saytga qo'shilmaydi, faqat solishtirish uchun).  python -m s2.nazorat_sin <til> <parallel> <chegara s>
ILDIZ=__import__('os').environ.get('F10_ILDIZ') or __import__('os').path.abspath(__file__+'/../../../..').replace('\\','/')   # loyiha papkasi
VOSITA=__import__('os').path.abspath(__file__+'/../..').replace('\\','/')
import asyncio,hashlib,json,os,re,sys,time
from s2.eskicha import eskicha
from s2.uzunlik import nutqlar,SONB
from s2.yunon_sin import s as sin
S=re.compile(r'[=/√·²³α-ωΔΩ₀-₉ₐ-ₜ+−×~≈<>|]'); D='s2/yunon/h/'
def yol(l,x): return D+hashlib.md5((l+'|'+x).encode()).hexdigest()[:16]+'.mp3'
def royxat():
    M,NT=nutqlar(); return [(k,M[k][1],M[k][2],eskicha(M[k][2],M[k][1])) for k in NT if S.search(M[k][2]) and not SONB.search(NT[k]) and not re.search('[⁰¹⁴-⁹⁻°%]',M[k][2])]
async def main(l,n,ch):
    os.makedirs(D,exist_ok=True); Q=list(dict.fromkeys(x for k,a,m,x in royxat() if a==l)); J=[x for x in Q if not os.path.exists(yol(l,x))]; T0=time.time(); q=asyncio.Semaphore(n); X=[]
    async def w(x):
        async with q:
            for i in range(4):
                if time.time()-T0>ch: return
                f=yol(l,x)
                try: await asyncio.wait_for(sin(l,x,f+'.tmp'),30); assert os.path.getsize(f+'.tmp')>1000; os.replace(f+'.tmp',f); return
                except Exception as e: await asyncio.sleep(1.5*(i+1)); er=repr(e)[:80]
            X.append((x[:60],er))
    await asyncio.gather(*[w(x) for x in J]); print(l,'xil',len(Q),'kerak edi',len(J),'qoldi',sum(not os.path.exists(yol(l,x)) for x in Q),round(time.time()-T0),'s',X[:3])
if __name__=='__main__': asyncio.run(main(sys.argv[1],int(sys.argv[2]),float(sys.argv[3])))
