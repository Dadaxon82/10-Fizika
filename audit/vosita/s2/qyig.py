# O'zgargan mashq/masala/lab matnlari va yozuvsiz qolgan umumiy yordam uchun qo'shimcha ovozlar: python -m s2.qyig <chiqish papkasi>
# ovoz/q/{mavzu}-{til}.mp3|.js va ovoz/q/x-{til}.mp3|.js  (eski ovoz/t yozuvlariga tegilmaydi; manifest ulardan OLDIN ulanadi)
ILDIZ=__import__('os').environ.get('F10_ILDIZ') or __import__('os').path.abspath(__file__+'/../../../..').replace('\\','/')   # loyiha papkasi
VOSITA=__import__('os').path.abspath(__file__+'/../..').replace('\\','/')
import asyncio,json,os,sys,collections,numpy as np
from concurrent.futures import ProcessPoolExecutor
import yigish; yigish.BR=int(os.environ.get('BITREYT','40000'))   # s2.yig bilan bir xil (1.1 dan boshqa mavzular 40 kbit/s)
from yigish import dec,qirq,enc,SR
from sintez import path,VOICE,one
from s2.ovoz_farq import T,matnlar,kalitlar,R
UM={'uz':('Endi formuladan noma’lumni ajrating va sonlarni SI birliklarida o‘zingiz qo‘ying.','Endi formuladan noma’lumni ajrating va sonlarni Xalqaro birliklar tizimida o‘zingiz qo‘ying.'),
    'ru':('Теперь выразите неизвестное из формулы и сами подставьте числа в СИ.','Теперь выразите неизвестное из формулы и сами подставьте числа в единицах Международной системы.'),
    'en':('Now isolate the unknown and put in the numbers in SI units yourself.','Now isolate the unknown and put in the numbers in S I units yourself.')}
QO={'uz':{'x-bol_kop':'Ko‘paytirish va bo‘lish almashib qolgan. Tenglamadan noma’lumni qayta ajrating.'}}
ORA=.20
def manba(l,x):
    b=path(l,x); return b+('.mp3' if os.path.exists(b+'.mp3') else '.flac')
def ish():
    N=json.load(open('s2/nq_hammasi.json',encoding='utf-8')); J=collections.OrderedDict()
    for l in UM:
        K=collections.OrderedDict((k,v) for k,v in QO.get(l,{}).items())
        for t in T:
            if t=='1-1': continue
            bor=kalitlar(t,l); nk={o[1] for o in N if o[0]==t and o[2]==l}
            for k,v in matnlar(R,t).items():
                if k not in bor and k not in nk: assert v[l]==UM[l][0],(t,k,v[l]); K[k]=UM[l][1]
        J['x',l]=K
    for t,k,l,b,n in N: J.setdefault((t,l),collections.OrderedDict())[k]=n
    return J
def yigma(a):
    t,l,K,out=a; T_={}; P=[]; pos=0.; joy={}; og=[]
    for k,x in K.items():
        if x not in joy:
            f=manba(l,x); w=json.load(open(path(l,x)+'.json',encoding='utf-8'))['words']; y,_,e=qirq(dec(f)); so=w[-1][0]+w[-1][1]
            if e<so-.35: og.append((k,round(e,2),round(so,2)))
            d=len(y)/SR; joy[x]=[round(pos,2),round(d,2)]; P+= [y,np.zeros(int(ORA*SR),np.float32)]; pos+=d+ORA
        T_[k]=joy[x]
    z=np.concatenate(P); src=f'ovoz/q/{t}-{l}.mp3'; m=enc(z,f"{'Umumiy' if t=='x' else t.replace('-','.')} ({l}): yangilangan nutqlar",f"{VOICE[l]} (sun'iy ovoz)"); q=os.path.join(out,src); os.makedirs(os.path.dirname(q),exist_ok=True); dur=len(dec(m))/SR
    assert all(0<=a and a+b<=dur for a,b in T_.values()),(t,l,dur)
    open(q,'wb').write(m); open(q[:-3]+'js','w',encoding='utf-8',newline='\n').write(f"/* {VOICE[l]}: sun'iy ovoz */(window.F10_OVOZ??=[]).push("+json.dumps({'src':src,'t':T_},ensure_ascii=False,separators=(',',':'))+")\n")
    return t,l,len(T_),len(joy),round(dur,1),len(m),og
if __name__=='__main__':
    async def sin(): return [await one(l,x,12) for l in UM for x in [UM[l][1],*QO.get(l,{}).values()] if not os.path.exists(path(l,x)+'.json')]
    print('yangi yozuv',[r if isinstance(r,str) else 'ok' for r in asyncio.run(sin())])
    J=ish();
    with ProcessPoolExecutor(8) as ex: RS=list(ex.map(yigma,[(t,l,K,sys.argv[1]) for (t,l),K in J.items()]))
    print('fayl',len(RS),'kalit',sum(r[2] for r in RS),'bo‘lak',sum(r[3] for r in RS),'daqiqa',round(sum(r[4] for r in RS)/60,1),'MB',round(sum(r[5] for r in RS)/1e6,2)); [print('OGOH',r[0],r[1],r[6]) for r in RS if r[6]]
