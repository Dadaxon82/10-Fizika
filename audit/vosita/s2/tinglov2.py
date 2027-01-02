# Eski yozuvlarda (tt) o'z matni 1-o'rinda chiqmagan bo'laklarni formula, son va birlik so'z bilan yozilgan matn bo'yicha qayta ranglash.  python -m s2.tinglov2 <tt|tq> [til…]  -> s2/natija/tinglov-<nom>-ayt.json
ILDIZ=__import__('os').environ.get('F10_ILDIZ') or __import__('os').path.abspath(__file__+'/../../../..').replace('\\','/')   # loyiha papkasi
VOSITA=__import__('os').path.abspath(__file__+'/../..').replace('\\','/')
import collections,glob,json,sys
from s2.ayt import so
from s2.tinglov import gr,osh
def main(nom,LL):
    r={'tb':'b','tq':'q','tt':'t'}[nom]; M=json.load(open(f's2/tinglov-{r}-matn.json',encoding='utf-8')); Z=json.load(open(f's2/natija/tinglov-{nom}.json',encoding='utf-8')); O={}
    for l in LL:
        B={b[0]:b for b in Z[l]['B']}; q={}
        try: q=json.load(open(f's2/tr/zich/{nom}-{l}-q.json',encoding='utf-8'))
        except FileNotFoundError: pass
        try: bir={b[0]:b[7] for b in json.load(open(f's2/natija/tinglov-{nom}-1.json',encoding='utf-8'))[l]['B']}      # birinchi eshittirish matni ham hisobga olinadi
        except FileNotFoundError: bir={}
        G=collections.defaultdict(list)
        for k,b in B.items(): G[b[1]].append(k)
        n=ok=0
        for t,K in G.items():
            X={k:' '.join(so(M[k][2],l)) for k in K}; GX={x:gr(x.split()) for x in set(X.values())}
            for k in K:
                b=B[k]
                if b[6]<12 and len(X[k])<12: continue
                eng=None
                for h in {b[7],q.get(k,b[7]),bir.get(k,b[7])}:
                    g=gr(so(h,l)); o=osh(GX[X[k]],g); e=max(((osh(v,g),x) for x,v in GX.items() if x!=X[k]),default=(0,''))
                    if eng is None or o-e[0]>eng[0]-eng[1]: eng=(round(o,3),round(e[0],3),e[1],h)
                n+=1; ok+=eng[0]>eng[1]; O[k]=[eng[0],eng[1],next((j for j in K if X[j]==eng[2]),None),eng[3]]
        print(l,'jami',n,'o‘z matni birinchi',ok,'qolgani',n-ok)
    f=f's2/natija/tinglov-{nom}-ayt.json'; E={}
    try: E=json.load(open(f,encoding='utf-8'))
    except FileNotFoundError: pass
    E.update(O); json.dump(E,open(f,'w',encoding='utf-8'),ensure_ascii=False); return O
if __name__=='__main__': main(sys.argv[1],sys.argv[2:] or ['uz','ru','en'])
