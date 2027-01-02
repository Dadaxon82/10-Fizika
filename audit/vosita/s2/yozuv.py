# Loyiha fayliga xavfsiz yozish: avval yoniga vaqtinchalik fayl, so'ng almashtirish; S: diski ba'zan vaqtincha xato qaytaradi, shuning uchun qayta uriniladi va natija o'qib solishtiriladi.
ILDIZ=__import__('os').environ.get('F10_ILDIZ') or __import__('os').path.abspath(__file__+'/../../../..').replace('\\','/')   # loyiha papkasi
VOSITA=__import__('os').path.abspath(__file__+'/../..').replace('\\','/')
import os,time
def yoz(f,b):
    for n in range(8):
        try:
            v=f+'.yangi'; open(v,'wb').write(b); assert open(v,'rb').read()==b; os.replace(v,f); assert open(f,'rb').read()==b; return
        except OSError as e:
            time.sleep(.5*(n+1)); x=e
    raise x
