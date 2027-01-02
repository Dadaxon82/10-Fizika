# Faqat ro'yxatdagi MP3 larni dekodlash (s2.dekod dagi o'sha tekshiruv) va natijani umumiy faylga qo'shish.
#   python -m s2.dekod_qism <nom> <versiya>   — manifestda shu versiyadagi fayllar   |   python -m s2.dekod_qism qosh <nom> <umumiy>
ILDIZ=__import__('os').environ.get('F10_ILDIZ') or __import__('os').path.abspath(__file__+'/../../../..').replace('\\','/')   # loyiha papkasi
VOSITA=__import__('os').path.abspath(__file__+'/../..').replace('\\','/')
import sys,json,os
from concurrent.futures import ProcessPoolExecutor
from s2.dekod import royxat,fayl
def main():
    F,tk=royxat()
    if sys.argv[1]=='qosh':
        Y=json.load(open(f's2/natija/dekod-{sys.argv[2]}.json',encoding='utf-8')); U=json.load(open(f's2/natija/dekod-{sys.argv[3]}.json',encoding='utf-8')); y={z['src'] for z in Y}; n=len(U)
        U=[z for z in U if z['src'] in F and z['src'] not in y]+Y; o={s:i for i,s in enumerate(F)}; U.sort(key=lambda z:o[z['src']]); assert [z['src'] for z in U]==list(F),(len(U),len(F))
        for z in U:
            k=[g['k'] for g in z['seg']]; m=sorted((a,q,k_) for e in F[z['src']][2] for k_,(a,q) in e['t'].items()); assert k==[x[2] for x in m],z['src']   # eski qatorlar hozirgi manifestga mos
        json.dump(U,open(f's2/natija/dekod-{sys.argv[3]}.json','w',encoding='utf-8'),ensure_ascii=False); print('umumiy',n,'→',len(U)); return
    nom,V=sys.argv[1],int(sys.argv[2]); S=[s for s,v in F.items() if v[0]=='bayon' and any(e.get('versiya')==V for e in v[2]) and s.split('/')[2] not in('1-3','2-4') and not(s.split('/')[2]=='6-1' and '-n3-' in s)]
    with ProcessPoolExecutor(4) as ex: Z=list(ex.map(fayl,[(s,F[s][2]) for s in S],chunksize=4))
    for z in Z: z['tur'],z['man']=F[z['src']][:2]
    json.dump(Z,open(f's2/natija/dekod-{nom}.json','w',encoding='utf-8'),ensure_ascii=False); import collections
    print('fayl',len(Z),'segment',sum(len(z['seg']) for z in Z),'daqiqa',round(sum(z['d'] for z in Z)/60,1),'xatoli',sum(bool(z['xato']) for z in Z),collections.Counter((z['kodek'],z['sr'],z['kanal']) for z in Z)); G=[g for z in Z for g in z['seg']]; print('segment balandligi dB',min(g['db'] for g in G),'…',max(g['db'] for g in G),'cho‘qqi',max(z['cho'] for z in Z)); [print(z['src'],x) for z in Z for x in z['xato']]
if __name__=='__main__': main()
