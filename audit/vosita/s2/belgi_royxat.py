# Formula belgisi aytilmagan yoki noto'g'ri aytilgan eski yozuvlar ro'yxati: HAR yozuv alohida o'lchanadi (bir xil matnli yozuvlarga natija ko'chirilmaydi).
# python -m s2.belgi_royxat <til…>  -> s2/natija/belgi-<til>.json  {kalit:[matn, aslida aytilgani, tur, d to'liq, d aslida, uzunlik, to'liq uzunligi, aslida uzunligi, r to'liq, r aslida]}
ILDIZ=__import__('os').environ.get('F10_ILDIZ') or __import__('os').path.abspath(__file__+'/../../../..').replace('\\','/')   # loyiha papkasi
VOSITA=__import__('os').path.abspath(__file__+'/../..').replace('\\','/')
import asyncio,collections,glob,json,os,re,sys
from concurrent.futures import ProcessPoolExecutor
from s2.eskicha import eskicha
from s2.nazorat_sin import yol
from s2.nazorat_var import yoz
from s2.tiklash import toza,amallar,qur,_ol,baho
from s2.tiklash_jadval import tur
# formula emas: oddiy so'z yoki birlik boshqacha yozilgani uchun farq chiqqan, yozuvi to'g'ri matnlar (har biri qo'lda berilgan nutq bilan solishtirib tasdiqlangan)
CHIQ={'uz':['Bu yuk momenti (tonna','EYuKlar','F − μmg = ma dan F','mg − N = ma tenglamasidan','μmg = ma va v² = 2as','Kuchni tezlanishga ko','O‘quvchi vodorod uchun','M(H₂) = 2 g/mol','Tezlik 2 m/s','2-bosqich: u²','Uchqundan oldin','Halqa radiusi','Qiya taxtada: F₁','Ishqalanish: F = mg/(2tg'],'ru':[],'en':[]}
# qo'lda tiklangan nutq (erkin_sina bilan eng yaqin chiqqani)
# ru/en: faqat shu matnlar (qolgan farqlar tanilgan matn va qo'lda berilgan nutq bilan solishtirilib, to'g'ri o'qilgani aniqlangan)
FAQAT={'en':['a = 2s/t²','v = √(2mg/(ρS))','mv = mw + mu','Momentum: mv = −mu','ν′ = v/λ′','F = mgl₂/(2l₁)','pV = p′(V + V₀)']}
QOL={'uz':{'tg α = a/(2h).':('tangens alfa teng a bo‘lingan ikki soat.','birlik'),'Foydali ish mgh, to‘la ish F·4h.':('Foydali ish em ge ha, to‘la ish ef ko‘paytirilgan to‘rt soat.','birlik'),'C = 2W/U².':('se teng ikki W bo‘lingan u kvadrat.','xom'),
 'F = mgl₂/(2l₁).':('ef teng em ge el ikki bo‘lingan ikki l.','tushgan+xom'),'Masofa 2h: maxrajda 4h².':('Masofa ikki soat: maxrajda to‘rt ha.','birlik+tushgan'),'(2h)² = 4h².':('ikki soat kvadrat teng to‘rt ha.','birlik+tushgan'),'v₀ = l/t, t = √(2h/g).':('ve nol teng el bo‘lingan te, te teng ildiz ostida ikki h bo‘lingan ge.','xom'),
 'H = v_y²/(2g).':('ha teng ve igrek bo‘lingan ikki gramm.','birlik+tushgan'),'η = l/l₀, l₀ = v₀²·sin 2α/g.':('eta teng el bo‘lingan el nol, el nol teng ve nol kvadrat ko‘paytirilgan sinus ikki bo‘lingan ge.','tushgan'),'v = 4Q/(πd²), H = v²/(2g).':('ve teng to‘rt Q bo‘lingan pi de kvadrat, ha teng ve kvadrat bo‘lingan ikki gramm.','birlik+xom')},'ru':{},'en':{'pV = p′(V + V₀).':('p V equals p, V plus V zero.','tushgan'),'F = mgl₂/(2l₁).':('F equals m g l two over two l.','tushgan'),'mv = mw + mu.':('m v equals m w plus mu.','xom')}}
def main(l):
    O=json.load(open(f's2/natija/tiklash-{l}.json',encoding='utf-8')); N={}; [N.update(json.load(open(f,encoding='utf-8'))) for f in glob.glob(f's2/natija/teng-{l}-*.json')]; G=collections.defaultdict(list)
    for k,o in N.items(): G[o[0].replace('\u00a0',' ')].append(k)
    S={}
    for m,o in O.items():
        m0=m.replace('\u00a0',' ')
        if m0 in QOL[l] or any(m0.startswith(c) for c in CHIQ[l]) or not o['var']: continue
        a,q=o['var'][0]
        if l in FAQAT and not any(m0.startswith(c) for c in FAQAT[l]) and not(l=='en' and '→' in a and 'Friction' not in m0): continue
        if baho(o['toliq'])-baho(q)<.05: continue
        x=toza(m); A=amallar(x,l); M={}
        for b in a.split(' + '): M.update(A[b])
        S[m0]=(qur(x,l,M),'+'.join(sorted({tur(b) for b in a.split(' + ')})))
    for m,(y,t) in QOL[l].items(): assert m in G,m; S[m]=(y,t)
    asyncio.run(yoz(l,[x for m,(y,t) in S.items() for x in(y,eskicha(m,l))],6)); Z={}
    with ProcessPoolExecutor(6) as P: D=dict(P.map(_ol,[(l,k,[S[m][0],eskicha(m,l)]) for m in S for k in G[m]],chunksize=4))
    past=[]
    for m,(y,t) in S.items():
        for k in G[m]:
            a=D[k][eskicha(m,l)]; b=D[k][y]; Z[k]=[m,y,t,a[3],b[3],a[0],a[1],b[1],a[2],b[2]]
            if baho(a)-baho(b)<.02: past.append((k.split('|')[1],m[:50],a[3],b[3],a[0],a[1],b[1]))
    json.dump(Z,open(f's2/natija/belgi-{l}.json','w',encoding='utf-8'),ensure_ascii=False); print(l,'matn',len(S),'yozuv',len(Z),collections.Counter(z[2] for z in Z.values()),'| ustunligi kichik:',past); return Z
if __name__=='__main__':
    for l in sys.argv[1:]: main(l)
