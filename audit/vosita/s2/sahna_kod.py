# Sahna kodining harakatga oid qismi (js/masala.js): vaqt, olch, yur, holat va yordamchi funksiyalar.   python -m s2.sahna_kod lift tik …
ILDIZ=__import__('os').environ.get('F10_ILDIZ') or __import__('os').path.abspath(__file__+'/../../../..').replace('\\','/')   # loyiha papkasi
VOSITA=__import__('os').path.abspath(__file__+'/../..').replace('\\','/')
import re,sys
s=open((ILDIZ+'/js/masala.js'),encoding='utf-8').read(); T=dict(re.findall(r"(?<![\w$])(\w+):\(\)=>([\w$]+)",s))
def blok(i,o='{',y='}'):
    j=s.index(o,i)+1; d=1
    while d: c=s[j]; d+=c==o; d-=c==y; j+=1
    return j
def boshi(v):
    m=re.search(r'(?<![\w.$])'+re.escape(v)+r'=(?=\{)',s); return s[m.start():blok(m.start())] if m else ''
def kod(n):
    k=boshi(T[n])
    for b in re.findall(r'\.\.\.(\w+),',k[:60]): k+='\n  ← '+boshi(b)      # PM={...n0,muhit:"kech"} kabi meros
    return k
def fn(f):
    for m in re.finditer(r'(?<![\w.$])'+re.escape(f)+r'=(?:\([^()]*\)|\w+)=>',s):
        e=m.end()
        if s[e]=='{': return s[m.start():blok(e)]
        d=0; j=e
        while not(d==0 and s[j] in ',;'): d+=s[j] in '([{'; d-=s[j] in ')]}'; j+=1
        return s[m.start():j]
if __name__=='__main__':
    KO=set()
    for n in sys.argv[1:]:
        k=kod(n); print('=====',n)
        for v in ('vaqt:','olch('):
            i=k.find(v); print('  ',k[i:i+330].split('qur(')[0])
        i=k.rfind('yur('); i=i if i>0 else k.rfind('holat('); print('  …',k[i:])
        for f in sorted(set(re.findall(r'(?<![\w.$])([a-zA-Z_$][\w$]{1,3})\(',k))-KO-{'y','L','Ct','Tt','Ne','bt','for','if'}):
            b=fn(f)
            if b and len(b)<1100 and re.search(r'Math|\bi\.\w|/|\*',b): KO.add(f); print('    fn',b)
