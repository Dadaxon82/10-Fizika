# audit/labs.csv: 51 laboratoriya — maqsad, parametrlar, birliklar, kutilgan bog'lanish, model shartlari va sinov natijasi.  python -m s2.hisobot_lab <nom>
ILDIZ=__import__('os').environ.get('F10_ILDIZ') or __import__('os').path.abspath(__file__+'/../../../..').replace('\\','/')   # loyiha papkasi
VOSITA=__import__('os').path.abspath(__file__+'/../..').replace('\\','/')
import collections,csv,glob,json,os,re,sys
from s2.ovoz_farq import T
R=(ILDIZ+'/'); A=os.environ.get('F10_AUDIT',R+'audit/'); LL=('uz','ru','en'); PRE={'uz':'','ru':'ru-','en':'en-'}
# mustaqil formulalar (s2/labfiz.py dagi hisobning o'qiladigan yozuvi)
F={'1-1':'F₃ = |F₁ + F₂| (vektor yig‘indi), F = mg; |F₁ + F₂| = √(F₁² + F₂² + 2F₁F₂·cos α); uchala kuch yig‘indisi nol bo‘lsa, halqa markazda turadi',
'1-2':'N = mg − F·sin α; F_ishq = μN; a = (F·cos α − μN)/m; t = √(2s/a), s = 2 m','1-3':'a = (m₂ − m₁)g/(m₁ + m₂); T = m₁(g + a); t = √(2s/a), s = 0,5 m',
'1-4':'T = √(2h/g); l = v₀T; vₓ = v₀; |v_y| = gT','1-5':'T = 2v₀·sin α/g; l = v₀²·sin 2α/g; H = v₀²·sin²α/(2g)','1-6':'tg α > μ bo‘lsa, a = g(sin α − μ·cos α), aks holda jism qo‘zg‘almaydi; t = √(2s/a), s = 0,7 m',
'1-7':'F = mg(sin α + μ·cos α); h = L·sin α; η = mgh/(FL)','2-1':'v = 2πR/T; a = v²/R = 4π²R/T²','2-2':'r = L·sin α; T = 2π√(L·cos α/g); F = 4π²mr/T² = mg·tg α','2-3':'F = Gm₁m₂/r²','2-4':'r = R + h; T = 2π√(r³/(GM)); v = √(GM/r); T²/r³ = const',
'2-5':'N = mg − mv²/R (qavariq ko‘prik ustida)','2-6':'m₁v₁ + m₂v₂ = (m₁ + m₂)u; E₂/E₁ = m₁/(m₁ + m₂)','3-1':'tg α = a/H (a — asosning eni, H — balandlik): shundan katta burchakda jism ag‘dariladi','3-2':'F₁l₁ = F₂l₂, F = mg','3-3':'N₂ = (M/2 + mx/L)g; N₁ + N₂ = (M + m)g',
'3-4':'S₁v₁ = S₂v₂, ya’ni v₂ = v₁(d₁/d₂)²; Q = πd₁²v₁/4','3-5':'p₁ + ρv₁²/2 = p₂ + ρv₂²/2; h₁ − h₂ = (v₂² − v₁²)/(2g)','3-6':'v = √(2gH); t = √(2h/g); l = vt = 2√(Hh)',
'4-1':'kA²/2 = mvₘ²/2, ya’ni vₘ = A√(k/m)','4-2':'T = 2π√(m/k); T²/m = 4π²/k','4-3':'T = 2π√(l/g); g = 4π²l/T²; kichik amplitudada T amplitudaga bog‘liq emas','4-4':'ν₀ = √(k/m)/(2π); amplituda ν ≈ ν₀ da eng katta (so‘nish koeffitsiyenti 0,06)','4-5':'T = 1/ν; v = λν; vₘ = 2πνA','4-6':'ν = (n/2L)√(F/μ); λ = 2L/n; v = √(F/μ)',
'4-7':'yaqinlashganda ν₁ = νv/(v − vₘ), uzoqlashganda ν₂ = νv/(v + vₘ), v = 340 m/s','4-8':'amplituda ν = ν₀ yaqinida eng katta; A/x₀ faqat ν/ν₀ ga bog‘liq (so‘nish koeffitsiyenti 0,06)',
'5-1':'S = V/d; D = 2√(S/π)','5-2':'ν = m/M; N = νN_A','5-3':'E = 3kT/2; v = √(3RT/M)','5-4':'pV = νRT','5-5':'T = const bo‘lsa, pV = const','5-6':'p = const bo‘lsa, V/T = const','5-7':'h = 2σ·cos θ/(ρgr); hr = const','5-8':'mg = 2πrσ; 50 tomchi massasi 50·2πrσ/g','5-9':'σ = F/S; Δl = Fl/(ES)',
'6-1':'p = const: A = pΔV; ΔU = (3/2)νRΔT; Q = ΔU + A','6-2':'Q = 0: TV^(γ−1) = const, γ = 5/3; A = −ΔU = (3/2)νR(T₁ − T₂)','6-3':'A = Q₁/k, k = kᵢ·η, kᵢ = T₁/(T₁ − T₂), η = 0,45; Q₂ = Q₁ − A','6-4':'c₁m₁(T − T₁) = c₂m₂(T₂ − T)',
'7-1':'F = kq₁q₂/r²','7-2':'E = E₁ + E₂ (vektor yig‘indi), Eᵢ = k|qᵢ|/rᵢ²','7-3':'r < R da E = 0; r ≥ R da E = kq/r²; σ = q/(4πR²)','7-4':'φ = kq/r; zaryadni shu nuqtadan cheksizlikka ko‘chirishda maydon ishi A = q₀φ','7-5':'y = UL²/(4dU₀), U₀ — tezlatuvchi kuchlanish; E = U/d','7-6':'C = εε₀S/d; q = CU','7-7':'W = CU²/2',
'8-1':'R = R₀(1 + αΔT), R₀ = ρl/S; I = U/R','8-2':'I = ε/(R + r)','8-3':'U = ε − Ir; P = I²R, R = r bo‘lganda eng katta','8-4':'U = ε − Ir; zanjir uzilganda I = 0, U = ε'}
son=lambda x:f'{x:g}'.replace('.',',')
def raqam(s):
    m=re.search(r'[−-]?\d[\d\s  ]*(?:[.,]\d+)?',s); return float(re.sub(r'[\s  ]','',m[0]).replace('−','-').replace(',','.')) if m else None
