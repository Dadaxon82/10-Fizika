# 1.2-8.4 bayonlari: sahifa tuzilmasidan nutq bo'laklari ro'yxati (blok manzillari) va har bo'lakning uch tildagi sahifa matni
ILDIZ=__import__('os').environ.get('F10_ILDIZ') or __import__('os').path.abspath(__file__+'/../../../..').replace('\\','/')   # loyiha papkasi
VOSITA=__import__('os').path.abspath(__file__+'/../..').replace('\\','/')
import re,sys,json,collections
from concurrent.futures import ProcessPoolExecutor
from bs4 import BeautifulSoup,NavigableString
from s2.tuz import R,PRE,T,kids,tag
LANGS=('uz','ru','en')
def toza(e,olib=()):
    e=BeautifulSoup(str(e),'html.parser')
    for k in e.select('script,style,svg,.vh,.sr,.num,details,.src,.credit,small.lic'): k.decompose()
    for q in olib:
        for k in e.select(q): k.decompose()
    for k in e.select('br'): k.replace_with(' ')
    return re.sub(r'\s+',' ',e.get_text('',strip=False)).strip()
def bolaklar(so):
    """[(bo'lim, sarlavha manzili, [(manzillar, tur)])]"""
    S={s['id']:kids(s) for s in so.select('section[id]')}; out=[]
    def yangi(i,t): out.append([i,t,[]]); return out[-1][2]
    def blok(L,pre,i,k,bosh=None):
        """bitta oddiy blok -> bo'lak(lar); bosh: oldingi sarlavha manzili"""
        n=tag(k); loc=f'{pre}/{i}'; q=[bosh] if bosh else []
        if n in('textarea.mtext','p.m3d-go','div.m3d-bar','div.m3d-wrap.lab-wrap','div.prompt-box') or k.has_attr('hidden'): return False
        if k.name=='figure': L.append((q+[loc+'/figcaption'],'rasm' if 'haqiqiy' not in k.get('class',[]) else 'foto'))
        elif n=='div.sub': L.append((q+[loc+'/p/0'],'savol'))
        elif n=='div.quiz':
            for j,_ in enumerate(k.select('.q')): L.append(((q if j==0 else [])+[f'{loc}/.q:nth-of-type({j+1}) > p'],f'quiz{j+1}'))
        elif k.name in('ul','ol'): L.append((q+[loc],'royxat-'+k.name))
        elif n=='div.tw':
            for j,tr in enumerate(k.select('tr')):
                if not tr.find('td'): continue   # sarlavha qatori
                L.append((q+[f'{loc}/tr/{j}'],'jadval')); q=[]
        elif n=='div.reja':
            L.append((q+[loc+'/h3',loc+'/[id$="-p0"] > p'],'reja'))
        else: L.append((q+[loc],n))
        return True
    for sid,K in S.items():
        if sid in('test','masalalar','adabiyot'): continue
        if sid=='nazariya':
            L=None; n=0; bosh=None; kut=['nazariya/0']
            for i,k in enumerate(K[1:],1):
                if k.name=='h3':
                    n+=1; L=yangi(f'n{n}',f'nazariya/{i}'); L.append((kut+[f'nazariya/{i}'],'h3')); kut=[]; continue
                if L is None: n+=1; L=yangi(f'n{n}','nazariya/0'); L.append((kut,'h2')); kut=[]
                blok(L,'nazariya',i,k)
            continue
        L=yangi(sid,f'{sid}/0'); bosh=f'{sid}/0'
        if sid=='kirish': L.append((['bosh/h1'],'h1')); L.append((['bosh/p.lead'],'lead'))
        for i,k in enumerate(K[1:],1):
            if k.name=='h3':
                if bosh: L.append(([bosh],'sarlavha'))
                bosh=f'{sid}/{i}'; continue
            if blok(L,sid,i,k,bosh): bosh=None
        if bosh: L.append(([bosh],'sarlavha'))
    return out
def resolve(so,loc):
    p=loc.split('/')
    if p[0]=='bosh': r=so.select('.page-hero '+p[1]); assert len(r)==1,(loc,len(r)); return r[0]
    el=kids(so.select_one('section#'+p[0]))[int(p[1])]
    if len(p)==2: return el
    css=p[2]; idx=int(p[3]) if len(p)==4 else None; r=el.select(css)
    if idx is None: assert len(r)==1,(loc,len(r)); return r[0]
    return r[idx]
def bir(t):
    SO={l:BeautifulSoup(open(R+f'{PRE[l]}mavzu-{t}.html',encoding='utf-8').read(),'html.parser') for l in LANGS}; B={l:bolaklar(SO[l]) for l in LANGS}; assert B['uz']==B['ru']==B['en'],t
    return t,[dict(id=i,sar=s,b=[dict(loc=loc,tur=tur,t={l:[toza(resolve(SO[l],x)) for x in loc] for l in LANGS}) for loc,tur in L]) for i,s,L in B['uz']]
if __name__=='__main__':
    TT=[t for t in T if t!='1-1']
    with ProcessPoolExecutor(6) as ex: D=dict(ex.map(bir,TT))
    json.dump(D,open('s2/bolak.json','w',encoding='utf-8'),ensure_ascii=False,indent=0)
    maxsus=re.compile(r'[0-9\\=+×·√°±²³⁻%/→←↑↓<>≈≤≥∆Δα-ωΑ-Ω−]')
    for l in LANGS:
        U=collections.OrderedDict()
        for t in D:
            for s in D[t]:
                for b in s['b']: U.setdefault(' ¶ '.join(b['t'][l]),[]).append((t,s['id'],b['tur']))
        m=[x for x in U if maxsus.search(x)]; print(l,'bo‘laklar',sum(len(v) for v in U.values()),'xil matn',len(U),'belgilar',sum(map(len,U)),'| maxsus belgili',len(m),'belgilar',sum(map(len,m)),'| takror 5+',sum(len(v)>=5 for v in U.values()))
    print('bo‘lim soni',sum(len(D[t]) for t in D),'mavzu boshiga bo‘lak',min(sum(len(s['b']) for s in D[t]) for t in D),'-',max(sum(len(s['b']) for s in D[t]) for t in D))
    print(collections.Counter(b['tur'] for t in D for s in D[t] for b in s['b']).most_common())
