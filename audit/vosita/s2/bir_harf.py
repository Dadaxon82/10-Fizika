# Uch til sahifasini elementma-element solishtirib, matni til raqami bo'yicha bitta harfga qirqilgan joylarni topish (masalan «65°» o'rnida «6», «5», «°»).  python -m s2.bir_harf [ildiz]
ILDIZ=__import__('os').environ.get('F10_ILDIZ') or __import__('os').path.abspath(__file__+'/../../../..').replace('\\','/')   # loyiha papkasi
VOSITA=__import__('os').path.abspath(__file__+'/../..').replace('\\','/')
import json,os,re,sys
from concurrent.futures import ProcessPoolExecutor
from lxml import html
from s2.tuz import R,PRE,T
ROOT=sys.argv[1].rstrip('/')+'/' if len(sys.argv)>1 else R
def barg(f):
    d=html.parse(ROOT+f,html.HTMLParser(encoding='utf-8')).getroot(); O=[]
    for e in d.iter():
        if not isinstance(e.tag,str) or e.tag in('script','style'): continue
        for w,x in(('matn',e.text),('keyin',e.tail)):
            x=(x or '').strip()
            if x: O.append((e.getroottree().getpath(e),w,x))
        for a in('aria-label','title','alt','placeholder','value','data-h','data-f'):
            if e.get(a): O.append((e.getroottree().getpath(e),a,e.get(a).strip()))
    return O
def ish(f):
    D=[dict(((p,w),x) for p,w,x in barg(q+f)) for q in(PRE['uz'],PRE['ru'],PRE['en'])]; X=[]; n=0
    for k,u in D[0].items():
        if k in D[1] and k in D[2]:
            n+=1; r,e=D[1][k],D[2][k]
            if len(u)<=1 and len(r)<=1 and len(e)<=1 and not(u==r==e): X.append([f,*k,u,r,e])
    yolg=[[f,l,p,w,x] for l,d in zip(('uz','ru','en'),D) for (p,w),x in d.items() if w=='matn' and re.search(r'/label(\[\d+\])?/span(\[\d+\])?$',p) and len(x)<=1 and not x.isdigit()]
    return f,n,X,yolg,[len(d) for d in D]
if __name__=='__main__':
    F=[f'{x}-{t}.html' for t in T for x in('mavzu','mashq','masala','lab')]+[x+'.html' for x in('index','haqida','natijalarim','oqituvchi')]; F=[f for f in F if all(os.path.exists(ROOT+PRE[l]+f) for l in PRE)]
    with ProcessPoolExecutor(4) as ex: Z=list(ex.map(ish,F,chunksize=8))
    print('sahifa',len(Z)*3,'solishtirilgan matn',sum(z[1] for z in Z),'qirqilgan',sum(len(z[2]) for z in Z),'bir belgili variant',sum(len(z[3]) for z in Z)); [print('  ',x) for z in Z for x in z[2][:12]]; [print('   yolg‘iz',x) for z in Z for x in z[3][:6]]; print('tuzilishi farqli',[(z[0],z[4]) for z in Z if len(set(z[4]))>1][:10])
