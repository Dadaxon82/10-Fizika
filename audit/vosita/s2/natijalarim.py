# «Natijalarim» sahifasidagi ro'yxat = darslik sahifalari (51 mavzu, uch til): topshiriq nomlari, soni, ko'nikma ro'yxatlari, test va reja kalitlari.  python -m s2.natijalarim
ILDIZ=__import__('os').environ.get('F10_ILDIZ') or __import__('os').path.abspath(__file__+'/../../../..').replace('\\','/')   # loyiha papkasi
VOSITA=__import__('os').path.abspath(__file__+'/../..').replace('\\','/')
import re,json,collections
from bs4 import BeautifulSoup as BS
from s2.ovoz_farq import T
R=(ILDIZ+'/'); PRE={'uz':'','ru':'ru-','en':'en-'}; X=[]; C=collections.Counter()
zz=lambda s: re.sub(r'[\s.:;,()«»“”"’‘\']+','',s.replace('\u00a0',' ')).lower()
for l,p in PRE.items():
    s=open(R+p+'natijalarim.html',encoding='utf-8').read(); d=json.loads(re.search(r'<script[^>]*id="ids"[^>]*>([\s\S]*?)</script>',s)[1]); w=lambda x:x if isinstance(x,str) else x[l]
    Z=[dict(n='1.1',nom=d['nom'],mv=d['mavzu'],r=['F10-B01-M01-R1','F10-B01-M01-R2','F10-B01-M01-R3'],q='F10-B01-M01',lab='F10-L1.1',P=None,kon=None)]+d['boshqa']
    if len(Z)!=51: X.append((l,'mavzular soni',len(Z)))
    for z in Z:
        t=z['n'].replace('.','-'); h=BS(open(f'{R}{p}mavzu-{t}.html',encoding='utf-8').read(),'lxml'); C['mavzu']+=1
        if zz(w(z['nom'])) not in zz(h.select_one('h1').get_text()): X.append((l,t,'nom',w(z['nom']),h.select_one('h1').get_text()))
        mv=[[c['data-id'],len(c.select('.sub'))] for c in h.select('.mcard')]
        if mv!=[list(x) for x in z['mv']]: X.append((l,t,'topshiriq bandlari',z['mv'],mv))
        rj=[r['data-rid'] for r in h.select('.reja')]
        if rj!=z['r']: X.append((l,t,'reja',z['r'],rj))
        qz={q['data-tid']:len(q.select('.q')) for q in h.select('.quiz[data-tid]')}
        if qz.get(z['q'])!=10: X.append((l,t,'nazorat testi',z['q'],qz))
        if z['P'] is None: continue
        N={}
        for pg in('mashq','masala'):
            b=BS(open(f'{R}{p}{pg}-{t}.html',encoding='utf-8').read(),'lxml')
            for m in b.select('.mk'): N[m['data-mid']]=m.select_one('h3').get_text(' ')
        if [x['id'] for x in z['P']]!=list(N): X.append((l,t,'topshiriqlar ro‘yxati',[x['id'] for x in z['P']],list(N)))
        for x in z['P']:
            C['topshiriq']+=1
            if zz(w(x['nom'])) not in zz(N.get(x['id'],'')): X.append((l,t,'topshiriq nomi',x['id'],w(x['nom']),N.get(x['id'])))
        ks=[i for k in z['kon'] for i in k[1]]; C['ko‘nikma']+=len(z['kon'])
        if set(ks)!=set(N): X.append((l,t,'ko‘nikmaga kirmagan yoki ortiqcha topshiriq',sorted(set(N)^set(ks))))
print(dict(C),len(X)); [print(x) for x in X[:40]]; json.dump(X,open('s2/natija/natijalarim.json','w',encoding='utf-8'),ensure_ascii=False,indent=0)
