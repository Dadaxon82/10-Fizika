# Ruscha nuqsonli formula yozuvlari ro'yxati (s2/natija/tiklash-xavf-ru.json dan).  python -m s2.belgi_ru -> s2/natija/belgi-ru.json (belgi_royxat.py bilan bir xil tuzilish)
ILDIZ=__import__('os').environ.get('F10_ILDIZ') or __import__('os').path.abspath(__file__+'/../../../..').replace('\\','/')   # loyiha papkasi
VOSITA=__import__('os').path.abspath(__file__+'/../..').replace('\\','/')
import collections,json
from s2.eskicha import eskicha
b=lambda q:q[3]+.3*abs(q[0]-q[1]); O=json.load(open('s2/natija/tiklash-xavf-ru.json',encoding='utf-8')); Z={}
for k,o in O.items():
    if not o['var']: continue
    a,q,y=o['var'][0]; t=o['toliq']
    if '→' in a or b(t)-b(q)<=0: continue      # ruscha ovozda harf birlik deb o'qilmagani tanilgan matnda ko'rindi («разделить на два жэ»)
    Z[k]=[o['matn'].replace('\u00a0',' '),y,'+'.join(sorted({'tushgan' if 'yo‘q' in p else 'xom' for p in a.split(' + ')})),t[3],q[3],t[0],t[1],q[1],t[2],q[2]]
json.dump(Z,open('s2/natija/belgi-ru.json','w',encoding='utf-8'),ensure_ascii=False); print(len(Z),'matn',len({z[0] for z in Z.values()}),collections.Counter(z[2] for z in Z.values()))
