# Sahna ichidagi mahalliy strelka-funksiyalar (harakat qonunlari) va o'lcham o'zgaruvchilari.   python -m s2.sahna_mahalliy lift tik …
ILDIZ=__import__('os').environ.get('F10_ILDIZ') or __import__('os').path.abspath(__file__+'/../../../..').replace('\\','/')   # loyiha papkasi
VOSITA=__import__('os').path.abspath(__file__+'/../..').replace('\\','/')
import re,sys
from s2.sahna_kod import kod,s,T,blok
for n in sys.argv[1:]:
    k=kod(n); i=k.index('qur('); print('=====',n,'|',k[i:i+260])
    for m in re.finditer(r'(?<![\w.$])(\w)=(\([\w,=.]*\)|\w)=>',k):
        e=m.end(); d=0; j=e
        while j<len(k) and not(d==0 and k[j] in ',;'): d+=k[j] in '([{'; d-=k[j] in ')]}'; j+=1
        b=k[m.start():j]
        if len(b)<700: print('    ',b)
