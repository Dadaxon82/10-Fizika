# F10-186: sahnasi namuna sonlar bilan ishlaydigan kartalarda tugma yozuvi va izoh.  python -m s2.namuna_izoh kor|yoz <ekran_son natijasi nomi>
# Kartalar ro'yxati qo'lda emas, s2.ekran_son o'lchovidan olinadi; ISTISNO — shartdagi holat bilan bir xil ochiladigan, faqat izlanayotgan son surgich bilan tanlanadigan kartalar.
ILDIZ=__import__('os').environ.get('F10_ILDIZ') or __import__('os').path.abspath(__file__+'/../../../..').replace('\\','/')   # loyiha papkasi
VOSITA=__import__('os').path.abspath(__file__+'/../..').replace('\\','/')
import json,re,sys
from s2.ekran_son import tahlil
from s2.yozuv import yoz
R=(ILDIZ+'/'); PRE={'uz':'','ru':'ru-','en':'en-'}
_I=json.load(open('s2/namuna_istisno.json',encoding='utf-8')); ISTISNO=set(_I['istisno']); QOSH=set(_I['qosh'])   # QOSH: sahnadagi boshqa bir son tasodifan shartdagiga teng chiqqani uchun o'lchagich o'tkazib yuborgan karta
TUG={'uz':('Shartdagi holatga qaytarish','Boshlang‘ich holatga qaytarish'),'ru':('Вернуть как в условии','Вернуть начальное состояние'),'en':('Back to the problem values','Back to the starting state')}
IZ={'uz':('Surgich sahnani o‘zgartiradi, masala shartini emas.','Sahnadagi sonlar namuna, hisob uchun sonlarni shartdan oling.'),'ru':('Ползунок меняет сцену, а не условие задачи.','Числа в сцене даны для примера, для расчёта берите числа из условия.'),'en':('The slider changes the scene, not the problem.','The numbers in the scene are only an example; for your calculation use the numbers in the problem.')}
DVG='<p class="dvg" aria-live="polite"></p>'
def farqli(nom): return {o['id']:o for o,z in tahlil(nom) if (any(x[1]!='ortiqcha' for x in z) or o['id'] in QOSH) and o['id'] not in ISTISNO}
def sahifa(h,l,ID):
    n=[0,0]; A=re.split(r'(?=<article class="mk)',h)
    for i,a in enumerate(A):
        m=re.match(r'<article class="mk[^>]*data-mid="([^"]+)"',a)
        if not m or m[1] not in ID: continue
        if IZ[l][1] in a: continue
        b=f'type="button">{TUG[l][0]}</button><small>{IZ[l][0]}</small>'
        if b in a:
            assert a.count(b)==1; A[i]=a.replace(b,f'type="button">{TUG[l][1]}</button><small>{IZ[l][0]} {IZ[l][1]}</small>'); n[0]+=1
        else:
            assert a.count(DVG)==1 and 's3-sur' not in a,(m[1],l); A[i]=a.replace(DVG,DVG+f'\n<div class="s3-sur"><small>{IZ[l][1]}</small></div>'); n[1]+=1
    return ''.join(A),n
if __name__=='__main__':
    ID=farqli(sys.argv[2]); SH=sorted({(o['mavzu'],o['sahifa']) for o in ID.values()},key=lambda x:([int(v) for v in x[0].split('-')],x[1])); J={l:[0,0,0] for l in PRE}
    for t,pg in SH:
        for l in PRE:
            f=f'{R}{PRE[l]}{pg}-{t}.html'; h=open(f,'rb').read().decode('utf-8'); y,n=sahifa(h,l,ID); J[l][0]+=n[0]; J[l][1]+=n[1]; J[l][2]+=y!=h
            if sys.argv[1]=='yoz' and y!=h: yoz(f,y.encode('utf-8'))
    print(sys.argv[1],'karta',len(ID),'sahifa',len(SH),'til → [surgichli, surgichsiz, fayl]',J)
