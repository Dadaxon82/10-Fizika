# Boshlang'ich va hozirgi HTML dagi mahalliy manzillar farqi, turi bo'yicha
ILDIZ=__import__('os').environ.get('F10_ILDIZ') or __import__('os').path.abspath(__file__+'/../../../..').replace('\\','/')   # loyiha papkasi
VOSITA=__import__('os').path.abspath(__file__+'/../..').replace('\\','/')
import collections,glob,os,re
from bs4 import BeautifulSoup
from concurrent.futures import ProcessPoolExecutor
def san(f):
    so=BeautifulSoup(open(f,encoding='utf-8',errors='replace').read(),'lxml'); C=collections.Counter()
    for e in so.find_all(True):
        V=[e.get(a) for a in('href','src','poster','data-src','data','action') if e.get(a) is not None]+[v.strip().split()[0] for v in (e.get('srcset') or '').split(',') if v.strip()]
        for v in V:
            if not v.startswith(('http://','https://','//','data:','mailto:','tel:','blob:','javascript:')):
                C[e.name+' '+re.sub(r'\d+-\d+','N-N',v.split('#')[0].split('?')[0])]+=1
    return C
if __name__=='__main__':
    S=[]
    for K in(['asl2','asl'],[ILDIZ]):
        F={os.path.basename(f):f for k in K for f in glob.glob(k+'/*.html')}
        with ProcessPoolExecutor(3) as ex: S.append(sum(ex.map(san,F.values(),chunksize=20),collections.Counter()))
    for k in sorted(set(S[0])|set(S[1]),key=lambda k:-abs(S[1][k]-S[0][k])):
        if S[1][k]!=S[0][k]: print(S[1][k]-S[0][k],k)
