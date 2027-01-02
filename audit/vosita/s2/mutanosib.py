# Laboratoriya sahnasidagi strelka va o'lchamlar MUSTAQIL hisoblangan kattalikka mutanosibmi.
# Manba: s2/natija/qayta2-<nom>-lab.jsonl (brauzerda jonli sahnadan olingan uchlar) va s2/labfiz.py (mustaqil hisob).
#   python -m s2.mutanosib <nom>   → s2/natija/mutanosib-<nom>.json
ILDIZ=__import__('os').environ.get('F10_ILDIZ') or __import__('os').path.abspath(__file__+'/../../../..').replace('\\','/')   # loyiha papkasi
VOSITA=__import__('os').path.abspath(__file__+'/../..').replace('\\','/')
import json,sys,math
from math import *
from s2 import labfiz as L
g=9.8
def sin_(x): return sin(radians(x))
def cos_(x): return cos(radians(x))
def maydon(q):
    k=9e9*1e-9/1e-4/1e3; q2=q.get('q2') or 0; d=q.get('d') or 0; y=q.get('y') or 0
    def e(Q,x): r=hypot(x,y); return Q*x*k/r**3,Q*y*k/r**3
    a=e(q['q1'],q['x']); b=e(q2,q['x']-d) if q2 else (0,0); return hypot(a[0]+b[0],a[1]+b[1]),hypot(*a),hypot(*b)
