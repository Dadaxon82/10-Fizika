# Qayta yozilgan ovozlar (ovoz/q) kerakli har bir sahifaga ulanganmi va eski yozuvdan oldin yuklanadimi.  python -m s2.q_ulangan <nom>   (env ESKI: sahifalarning eski nusxasi turgan papka)  -> s2/natija/q-ulangan-<nom>.json
ILDIZ=__import__('os').environ.get('F10_ILDIZ') or __import__('os').path.abspath(__file__+'/../../../..').replace('\\','/')   # loyiha papkasi
VOSITA=__import__('os').path.abspath(__file__+'/../..').replace('\\','/')
import glob,json,os,re,sys
R=ILDIZ; PRE={'uz':'','ru':'ru-','en':'en-'}; E=os.environ.get('ESKI')
def man(p):
    if not os.path.exists(R+'/'+p): return set()
    s=open(R+'/'+p,encoding='utf-8').read(); return set(json.loads(s[s.index('push(')+5:s.rindex(')')])['t'])
def main(nom):
    T=sorted({re.search(r'(\d-\d)\.html',f)[1] for f in glob.glob(R+'/lab-?-?.html')}); X=[]; n=kal=0
    for l in PRE:
        um=man(f'ovoz/q/x-{l}.js')
        for t in T:
            Q=man(f'ovoz/q/{t}-{l}.js')
            for pg in('mashq','masala','lab'):
                f=f'{PRE[l]}{pg}-{t}.html'; h=open(f'{E}/{f}' if E and os.path.exists(f'{E}/{f}') else f'{R}/{f}',encoding='utf-8').read(); S=re.findall(r'<script src="(ovoz/[^"]+)"',h); n+=1; q=t.replace('-','_')
                pfx={'mashq':f'T{q}M','masala':f'T{q}P','lab':'lab'+t.replace('-','.')+'-'}[pg] if t!='1-1' else {'mashq':'M','masala':'P','lab':'lab-'}[pg]
                for m,K in((t,Q),('x',um)):
                    k=sorted(a for a in K if a.startswith(pfx) or a.startswith('x-'+pfx)); g=f'ovoz/q/{m}-{l}.js'; kal+=len(k)
                    if not k: continue
                    if g not in S: X.append([f,g,'ulanmagan',k]); continue
                    e=[i for i,s in enumerate(S) if s.startswith('ovoz/t/') or re.fullmatch(r'ovoz/(uz|ru|en)\.js',s)]
                    if e and S.index(g)>min(e): X.append([f,g,'eski yozuvdan keyin yuklanadi',k])
    json.dump({'sahifa':n,'kalit':kal,'xato_sahifa':len({x[0] for x in X}),'xato_kalit':sum(len(x[3]) for x in X),'xato':X},open(f's2/natija/q-ulangan-{nom}.json','w',encoding='utf-8'),ensure_ascii=False,indent=1); print(nom,'sahifa',n,'kalit',kal,'xato sahifa',len({x[0] for x in X}),'kalit',sum(len(x[3]) for x in X),X)
if __name__=='__main__': main(sys.argv[1])
