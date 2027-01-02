# Ruscha eski yozuvlar: faqat xavfli joylar (o'zbekcha va inglizcha tahlilda topilgan mexanizm) bo'yicha tiklash.  python -m s2.tiklash_xavf <til> <parallel> [hisob]
ILDIZ=__import__('os').environ.get('F10_ILDIZ') or __import__('os').path.abspath(__file__+'/../../../..').replace('\\','/')   # loyiha papkasi
VOSITA=__import__('os').path.abspath(__file__+'/../..').replace('\\','/')
import asyncio,glob,itertools,json,re,sys
from concurrent.futures import ProcessPoolExecutor
from s2.tiklash import toza,qur,_ol,baho
from s2.nazorat_sin import yol
from s2.nazorat_var import yoz,BIR
import os
def joylar(x,l):
    """[(tur, {boshlanish:(tugash, aytilgani)})]"""
    O=[]
    for q in re.finditer(r'(?<=\d)[α-ωΔΩ](?=[/√])',x): O.append((f'{q[0]}@{q.start()} yo‘q',{q.start():(q.end(),'')}))
    for q in re.finditer(r'(?<=[A-Za-z][a-z₀-₉ₐ-ₜ])[²³]|(?<=\d[A-Za-z])[²³]|(?<=[a-z]{2}[a-z])[²³]',x): O.append((f'{q[0]}@{q.start()} yo‘q',{q.start():(q.end(),'')}))
    for q in re.finditer(r"[′']",x): O.append((f'′@{q.start()} yo‘q',{q.start():(q.end(),'')}))
    if x.startswith('δ'): O.append(('δ@0 yo‘q',{0:(1,'')}))
    for q in re.finditer(r'(?<=\d[A-Za-z])[₀-₉]',x): O.append((f'{q[0]}@{q.start()} yo‘q',{q.start():(q.end(),'')}))
    for q in re.finditer(r'(?<![\d.,]\d)(?<=\d)([A-Za-z])(?=[).,; :]|$|²|₁)',x):
        if q[1] in BIR[l]: O.append((f'{q[1]}@{q.start()} → {BIR[l][q[1]]}',{q.start():(q.end(),BIR[l][q[1]])}))
    for q in re.finditer(r'\b(?:mu|mw|mn|vf|kl|qm)\b',x): O.append((f'{q[0]}@{q.start()} xom',{q.start():(q.end(),q[0])}))
    for q in re.finditer(r'(?<=\d)(?:mg|GM|RT|pV|kT|Mgh|h|s|l|L|W|Q|F|g)(?=/)',x): O.append((f'{q[0]}@{q.start()} xom',{q.start():(q.end(),q[0])}))
    return O
def variantlar(x,l):
    J=joylar(x,l); A={a:M for a,M in J}
    if len(J)>1:
        for n in range(2,min(len(J),4)+1):
            for c in itertools.combinations(J,n):
                if len({i for _,M in c for i in M})==n and(n==len(J) or len(J)<=3): A[' + '.join(a for a,_ in c)]={k:v for _,M in c for k,v in M.items()}
    return A
if __name__=='__main__':
    l,n=sys.argv[1],int(sys.argv[2]); N={}; [N.update(json.load(open(f,encoding='utf-8'))) for f in glob.glob(f's2/natija/teng-{l}-*.json')]; G={}
    for k in sorted(N): G.setdefault(N[k][0],[]).append(k)
    S={m:(toza(m),variantlar(toza(m),l)) for m in G if len(m)<=150}; S={m:s for m,s in S.items() if s[1]}; V={m:{qur(x,l,M):a for a,M in A.items()} for m,(x,A) in S.items()}; Y=list(dict.fromkeys(y for v in V.values() for y in v))
    print(l,'matn',len(S),'yozuv',sum(len(G[m]) for m in S),'variant',len(Y),'yozilishi kerak',sum(not os.path.exists(yol(l,y)) for y in Y),flush=True)
    if len(sys.argv)>3: sys.exit()
    for _ in range(4):
        if all(os.path.exists(yol(l,y)) for y in Y): break
        asyncio.run(yoz(l,Y,n))
    with ProcessPoolExecutor(6) as P: Z=dict(P.map(_ol,[(l,k,list(V[m])) for m in S for k in G[m]],chunksize=4))
    O={}
    for m in S:
        for k in G[m]:
            t=[float(v) for v in N[k][2:]]; Q=sorted([(baho(q),V[m][y],q,y) for y,q in Z[k].items()]); O[k]=dict(matn=m,toliq=t,var=[(a,q,y) for _,a,q,y in Q],yoq=len(V[m])-len(Q))
    json.dump(O,open(f's2/natija/tiklash-xavf-{l}.json','w',encoding='utf-8'),ensure_ascii=False); print(l,'tayyor',len(O),'yetishmagan variant',sum(o['yoq'] for o in O.values()))
