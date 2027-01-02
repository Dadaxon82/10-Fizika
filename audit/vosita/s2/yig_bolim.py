# Faqat o'zgargan bo'limlarni qayta yig'ish: yangi versiya raqami bilan MP3, manifestda shu bo'lim yozuvi almashadi, qolgan qatorlar baytma-bayt o'zgarmaydi.
#   python -m s2.yig_bolim <chiqish papkasi> yig        — matni manifestdan farq qilgan hamma bo'lim (50 mavzu, uch til)
#   python -m s2.yig_bolim <chiqish papkasi> kochir     — MP3 va manifestlarni loyihaga ko'chirish (mavjud MP3 ustidan yozmaydi)
ILDIZ=__import__('os').environ.get('F10_ILDIZ') or __import__('os').path.abspath(__file__+'/../../../..').replace('\\','/')   # loyiha papkasi
VOSITA=__import__('os').path.abspath(__file__+'/../..').replace('\\','/')
import io,json,os,re,sys,shutil,filecmp
from concurrent.futures import ProcessPoolExecutor
from bs4 import BeautifulSoup
import s2.yig as Y
from s2.nut import load,LANGS
from s2.tuz import R,PRE,T
def oqi(p): s=open(p,encoding='utf-8',newline='').read(); i=s.index('push(')+5; j=s.rindex(')'); return s,i,j,json.loads('['+s[i:j]+']')
def bir(a):
    t,l,sid,segs,nom,v,out=a; Y.ver=lambda *_:v; return Y.bolim((t,l,sid,segs,nom,out)),v
def yig(out):
    J=[]; E={}
    for t in T:
        if t=='1-1': continue
        L=load(t)
        for l in LANGS:
            _,_,_,M=oqi(R+f'ovoz/b/{t}-{l}.js'); so=None
            for s,e in zip(L,M):
                assert s['id']==e['bolim'],(t,l,s['id'],e['bolim']); mt={f"b{t.replace('-','.')}-{g['id']}":g['t'][l] for g in s['segs']}
                if mt==e['matn']: continue
                so=so or BeautifulSoup(open(R+PRE[l]+f'mavzu-{t}.html',encoding='utf-8').read(),'html.parser'); n=Y.nomi(so,s['title']); assert n==e['nomi'],(t,l,n,e['nomi'])
                v=e['versiya']+1; J.append((t,l,s['id'],[(g['id'],g['t'][l]) for g in s['segs']],n,v,out)); E[t,l,s['id']]=mt
    print('qayta yig‘iladigan bo‘lim',len(J),sorted({j[2] for j in J}),'versiyalar',sorted({j[5] for j in J}))
    with ProcessPoolExecutor(6) as ex: RS=list(ex.map(bir,J,chunksize=2))
    F={}; kb=0
    for (t,l,sid,p,TT,dur,size,og),v in RS:
        for o in og: print('OGOH',o)
        F.setdefault((t,l),{})[sid]=(v,p,round(dur,3),TT); kb+=size
    for (t,l),D in F.items():
        s,i,j,M=oqi(R+f'ovoz/b/{t}-{l}.js'); q=s[i:j].strip('\n').split(',\n'); assert len(q)==len(M) and s[i]=='\n'
        for k,e in enumerate(M):
            if e['bolim'] not in D: continue
            v,p,d,TT=D[e['bolim']]; assert json.dumps(e,ensure_ascii=False,separators=(',',':'))==q[k]; e.update({'versiya':v,'src':p,'fayl':d,'t':TT,'matn':E[t,l,e['bolim']]}); q[k]=json.dumps(e,ensure_ascii=False,separators=(',',':'))
        os.makedirs(out+'/ovoz/b',exist_ok=True); open(out+f'/ovoz/b/{t}-{l}.js','w',encoding='utf-8',newline='\n').write(s[:i]+'\n'+',\n'.join(q)+'\n'+s[j:])
    print('fayl',len(RS),'manifest',len(F),'MB',round(kb/1e6,2),'daqiqa',round(sum(x[0][5] for x in RS)/60,1))
def kochir(out):
    n=m=0
    for d,_,G in os.walk(out+'/ovoz/b'):
        for f in G:
            a=os.path.join(d,f); c=R+os.path.relpath(a,out).replace('\\','/')
            if f.endswith('.mp3'):
                if os.path.exists(c): assert filecmp.cmp(a,c,False),('boshqa mazmunli fayl bor',c); continue
                shutil.copyfile(a,c); n+=1
            else:
                if not filecmp.cmp(a,c,False): shutil.copyfile(a,c); m+=1
    print('yangi MP3',n,'yangilangan manifest',m)
if __name__=='__main__': {'yig':yig,'kochir':kochir}[sys.argv[2]](sys.argv[1])
