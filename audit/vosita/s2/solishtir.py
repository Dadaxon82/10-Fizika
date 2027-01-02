# Oxirgi tuzatishlardan oldingi va keyingi to'liq yurish natijalarini maydonma-maydon solishtirish.  python -m s2.solishtir [eski papka…]  → s2/natija/solishtir.json
ILDIZ=__import__('os').environ.get('F10_ILDIZ') or __import__('os').path.abspath(__file__+'/../../../..').replace('\\','/')   # loyiha papkasi
VOSITA=__import__('os').path.abspath(__file__+'/../..').replace('\\','/')
import collections,json,os,sys
N='s2/natija/'; AM=sys.argv[1:]==['amaliy']      # amaliy: F10-159 dan keyin qayta sinalgan qatorlar, alohida faylga
E=['s2/natija/eski/amaliydan-oldin/'] if AM else sys.argv[1:] or ['s2/natija/eski/f-179dan-oldin/','s2/natija/eski/f-180dan-oldin/']
KAL=('mavzu','sahifa','til','olcham','rejim','id','tur','kalit','t','l'); VAQT={'s','brauzer','vaqt','ms','dt','t0','boshlandi','matn'}   # matn: tasodifiy variant va tasodifiy tartib, xatolar alohida maydonda
def qator(p):
    if p.endswith('l'): L=[json.loads(x) for x in open(p,encoding='utf-8')]
    else:
        z=json.load(open(p,encoding='utf-8')); z=z.get('Z',z) if isinstance(z,dict) else z; L=z if isinstance(z,list) and z and isinstance(z[0],dict) else [{'hammasi':z}]
    o={}
    for i,r in enumerate(L):
        k=tuple(str(r[x]) for x in KAL if x in r and not isinstance(r[x],(dict,list)))
        while k in o: k=k+('+',)
        o[k]={a:b for a,b in r.items() if a not in VAQT}
    return o
def xato(r): return bool(r.get('xato') or r.get('x'))
def main():
    Z=[]
    for e in E:
        for f in sorted(os.listdir(e)):
            if not os.path.exists(N+f): continue
            a,b=qator(e+f),qator(N+f); u=a.keys()&b.keys(); M=collections.Counter(k for q in u for k in a[q].keys()|b[q].keys() if a[q].get(k)!=b[q].get(k)); d=sum(a[q]!=b[q] for q in u)
            Z.append({'fayl':f,'oldin':len(a),'keyin':len(b),'umumiy':len(u),'bir_xil':len(u)-d,'farqli_maydon':dict(M.most_common(8)),'xato_oldin':sum(map(xato,a.values())),'xato_keyin':sum(map(xato,b.values())),'xato_umumiy':sum(xato(b[q]) for q in u)})
    json.dump(Z,open(N+('solishtir-amaliy.json' if AM else 'solishtir.json'),'w',encoding='utf-8'),ensure_ascii=False,indent=1)
    for z in Z: print(f"{z['fayl']:28} {z['oldin']:5} → {z['keyin']:5} bir xil {z['bir_xil']:5}/{z['umumiy']:5} xato {z['xato_oldin']} → {z['xato_keyin']} {z['farqli_maydon']}")
if __name__=='__main__': main()
