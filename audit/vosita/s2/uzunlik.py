# Eski yozuvda so'z tushib qolganini nutq uzunligidan topish: to'liq o'qilgan matn so'zlarining kutilgan vaqti (shu tildagi yozuvlardan chiqarilgan, har so'zga alohida) bilan solishtirish.  python -m s2.uzunlik -> s2/natija/uzunlik.json
ILDIZ=__import__('os').environ.get('F10_ILDIZ') or __import__('os').path.abspath(__file__+'/../../../..').replace('\\','/')   # loyiha papkasi
VOSITA=__import__('os').path.abspath(__file__+'/../..').replace('\\','/')
import collections,glob,json,re,numpy as np
from s2.formula_matn import nutq
ESK={'uz':[(r'kvadrat ildiz ostida','ildiz ostida'),(r'\btaqsim\b','bo‘lingan'),(r'\bkarra\b','ko‘paytirilgan'),(r'\bqo‘shuv\b','plyus'),(r'\bayiruv\b','minus')],'ru':[('корень квадратный из','корень из')],'en':[]}
W=re.compile(r"[^\W\d_]+(?:[‘’'-][^\W\d_]+)*"); UN=re.compile('[aeiouоуыэаеёюяи]'); HA=re.compile(r"[^\W\d_]")
SONB=re.compile(r'[0-9α-ωΑ-Ω²³√₀-₉=]')
def sozlar(x): return W.findall(x.lower())
def prior(w): v=len(UN.findall(w)); return np.array([1,v,len(HA.findall(w))-v],float)
def nutqlar():
    M=json.load(open('s2/tinglov-t-matn.json',encoding='utf-8')); D=collections.defaultdict(dict); NT={}
    for k,(t,l,m) in M.items(): a,b=k.split('|'); D[re.sub(r'(?:-)?(uz|ru|en)(?=[.-])','',a,count=1)+'|'+b][l]=(k,m)
    for g,d in D.items():
        if 'ru' not in d: continue
        try: n=nutq({l:d[l][1] for l in d})
        except Exception: continue
        for l,y in n.items():
            for a,b in ESK[l]: y=re.sub(a,b,y)
            NT[d[l][0]]=y
    return M,NT
def main():
    N={}; [N.update(json.load(open(f))) for f in glob.glob('s2/natija/nutq-uzun-t-*.json')]; M,NT=nutqlar(); O={}
    for l in('ru','uz','en'):
        bf=lambda k:bool(re.search(r'[=/√·²³α-ωΔ₀-₉]',M[k][2])); K=[k for k in NT if M[k][1]==l and not SONB.search(NT[k]) and N.get(k,[0,0])[1]>0]; K=[k for k in K if bf(k)]+[k for k in K if not bf(k)][:900]; S=[sozlar(NT[k]) for k in K]; C=collections.Counter(w for k,s in zip(K,S) if bf(k) for w in s); V={w:i for i,w in enumerate(w for w,n in C.items() if n>=10)}
        A=np.zeros((len(K),4+len(V))); A[:,0]=1
        for i,s in enumerate(S):
            for w in s:
                A[i,1:4]+=prior(w)
                if w in V: A[i,4+V[w]]+=1
        Y=np.array([N[k][1] for k in K]); lam=np.r_[np.full(4,1e-6),np.full(len(V),.6)]; w_=np.ones(len(K))
        for _ in range(25):
            G=A*w_[:,None]; b=np.linalg.solve(G.T@A+np.diag(lam),G.T@Y); R=Y-A@b; s=1.4826*np.median(abs(R)); w_=np.where(abs(R)<2*s,1,np.maximum(2*s/np.maximum(abs(R),1e-9),0)*(abs(R)<5*s))
        bel=np.array([bool(re.search(r'[=/√·²³α-ωΔ₀-₉]',M[k][2])) for k in K]); print(l,'bo‘lak',len(K),'asos',b[:4].round(3),'σ',round(s,3),'| formulali',int(bel.sum()),'o‘rtacha',round(float(R[bel].mean()),3),'σ',round(float(1.4826*np.median(abs(R[bel]-np.median(R[bel])))),3),'| R<-0.2',int((R[bel]<-.2).sum()),'R>0.3',int((R[bel]>.3).sum()))
        for k,r,p in zip(K,R,A@b): O[k]=[round(float(r),3),round(float(p),3),NT[k]]
    json.dump(O,open('s2/natija/uzunlik.json','w',encoding='utf-8'),ensure_ascii=False)
if __name__=='__main__': main()
