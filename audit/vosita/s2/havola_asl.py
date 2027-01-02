# Boshlang'ich nusxadagi (asl2 + asl) havolalarni hozirgi bilan BIR XIL usulda sanash: s2/natija/havola-asl.json
ILDIZ=__import__('os').environ.get('F10_ILDIZ') or __import__('os').path.abspath(__file__+'/../../../..').replace('\\','/')   # loyiha papkasi
VOSITA=__import__('os').path.abspath(__file__+'/../..').replace('\\','/')
import collections,glob,json,os
from bs4 import BeautifulSoup
def san(f):
    so=BeautifulSoup(open(f,encoding='utf-8',errors='replace').read(),'lxml'); C=collections.Counter()
    for e in so.find_all(True):
        V=[e.get(a) for a in('href','src','poster','data-src','data','action') if e.get(a) is not None]+[v.strip().split()[0] for v in (e.get('srcset') or '').split(',') if v.strip()]
        for v in V:
            if v.startswith(('http://','https://','//')): C['tashqi']+=1
            elif v.startswith(('data:','mailto:','tel:','blob:','javascript:')): C['boshqa']+=1
            else: C['mahalliy']+=1; C['langar']+='#' in v
    return C
if __name__=='__main__':
    from concurrent.futures import ProcessPoolExecutor
    O={}
    for nom,K in(('boshlang‘ich',['asl2','asl']),('hozir',[ILDIZ])):
        F={os.path.basename(f):f for k in K for f in glob.glob(k+'/*.html')}
        with ProcessPoolExecutor(3) as ex: C=sum(ex.map(san,F.values(),chunksize=20),collections.Counter())
        O[nom]={'html':len(F),**C}; print(nom,O[nom],flush=True)
    json.dump(O,open('s2/natija/havola-asl.json','w',encoding='utf-8'),ensure_ascii=False)
