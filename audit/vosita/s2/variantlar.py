# Har bir savolning variantlari: bo'sh, takrorlangan yoki uch tilda soni har xil emasmi; belgilangan javob raqami variantlar ichidami.  python -m s2.variantlar
ILDIZ=__import__('os').environ.get('F10_ILDIZ') or __import__('os').path.abspath(__file__+'/../../../..').replace('\\','/')   # loyiha papkasi
VOSITA=__import__('os').path.abspath(__file__+'/../..').replace('\\','/')
import collections,json,os,re
from concurrent.futures import ProcessPoolExecutor
from lxml import html
from s2.ovoz_farq import T
R=(ILDIZ+'/'); P={'uz':'','ru':'ru-','en':'en-'}
def matn(e):
    o=[]
    def y(z):
        if not isinstance(z.tag,str) or 'katex-mathml' in (z.get('class') or ''): return
        o.append(z.text or '')
        for c in z: y(c); o.append(c.tail or '')
    y(e); return re.sub(r'[\s\u200b]+',' ',''.join(o)).strip()
def sahifa(a):
    t,u=a; W={}; X=[]
    for l,p in P.items():
        d=html.parse(f'{R}{p}{u}-{t}.html',html.HTMLParser(encoding='utf-8')).getroot(); G=collections.OrderedDict()
        for i in d.iter('input'):
            if i.get('type') in('radio','checkbox') and i.get('name'):
                z=i.getparent()
                while z is not None and z.tag!='label': z=z.getparent()
                q=i.getparent()
                while q is not None and not(q.get('data-a') or q.get('data-tx') or q.get('data-t')): q=q.getparent()
                G.setdefault(i.get('name'),[q.get('data-a') or q.get('data-tx') if q is not None else None,[]])[1].append(matn(z) if z is not None else '')
        for k,(j,v) in G.items():
            if any(not x for x in v): X.append([l,k,'bo‘sh variant',v])
            if len({x.lower() for x in v})<len(v) and len(set(v))<len(v): X.append([l,k,'takror variant',v])
            if len(v)<2: X.append([l,k,'variant kam',v])
            if j and j.isdigit() and int(j)>=len(v): X.append([l,k,'javob raqami tashqarida',[j,*v]])
        W[l]={k:(j,len(v)) for k,(j,v) in G.items()}
    if not W['uz']==W['ru']==W['en']: X.append(['-','-','uch tilda farqli',[str({k:W[l].get(k) for l in P})[:160] for k in set().union(*W.values()) if len({W[l].get(k) for l in P})>1][:3]])
    return f'{u}-{t}',sum(len(w) for w in W.values()),sum(n for w in W.values() for _,n in w.values()),X
if __name__=='__main__':
    with ProcessPoolExecutor(4) as ex: O=list(ex.map(sahifa,[(t,u) for t in T for u in('mavzu','mashq','masala','lab')],chunksize=8))
    B=[(s,x) for s,_,_,X in O for x in X]; json.dump({'savol':sum(o[1] for o in O),'variant':sum(o[2] for o in O),'xato':B},open('s2/natija/variantlar.json','w',encoding='utf-8'),ensure_ascii=False); print('savol',sum(o[1] for o in O),'variant',sum(o[2] for o in O),'xato',len(B)); print(collections.Counter(x[2] for _,x in B)); [print(s,str(x)[:260]) for s,x in B[:14]]
