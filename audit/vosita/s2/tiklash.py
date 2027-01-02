# Eski formula yozuvida aslida nima aytilganini tiklash: sahifa matni to'liq o'qilgan nazorat nusxasi, belgi tushib qolgan, harf birlik deb yoki xom (nomi aytilmay) o'qilgan nusxalar bilan solishtiriladi; eng mosi tanlanadi.
# python -m s2.tiklash <til> <parallel>  -> s2/natija/tiklash-<til>.json
ILDIZ=__import__('os').environ.get('F10_ILDIZ') or __import__('os').path.abspath(__file__+'/../../../..').replace('\\','/')   # loyiha papkasi
VOSITA=__import__('os').path.abspath(__file__+'/../..').replace('\\','/')
import asyncio,collections,glob,json,os,re,sys,unicodedata
from concurrent.futures import ProcessPoolExecutor
from s2.eskicha import eskicha,T,HA
from s2.nazorat_sin import yol
from s2.nazorat_teng import olch
from s2.nazorat_var import yoz,BIR
from s2.ovoz_teng import kes
from s2.yunon_sin import oqi
def toza(m): return re.sub(r'_([A-Za-z])',r'\1',unicodedata.normalize('NFC',m)).replace('µ','μ').replace('∆','Δ').replace('\u00a0',' ').replace('\u202f',' ').replace('−','-').replace('–','-')
def qur(x,l,M):
    """M: {boshlanish: (tugash, o'rniga aytiladigan so'z)}"""
    y=x; B=[]
    for i,a in enumerate(sorted(M,reverse=True)):
        b,s=M[a]; c=chr(0xE000+i); y=y[:a]+(' '+c+' ' if s else ' ')+y[b:]; B.append((c,s))
    t=eskicha(y,l)
    for c,s in B: t=t.replace(c,s) if s else t
    return re.sub(r'\s+',' ',t).strip()
def amallar(x,l):
    """{nomi: {boshlanish:(tugash,so'z)}}"""
    O=collections.OrderedDict(); G=collections.defaultdict(dict); X={}
    for q in T.finditer(x):
        a,b,s,k=q.start(),q.end(),q[0],q.lastgroup; formula=k=='lot' and eskicha(x,l)!=eskicha(x[:a]+'☼'+x[b:],l).replace('☼',s)
        if k in('yun','ind','fn') or k=='son' and not re.match(r'[\d.,]',x[b:b+1]) and not re.search(r'[\d.,]$',x[:a]) or s in '′²³√': O[f'{s}@{a} yo‘q']={a:(b,'')}; G[s][a]=(b,'')
        if k=='lot':
            son=bool(re.search(r'\d$',x[:a])); f=l=='en' or formula
            if (len(s)==1 or son) and f and len(s)<=3: O[f'{s}@{a} yo‘q']={a:(b,'')}
            if son and s in BIR[l]: O[f'{s}@{a} → {BIR[l][s]}']={a:(b,BIR[l][s])}
            if son and s[0] in BIR[l] and len(s)>1: O[f'{s[0]}@{a} → {BIR[l][s[0]]}']={a:(a+1,BIR[l][s[0]])}
            if l!='en' and f and (son or len(s)>1): O[f'{s}@{a} xom']={a:(b,s)}; X[a]=(b,s)
            if l=='en' and f and (son or s in('mu','mw','mn')):
                i=a-1 if son else a; O[f'{x[i:b]}@{i} xom']={i:(b,x[i:b])}
    for s,M in G.items():
        if len(M)>1: O[f'{s}×{len(M)} yo‘q']=M
    if len(X)>1:
        O[f'xom×{len(X)}']=X; D={a:v for a,v in X.items() if re.search(r'\d$',x[:a])}
        if 1<len(D)<len(X): O[f'son ortidagi xom×{len(D)}']=D
    return O
_J=None
def _ol(a):
    global _J
    from s2.trans import dek,R
    if _J is None: _J={o['src']+'|'+o['k']:o for o in json.load(open('s2/tinglov-t.json',encoding='utf-8'))}
    l,k,X=a; o=_J[k]; y=kes(dek(R+o['src'])[int(o['a']*16000):int((o['a']+o['d'])*16000)])
    return k,{x:[float(v) for v in olch(y,kes(oqi(yol(l,x))))] for x in X if os.path.exists(yol(l,x))}
