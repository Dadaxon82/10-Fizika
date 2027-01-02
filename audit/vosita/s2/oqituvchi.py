# O'qituvchi sahifasidagi kalitlar = bayon, mashq va masala sahifalari = dastur natijasi (uch til).  python -m s2.oqituvchi
ILDIZ=__import__('os').environ.get('F10_ILDIZ') or __import__('os').path.abspath(__file__+'/../../../..').replace('\\','/')   # loyiha papkasi
VOSITA=__import__('os').path.abspath(__file__+'/../..').replace('\\','/')
import re,json,collections,sys
from bs4 import BeautifulSoup as BS
from s2.ovoz_farq import T
R=(ILDIZ+'/'); PRE={'uz':'','ru':'ru-','en':'en-'}
n=lambda s: re.sub(r'\s+',' ',s.replace('\u00a0',' ').replace('\u202f',' ').replace('\u200b','')).strip()
def tx(e):
    e=BS(str(e),'lxml')
    for k in e.select('script,style'): k.decompose()
    return n(e.get_text(' '))
zz=lambda s: re.sub(r'[\s.:;,()«»“”"\']+','',s).lower()
SUP=str.maketrans('⁰¹²³⁴⁵⁶⁷⁸⁹⁻','0123456789-')
def ajrat(s):
    '''(qiymat, birlik): 1,98 · 10²⁰ N va 6,64·10^-11 ko'rinishlari ham'''
    m=re.match(r'\s*([−-]?\d+(?:[ \u2009]\d{3})*(?:[.,]\d+)?)\s*(?:[·×]\s*10(?:\^([−-]?\d+)|([⁰¹²³⁴⁵⁶⁷⁸⁹⁻]+)))?\s*(.*)$',s)
    if not m: return None,s
    v=float(m[1].replace('−','-').replace(' ','').replace('\u2009','').replace(',','.')); e=int((m[2] or (m[3] or '0').translate(SUP)).replace('−','-')); return v*10**e,n(re.sub(r'\(.*?\)','',m[4]))
def son(s):
    m=re.search(r'[−-]?\d+(?:[ \u2009]\d{3})*(?:[.,]\d+)?',s); return None if not m else float(m[0].replace('−','-').replace(' ','').replace('\u2009','').replace(',','.'))
def main():
    X=[]; C=collections.Counter(); MQ={}
    for pg in('mashq','masala'):
        for x in open(f's2/natija/masq-{pg}-f.jsonl',encoding='utf-8'):
            o=json.loads(x)
            for z in o['out']: MQ[o['mavzu'],o['til'],z['id'][-3:]]=z['togri'][0]
    for l in PRE:
        O=BS(open(R+PRE[l]+'oqituvchi.html',encoding='utf-8').read(),'lxml')
        for t in T:
            dars=BS(open(f'{R}{PRE[l]}mavzu-{t}.html',encoding='utf-8').read(),'lxml'); dt=zz(tx(dars.select_one('main')))
            if t=='1-1': TB={'son':O.select_one('#kalit table'),'mp':O.select_one('#kalit2 table')}
            else:
                d=O.select_one(f'#oq-{t}')
                if d is None: X.append((t,l,'yo‘q','bo‘lim')); continue
                tb=d.select('table'); C['bo‘lim']+=1
                if len(tb)!=4: X.append((t,l,'jadval soni',len(tb)))
                TB=dict(zip(('reja','t','son','mp'),tb)); nomi=tx(d.select_one('summary')); h=tx(dars.select_one('h1'))
                if zz(h)!=zz(nomi): X.append((t,l,'mavzu nomi',nomi,h))
                for tr in TB['t'].select('tbody tr'):      # yozma topshiriqlar: bayondagi javob bilan bir xilmi
                    td=tr.select('td'); a=tx(td[0]); C['T']+=1; k=a[:3]; kn=a[4:]; ql=[tx(BS(q,'lxml')) for q in re.split(r'<br\s*/?>',td[1].decode_contents())]
                    if zz(kn) not in dt: X.append((t,l,'T nomi',a))
                    for b in ql:
                        if zz(b) not in dt: X.append((t,l,'T javobi bayonda boshqacha',a,b))
            ans=[s for s in dars.select('[data-ans]')]; rows=TB['son'].select('tbody tr'); C['son']+=len(rows)
            A=[]
            for s in ans:
                sq=BS(str(s),'lxml'); [e.decompose() for e in sq.select('.ans-row,.fbk,details,ol,.hints,button,textarea,script')]; A.append((tx(sq),json.loads(s['data-ans'])))
            if len(A)!=len(rows): X.append((t,l,'son: qator soni',len(rows),len(A)))
            for i,tr in enumerate(rows):
                a,b=[tx(c) for c in tr.select('td')][:2]; q=[(z,v) for z,v in A if zz(a) in zz(z) or zz(z) in zz(a)]
                if not q: X.append((t,l,'son: savol matni bayonda yo‘q'+(' (amaliy topshiriq)' if re.match('Amaliy topshiriq|Практическ|Practical|Hands',a) else ''),a,b,zz(a) in dt)); q=[]
                if q and not any(ajrat(b)[0] is not None and abs(ajrat(b)[0]-v[0][0])<=6e-3*abs(v[0][0])+1e-30 for z,v in q): X.append((t,l,'son: javob',a[:90],b,[v for z,v in q]))
            for tr in TB['mp'].select('tbody tr'):
                c=[tx(e) for e in tr.select('td')]; C['MP']+=1; g=MQ.get((t,l,c[0])); b=c[3]
                if g is None: X.append((t,l,'MP: dasturda yo‘q',c)); continue
                (gv,u),(bv,ub)=ajrat(g),ajrat(b); sm=lambda z:{'marta':'','раза':'','раз':'','times':''}.get(z,z)
                if gv is None or bv is None: X.append((t,l,'MP: o‘qilmadi',c[0],b,g))
                elif sm(u)!=sm(ub): X.append((t,l,'MP: birlik boshqacha',c[0],b,g))
                elif abs(gv-bv)>6e-3*abs(gv)+1e-30: X.append((t,l,'MP: javob',c[0],b,g))
            pgt={}
            for pg,h in(('mashq','M'),('masala','P')):
                z=BS(open(f'{R}{PRE[l]}{pg}-{t}.html',encoding='utf-8').read(),'lxml')
                for m in z.select('.mk'): pgt[m['data-mid'][-3:]]=tx(m.select_one('h3'))
            ids=[tx(tr.select('td')[0]) for tr in TB['mp'].select('tbody tr')]
            if sorted(ids)!=sorted(pgt): X.append((t,l,'MP: ro‘yxat',ids,sorted(pgt)))
            for tr in TB['mp'].select('tbody tr'):
                c=[tx(e) for e in tr.select('td')]
                if zz(c[1])!=zz(re.sub(r'^\S*\d+\s*','',pgt.get(c[0],''))) and zz(c[1]) not in zz(pgt.get(c[0],'')): X.append((t,l,'MP: nomi',c[0],c[1],pgt.get(c[0])))
    json.dump(X,open('s2/natija/oqituvchi.json','w',encoding='utf-8'),ensure_ascii=False,indent=0); print(dict(C),'topilma',len(X)); K=collections.Counter((x[2],x[1]) for x in X); print(K.most_common(40))
    for k in dict.fromkeys(x[2] for x in X): print('##',k); [print('  ',str(x)[:420]) for x in [x for x in X if x[2]==k][:7]]
main()
