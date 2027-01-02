# Son va birlikli eski yozuvlar: nutq uzunligi matn tarkibidan kutilgan vaqt bilan solishtiriladi (kesilgan yoki ortiqcha o'qilgan yozuvni topish).  python -m s2.son_uzunlik -> s2/natija/son-uzunlik.json
ILDIZ=__import__('os').environ.get('F10_ILDIZ') or __import__('os').path.abspath(__file__+'/../../../..').replace('\\','/')   # loyiha papkasi
VOSITA=__import__('os').path.abspath(__file__+'/../..').replace('\\','/')
import collections,glob,json,re,numpy as np
M=json.load(open('s2/tinglov-t-matn.json',encoding='utf-8')); N={}; [N.update(json.load(open(f))) for f in glob.glob('s2/natija/nutq-uzun-t-*.json')]
S=re.compile(r'[=/√·²³⁰¹⁴-⁹⁻α-ωΔΩ₀-₉ₐ-ₜ+−×~≈<>|°%]'); TT={}; [TT.update(json.load(open(f,encoding='utf-8'))) for l in('uz','ru','en') for f in glob.glob(f's2/natija/teng-{l}-*.json')]
SOZ=re.compile(r"[^\W\d_]+(?:[‘’'-][^\W\d_]+)*"); UN=re.compile('[aeiouоуыэаеёюяи]',re.I); BIR=re.compile(r'(?<=[\d]) ?(?:[A-Za-zΩμ°%²³⁰¹⁴-⁹⁻·/]+)')
def bel(x):
    x=x.replace('\u00a0',' ').replace('\u202f',' '); b=BIR.findall(x); y=BIR.sub(' ',x); w=SOZ.findall(y); uz=[s for s in w if len(s)>1]; ha=[s for s in w if len(s)==1]; sonlar=re.findall(r'\d+(?:[.,]\d+)?',y); bb=''.join(b)
    return [1,len(uz),sum(len(UN.findall(s)) for s in uz),sum(len(s)-len(UN.findall(s)) for s in uz),len(ha),len(sonlar),sum(len(s.replace('.','').replace(',','').strip('0')) for s in sonlar),sum('.' in s or ',' in s for s in sonlar),sum(s.count('0') for s in sonlar),len(b),len(re.findall('[A-Za-zΩμ]',bb)),x.count('/'),x.count('='),x.count('·'),len(re.findall('[⁰¹²³⁴-⁹⁻]',x)),len(re.findall(r'[.!?:;](?= |$)',x)),x.count(', '),x.count('°')+x.count('%'),len(re.findall('[α-ωΔ√₀-₉]',y))]
O={}
for l in('uz','ru','en'):
    K=[k for k in M if M[k][1]==l and k not in TT and re.search(r'\d',M[k][2]) and N.get(k,[0,0])[1]>0]; A=np.array([bel(M[k][2]) for k in K],float); Y=np.array([N[k][1] for k in K]); w=np.ones(len(K))
    for _ in range(40):
        G=A*w[:,None]; b=np.linalg.solve(G.T@A+.5*np.eye(A.shape[1]),G.T@Y); R=Y-A@b; s=1.4826*np.median(abs(R)); w=np.where(abs(R)<2*s,1,2*s/np.maximum(abs(R),1e-9)*(abs(R)<5*s))
    print(l,len(K),'σ',round(s,3),'| < -3σ',int((R<-3*s).sum()),'| > 3σ',int((R>3*s).sum()))
    for i in np.argsort(R)[:12]: print(f"   {R[i]:+.2f} /{Y[i]:.2f} {K[i].split('|')[0][-10:-4]} {K[i].split('|')[1]} {M[K[i]][2][:120]}")
    print('   ---');
    for i in np.argsort(-R)[:10]: print(f"   {R[i]:+.2f} /{Y[i]:.2f} {K[i].split('|')[0][-10:-4]} {K[i].split('|')[1]} {M[K[i]][2][:120]}")
    for k,r,y in zip(K,R,Y): O[k]=[round(float(r),3),round(float(y),3)]
json.dump(O,open('s2/natija/son-uzunlik.json','w',encoding='utf-8'),ensure_ascii=False)
