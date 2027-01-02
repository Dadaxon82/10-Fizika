# Avval chiqarilgan commit nusxasini yangi commitga o'tkazish: faqat ikki commit orasida o'zgargan fayllar git dan olinadi, keyin hamma fayl git blob xeshi bilan tekshiriladi.  python -m s2.nusxa_yangila <eski> <yangi> <papka>
ILDIZ=__import__('os').environ.get('F10_ILDIZ') or __import__('os').path.abspath(__file__+'/../../../..').replace('\\','/')   # loyiha papkasi
VOSITA=__import__('os').path.abspath(__file__+'/../..').replace('\\','/')
import hashlib,json,os,subprocess,sys
from concurrent.futures import ThreadPoolExecutor
R=ILDIZ; G=lambda *a:subprocess.run(['git','-C',R,'-c','core.quotepath=false',*a],capture_output=True).stdout
def main(e,y,P):
    y=G('rev-parse',y).decode().strip(); D=[x.split('\t') for x in G('diff','--name-status','--no-renames',e,y).decode('utf-8').splitlines()]
    for s,f in D:
        q=P+'/'+f
        if s=='D': os.remove(q); continue
        os.makedirs(os.path.dirname(q),exist_ok=True); open(q,'wb').write(G('show',f'{y}:{f}'))
    T=[x.split('\t',1) for x in G('ls-tree','-r','-z',y).decode('utf-8').split('\0') if x]; X=[]
    def t(z):
        b=open(P+'/'+z[1],'rb').read(); return hashlib.sha1(b'blob %d\0'%len(b)+b).hexdigest()==z[0].split()[2]
    with ThreadPoolExecutor(8) as ex: X=[z[1] for z,ok in zip(T,ex.map(t,T)) if not ok]
    n=sum(len(x) for _,_,x in os.walk(P)); o={'commit':y,'asos':G('rev-parse',e).decode().strip(),'yangilangan':[f for _,f in D],'fayl':len(T),'nusxada':n,'xeshi mos emas':X}; json.dump(o,open('s2/natija/nusxa-yangi.json','w',encoding='utf-8'),ensure_ascii=False); print({k:(v if k!='yangilangan' else v[:8]) for k,v in o.items()})
main(*sys.argv[1:4])