def izoh(t):
    h=open(f'{R}lab-{t}.html',encoding='utf-8').read(); m=re.search(r'<p\b[^>]*\bid="?model"?[^>]*>(.*?)</p>',h,re.S); return re.sub(r'\s+',' ',re.sub(r'<[^>]+>','',m[1]).replace('\u00a0',' ').replace('&nbsp;',' ')).strip() if m else ''
def nom(t):
    h=open(f'{R}lab-{t}.html',encoding='utf-8').read(); m=re.search(r'<h1[^>]*>(.*?)</h1>',h,re.S); return re.sub(r'\s+',' ',re.sub(r'<[^>]+>','',m[1]).replace('\u00a0',' ').replace('&nbsp;',' ')).strip()
def yon(o,par,olch,qator,var):
    """har bir parametr oshganda ko'rsatkichlar qanday o'zgaradi: mustaqil hisob va ekrandagi son alohida, ikkalasi bir xil bo'lishi shart"""
    V=collections.defaultdict(dict)
    for h,k,ek,ku,_ in o['oqish']:
        m=re.fullmatch(r'(\w+)=(min|orta|max)',h)
        if m: V[m[1],k][m[2]]=(ku,raqam(ek)) if k!='vy' else (abs(ku),abs(raqam(ek)))
    # uzilgan zanjirdan boshlanadigan tajribada (8.4) yopiq zanjirdagi jadval qatorlari olinadi
    if all(abs(w[0])<1e-12 for (p_,k),v in V.items() if k=='I' for w in v.values()) and any(k=='I' for _,k in V):
        V.clear(); v0=min(x[0] for x in o['katak'])
        for a,b,k,ku,ol,_ in o['katak']:
            if a==v0: V[qator,k][('min','orta','max')[b]]=(ku,ol)
    Z=[]; X=[]; bel=lambda a,b,c:'o‘zgarmaydi' if max(a,b,c)-min(a,b,c)<=1e-3*max(abs(a),abs(b),abs(c),1e-9) else 'ortadi' if a<=b<=c else 'kamayadi' if a>=b>=c else 'avval ortadi, keyin kamayadi' if b>a else 'avval kamayadi, keyin ortadi'
    for p in par:
        S=[]
        for k,n in olch:
            v=V.get((p['k'],k),{})
            if len(v)<3 or any(x in(None,float('inf')) for w in v.values() for x in w): continue
            a,b=(bel(*[v[h][i] for h in('min','orta','max')]) for i in(0,1)); S.append(f'{n} {a}')
            if a!=b and not(b=='o‘zgarmaydi'): X.append((p['k'],k,a,b,v))
        if S: Z.append(f"{p['n']['uz']} ortsa: "+', '.join(S).replace('\u00a0',' '))
    return '; '.join(Z),X
