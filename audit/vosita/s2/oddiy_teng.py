# Formulasiz eski yozuvlar: kutilgandan qisqa yoki uzun chiqqanlari shu matnning yangi o'qilishi bilan solishtiriladi (kesilgan gap bormi).  python -m s2.oddiy_teng <til> <qisqa chegara> <uzun chegara> <parallel>
ILDIZ=__import__('os').environ.get('F10_ILDIZ') or __import__('os').path.abspath(__file__+'/../../../..').replace('\\','/')   # loyiha papkasi
VOSITA=__import__('os').path.abspath(__file__+'/../..').replace('\\','/')
import asyncio,json,os,re,sys
from concurrent.futures import ProcessPoolExecutor
from s2.uzunlik import nutqlar
from s2.nazorat_sin import yol
from s2.nazorat_var import yoz
from s2.tiklash import _ol
S=re.compile(r'[=/√·²³⁰¹⁴-⁹⁻α-ωΔΩ₀-₉ₐ-ₜ+−×~≈<>|°%]')
if __name__=='__main__':
    l=sys.argv[1]; a,b=float(sys.argv[2]),float(sys.argv[3]); U=json.load(open('s2/natija/uzunlik.json',encoding='utf-8')); M,NT=nutqlar(); X=[(k,v[2]) for k,v in U.items() if M[k][1]==l and not S.search(M[k][2]) and (v[0]<=a or v[0]>=b)]
    asyncio.run(yoz(l,list(dict.fromkeys(x for _,x in X)),int(sys.argv[4])))
    with ProcessPoolExecutor(4) as P: D=dict(P.map(_ol,[(l,k,[x]) for k,x in X],chunksize=4))
    O=[]
    for k,x in X:
        if x in D[k]: q=D[k][x]; O.append((q[1]-q[0],q[3],q[0],q[1],q[4],q[5],k,x))
    O.sort(key=lambda o:-abs(o[0])-o[1]*.3); f=f's2/natija/oddiy-{l}.json'; json.dump(O,open(f,'w',encoding='utf-8'),ensure_ascii=False); print(l,'tekshirildi',len(O),'/',len(X))
    for o in O[:10]: print(f"    farq {o[0]:+.2f} d {o[1]} {o[2]}/{o[3]} kam {o[4]} ort {o[5]} {o[6].split('|')[1]} {o[7][:80]}")