def T_(q): return 2*pi*sqrt(q['m']/q['k'])
# kalit: (kutilgan kattalik(q,f,u), 'mut' — mutanosib | son — 1 birlikning sahnadagi uzunligi)
K={
 'tortish':{'F':lambda q,f,u:q['F'],'N':lambda q,f,u:f['N'],'mg':lambda q,f,u:q['m']*g,'f':lambda q,f,u:f['Fi'],'a':lambda q,f,u:f['a']},
 'atvud':{'T':lambda q,f,u:f['T'],'m1g':lambda q,f,u:q['m1']*g,'m2g':lambda q,f,u:q['m2']*g,'a':lambda q,f,u:abs(f['a'])},
 'otish':{'v0':lambda q,f,u:q['v'],'vx':lambda q,f,u:f['vx'],'vy':lambda q,f,u:abs(q['v']*sin_(q.get('al',0))-g*f['T']*u),'h':(lambda q,f,u:q['h'],1),'l1':(lambda q,f,u:f['l'],1),'H':(lambda q,f,u:f['H'],1)},
 'qiya':{'mg':lambda q,f,u:q['m']*g,'N':lambda q,f,u:q['m']*g*cos_(q['al']),'Px':lambda q,f,u:q['m']*g*sin_(q['al']),'f':lambda q,f,u:f['Fi'],'F':lambda q,f,u:f.get('Fk',0),'a':lambda q,f,u:abs(f.get('a',0)),'h':(lambda q,f,u:q['L']*sin_(q['al']),1),'L':(lambda q,f,u:q['L'],1)},
 'aylana':{'v':lambda q,f,u:f['v'],'a':lambda q,f,u:f['a'],'R':(lambda q,f,u:q['R'],1)},
 'konus':{'mg':lambda q,f,u:q['m']*g,'Tn':lambda q,f,u:q['m']*g/cos_(q['al']),'F':lambda q,f,u:f['Fm'],'v':lambda q,f,u:f['v'],'r':(lambda q,f,u:f['r'],1),'L':(lambda q,f,u:q['L'],1)},
 'gravit':{'F1':lambda q,f,u:f['F'],'F2':lambda q,f,u:f['F'],'r':(lambda q,f,u:q['r'],1)},
 'orbita':{'v':lambda q,f,u:f['v'],'F':lambda q,f,u:q['M']/f['r']**2,'r':lambda q,f,u:f['r']},
 'koprik':{'mg':lambda q,f,u:f['P'],'N':lambda q,f,u:f['N'],'F':lambda q,f,u:q['m']*q['v']**2/q['R'],'v':lambda q,f,u:q['v']},
 'toqnash':{'v1':lambda q,f,u:abs(q['v1']) if u<.46 else None,'u1':lambda q,f,u:abs(f['u']) if u>.46 else None},
 'agar':{'a':(lambda q,f,u:q['a'],1),'h':(lambda q,f,u:q['H']/2,1)},
 'richag':{'F1':lambda q,f,u:f['F1'],'F2':lambda q,f,u:f['F2'],'l1':(lambda q,f,u:q['l1'],1),'l2':(lambda q,f,u:q['l2'],1)},
 'balka':{'N1':lambda q,f,u:f['N1'],'N2':lambda q,f,u:f['N2'],'mg':lambda q,f,u:q['m']*g,'Mg':lambda q,f,u:q['M']*g,'x':(lambda q,f,u:q['x'],1),'L':(lambda q,f,u:q['L'],1)},
 'quvur':{'v1':lambda q,f,u:q['v1'],'v2':lambda q,f,u:f['v2'],'h1':lambda q,f,u:None if q.get('noh') else f['h1'],'h2':lambda q,f,u:None if q.get('noh') else f['h2'],'d1':lambda q,f,u:q['d1'],'d2':lambda q,f,u:q['d2']},
 'bak':{'H':(lambda q,f,u:q['H'],1),'h':(lambda q,f,u:q['h'],1),'l':(lambda q,f,u:f['l'],1),'v':lambda q,f,u:f['v']},
 'prujina':{'F':lambda q,f,u:q['k']*q['A']/100*abs(cos(8*pi*u)),'v':lambda q,f,u:q['A']/100*sqrt(q['k']/q['m'])*abs(sin(8*pi*u)),'x':(lambda q,f,u:q['A']/100*abs(cos(8*pi*u)),1),'A':(lambda q,f,u:q['A']/100,1)},
 'mayatnik':{'l':(lambda q,f,u:q['l'],1)},
 'rezonans':{'A':lambda q,f,u:f['A']},
 'tolqin':{'lam':(lambda q,f,u:q['lam'],1),'A':lambda q,f,u:q['A'],'v':lambda q,f,u:q['lam']*q['nu']},
 'turgun':{'L':(lambda q,f,u:q['L'],1),'lam':(lambda q,f,u:q['L'] if q['n']==1 else 2*q['L']/q['n'],1)},
 'dopler':{'vs':lambda q,f,u:q['vs'],'lam1':lambda q,f,u:(q['v']-q['vs'])/q['nu'],'lam2':lambda q,f,u:(q['v']+q['vs'])/q['nu']},
 'yogpar':{'D':(lambda q,f,u:f['D']/100 if u==1 else None,1)},
 'gaz':{'p':lambda q,f,u:f['p'] if u==1 else None,'h':lambda q,f,u:f['V'] if u==1 else None,'v':lambda q,f,u:sqrt(f['T']) if u==1 else None,
   'A':lambda q,f,u:None if u<1 else q['nu']*8.31*(q['T']*(q['V2']/q['V']-1)) if q.get('jar')==2 else abs(1.5*q['nu']*8.31*(f['T']-q['T'])) if q.get('jar')==4 else q['nu']*8.31*q['T']*abs(log(q['V2']/q['V'])) if q.get('jar')==1 else None,
   'Q':lambda q,f,u:None if u<1 else 2.5*q['nu']*8.31*(q['T']*(q['V2']/q['V']-1)) if q.get('jar')==2 else None},
 'kapil':{'h':lambda q,f,u:f['h']*(1-exp(-5*u*1.4)) if u==1 else None,'r':lambda q,f,u:q['r'],'F':lambda q,f,u:q['r']*q['sig']},
 'tomchi':{'F':lambda q,f,u:q['r']*q['sig'],'mg':lambda q,f,u:q['r']*q['sig'],'r':lambda q,f,u:q['r']},
 'choz':{'F':lambda q,f,u:q['F'],'T':lambda q,f,u:q['F'],'dl':lambda q,f,u:q['F']/q['S']/q['E']*q['l'] if u==1 else None},
 'mash':{'Q1':lambda q,f,u:q['Q1'],'A':lambda q,f,u:q['Q1']/(q['kf']*q['T1']/(q['T1']-q['T2'])),'Q2':lambda q,f,u:q['Q1']*(1-1/(q['kf']*q['T1']/(q['T1']-q['T2'])))},
 'kulon':{'F1':lambda q,f,u:q['q1']*q['q2']/q['r']**2,'F2':lambda q,f,u:q['q1']*q['q2']/q['r']**2,'r':lambda q,f,u:q['r'] if u==1 else None},
 'maydon':{'E':lambda q,f,u:maydon(q)[0],'E1':lambda q,f,u:maydon(q)[1],'E2':lambda q,f,u:maydon(q)[2] or None,'r':lambda q,f,u:hypot(q['x'],q.get('y') or 0)},
 'shar':{'E':lambda q,f,u:(9*q['q']/q['r']**2 if q['r']>=q['R'] else 0) if u==1 else None,'r':lambda q,f,u:q['r'] if u==1 else None,'R':lambda q,f,u:q['R']},
 'plast':{'E':lambda q,f,u:q['U']/q['d'],'F':lambda q,f,u:q['U']/q['d'] if u==.3 else None,'d':lambda q,f,u:q['d']},
 'kond':{'E':lambda q,f,u:q['U']/q['d']},
 'sim':{'I':lambda q,f,u:q['U']/(q['ro']*q['l']/q['S']*1e-2*(1+q['al']*(q['T']-293)))},
 'zanjir':{'I':lambda q,f,u:0 if q.get('uz') or u<.2 else q['E']/(q['R']+q['r'])},
}
def main(nom):
    J={};ok=yom=0;n=0
    for x in open(f's2/natija/qayta2-{nom}-lab.jsonl',encoding='utf-8'):
        r=json.loads(x); t=r['t']; m=r['model']; J[t]={}
        if m not in K: continue
        for k,f in K[m].items():
            f,b=f if isinstance(f,tuple) else (f,None); P=[]
            for o in r['O']:
                q=o['q']
                try: F=L.model(m,q)
                except Exception as e: F={}
                for i,u in enumerate((0,.3,1)):
                    if i==0 and m in('kulon','shar','zanjir','kapil','choz','yogpar'): continue   # jarayon boshidagi oraliq holat
                    A=[a for a in o['oqA'][i] if a[0]==k]
                    w=f(q,F,u)
                    if w is None or not A: continue
                    for a in A: P.append((w,math.dist(a[1:4],a[4:7]),o['n'],u))
            if not P: continue
            s=b or max((p[1]/p[0] for p in P if p[0]>1e-9),key=lambda z:0) if b else None
            if not b:
                D=sorted(p[1]/p[0] for p in P if p[0]>1e-9); s=D[len(D)//2] if D else 0
            C=[(round(p[1],4),round(p[0]*s,4),p[2],p[3]) for p in P if abs(p[1]-p[0]*s)>max(3e-4,.012*p[0]*s)]
            n+=len(P); J[t][k]={'nuqta':len(P),'masshtab':round(s,6),'mutlaq':bool(b),'chetlangan':len(C),'misol':C[:4]}
            ok+=not C; yom+=bool(C)
            if C: print(t,m,k,f'{len(C)}/{len(P)}','masshtab',round(s,5),C[:3])
    json.dump(J,open(f's2/natija/mutanosib-{nom}.json','w',encoding='utf-8'),ensure_ascii=False)
    print('laboratoriya',sum(bool(v) for v in J.values()),'strelka turi',ok+yom,'mos',ok,'chetlanish bor',yom,'solishtirilgan nuqta',n)
if __name__=='__main__': main(sys.argv[1])
