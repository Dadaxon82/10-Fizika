# Eski yozuv ↔ nazorat o'qilishi: to'lqin korrelyatsiyasi, DTW masofasi va bir tomonda yetishmayotgan nutq bo'lagi (s).  python -m s2.nazorat_teng <til> <i/n>  -> s2/natija/teng-<til>-<i>.json
ILDIZ=__import__('os').environ.get('F10_ILDIZ') or __import__('os').path.abspath(__file__+'/../../../..').replace('\\','/')   # loyiha papkasi
VOSITA=__import__('os').path.abspath(__file__+'/../..').replace('\\','/')
import collections,json,os,sys,numpy as np
from s2.nazorat_sin import royxat,yol
from s2.ovoz_teng import kes,korr,mel
from s2.trans import dek,R
from s2.yunon_sin import oqi
def dtw2(A,B,p=.25):
    D=np.sqrt(((A[:,None]-B[None])**2).mean(2)); n,m=D.shape; C=[[1e9]*(m+1) for _ in range(n+1)]; C[0][0]=0; P=[bytearray(m+1) for _ in range(n+1)]; L=D.tolist()
    for i in range(1,n+1):
        c0=C[i-1]; c1=C[i]; d=L[i-1]; q=P[i]
        for j in range(1,m+1):
            a=c0[j-1]; b=c0[j]+p; c=c1[j-1]+p
            if a<=b and a<=c: c1[j]=a+d[j-1]
            elif b<=c: c1[j]=b+d[j-1]; q[j]=1
            else: c1[j]=c+d[j-1]; q[j]=2
    i,j=n,m; Y=[]
    while i and j:
        Y.append((i-1,j-1)); k=P[i][j]
        if k!=2: i-=1
        if k!=1: j-=1
    return C[n][m]/len(Y),Y[::-1]
def tafovut(Y,va,vb,w=14):
    """(yozuvda yetishmayotgan, yozuvda ortiqcha) nutqning eng uzun bo'lagi, s: w kadrli oynada bir tomon yurgan-u ikkinchisi turib qolgan"""
    Y=np.array(Y); best=[0,0,0,0]
    for s,(a,b,v) in enumerate(((1,0,vb),(0,1,va))):       # s=0: nazoratda bor, yozuvda yo'q
        for i in range(len(Y)):
            j=np.searchsorted(Y[:,a],Y[i,a]+w,'right')-1; d=(Y[j,a]-Y[i,a])-(Y[j,b]-Y[i,b]); u=v[Y[i,a]:Y[j,a]+1]
            if len(u) and u.mean()>.75 and d>best[s]: best[s]=d; best[s+2]=(Y[i,a]+Y[j,a])/2
    return [round(best[0]*.02,2),round(best[1]*.02,2),round(best[2]*.02,2),round(best[3]*.02,2)]
def olch(y,z):
    A=mel(y)[::2]; B=mel(z)[::2]; e=lambda q,n:np.array([np.sqrt((q[i*320:i*320+320]**2).mean()) if i*320<len(q) else 0 for i in range(n)])>.012
    d,Y=dtw2(A,B); return [round(len(y)/16000,2),round(len(z)/16000,2),round(korr(y,z),3),round(float(d),3),*tafovut(Y,e(y,len(A)),e(z,len(B)))]
if __name__=='__main__':
    l=sys.argv[1]; i,n=map(int,sys.argv[2].split('/')); J={o['src']+'|'+o['k']:o for o in json.load(open('s2/tinglov-t.json',encoding='utf-8'))}; G=collections.defaultdict(list); O={}
    for k,a,m,x in royxat():
        if a==l and os.path.exists(yol(l,x)): G[J[k]['src']].append((k,m,x))
    for s in sorted(G)[i::n]:
        y=dek(R+s)
        for k,m,x in G[s]: o=J[k]; O[k]=[m,x,*olch(kes(y[int(o['a']*16000):int((o['a']+o['d'])*16000)]),kes(oqi(yol(l,x))))]
    json.dump(O,open(f's2/natija/teng-{l}-{i}.json','w',encoding='utf-8'),ensure_ascii=False); print(l,i,len(O))
