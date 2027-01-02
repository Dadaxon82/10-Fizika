# Qayta yozilgan (v2) bo'limlardagi 28,5 s dan uzun bo'laklarni oxirigacha eshittirib, s2/natija/tinglov-uzun-b.json dagi eskirgan qatorlar o'rniga qo'yish.  GPU=1 python -m s2.uzun_yangi
ILDIZ=__import__('os').environ.get('F10_ILDIZ') or __import__('os').path.abspath(__file__+'/../../../..').replace('\\','/')   # loyiha papkasi
VOSITA=__import__('os').path.abspath(__file__+'/../..').replace('\\','/')
import json,numpy as np,ctypes
ctypes.windll.kernel32.SetPriorityClass(ctypes.windll.kernel32.GetCurrentProcess(),0x4000)
from s2.trans import dek,R
from s2.tinglov import oddiy,gr,osh,ulush
from s2.uzun import bol,SR
from s2.gpu import model
P='s2/natija/tinglov-uzun-b.json'; U=json.load(open(P,encoding='utf-8')); B={o['src']+'|'+o['k']:o for o in json.load(open('s2/tinglov-b.json',encoding='utf-8'))}; M=json.load(open('s2/tinglov-b-matn.json',encoding='utf-8'))
S=[o for o in U if o['k'] in B]; bor={o['k'] for o in S}; J=[k for k,o in B.items() if o['d']>28.5 and k not in bor]; eski={o['k'].split('|')[1]+o['l']:o for o in U if o['k'] not in B}; print('qoladi',len(S),'yangi',len(J)); m=model(2)
for k in sorted(J):
    o=B[k]; x=dek(R+o['src'])[int(o['a']*SR):int((o['a']+o['d'])*SR)]; h=[]
    for a,b in bol(x):
        g,_=m.transcribe(np.concatenate([np.zeros(4000,np.float32),x[a:b],np.zeros(4000,np.float32)]),language='tr' if o['l']=='uz' else o['l'],beam_size=3,condition_on_previous_text=False,temperature=[0,.2,.4],without_timestamps=True); h.append(' '.join(y.text.strip() for y in g))
    t=oddiy(M[k][2],o['l']); H=oddiy(' '.join(h),'uz' if o['l']=='uz' else o['l']); n=max(6,len(t)//4); q={'k':k,'l':o['l'],'d':o['d'],'umumiy':round(osh(gr(t),gr(H)),3),'boshi':round(osh(gr(t[:n]),gr(H[:n])),3),'oxiri':round(osh(gr(t[-n:]),gr(H[-n:])),3),'soz':None if o['l']=='uz' else round(ulush(t,H) or 0,3),'eshitildi':' '.join(h)}; S.append(q); e=eski.get(k.split('|')[1]+o['l'],{}); print(k.split('/',2)[2],q['d'],'umumiy',q['umumiy'],'(eski',e.get('umumiy'),') oxiri',q['oxiri'],'(eski',e.get('oxiri'),')')
S.sort(key=lambda o:(o['k'].split('|')[0],B[o['k']]['a'])); json.dump(S,open(P,'w',encoding='utf-8'),ensure_ascii=False); print('jami',len(S))
