# Boshlang'ich holat (sha-oldin.json, ish boshlanishidan oldin olingan) bilan hozirgi fayllar farqi: audit/fayllar.csv.  python -m s2.fayllar
ILDIZ=__import__('os').environ.get('F10_ILDIZ') or __import__('os').path.abspath(__file__+'/../../../..').replace('\\','/')   # loyiha papkasi
VOSITA=__import__('os').path.abspath(__file__+'/../..').replace('\\','/')
import collections,csv,hashlib,json,os
R=(ILDIZ+'/'); A=os.environ.get('F10_AUDIT',R+'audit/')
BEGONA={'index.html','ru-index.html','en-index.html','css/bosh.css','js/bosh.js','js/bosh-malumot.js'}      # 2027-01-01 23:22 da boshqa ish oynasi yangilagan bosh sahifa
def main():
    E=json.load(open('sha-oldin.json',encoding='utf-8')); D={}
    for d,S,F in os.walk(R):
        S[:]=[s for s in S if s not in('.git','audit','graphify-out')]
        for f in F: p=os.path.join(d,f); b=open(p,'rb').read(); D[os.path.relpath(p,R).replace('\\','/')]=(hashlib.sha256(b).hexdigest(),len(b))
    Q=[]; C=collections.Counter(); e=lambda k:os.path.splitext(k)[1] or '(kengaytmasiz)'
    for k in sorted(set(E)|set(D)):
        a,b=E.get(k),D.get(k); h='yangi' if a is None else 'o‘chirilgan' if b is None else 'bir xil' if a[0]==b[0] else 'o‘zgargan'; C[h,e(k)]+=1
        if h!='bir xil': Q.append([k,h,a[1] if a else '',b[1] if b else '',a[0] if a else '',b[0] if b else '','bosh sahifaning yangi ko‘rinishi, bu audit commitlariga kirmaydi' if k in BEGONA else ''])
    with open(A+'fayllar.csv','w',encoding='utf-8-sig',newline='') as g: w=csv.writer(g); w.writerow(['fayl','holat','hajm_oldin','hajm_keyin','sha256_oldin','sha256_keyin','izoh']); w.writerows(Q)
    M=collections.Counter(e(k) for k in D); json.dump({'oldin':[len(E),sum(v[1] for v in E.values())/1e6],'hozir':[len(D),sum(v[1] for v in D.values())/1e6],'hozir_tur':M,'holat':{' '.join(k):v for k,v in C.items()},'ozgargan':sum(v for k,v in C.items() if k[0]=='o‘zgargan')},open('s2/natija/fayllar-son.json','w',encoding='utf-8'),ensure_ascii=False)
    print('oldin',len(E),sum(v[1] for v in E.values())/1e6,'MB | hozir',len(D),sum(v[1] for v in D.values())/1e6,'MB'); [print(k,v) for k,v in sorted(C.items())]
if __name__=='__main__': main()
