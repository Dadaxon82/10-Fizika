# Mashq va masala kartalari: strelka uzunligi mustaqil hisoblangan kattalikka mutanosibmi (surgichning hamma holatida bitta masshtab).
#   python -m s2.mutanosib_karta <nom>  → s2/natija/mutanosib-karta-<nom>.json
ILDIZ=__import__('os').environ.get('F10_ILDIZ') or __import__('os').path.abspath(__file__+'/../../../..').replace('\\','/')   # loyiha papkasi
VOSITA=__import__('os').path.abspath(__file__+'/../..').replace('\\','/')
import json,sys,math,collections
from math import *
from s2 import labfiz as L, mutanosib as M
g=9.8; s_=M.sin_; c_=M.cos_
def bur(q): N=q.get('m',1)*g; F=q.get('m',1)*q['v']**2/q['R']; return N,F
X={
 'burilish':{'mg':lambda q,f,u:q.get('m',1)*g,'N':lambda q,f,u:q.get('m',1)*g/c_(q.get('al',0)),'F':lambda q,f,u:bur(q)[1],'f':lambda q,f,u:min(bur(q)[1],q['mu']*bur(q)[0]) if 'mu' in q else None,'a':lambda q,f,u:q['v']**2/q['R'],'v':lambda q,f,u:q['v']},
 'kalit':{'l':(lambda q,f,u:q['l'],1),'d':(lambda q,f,u:q['l']*s_(q['al']),1),'F':lambda q,f,u:q['F']},
 'chigir':{'mg':lambda q,f,u:q['m']*g,'Tn':lambda q,f,u:q['m']*g,'F':lambda q,f,u:q['m']*g*q['r']/q['R'],'R':(lambda q,f,u:q['R'],1),'r':(lambda q,f,u:q['r'],1)},
 'bloklar':{'mg':lambda q,f,u:q['m']*g,'F':lambda q,f,u:q['m']*g/q['n']/q.get('eta',1),'Tn':lambda q,f,u:q['m']*g/q['n']/q.get('eta',1)},
 'ariq':{'v1':lambda q,f,u:q['v1'],'v2':lambda q,f,u:q['v1']*q['b1']*q['h1']/q['b2']/q['h2']},
 'qanot':{'v1':lambda q,f,u:q['v1'],'v2':lambda q,f,u:q['v2'],'F':lambda q,f,u:(q['v2']**2-q['v1']**2)*q['S'] if q['v2']>q['v1'] else None},
 'ramka':{'F':lambda q,f,u:q['l'],'mg':lambda q,f,u:2*q['l'],'l':lambda q,f,u:q['l']},
 'batC':{'q':lambda q,f,u:[q['U']*q['C1'],q['U']*q['C2']] if not q.get('tur') else [q['U']*q['C1']*q['C2']/(q['C1']+q['C2'])]*2},
 'lift':{'mg':lambda q,f,u:q['m']*g,'N':lambda q,f,u:q['m']*(g+q['a']),'a':lambda q,f,u:abs(q['a']) or None},
 'tik':{'mg':lambda q,f,u:q['m']*g,'mgb':lambda q,f,u:q['m']*g,'Nt':lambda q,f,u:q['m']*(q['v']**2/q['R']-g) if q['v']**2/q['R']>g else None,'Nb':lambda q,f,u:q['m']*((q['v']**2+4*g*q['R'])/q['R']+g),'vt':lambda q,f,u:q['v'],'vb':lambda q,f,u:sqrt(q['v']**2+4*g*q['R'])},
 'narvon':{'mg':lambda q,f,u:q['m']*g,'N':lambda q,f,u:q['m']*g,'Nd':lambda q,f,u:q['m']*g/2/tan(radians(q['al']))},
 'osma':{'mg':lambda q,f,u:q['m']*g,'Tn':lambda q,f,u:(q['m']+q.get('M',0)/2)*g/s_(q['al']),'S':lambda q,f,u:(q['m']+q.get('M',0)/2)*g/tan(radians(q['al'])),'L':(lambda q,f,u:q['L'],1)},
}
K={**M.K,**X}
def gaz(q):
    j=q.get('jar',0); V,T=q['V'],q['T']
    if j in(1,2,4): V=q['V2']
    if j==2: T=q['T']*V/q['V']
    if j==3: T=q['T2']
    if j==4: T=q['T']*(q['V']/V)**(2/q.get('i',3))
    return V,T
