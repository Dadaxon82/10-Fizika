# Nazoratdan qisqa chiqqan yozuvlarda aynan qaysi belgi o'qilmagani: har belgini (va bir xil belgilarni birga) tashlab qayta o'qish, eng mos variantni topish.  python -m s2.nazorat_var <til> <parallel> [chegara]  -> s2/natija/var-<til>.json
ILDIZ=__import__('os').environ.get('F10_ILDIZ') or __import__('os').path.abspath(__file__+'/../../../..').replace('\\','/')   # loyiha papkasi
VOSITA=__import__('os').path.abspath(__file__+'/../..').replace('\\','/')
import asyncio,collections,glob,json,os,re,sys
from s2.eskicha import eskicha,T
from s2.nazorat_sin import yol
from s2.nazorat_teng import olch
from s2.ovoz_teng import kes
from s2.trans import dek,R
from s2.yunon_sin import oqi,s as sin
BIR={'uz':dict(h='soat',F='farad',g='gramm',m='metr',s='sekund',t='tonna',l='litr',N='nyuton',J='joul',W='vatt',V='volt',A='amper',K='kelvin',C='kulon',T='tesla',mg='milligramm',cm='santimetr',kg='kilogramm'),
     'ru':dict(h='часа',F='фарада',g='грамма',m='метра',s='секунды',t='тонны',l='литра',N='ньютона',J='джоуля',W='ватта',V='вольта',A='ампера',K='кельвина',C='кулона',T='теслы',mg='миллиграмма',cm='сантиметра',kg='килограмма'),
     'en':dict(h='hours',F='farads',g='grams',m='metres',s='seconds',t='tonnes',l='litres',N='newtons',J='joules',W='watts',V='volts',A='amperes',K='kelvin',C='coulombs',T='tesla',mg='milligrams',cm='centimetres',kg='kilograms')}
def variantlar(m,l):
    """{nutq matni: qanday o'qilgani}: har belgi (va bir xil belgilar birga) tushib qolgan, formuladagi harf birlik deb o'qilgan, harflar to'plamidan bittasi tushib qolgan holatlar"""
    import unicodedata
    x=re.sub(r'_([A-Za-z])',r'\1',unicodedata.normalize('NFC',m)).replace('µ','μ').replace('∆','Δ').replace('\u00a0',' ').replace('\u202f',' ').replace('−','-').replace('–','-'); J=[]; H=[]
    for q in T.finditer(x):
        if q.lastgroup in('yun','ind','son','fn') or q[0] in '′²³√' or q.lastgroup=='lot' and (len(q[0])==1 or l=='ru' and len(q[0])<=3): J.append((q.start(),q[0]))
        if q.lastgroup=='lot' and 2<=len(q[0])<=4 and eskicha(x,l)!=eskicha(x[:q.start()]+q[0][0]+x[q.end():],l): H+=[(q.start()+i,q.start(),q.end()) for i in range(len(q[0]))]
    V=collections.OrderedDict(); t0=eskicha(x,l)
    for a,b in J:
        y=eskicha(x,l,(a,)); V.setdefault(y,f'{b}@{a} yo‘q')
    for b in dict.fromkeys(b for _,b in J):
        A=tuple(a for a,c in J if c==b)
        if len(A)>1: V.setdefault(eskicha(x,l,A),f'{b}×{len(A)} yo‘q')
    for i,a,b in H: V.setdefault(eskicha(x[:i]+x[i+1:],l),f'{x[i]}@{i} yo‘q')
    for q in re.finditer(r'(?<=\d)([A-Za-z]{1,2})(?![A-Za-z])|(?<=\d)([A-Za-z])(?=[A-Za-z])',x):
        u=BIR[l].get(q[0])
        if u: V.setdefault(eskicha(x[:q.start()]+' ☼ '+x[q.end():],l).replace('☼',u),f'{q[0]}@{q.start()} → {u}')
    V.pop(t0,None); return V
async def yoz(l,X,n):
    q=asyncio.Semaphore(n)
    async def w(x):
        async with q:
            f=yol(l,x)
            for i in range(4):
                if os.path.exists(f): return
                try: await asyncio.wait_for(sin(l,x,f+'.tmp'),30); assert os.path.getsize(f+'.tmp')>1000; os.replace(f+'.tmp',f); return
                except Exception: await asyncio.sleep(1.5*(i+1))
    await asyncio.gather(*[w(x) for x in X])
def nomzod(N,l):
    """qaysi yozuvlarda qaysi variantlar sinaladi: qisqa chiqqanida — tushib qolish, uzun chiqqanida yoki farqi katta bo'lsa — birlik deb o'qish"""
    G=collections.OrderedDict(); V={}
    for k in sorted(N,key=lambda k:-N[k][6]):
        m,x,a,b,r,d,kam,ort=N[k][:8]; u=b-a
        if len(m)>110: continue
        W=variantlar(m,l); B={x:n for x,n in W.items() if '→' in n}; Y={x:n for x,n in W.items() if '→' not in n}
        Q={**(Y if u>=.05 and (kam>=.1 or d>=.36 or u>=.07) or kam>=.14 else {}),**(B if u<=-.04 or d>=.36 or kam>=.1 else {})}
        if Q: G.setdefault(m,[]).append(k); V.setdefault(m,{}).update(Q)
    return G,V
if __name__=='__main__':
    l=sys.argv[1]; N={}; [N.update(json.load(open(f,encoding='utf-8'))) for f in glob.glob(f's2/natija/teng-{l}-*.json')]; J={o['src']+'|'+o['k']:o for o in json.load(open('s2/tinglov-t.json',encoding='utf-8'))}
    G,VV=nomzod(N,l); X=list({x for V in VV.values() for x in V}); print(l,'yozuv',len(N),'tekshiriladi',sum(map(len,G.values())),'xil',len(G),'variant',len(X),'bor',sum(os.path.exists(yol(l,x)) for x in X),flush=True)
    if len(sys.argv)<3: sys.exit()
    asyncio.run(yoz(l,X,int(sys.argv[2]))); O={}
    for m,K in G.items():
        k=K[0]; o=J[k]; y=kes(dek(R+o['src'])[int(o['a']*16000):int((o['a']+o['d'])*16000)]); Q=[['—',*N[k][2:8]]]
        for x,b in VV[m].items():
            if os.path.exists(yol(l,x)): Q.append([b,*olch(y,kes(oqi(yol(l,x))))])
        Q.sort(key=lambda q:q[4]+.3*abs(q[1]-q[2])); O[m]={'kalit':K,'var':Q}
    json.dump(O,open(f's2/natija/var-{l}.json','w',encoding='utf-8'),ensure_ascii=False); print(l,'tayyor',len(O))
