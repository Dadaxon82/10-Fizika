import re,difflib,sys
from bs4 import BeautifulSoup
from matn import *
def w(t):
    t=t.replace('\u2018',"'").replace('\u2019',"'").replace('\u00a0',' '); return re.findall(r"[\w']+|[=+\-−·√°±×÷≈≤≥<>/%²₁₂₃ₓ⃗]",t)
def pagetext(el):
    e=BeautifulSoup(str(el),'html.parser')
    for k in e.select('.katex-mathml,annotation,svg,.vh,.sr'): k.decompose()
    for k in e.select('.katex'): k.replace_with(' ⟦formula⟧ ')
    return re.sub(r'\s+',' ',e.get_text(' ',strip=True))
if __name__=='__main__':
    lang=sys.argv[1]; secs=load(); so=BeautifulSoup(open(R+PRE[lang]+'mavzu-1-1.html',encoding='utf-8').read(),'html.parser'); same=0
    for s in secs:
        for g in s['segs']:
            P=' '.join(pagetext(resolve(so,x)) for x in g['loc']); a,b=w(P),w(g['t'][lang])
            al,bl=[x.lower() for x in a],[x.lower() for x in b]
            if al==bl: same+=1; continue
            o=[]
            for t,i1,i2,j1,j2 in difflib.SequenceMatcher(None,al,bl,autojunk=False).get_opcodes():
                if t!='equal': o.append('«'+' '.join(a[i1:i2])+'»→«'+' '.join(b[j1:j2])+'»')
            print(g['id'],' ; '.join(o))
    print(lang,'so‘zma-so‘z bir xil:',same)