def ishA(q):
    j=q.get('jar',0); V,T=gaz(q); n=q['nu']*8.31
    return {1:n*T*abs(log(V/q['V'])),2:n*abs(T-q['T']),4:q.get('i',3)/2*n*abs(T-q['T'])}.get(j,0)
def issQ(q):
    j=q.get('jar',0); V,T=gaz(q); n=q['nu']*8.31
    return {1:n*T*abs(log(V/q['V'])),2:(q.get('i',3)+2)/2*n*abs(T-q['T']),3:q.get('i',3)/2*n*abs(T-q['T'])}.get(j,0)
K['gaz']={'p':lambda q,f,u:q['nu']*gaz(q)[1]/gaz(q)[0] if u==1 else None,'h':lambda q,f,u:gaz(q)[0] if u==1 else None,'v':lambda q,f,u:sqrt(gaz(q)[1]) if u==1 else None,'A':lambda q,f,u:(ishA(q) or None) if u==1 else None,'Q':lambda q,f,u:(issQ(q) or None) if u==1 else None}
def kFk(q): return q['F']-q['m']*g*(s_(q['al'])+q['mu']*c_(q['al']))
K['qiya']={**K['qiya'],'F':lambda q,f,u:f['Fk'] if q.get('tekis') else q['F'] or None,'a':lambda q,f,u:0 if q.get('tekis') else abs(kFk(q)/q['m']) if q.get('F') else abs(f.get('a',0))}   # Fn — «F = ?» belgisi, uzunligi ataylab doimiy
K['koprik']={**K['koprik'],'N':lambda q,f,u:q['m']*(g+q['v']**2/q['R']) if q.get('tur')==-1 else f['N']}
K['kond']={**K['kond'],'E':lambda q,f,u:q['U']/q['d0'] if q.get('uz') else q['U']/q['d']}
K['agar']={**K['agar'],'h':(lambda q,f,u:q.get('h',q['H']/2),1)}
K['turgun']={'L':lambda q,f,u:q['L'],'lam':lambda q,f,u:q['L'] if q['n']==1 else 2*q['L']/q['n']}
K['kapil']={**K['kapil'],'h':lambda q,f,u:abs(f['h']) if u==1 else None}
def msA(q): return q['A'] if 'A' in q else q['Q1']*(q['T1']-q['T2'])/(q['kf']*q['T1'])
K['mash']={'Q1':lambda q,f,u:q['Q1'],'A':lambda q,f,u:msA(q),'Q2':lambda q,f,u:q['Q1']-msA(q)}
K['sim']={'I':lambda q,f,u:q['U']/(q['ro']*q['l']/q['S']*1e-2*(1+q.get('al',0)*(q.get('T',293)-293)))}
def kul(q,i):
    if not q.get('q3'): return abs(q['q1']*q['q2'])/q['r']**2
    return abs(q['q1']*q['q3'])/q['x3']**2 if i==1 else abs(q['q2']*q['q3'])/(q['r']-q['x3'])**2
