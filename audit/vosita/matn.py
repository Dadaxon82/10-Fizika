# matn-1-1.txt ni o'qish va blok manzillarini uch sahifada tekshirish
import re,sys,json
from bs4 import BeautifulSoup
S=__import__('os').path.abspath(__file__+'/..').replace('\\','/')+'/'
R=__import__('os').path.abspath(__file__+'/../../..').replace('\\','/')+'/'
LANGS=('uz','ru','en'); PRE={'uz':'','ru':'ru-','en':'en-'}
def load(p=S+'matn-1-1.txt'):
    secs=[]; seg=None
    for ln in open(p,encoding='utf-8'):
        ln=ln.rstrip('\n')
        if not ln.strip() or ln.startswith('#'): continue
        if ln.startswith('='):
            i,t=[x.strip() for x in ln[1:].split('|')]; secs.append({'id':i,'title':t,'segs':[]}); continue
        if ln.startswith('@'):
            h,loc=[x.strip() for x in ln[1:].split('|',1)]; i,n=h.split(); assert i==secs[-1]['id'],h; assert int(n)==len(secs[-1]['segs']),h
            seg={'id':f'{i}-{n}','loc':[x.strip() for x in loc.split(';')],'t':{}}; secs[-1]['segs'].append(seg); continue
        m=re.match(r'(uz|ru|en): (.+)$',ln); assert m,ln; assert m[1] not in seg['t']; seg['t'][m[1]]=m[2].strip()
    for s in secs:
        for g in s['segs']: assert set(g['t'])==set(LANGS),g['id']
    return secs
def kids(el): return [c for c in el.children if getattr(c,'name',None)]
def resolve(soup,loc):
    p=loc.split('/')
    if p[0]=='bosh':
        r=soup.select('.page-hero '+p[1]); assert len(r)==1,(loc,len(r)); return r[0]
    sec=soup.select('section#'+p[0]); assert len(sec)==1,(loc,len(sec)); el=kids(sec[0])[int(p[1])]
    if len(p)==2: return el
    if len(p)==4 or (len(p)==3): 
        css=p[2]; idx=int(p[3]) if len(p)==4 else None; r=el.select(css)
        if idx is None: assert len(r)==1,(loc,len(r)); return r[0]
        return r[idx]
    raise Exception(loc)
if __name__=='__main__':
    secs=load(); n=sum(len(s['segs']) for s in secs); print('bo‘limlar',len(secs),'bo‘laklar',n)
    soups={l:BeautifulSoup(open(R+PRE[l]+'mavzu-1-1.html',encoding='utf-8').read(),'html.parser') for l in LANGS}
    out=[]
    used={l:{} for l in LANGS}
    for s in secs:
        tt={l:resolve(soups[l],s['title']).get_text(' ',strip=True) for l in LANGS}; out.append('=== '+s['id']+' | '+' | '.join(tt.values()))
        for g in s['segs']:
            tags=[]
            for l in LANGS:
                els=[resolve(soups[l],x) for x in g['loc']]
                for e in els:
                    k=(e.sourceline,e.sourcepos); assert k not in used[l],(g['id'],used[l].get(k)); used[l][k]=g['id']
                tags.append([(e.name,e.get('class')) for e in els])
            assert tags[0]==tags[1]==tags[2],(g['id'],tags)
            out.append(f"--- {g['id']} {g['loc']}")
            for l in LANGS:
                out.append(f"  {l} SAHIFA: "+' ¶ '.join(re.sub(r'\s+',' ',resolve(soups[l],x).get_text(' ',strip=True)) for x in g['loc'])); out.append(f"  {l} NUTQ  : "+g['t'][l])
    open(S+'juft.txt','w',encoding='utf-8').write('\n'.join(out)); print('juft.txt yozildi, qatorlar',len(out))
    for l in LANGS: print(l,'belgilar',sum(len(g['t'][l]) for s in secs for g in s['segs']))
