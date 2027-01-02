# 28,5 s dan uzun bo'laklar: butun bo'lak jimlik joylaridan 6–14 s li qismlarga bo'linib eshittiriladi (zich usul faqat birinchi 28,8 s ni oladi).  python -m s2.uzun <b|q|t>   → s2/natija/tinglov-uzun-<r>.json
ILDIZ=__import__('os').environ.get('F10_ILDIZ') or __import__('os').path.abspath(__file__+'/../../../..').replace('\\','/')   # loyiha papkasi
VOSITA=__import__('os').path.abspath(__file__+'/../..').replace('\\','/')
import json,sys,numpy as np
from s2.trans import dek,R
from s2.tinglov import oddiy,gr,osh,ulush
SR=16000
def bol(x):
    e=np.sqrt(np.convolve(x**2,np.ones(800)/800,'same')); j=e<.01; J=[]; i=0
    while i<len(j):
        if j[i]:
            s=i
            while i<len(j) and j[i]: i+=1
            if i-s>1600: J.append((s+i)//2)
        i+=1
    K=[0]
    while len(x)-K[-1]>14*SR:
        c=[p for p in J if K[-1]+5*SR<p<=K[-1]+14*SR]; K.append(c[-1] if c else K[-1]+14*SR)
    return list(zip(K,K[1:]+[len(x)]))
if __name__=='__main__':
    from s2.gpu import model
    r=sys.argv[1]; J=[o for o in json.load(open(f's2/tinglov-{r}.json',encoding='utf-8')) if o['d']>28.5 or o['src']+'|'+o['k'] in sys.argv[2:]]; M=json.load(open(f's2/tinglov-{r}-matn.json',encoding='utf-8')); m=model(); O=[]; buf={}
    for o in sorted(J,key=lambda o:(o['src'],o['a'])):
        k=o['src']+'|'+o['k']
        if o['src'] not in buf: buf={o['src']:dek(R+o['src'])}
        x=buf[o['src']][int(o['a']*SR):int((o['a']+o['d'])*SR)]; h=[]
        for a,b in bol(x):
            g,_=m.transcribe(np.concatenate([np.zeros(4000,np.float32),x[a:b],np.zeros(4000,np.float32)]),language='tr' if o['l']=='uz' else o['l'],beam_size=3,condition_on_previous_text=False,temperature=[0,.2,.4],without_timestamps=True); h.append(' '.join(y.text.strip() for y in g))
        t=oddiy(M[k][2],o['l']); H=oddiy(' '.join(h),'uz' if o['l']=='uz' else o['l']); n=max(6,len(t)//4); O.append({'k':k,'l':o['l'],'d':o['d'],'umumiy':round(osh(gr(t),gr(H)),3),'boshi':round(osh(gr(t[:n]),gr(H[:n])),3),'oxiri':round(osh(gr(t[-n:]),gr(H[-n:])),3),'soz':None if o['l']=='uz' else round(ulush(t,H) or 0,3),'eshitildi':' '.join(h)})
    json.dump(O,open(f's2/natija/tinglov-uzun-{r}.json','w',encoding='utf-8'),ensure_ascii=False)
    for l in('uz','ru','en'):
        q=[o for o in O if o['l']==l]
        if q: print(l,len(q),'o‘rtacha',round(sum(o['umumiy'] for o in q)/len(q),3),'oxiri',round(sum(o['oxiri'] for o in q)/len(q),3),'eng pastlari',sorted((o['oxiri'],o['umumiy'],o['k'].split('|')[1]) for o in q)[:6])
