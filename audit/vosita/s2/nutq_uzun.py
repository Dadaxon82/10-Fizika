# Eski yozuvlardagi har bo'lakning sof nutq uzunligi: birinchi–oxirgi tovush orasi va 0,12 s dan uzun jimliklarsiz faol vaqt.  python -m s2.nutq_uzun <b|q|t> <i/n>  -> s2/natija/nutq-uzun-<r>-<i>.json
ILDIZ=__import__('os').environ.get('F10_ILDIZ') or __import__('os').path.abspath(__file__+'/../../../..').replace('\\','/')   # loyiha papkasi
VOSITA=__import__('os').path.abspath(__file__+'/../..').replace('\\','/')
import collections,json,sys,numpy as np
from s2.trans import dek,R
def olch(y,sr=16000):
    n=160; m=len(y)//n
    if not m: return 0,0
    e=np.sqrt((y[:m*n].reshape(m,n)**2).mean(1)); k=np.where(e>.01)[0]
    if not len(k): return 0,0
    g=np.diff(k); return float((k[-1]-k[0]+1)*.01),float((k[-1]-k[0]+1-(g[g>12]-1).sum())*.01)
if __name__=='__main__':
    r,q=sys.argv[1:3]; i,n=map(int,q.split('/')); G=collections.defaultdict(list); [G[o['src']].append(o) for o in json.load(open(f's2/tinglov-{r}.json',encoding='utf-8'))]; O={}
    for s in sorted(G)[i::n]:
        y=dek(R+s)
        for o in G[s]: O[s+'|'+o['k']]=[round(x,2) for x in olch(y[int(o['a']*16000):int((o['a']+o['d'])*16000)])]
    json.dump(O,open(f's2/natija/nutq-uzun-{r}-{i}.json','w')); print(r,i,len(O))