def main(nm):
    L={(o['t'],o['l']):o for o in(json.loads(x) for x in open(f's2/natija/lab-{nm}.jsonl',encoding='utf-8'))}; Q=[]; XX=[]
    P={r['sahifa_kaliti']:r['umumiy_holat'] for r in csv.DictReader(open(A+'pages.csv',encoding='utf-8-sig'))} if os.path.exists(A+'pages.csv') else {}
    for t in T:
        O=[L.get((t,l)) for l in LL]; g=lambda k:sum(o[k] or 0 for o in O if o); st=[P.get(f"{t.replace('-','.')}|lab|{l}",'NOT_RUN') for l in LL]
        if t=='1-1': mq='1- va 2-ipni jadvaldagi shartga keltiring. 3-ip massasi va burchagini shunday tanlangki, halqa markazga kelsin.'; pr='har bir ip uchun massa: 0…400 g, qadam 5; burchak: 0…359°, qadam 1'; ol='kuch F (N), burchak (°), halqaning holati'; us='F₃ = m₃g, N; F hisob, N'; yo=''; nb=''
        else:
            s=open(f'{R}js/l-{t}.js',encoding='utf-8').read(); D=json.loads(s[s.index('=')+1:].strip().rstrip(';')); u=lambda x:f' {x}' if x else ''
            mq=D['ish']['maqsad'][0]; pr='; '.join(f"{p['n']['uz']} ({p['k']}): {son(p['a'])}…{son(p['b'])}{u(p['u'])}, qadam {son(p['s'])}, boshida {son(D['q'][p['k']]) if p['k'] in D['q'] else '—'}" for p in D['par']); ol='; '.join(f"{x[1]['uz']}{f' ({x[2]})' if x[2] else ''}" for x in D['olch']).replace('\u00a0',' '); us='; '.join(f"{x['n']['uz']}{f' ({x[chr(117)]})' if x.get('u') else ''}" for x in D['ish']['ustun'])
            assert len(D['ish']['maqsad'])==3 and all(D['ish']['maqsad']),t
            yo,X=yon(O[0],D['par'],[(x[0],x[1]['uz']+(' (moduli)' if x[0]=='vy' else '')) for x in D['olch']],D['ish']['qator']['k'],D['ish']['var']) if O[0] else ('',[]); XX+=[(t,*x) for x in X]; nb=str(sum(len(d['b']) for d in D['demo']))
        Q.append([t.replace('-','.'),nom(t),f'lab-{t}.html, ru-lab-{t}.html, en-lab-{t}.html',mq,pr,ol,us,F[t],yo,izoh(t),nb,g('son'),g('asb'),g('var'),g('oq'),g('tortta'),sum(len(o['xato']) for o in O if o),*st])
    with open(A+'labs.csv','w',encoding='utf-8-sig',newline='') as f:
        w=csv.writer(f); w.writerow(['laboratoriya','nomi','sahifalar','maqsad_va_ko‘rsatma','boshqariladigan_parametrlar','o‘lchanadigan_kattaliklar','jadval_ustunlari','kutilgan_bog‘lanish','bog‘lanish_yo‘nalishi','model_shartlari_va_masshtab','namoyish_bo‘laklari','tekshirilgan_holatlar','solishtirilgan_ko‘rsatkichlar','tekshirilgan_variantlar','solishtirilgan_jadval_kataklari','to‘liq_bajarilgan_tajribalar','topilgan_xatolar','holat_uz','holat_ru','holat_en']); w.writerows(Q)
    print('labs.csv',len(Q),'qator; yo‘nalishi mos kelmagan',len(XX),XX[:4],'bo‘sh katak',[(q[0],i) for q in Q for i,v in enumerate(q) if v=='' and not(q[0]=='1.1' and i in(8,10))][:8]); return Q
if __name__=='__main__': main(sys.argv[1])
