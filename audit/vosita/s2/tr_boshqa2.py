# tinglov2 dan keyin ham shubhali qolgan bo'laklar: boshqa til rejimlari va boshqa jimlik to'ldirmasi bilan qayta eshittirish, og'zaki matn bo'yicha ranglash.  python -m s2.tr_boshqa2 <tt|tq>  -> s2/natija/tinglov-<nom>-ayt2.json
ILDIZ=__import__('os').environ.get('F10_ILDIZ') or __import__('os').path.abspath(__file__+'/../../../..').replace('\\','/')   # loyiha papkasi
VOSITA=__import__('os').path.abspath(__file__+'/../..').replace('\\','/')
import collections,json,os,sys,numpy as np
from s2.trans import dek,R
from s2.ayt import so
from s2.tinglov import gr,osh
if __name__=='__main__':
    from s2.gpu import model
    nom=sys.argv[1]; r={'tb':'b','tq':'q','tt':'t'}[nom]; M=json.load(open(f's2/tinglov-{r}-matn.json',encoding='utf-8')); J={o['src']+'|'+o['k']:o for o in json.load(open(f's2/tinglov-{r}.json',encoding='utf-8'))}; A=json.load(open(f's2/natija/tinglov-{nom}-ayt.json',encoding='utf-8')); F=f's2/natija/tinglov-{nom}-ayt2.json'; E={k:v for k,v in (json.load(open(F,encoding='utf-8')) if os.path.exists(F) else {}).items() if k in M}; A={k:o for k,o in A.items() if k in M}; S=[k for k,o in A.items() if o[0]<=o[1] and k not in E]   # avval eshittirilganlari qayta eshittirilmaydi
    G=collections.defaultdict(list)
    for k in A: G[M[k][0],M[k][1]].append(k)
    m=model(); O={}; buf={}
    for k in sorted(S,key=lambda k:(k.split('|')[0],J[k]['a'])):
        o=J[k]; l=o['l']
        if o['src'] not in buf: buf={o['src']:dek(R+o['src'])}
        y=buf[o['src']][int(o['a']*16000):int((o['a']+o['d'])*16000)]; X={j:' '.join(so(M[j][2],l)) for j in G[M[k][0],l]}; V={x:gr(x.split()) for x in set(X.values())}; T=[]
        for til,a,b in ((('tr',4800,4800),('az',4800,4800),('uz',16000,16000),('tr',16000,8000)) if l=='uz' else ((l,16000,16000),(l,8000,1600),(l,1600,8000))):
            x=np.concatenate([np.zeros(a,np.float32),y,np.zeros(b,np.float32)]); g,_=m.transcribe(x,language=til,beam_size=5,condition_on_previous_text=False,temperature=[0,.2,.4],without_timestamps=True); h=' '.join(z.text.strip() for z in g); q=gr(so(h,l)); e=max(((osh(v,q),z) for z,v in V.items() if z!=X[k]),default=(0,'')); T.append([til,round(osh(V[X[k]],q),3),round(e[0],3),h])
        O[k]=T
    n1=len(O); O={**E,**O}; json.dump(O,open(F,'w',encoding='utf-8'),ensure_ascii=False); ok=[k for k,T in O.items() if any(t[1]>t[2] for t in T)]; print(nom,'boshqa rejimda',len(O),'yangi',n1,'endi o‘z matni birinchi',len(ok),'| qoldi',collections.Counter(M[k][1] for k in O if k not in ok))
