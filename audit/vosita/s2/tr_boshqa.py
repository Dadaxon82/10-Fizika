# O'zbekcha bo'laklarni model o'zbekcha rejimda taniy olmasa, yaqin tillar (turk, ozarbayjon) rejimida eshittirish va o'z matniga yaqinligini qayta ranglash.  python -m s2.tr_boshqa <tb|tq|tt>
ILDIZ=__import__('os').environ.get('F10_ILDIZ') or __import__('os').path.abspath(__file__+'/../../../..').replace('\\','/')   # loyiha papkasi
VOSITA=__import__('os').path.abspath(__file__+'/../..').replace('\\','/')
import collections,glob,json,os,sys,numpy as np
from s2.trans import dek,R
from s2.tinglov import oddiy,gr,osh
if __name__=='__main__':
    from s2.gpu import model
    nom=sys.argv[1]; r={'tb':'b','tq':'q','tt':'t'}[nom]; Z=json.load(open(f's2/natija/tinglov-{nom}.json',encoding='utf-8')); J={o['src']+'|'+o['k']:o for o in json.load(open(f's2/tinglov-{r}{"-qol" if nom=="tt" else ""}.json',encoding='utf-8'))}; J.update({o['src']+'|'+o['k']:o for o in json.load(open(f's2/tinglov-{r}.json',encoding='utf-8'))}) if nom=='tt' else None
    M=json.load(open(f's2/tinglov-{r}-matn.json',encoding='utf-8')); G=collections.defaultdict(list)
    for b in Z['uz']['B']: G[b[1]].append(b[0])
    B={b[0]:b for b in Z['uz']['B']}; m=model(); O={}; buf={}
    for k in sorted(Z['uz']['shubha'],key=lambda k:(k.split('|')[0],J[k]['a'])):
        o=J[k]
        if o['src'] not in buf: buf={o['src']:dek(R+o['src'])}
        x=buf[o['src']][int(o['a']*16000):int((o['a']+o['d'])*16000)]; x=np.concatenate([np.zeros(4800,np.float32),x,np.zeros(4800,np.float32)]); X={j:' '.join(oddiy(M[j][2],'uz')) for j in G[B[k][1]]}; T={}
        for l in('tr','az'):
            g,_=m.transcribe(x,language=l,beam_size=5,condition_on_previous_text=False,temperature=[0,.2,.4],without_timestamps=True); h=' '.join(y.text.strip() for y in g); q=gr(oddiy(h,'uz')); e=osh(gr(oddiy(M[k][2],'uz')),q); b=max((osh(gr(X[j].split()),q),j) for j in X if X[j]!=X[k]); T[l]=(round(e,3),round(b[0],3),b[1],h)
        O[k]=T
    json.dump(O,open(f's2/natija/tinglov-{nom}-uz2.json','w',encoding='utf-8'),ensure_ascii=False); ok=[k for k,T in O.items() if any(t[0]>t[1] and t[0]>.08 for t in T.values())]; print(nom,'qayta',len(O),'endi o‘z matni birinchi',len(ok))
    for k,T in O.items():
        if k not in ok: print(' ',k.replace('ovoz/b/','').replace('.mp3',''),'| matn:',M[k][2][:90],*(f'| {l} {t[0]} {t[1]} {t[3][:90]}' for l,t in T.items()))
