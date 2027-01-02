# Uch til sahifalari tuzilmasi bir xilmi: teglar ketma-ketligi va sonlar/formulalar farqi. 208 sahifa uchligi.
ILDIZ=__import__('os').environ.get('F10_ILDIZ') or __import__('os').path.abspath(__file__+'/../../../..').replace('\\','/')   # loyiha papkasi
VOSITA=__import__('os').path.abspath(__file__+'/../..').replace('\\','/')
import re,difflib,os,json
from concurrent.futures import ProcessPoolExecutor
from bs4 import BeautifulSoup
from s2.tuz import R,PRE,T
def teg(f):
    so=BeautifulSoup(open(R+f,encoding='utf-8').read(),'lxml'); return [(e.name+'.'+'.'.join(e.get('class',[])) if e.get('class') else e.name) for e in so.find_all(True) if e.name not in('script','style','sub','sup','b','i','em','strong','span','small','br')],so
def bir(pg):
    A={l:teg(PRE[l]+pg)[0] for l in PRE}; out=[]
    for l in('ru','en'):
        if A[l]!=A['uz']:
            sm=difflib.SequenceMatcher(None,A['uz'],A[l],autojunk=False); out.append((l,pg,[(o,A['uz'][a:b][:6],A[l][c:d][:6]) for o,a,b,c,d in sm.get_opcodes() if o!='equal'][:6]))
    return out
if __name__=='__main__':
    PG=[f'{k}-{t}.html' for t in T for k in('mavzu','mashq','masala','lab')]+['index.html','haqida.html','natijalarim.html','oqituvchi.html']
    with ProcessPoolExecutor(6) as ex: D=[x for d in ex.map(bir,PG,chunksize=5) for x in d]
    print('uchlik',len(PG),'tuzilma farqi',len(D)); print(*D[:40],sep='\n')
    import json; json.dump({'uchlik':len(PG),'farq':D,'taqqoslangan':'teglar ketma-ketligi va sinflari (script, style, sub, sup, b, i, em, strong, span, small, br dan tashqari)'},open('s2/natija/tuzilma.json','w',encoding='utf-8'),ensure_ascii=False)
