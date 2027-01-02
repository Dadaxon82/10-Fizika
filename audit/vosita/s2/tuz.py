# 153 bayonning tuzilishi: bo'limlar ketma-ketligi va har bo'limdagi bola elementlar turi
ILDIZ=__import__('os').environ.get('F10_ILDIZ') or __import__('os').path.abspath(__file__+'/../../../..').replace('\\','/')   # loyiha papkasi
VOSITA=__import__('os').path.abspath(__file__+'/../..').replace('\\','/')
import re,sys,json,collections
from concurrent.futures import ProcessPoolExecutor
from bs4 import BeautifulSoup
R=(ILDIZ+'/'); PRE={'uz':'','ru':'ru-','en':'en-'}
import glob,os
T=sorted({re.search(r'mavzu-(\d+-\d+)\.html',f)[1] for f in glob.glob(R+'mavzu-*.html')},key=lambda s:tuple(map(int,s.split('-'))))
def kids(el): return [c for c in el.children if getattr(c,'name',None)]
def tag(e): return e.name+('.'+'.'.join(e.get('class',[])) if e.get('class') else '')
def bir(a):
    l,t=a; h=open(R+f'{PRE[l]}mavzu-{t}.html',encoding='utf-8').read(); so=BeautifulSoup(h,'html.parser'); m=so.find(id='main') or so
    return l,t,[(s.get('id'),[tag(k) for k in kids(s)]) for s in m.select('section[id]')],len(re.findall(r'\\\(|\\\[|\$\$',h)),len(h)
if __name__=='__main__':
    with ProcessPoolExecutor(6) as ex: D=list(ex.map(bir,[(l,t) for t in T for l in PRE]))
    json.dump(D,open('s2/tuz.json','w',encoding='utf-8'),ensure_ascii=False)
    print(len(T),'mavzu'); seq=collections.Counter(tuple(x[0] for x in d[2]) for d in D)
    for k,v in seq.most_common(8): print(v,k)
    X={(d[0],d[1]):d for d in D}; print('uch tilda tuzilma farqli:',[t for t in T if not(X['uz',t][2]==X['ru',t][2]==X['en',t][2])])
    c=collections.Counter(k for d in D if d[0]=='uz' for s in d[2] for k in s[1]); print(len(c),c.most_common(60))
