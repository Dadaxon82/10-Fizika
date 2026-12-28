# 1-usul: xizmat qaytargan so'z vaqtlari ro'yxatini berilgan matn bilan so'zma-so'z solishtirish (nutqda tushib qolgan so'z bormi)
import json,re
from matn import *
from sintez import path
def w(t): return re.findall(r"[\w'’‘]+",t.lower())
for l in LANGS:
    n=bad=tot=0; maxgap=0
    for s in load():
        for g in s['segs']:
            j=json.load(open(path(l,g['t'][l])+'.json',encoding='utf-8')); a=''.join(w(g['t'][l])); b=''.join(w(' '.join(x[2] for x in j['words']))); n+=1; tot+=len(j['words'])
            assert j['text']==g['t'][l]
            if a!=b: bad+=1; print(l,g['id'],'FARQ',a[:80],'|',b[:80])
            gaps=[(j['words'][k+1][0]-j['words'][k][0]-j['words'][k][1],j['words'][k][2]) for k in range(len(j['words'])-1)]
            if gaps: m=max(gaps); maxgap=max(maxgap,m[0])
    print(l,'segment',n,'so‘z',tot,'farqli segment',bad,'jumla ichidagi eng uzun tanaffus',round(maxgap,2),'s')
