# Bosilgandan keyin (JS) chiqadigan matnlar orasida bitta belgigacha qirqilgani bormi: til-f dagi ko'ringan matnlardan sahifaning HTML faylida yo'q bir belgili matnlar.  python -m s2.bir_harf_js f
ILDIZ=__import__('os').environ.get('F10_ILDIZ') or __import__('os').path.abspath(__file__+'/../../../..').replace('\\','/')   # loyiha papkasi
VOSITA=__import__('os').path.abspath(__file__+'/../..').replace('\\','/')
import collections,json,re,sys
from lxml import html
from s2.tuz import R
def main(n):
    C=collections.Counter(); J=collections.defaultdict(set); ns=0; nt=0
    for x in open(f's2/natija/til-{n}.jsonl',encoding='utf-8'):
        o=json.loads(x); f=f"{o['til']}-{o['sahifa']}-{o['mavzu']}.html"; d=html.parse(R+f,html.HTMLParser(encoding='utf-8')).getroot(); S={t.strip() for t in d.itertext()}|{v.strip() for e in d.iter() if isinstance(e.tag,str) for v in e.attrib.values()}; ns+=1
        for m in o['matn']:
            m=m.strip(); nt+=1
            if len(m)==1 and m not in S and not m.isdigit(): C[m]+=1; J[m].add(f)
    print('sahifa',ns,'matn',nt,'HTML da yo‘q bir belgili',sum(C.values()),len(C))
    for k,v in C.most_common(60): print('  ',repr(k),v,sorted(J[k])[:3])
main(sys.argv[1])