K['kulon']={**K['kulon'],'F1':lambda q,f,u:kul(q,1),'F2':lambda q,f,u:kul(q,2)}
# ataylab cheklangan strelkalar (sahnaga sig'masligi sahifada aytilgan)
CHEK={('maydon','E'):.44,('maydon','E1'):.44,('maydon','E2'):0,('gravit','F1'):0,('gravit','F2'):0,('kulon','F1'):.39,('kulon','F2'):.39}
BIR={('tortish',):[('F','N','mg','f')],('qiya',):[('mg','N','Px','f','F')],('konus',):[('mg','Tn','F')],('koprik',):[('mg','N','F')],('atvud',):[('T','m1g','m2g')],('otish',):[('v0','vx','vy')],('burilish',):[('mg','N','F','f')],('balka',):[('N1','N2','mg','Mg')],('richag',):[('F1','F2')],('quvur',):[('v1','v2')],('ariq',):[('v1','v2')],('chigir',):[('mg','Tn','F')],('bloklar',):[('mg','F','Tn')],('mash',):[('Q1','Q2','A')],('tomchi',):[('F','mg')],('ramka',):[('F','mg')],('osma',):[('mg','Tn','S')],('narvon',):[('mg','N','Nd','f')],('lift',):[('mg','N')],('choz',):[('F','T')],('kulon',):[('F1','F2')],('maydon',):[('E','E1','E2')],('qanot',):[('v1','v2')],('tik',):[('mg','mgb','Nt','Nb'),('vt','vb')],('toqnash',):[('v1','u1')]}
def main(nom,kor=40):
    C=collections.Counter(); J={}; n=0; chet=[]
    for tur in('mashq','masala'):
        for x in open(f's2/natija/qayta2-{nom}-{tur}.jsonl',encoding='utf-8'):
            for k in json.loads(x)['K']:
                m=k['t']; C['karta']+=1
                if m not in K: C['formulasiz '+m]+=1; continue
                J[k['id']]={}; S={}
                for a,fb in K[m].items():
                    f,b=fb if isinstance(fb,tuple) else (fb,None); P=[]
                    for o in k.get('O',[]):
                        q=o['q']
                        try: F=L.model(m,q)
                        except Exception: F={}
                        for i,u in enumerate((0,.3,1)):
                            if i==0 and m in('kulon','shar','zanjir','kapil','choz','yogpar'): continue
                            A=[z for z in o['oqA'][i] if z[0]==a]
                            try: w=f(q,F,u)
                            except KeyError as e: w=None; C[f'{m}.{a}: {e} yo‘q']+=1
                            if w is None or not A: continue
                            for z,ww in zip(A,w if isinstance(w,list) else [w]*len(A)): P.append((ww,math.dist(z[1:4],z[4:7])/q.get('kat',{}).get(a,1),o['n'],u))      # kat: ataylab uzaytirilgan strelka, izohi sahifada
                    if not P: continue
                    D=sorted(p[1]/p[0] for p in P if p[0]>1e-9); s=b or (D[len(D)//2] if D else 0); S[a]=s
                    H=[(round(p[1],4),round(p[0]*s,4),p[2],p[3]) for p in P if abs(p[1]-p[0]*s)>max(3e-4,.025*p[0]*s)]
                    if H and (m,a) in CHEK and all(h[0]<h[1] for h in H): C['cheklangan strelka']+=1; C['strelka']+=1; n+=len(P); J[k['id']][a]={'nuqta':len(P),'masshtab':s,'cheklangan':len(H),'misol':H[:3]}; continue
                    n+=len(P); J[k['id']][a]={'nuqta':len(P),'masshtab':s,'chetlangan':len(H),'misol':H[:3]}; C['strelka']+=1; C['mos']+=not H
                    if H: chet.append((m,k['id'],a,f'{len(H)}/{len(P)}',H[:2]))
                for kl in BIR.get((m,),[]):
                    v={a:S[a] for a in kl if S.get(a)}
                    if len(v)>1:
                        C['umumiy masshtab']+=1
                        if max(v.values())/min(v.values())>1.03: C['umumiy masshtab buzilgan']+=1; chet.append((m,k['id'],'HAR XIL',{a:float(f'{z:.3g}') for a,z in v.items()},''))
    json.dump(J,open(f's2/natija/mutanosib-karta-{nom}.json','w',encoding='utf-8'),ensure_ascii=False)
    for c in chet[:kor]: print(*c)
    print(len(chet),'chetlanish; nuqta',n); print(dict(C))
if __name__=='__main__': main(sys.argv[1],int(sys.argv[2]) if len(sys.argv)>2 else 60)
