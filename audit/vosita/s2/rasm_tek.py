# Bayondagi 3D tasvir ostidagi yozuvda aytilgan har bir belgi (v, a, E₁, λ …) rasmning o'zida bormi, rasm tili sahifa tiliga mosmi. Uch til.
#   python -m s2.rasm_tek      -> s2/natija/rasm-tek.json
ILDIZ=__import__('os').environ.get('F10_ILDIZ') or __import__('os').path.abspath(__file__+'/../../../..').replace('\\','/')   # loyiha papkasi
VOSITA=__import__('os').path.abspath(__file__+'/../..').replace('\\','/')
import glob,json,os,re
from bs4 import BeautifulSoup
R=(ILDIZ+'/'); A=json.load(open('s2/rasm3d/dars.json',encoding='utf-8')); PRE={'uz':'','ru':'ru-','en':'en-'}
SUB=str.maketrans('₀₁₂₃₄₅₆₇₈₉ₓₑ','0123456789xe')
BEL=re.compile(r'(?<![A-Za-zА-Яа-яʼ‘’])(?:mg|[A-Za-zσελα](?:[₀-₉ₓₑ]|_\w+)?)(?![A-Za-zА-Яа-я‘’ʼ])')       # bitta harf (indeks bilan) yoki mg
QOL={'T8_2M04':'R: reostat','T8_3M03':'R, r: reostat va batareya','T7_3M01':'formuladagi k, q, r','T7_5M01':'U: voltmetrda'}
def main():
    O=[]; n=b=0
    for l,pre in PRE.items():
        for f in sorted(glob.glob(R+pre+'mavzu-?-?.html')):
            for im in BeautifulSoup(open(f,encoding='utf-8').read(),'lxml').select('img[src*="img/s-T"]'):
                m=re.match(r'img/s-(T\d_\d[MP]\d\d)(?:-(ru|en))?\.webp',im['src']); i=m[1]; n+=1; t=im['alt']; Y=' '.join(x.translate(SUB).replace('_','') for x in A[i][l]['Y'])
                if l=='ru': t=re.sub(r'(?<![А-Яа-я])[авикосу](?![А-Яа-я])',' ',t)
                if l=='en': t=re.sub(r"(?<![A-Za-z])(?:a|A|I)(?= [a-z])|['’]s\b",' ',t)
                S={x.translate(SUB) for x in BEL.findall(t)}; b+=len(S); q=[x for x in S if not re.search(r'(?<![A-Za-z])'+re.escape(x)+r'(?![A-Za-z0-9])',Y)]
                til=(m[2] or 'uz')==l or A[i][l]['Y']==A[i]['uz']['Y']
                if q or not til: O.append([l,i,q,'til' if not til else '',t,A[i][l]['chiqqan'],QOL.get(i,'')])
    json.dump({'rasm':n,'belgi':b,'qator':O},open('s2/natija/rasm-tek.json','w',encoding='utf-8'),ensure_ascii=False,indent=0); print('rasm',n,'yozuvdagi belgi',b,'rasmda topilmagan',sum(bool(x[2]) for x in O),'izohsiz',sum(bool(x[2]) and not x[6] for x in O),'til',sum(bool(x[3]) for x in O))
    for x in O: print(x)
main()
