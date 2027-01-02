# Foydalanilayotgan eski yozuvlarning hammasi: bo'lak chegarasi nutq ustiga tushganmi (birinchi va oxirgi 20 ms oynalar darajasi).  python -m s2.chekka_daraja -> s2/natija/chekka-daraja.json
ILDIZ=__import__('os').environ.get('F10_ILDIZ') or __import__('os').path.abspath(__file__+'/../../../..').replace('\\','/')   # loyiha papkasi
VOSITA=__import__('os').path.abspath(__file__+'/../..').replace('\\','/')
import collections,json,numpy as np
from concurrent.futures import ProcessPoolExecutor
def fayl(a):
    from s2.trans import dek,R
    src,J=a; x=dek(R+src); O=[]; db=lambda y:round(float(20*np.log10(np.sqrt(np.mean(y**2))+1e-6)),1) if len(y) else -120.
    for k,a0,d in J:
        y=x[int(a0*16000):int((a0+d)*16000)]; n=320; O.append((src+'|'+k,a0,d,db(y[:n]),db(y[n:2*n]),db(y[-2*n:-n]),db(y[-n:]),round(float(np.max([db(y[i:i+n]) for i in range(0,max(1,len(y)-n),n)])),1)))
    return O
if __name__=='__main__':
    G=collections.defaultdict(list); [G[o['src']].append((o['k'],o['a'],o['d'])) for o in json.load(open('s2/tinglov-t.json',encoding='utf-8'))]
    with ProcessPoolExecutor(5) as P: O=[q for z in P.map(fayl,G.items()) for q in z]
    json.dump(O,open('s2/natija/chekka-daraja.json','w')); B=[q for q in O if q[3]>-45 or q[6]>-45]; print('bo‘lak',len(O),'chegarada tovush bor',len(B))
    for q in sorted(B,key=lambda q:-max(q[3],q[6]))[:40]: print(q)