baho=lambda q: q[3]+.3*abs(q[0]-q[1])
def maqsad(x,A):
    """faqat o'zbekcha tahlilda aniqlangan xavfli joylar: son ortidagi yunon harfi/lotin harfi, undan keyingi indeks yoki daraja, pastki indeksli daraja, shtrix, harflar to'plami"""
    O={}
    for a,M in A.items():
        if '→' in a or '×' in a: O[a]=M; continue
        i=min(M); s=x[i:M[i][0]]; old=x[:i]
        if 'xom' in a: ok=s[0].isdigit() or s in('mu','mw','mn','vf','kl','qm','kT','mgx','Mgh','GM','RT','pV','sin','cos','tg','Mw') or bool(re.search(r'\d$',old)) and len(s)==1
        elif s in '′': ok=True
        elif re.match('[α-ωΔΩ]',s): ok=i==0 or bool(re.search(r'\d$',old))
        elif s in '²³' or re.match('[₀-₉]',s): ok=bool(re.search(r'(?:\d|[A-Za-z])[A-Za-z]$',old))
        elif 'nomma' in a: ok=True
        else: ok=bool(re.search(r'\d$',old))
        if ok: O[a]=M
    return O
def main(l,n,ish=6):
    N={}; [N.update(json.load(open(f,encoding='utf-8'))) for f in glob.glob(f's2/natija/teng-{l}-*.json')]; G=collections.OrderedDict()
    for k in sorted(N): G.setdefault(N[k][0],[]).append(k)
    S={}
    for m,K in G.items():
        k=K[0]; o=N[k]; x=toza(m); A=amallar(x,l) if len(x)<=120 else {}; u=o[3]-o[2]; A={a:v for a,v in A.items() if v}
        shub=o[5]>={'uz':.33,'ru':.45,'en':.47}[l] or o[6]>=.1 or u>={'uz':.05,'ru':.12,'en':.1}[l] or u<=-.15; xom={a:v for a,v in A.items() if 'xom' in a or '→' in a or 'nomma' in a}
        if u<-.03 and o[6]<.1: A=xom if l=='uz' else maqsad(x,xom)            # yozuv uzunroq: tushib qolish emas
        elif l!='uz': A=A if o[6]>=.2 or u>=.3 else maqsad(x,A)
        elif not shub: A=xom
        if A: S[m]=(k,x,A)
    print(l,'yozuv',len(N),'xil',len(G),'tekshiriladi',len(S),'variant',sum(len(s[2]) for s in S.values()),flush=True); O={}
    with ProcessPoolExecutor(ish) as P:
        V={m:{qur(x,l,M):(a,M) for a,M in A.items()} for m,(k,x,A) in S.items()}; asyncio.run(yoz(l,list(dict.fromkeys(y for v in V.values() for y in v)),n)); Z=dict(P.map(_ol,[(l,S[m][0],list(V[m])) for m in S],chunksize=4))
        for m,(k,x,A) in S.items():
            t=[float(v) for v in N[k][2:]]; Q=sorted([(baho(q),V[m][y][0],q) for y,q in Z[k].items()]); O[m]={'kalit':G[m],'toliq':t,'var':[(a,q) for _,a,q in Q[:4]]}
        # ikkinchi qadam: bitta yozuvda ikki xil nuqson bo'lishi mumkin
        W={}
        for m,(k,x,A) in S.items():
            v=O[m]['var']
            if not v or baho(O[m]['toliq'])-baho(v[0][1])<.05 or v[0][1][3]<.24: continue
            M0=A[v[0][0]]; W[m]={qur(x,l,{**M,**M0}):v[0][0]+' + '+a for a,M in A.items() if not set(M)&set(M0)}
        asyncio.run(yoz(l,list(dict.fromkeys(y for v in W.values() for y in v)),n)); Z=dict(P.map(_ol,[(l,S[m][0],list(W[m])) for m in W],chunksize=4))
        for m in W:
            Q=sorted([(baho(q),W[m][y],q) for y,q in Z[S[m][0]].items()])
            if Q and Q[0][0]<baho(O[m]['var'][0][1])-.04: O[m]['var'].insert(0,(Q[0][1],Q[0][2]))
    json.dump(O,open(f's2/natija/tiklash-{l}.json','w',encoding='utf-8'),ensure_ascii=False); print(l,'tayyor',len(O),'ikki qadamli',len(W))
if __name__=='__main__': main(sys.argv[1],int(sys.argv[2]))
