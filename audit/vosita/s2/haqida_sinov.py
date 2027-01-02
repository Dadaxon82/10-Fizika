# «Darslik haqida» dagi zamonaviy misollar jadvali = bayon sahifalaridagi manbalar (uch til).  python -m s2.haqida_sinov
ILDIZ=__import__('os').environ.get('F10_ILDIZ') or __import__('os').path.abspath(__file__+'/../../../..').replace('\\','/')   # loyiha papkasi
VOSITA=__import__('os').path.abspath(__file__+'/../..').replace('\\','/')
import re,json
from bs4 import BeautifulSoup as BS
from s2.ovoz_farq import T
R=(ILDIZ+'/'); n=lambda s: re.sub(r'\s+',' ',s.replace('\u00a0',' ')).strip(); zz=lambda s: re.sub(r'[\s.:;,()«»“”"’‘\']+','',s).lower(); X=[]; C=0
for p in('','ru-','en-'):
    h=BS(open(R+p+'haqida.html',encoding='utf-8').read(),'lxml'); tb=[t for t in h.select('table') if len(t.select('tbody tr'))>=50]; print(p,'jadval',len(tb),len(tb[0].select('tbody tr')) if tb else 0)
    for tr in tb[0].select('tbody tr'):
        td=tr.select('td'); t=n(td[0].get_text()).replace('.','-'); d=BS(open(f'{R}{p}mavzu-{t}.html',encoding='utf-8').read(),'lxml'); txt=zz(d.select_one('main').get_text(' ')); C+=1; a=td[2].select_one('a'); u=a['href'] if a else ''; s=n(td[2].get_text(' ')); s0=re.sub(r'\s*\S+\.\S+$','',s)
        if zz(n(td[1].get_text()))not in txt: X.append((p,t,'sarlavha',n(td[1].get_text())))
        if zz(s0) not in txt: X.append((p,t,'manba matni',s0))
        if u and not any(x.get('href')==u for x in d.select('a[href]')): X.append((p,t,'havola',u))
print(C,len(X)); [print(x) for x in X[:60]]; json.dump(X,open('s2/natija/haqida.json','w',encoding='utf-8'),ensure_ascii=False)
