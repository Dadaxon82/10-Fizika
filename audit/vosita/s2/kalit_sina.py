# Bitta yozuvni qo'lda berilgan nutq variantlari bilan solishtirish (kalit bo'yicha)
ILDIZ=__import__('os').environ.get('F10_ILDIZ') or __import__('os').path.abspath(__file__+'/../../../..').replace('\\','/')   # loyiha papkasi
VOSITA=__import__('os').path.abspath(__file__+'/../..').replace('\\','/')
import asyncio,os,sys
from s2.nazorat_sin import yol
from s2.nazorat_teng import olch
from s2.nazorat_var import yoz
from s2.ovoz_teng import kes
from s2.xom_sina import yozuv
from s2.yunon_sin import oqi
def sina(l,Z):
    asyncio.run(yoz(l,[x for k,V in Z for x in V],8)); O={}
    for k,V in Z:
        y=yozuv(k); Q=sorted([([float(v) for v in olch(y,kes(oqi(yol(l,x))))],x) for x in V if os.path.exists(yol(l,x))],key=lambda q:q[0][3]); O[k]=Q; print(k)
        for q,x in Q: print(f"     d {q[3]} r {q[2]} {q[0]}/{q[1]} kam {q[4]} ort {q[5]} | {x}")
    return O
