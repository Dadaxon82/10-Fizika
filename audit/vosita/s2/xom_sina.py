# Eski yozuv sahifa matnining o'zini (formula belgilarini so'zga aylantirmasdan) ovoz vositasiga berib olinganmi: to'lqin mosligi
ILDIZ=__import__('os').environ.get('F10_ILDIZ') or __import__('os').path.abspath(__file__+'/../../../..').replace('\\','/')   # loyiha papkasi
VOSITA=__import__('os').path.abspath(__file__+'/../..').replace('\\','/')
import asyncio,json,sys,glob,os
from s2.nazorat_sin import yol
from s2.nazorat_teng import olch
from s2.nazorat_var import yoz
from s2.ovoz_teng import kes
from s2.trans import dek,R
from s2.yunon_sin import oqi
J={o['src']+'|'+o['k']:o for o in json.load(open('s2/tinglov-t.json',encoding='utf-8'))}
def yozuv(k): o=J[k]; return kes(dek(R+o['src'])[int(o['a']*16000):int((o['a']+o['d'])*16000)])
if __name__=='__main__':
    for l,Q in {'uz':['ovoz/t/5-3-uz.mp3|T5_3P02-y0','ovoz/t/5-7-uz.mp3|T5_7P06-y0','ovoz/t/4-2-uz.mp3|T4_2M01-y1','ovoz/t/7-1-uz.mp3|x-T7_1P10e1','ovoz/t/8-4-uz.mp3|T8_4P02-y0'],'ru':['ovoz/t/5-7-ru.mp3|T5_7P06-y0','ovoz/t/5-7-ru.mp3|T5_7P03-y0','ovoz/t/1-5-ru.mp3|T1_5M03-y1'],'en':['ovoz/t/5-7-en.mp3|T5_7P06-y0','ovoz/t/1-5-en.mp3|T1_5M03-y1']}.items():
        X=[J[k]['m'] if 'm' in J[k] else None for k in Q]
        if X[0] is None:
            from s2.uzunlik import nutqlar
            M,NT=nutqlar(); X=[M[k][2] for k in Q]
        V=[x for m in X for x in(m,m.replace('\u00a0',' '))]; asyncio.run(yoz(l,V,6))
        for k,m in zip(Q,X):
            for x in dict.fromkeys((m,m.replace('\u00a0',' '))):
                print(l,k.split('|')[1],repr(x)[:60],olch(yozuv(k),kes(oqi(yol(l,x)))) if os.path.exists(yol(l,x)) else 'yo‘q')
