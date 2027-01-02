# 50 laboratoriya uchun MUSTAQIL fizik hisob (sahifa kodidan olinmagan; doimiylar darslikdagi qiymatlar)
ILDIZ=__import__('os').environ.get('F10_ILDIZ') or __import__('os').path.abspath(__file__+'/../../../..').replace('\\','/')   # loyiha papkasi
VOSITA=__import__('os').path.abspath(__file__+'/../..').replace('\\','/')
from math import *
g=9.8; G=6.67e-11; ME=5.97e24; ke=9e9; Ru=8.31; kB=1.38e-23; NA=6.022e23; e0=8.85e-12; rw=1000.; cw=4200.; zt=.06
inf=float('inf'); rd=radians
def sq(x): return sqrt(x) if x>0 else inf
def model(tur,q):
    q=dict(q); r={}
    if tur=='tortish':
        a=rd(q['al']); N=max(0,q['m']*g-q['F']*sin(a)); Fx=q['F']*cos(a); f=min(q['mu']*N,Fx); A=(Fx-f)/q['m']; r=dict(N=N,Fi=f,a=A,t2=sq(4/A) if A>1e-6 else inf)
    elif tur=='atvud':
        A=(q['m2']-q['m1'])*g/(q['m1']+q['m2']); r=dict(a=A,t5=sq(1/abs(A)) if abs(A)>1e-6 else inf,T=q['m1']*(g+A))
    elif tur=='otish':
        a=rd(q.get('al',0)); vy=q['v']*sin(a); vx=q['v']*cos(a); T=(vy+sqrt(vy*vy+2*g*q['h']))/g; r=dict(T=T,l=vx*T,vx=vx,vy=vy-g*T,H=q['h']+vy*vy/2/g)
    elif tur=='qiya':
        a=rd(q['al']); P=q['m']*g; Px=P*sin(a); N=P*cos(a)
        if q.get('tekis'): r=dict(Fk=Px+q['mu']*N,h=q['L']*sin(a),eta=100*Px/(Px+q['mu']*N),Fi=q['mu']*N)
        else:
            sl=tan(a)>q['mu']+1e-6; A=g*(sin(a)-q['mu']*cos(a)) if sl else 0; r=dict(a=A,am=A,t7=sq(2*.7*q['L']/A) if sl else inf,Px=Px,Fi=q['mu']*N if sl else Px)
    elif tur=='aylana':
        v=2*pi*q['R']/q['T']; r=dict(R=q['R'],v=v,a=4*pi**2*q['R']/q['T']**2,n=1,t=q['T'])
    elif tur=='konus':
        a=rd(q['al']); rr=q['L']*sin(a); T=2*pi*sqrt(q['L']*cos(a)/g); r=dict(r=rr,T=T,v=2*pi*rr/T,Fm=4*pi**2*q['m']*rr/T**2)
    elif tur=='gravit': r=dict(F=G*q['m1']*q['m2']/q['r']**2*1e9)
    elif tur=='orbita':
        rr=(q['R0']+q['h'])*1e6; mu=G*ME*q['M']; r=dict(r=rr/1e6,T=2*pi*sqrt(rr**3/mu)/3600,v=sqrt(mu/rr)/1000)
    elif tur=='koprik': r=dict(N=q['m']*(g-q['v']**2/q['R']),P=q['m']*g)
    elif tur=='toqnash':
        p=q['m1']*q['v1']+q['m2']*q['v2']; r=dict(u=p/(q['m1']+q['m2']),p=p)
    elif tur=='agar': r=dict(h=q['H']/2,z=q['a']/2-q['H']/2*tan(rd(q['al'])))
    elif tur=='richag': r=dict(F1=q['m1']*g,F2=q['m2']*g)
    elif tur=='balka':
        N2=(q['M']/2+q['m']*q['x']/q['L'])*g; r=dict(N2=N2,N1=(q['M']+q['m'])*g-N2)
    elif tur=='quvur':
        v2=q['v1']*(q['d1']/q['d2'])**2; h1=q['p1']*1e3/rw/g; r=dict(v2=v2,Q=pi*(q['d1']/200)**2*q['v1']*1000,h1=h1*100,h2=(h1-(v2**2-q['v1']**2)/2/g)*100)
    elif tur=='bak':
        t0=sqrt(2*q['h']/g); r=dict(t0=t0,l=sqrt(2*g*q['H'])*t0,v=sqrt(2*g*q['H']))
    elif tur=='prujina': r=dict(vm=q['A']/100*sqrt(q['k']/q['m']),T=2*pi*sqrt(q['m']/q['k']),t10=20*pi*sqrt(q['m']/q['k']))
    elif tur=='mayatnik': T=2*pi*sqrt(q['l']/q['gp']); r=dict(T=T,t20=20*T)
    elif tur=='rezonans':
        n0=q['nu0'] if 'nu0' in q else sqrt(q['k']/q['m'])/2/pi; x=q['nu']/n0; r=dict(nu=q['nu'],n0=n0,A=q['x0']/hypot(1-x*x,2*zt*x))
    elif tur=='tolqin': r=dict(T=1/q['nu'],vm=2*pi*q['nu']*q['A']/100)
    elif tur=='turgun': r=dict(nu=q['n']/2/q['L']*sqrt(q['F']/(q['mu']/1000)),tug=q['n']+1)
    elif tur=='dopler': r=dict(nu1=q['nu']/(1-q['vs']/q['v']),nu2=q['nu']/(1+q['vs']/q['v']))
    elif tur=='yogpar': S=q['Vt']*1e-9/(q['d']*1e-9); r=dict(D=2*sqrt(S/pi)*100,S4=S*1e4)
    elif tur=='mol': r=dict(nu=q['m']/q['M'],N=q['m']/q['M']*NA/1e23)
    elif tur=='gaz':
        j=q.get('jar',0); V,T=q['V'],q['T']; n=q['nu']
        if j in(1,2,4): V=q['V2']
        if j==2: T=q['T']*V/q['V']
        if j==4: T=q['T']*(q['V']/V)**(2/3)
        r=dict(V=V,T=T,p=n*Ru*T/V,Ek=1.5*kB*T*1e21,vk=sqrt(3*Ru*T/(q['M']/1000)))
    elif tur=='kapil': r=dict(h=2*q['sig']/1000*cos(rd(q.get('teta',0)))/(q['ro']*g*q['r']/1000)*1000)
    elif tur=='tomchi': m1=2*pi*q['r']/1000*q['sig']/1000/g; r=dict(m1=m1*1e6,M50=50*m1*1000)
    elif tur=='choz': r=dict(dl=q['F']*q['l']/(q['E']*1e9*q['S']*1e-6)*1000)
    elif tur=='mash': k=q['kf']*q['T1']/(q['T1']-q['T2']); r=dict(A=q['Q1']/k)
    elif tur=='kal': C1=cw*q['m1']; C2=q['c2']*q['m2']; r=dict(T=(C1*q['T1']+C2*q['T2'])/(C1+C2))
    elif tur=='kulon': r=dict(F=ke*q['q1']*1e-9*q['q2']*1e-9/(q['r']/100)**2*1000)
    elif tur=='maydon':
        E1=ke*q['q1']*1e-9/(hypot(q['x'],q['y'])/100)**2; r1=hypot(q['x'],q['y']); ex=E1*q['x']/r1; ey=E1*q['y']/r1; ph=ke*q['q1']*1e-9/(r1/100)
        if q.get('q2'):
            dx=q['x']-q['d']; r2=hypot(dx,q['y']); E2=ke*q['q2']*1e-9/(r2/100)**2; ex+=E2*dx/r2; ey+=E2*q['y']/r2; ph+=ke*q['q2']*1e-9/(r2/100)
        r=dict(E=hypot(ex,ey)/1000,phi=ph)
    elif tur=='shar': r=dict(E=0 if q['r']<q['R'] else ke*q['q']*1e-9/(q['r']/100)**2/1000)
    elif tur=='plast': r=dict(y=q['U']*(q['L']/100)**2/(4*q['d']/100*q['Uk'])*1000)
    elif tur=='kond': C=e0*q['eps']*q['S']*1e-4/(q['d']*1e-3); r=dict(C=C*1e12,q=C*q['U']*1e9,W=C*q['U']**2/2*1e9)
    elif tur=='sim': Rr=q['ro']*1e-8*q['l']/(q['S']*1e-6)*(1+q['al']*(q['T']-293)); r=dict(R=Rr,I=q['U']/Rr)
    elif tur=='zanjir': I=0 if q.get('uz') else q['E']/(q['R']+q['r']); r=dict(I=I,U=q['E']-I*q['r'])
    else: raise KeyError(tur)
    return r
def ustun(t,q,m):
    'tajriba jadvalidagi ustunlarning mustaqil (aniq) qiymati'
    k={'1-2':lambda:dict(t2=m['t2'],a=m['a']),'1-3':lambda:dict(t5=m['t5'],a=m['a']),'1-4':lambda:dict(T=m['T'],l=m['l'],gt=g),'1-5':lambda:dict(T=m['T'],l=m['l'],Hh=m['H']),'1-6':lambda:dict(t7=m['t7'],a=m['a']),
    '1-7':lambda:dict(Fk=m['Fk'],h=m['h'],et=m['eta']),'2-1':lambda:dict(v=m['v'],a=m['a'],b=q['R']),'2-2':lambda:dict(r=m['r'],T=m['T'],F=m['Fm']),'2-3':lambda:dict(F=m['F'],G=6.67),'2-4':lambda:dict(r=m['r'],T=m['T'],K=1000*m['T']**2/m['r']**3),
    '2-5':lambda:dict(N=m['N'],F=q['m']*q['v']**2/q['R'],K=q['m']/q['R']),'2-6':lambda:dict(u=m['u'],p=m['p'],E=q['m1']/(q['m1']+q['m2'])),'3-1':lambda:dict(x=degrees(atan(q['a']/q['H'])),T=q['a']/q['H'],K=q['a']),
    '3-2':lambda:dict(x=q['m1']*q['l1']/q['m2'],F2=m['F2'],K=q['m1']*g*q['l1']),'3-3':lambda:dict(N2=m['N2'],N1=m['N1'],K=(q['m']+q['M'])*g),'3-4':lambda:dict(v2=m['v2'],n=(q['d1']/q['d2'])**2,K=q['v1']*q['d1']**2),
    '3-5':lambda:dict(v2=m['v2'],dh=m['h1']-m['h2'],K=rw*(m['v2']**2-q['v1']**2)/2000),'3-6':lambda:dict(l=m['l'],v=m['v'],K=2*g),'4-1':lambda:dict(vm=m['vm'],E1=q['k']*(q['A']/100)**2/2*1000,E2=q['m']*m['vm']**2/2*1000),
    '4-2':lambda:dict(t10=m['t10'],T=m['T'],K=4*pi**2/q['k']),'4-3':lambda:dict(t20=m['t20'],T=m['T'],gt=q['gp']),'4-4':lambda:dict(nr=m['n0'],n0=m['n0'],K=q['m']*m['n0']**2),'4-5':lambda:dict(T=m['T'],vt=q['lam']*q['nu'],vm=m['vm']),
    '4-6':lambda:dict(nu=m['nu'],lm=2*q['L']/q['n'],vt=sqrt(q['F']/.005)),'4-7':lambda:dict(nu1=m['nu1'],nu2=m['nu2'],l1=q['v']/m['nu1']),'4-8':lambda:dict(A=m['A'],r=q['nu']/q['nu0'],kk=m['A']/2),
    '5-1':lambda:dict(D=m['D'],S4=m['S4'],d=q['d']),'5-2':lambda:dict(nu=m['nu'],M=q['M'],N=m['N']),'5-3':lambda:dict(vk=m['vk'],E=m['Ek'],Mt=q['M']),'5-4':lambda:dict(p=m['p'],pv=m['p']*q['V'],nn=q['nu']),'5-5':lambda:dict(p=m['p'],pv=m['p']*q['V2'],tt=q['T']),
    '5-6':lambda:dict(T=m['T'],p=m['p'],nn=q['nu']),'5-7':lambda:dict(h=m['h'],hr=m['h']*q['r'],sg=q['sig']),'5-8':lambda:dict(M50=m['M50'],m1=m['m1'],sg=q['sig']),'5-9':lambda:dict(dl=m['dl'],sg=q['F']/q['S'],E=q['E']),
    '6-1':lambda:dict(p=m['p'],aa=m['p']*(q['V2']-q['V']),uu=1.5*q['nu']*Ru*(m['T']-q['T'])),'6-2':lambda:dict(T=m['T'],aa=1.5*q['nu']*Ru*(q['T']-m['T'])),'6-3':lambda:dict(A=m['A'],kk=q['Q1']/m['A'],qq=q['Q1']-m['A']),
    '6-4':lambda:dict(T=m['T'],qs=cw*q['m1']*(m['T']-q['T1']),cc=q['c2']),'7-1':lambda:dict(F=m['F'],fr=m['F']*q['r']**2,qq=q['q2']),'7-2':lambda:dict(E=m['E'],ee=ke*q['q1']*1e-9/(q['x']/100)**2/1000,qq=abs(q['q2'])),
    '7-3':lambda:dict(E=m['E'],qq=q['q'],sg=q['q']/(4*pi*(q['R']/100)**2)),'7-4':lambda:dict(phi=m['phi'],qq=q['q1'],aa=2e-9*m['phi']*1e6),'7-5':lambda:dict(y=m['y'],ee=q['U']/(q['d']/100)/1000,uk=q['Uk']),
    '7-6':lambda:dict(C=m['C'],cd=m['C']*q['d'],ee=q['eps']),'7-7':lambda:dict(W=m['W'],u2=q['U']**2,cc=m['C']),'8-1':lambda:dict(I=m['I'],R=m['R'],aa=q['al']*1000),'8-2':lambda:dict(I=m['I'],j=q['R']+q['r'],rr=q['r']),
    '8-3':lambda:dict(I=m['I'],U=m['U'],pp=m['I']**2*q['R'],pr=m['I']**2*q['r']),'8-4':lambda:dict(I=m['I'],U=m['U'],du=m['I']*q['r'],rr=q['r'])}
    return k[t]()
def oquvchi(t,q,s):
    'o‘quvchi EKRANDA ko‘rgan (yaxlitlangan) sonlar s bilan qo‘llanmadagi formulani hisoblasa'
    k={'1-2':lambda:dict(a=4/s['t2']**2),'1-3':lambda:dict(a=1/s['t5']**2),'1-4':lambda:dict(gt=2*q['h']/s['T']**2),'1-5':lambda:dict(Hh=9.8*s['T']**2/8),'1-6':lambda:dict(a=1.4/s['t7']**2),'1-7':lambda:dict(et=100*q['m']*9.8*s['h']/s['Fk']),
    '2-1':lambda:(lambda v:dict(v=v,b=v*v/s['a']))(round(6.28*q['R']/q['T'],2)),'2-2':lambda:dict(F=4*3.14**2*q['m']*s['r']/s['T']**2),'2-3':lambda:dict(G=100*s['F']*q['r']**2/(q['m1']*q['m2'])),'2-4':lambda:dict(K=1000*s['T']**2/s['r']**3),
    '2-5':lambda:dict(F=9.8*q['m']-s['N'],K=(9.8*q['m']-s['N'])/q['v']**2),'2-6':lambda:dict(p=(q['m1']+q['m2'])*s['u'],E=(q['m1']+q['m2'])*s['u']**2/(q['m1']*q['v1']**2)),'3-1':lambda:(lambda x:dict(x=x,T=tan(rd(x)),K=q['H']*tan(rd(x))))(next(i/2 for i in range(0,91) if tan(rd(i/2))>q['a']/q['H'])),'3-2':lambda:(lambda x:dict(x=x,K=s['F2']*x))(round(q['m1']*q['l1']/q['m2'],2)),
    '3-3':lambda:dict(K=s['N1']+s['N2']),'3-4':lambda:dict(n=s['v2']/q['v1'],K=s['v2']*q['d2']**2),'3-5':lambda:dict(dh=s['h1']-s['h2'],K=(s['v2']**2-q['v1']**2)/2),'3-6':lambda:dict(v=s['l']/s['t0'],K=(s['l']/s['t0'])**2/q['H']),
    '4-1':lambda:dict(E1=500*q['k']*(q['A']/100)**2,E2=500*q['m']*s['vm']**2),'4-2':lambda:dict(T=round(s['t10']/10,2),K=round(s['t10']/10,2)**2/q['m']),'4-3':lambda:dict(T=round(s['t20']/20,2),gt=4*3.14**2*q['l']/round(s['t20']/20,2)**2),
    '4-4':lambda:(lambda n:dict(nr=max((i/20 for i in range(10,61)),key=lambda v:model('rezonans',{**q,'nu':v})['A']),n0=n,K=q['m']*n*n))(round(sqrt(q['k']/q['m'])/6.28,2)),'4-5':lambda:dict(vt=q['lam']/s['T'],vm=6.28*q['A']/100/s['T']),'4-6':lambda:dict(lm=2*q['L']/q['n'],vt=round(2*q['L']/q['n'],2)*s['nu']),'4-7':lambda:dict(l1=340/s['nu1']),
    '4-8':lambda:dict(r=q['nu']/q['nu0'],kk=s['A']/2),'5-1':lambda:(lambda S:dict(S4=S,d=q['Vt']*1e-9/(S*1e-4)*1e9))(round(3.14*s['D']**2/4)),'5-2':lambda:dict(M=q['m']/s['nu'],N=s['nu']*6.02),'5-3':lambda:dict(E=1.5*1.38e-2*q['T'],Mt=3*8.31*q['T']/s['vk']**2*1000),
    '5-4':lambda:dict(pv=s['p']*q['V'],nn=s['p']*q['V']/(8.31*q['T'])),'5-5':lambda:dict(pv=s['p']*q['V2'],tt=s['p']*q['V2']/(8.31*.4)),'5-6':lambda:dict(nn=s['p']*q['V2']/(8.31*s['T'])),'5-7':lambda:dict(hr=s['h']*q['r'],sg=s['h']*q['r']*9.8/2),
    '5-8':lambda:dict(m1=s['M50']*1000/50,sg=s['M50']*20*9.8/(2*3.14*q['r'])),'5-9':lambda:dict(sg=q['F']/.5,E=q['F']/(.5*s['dl'])),'6-1':lambda:dict(aa=s['p']*(q['V2']-6),uu=1.5*s['p']*(q['V2']-6)),'6-2':lambda:dict(aa=1.5*8.31*.4*(q['T']-s['T'])),
    '6-3':lambda:dict(kk=1000/s['A'],qq=1000-s['A']),'6-4':lambda:dict(qs=840*(s['T']-293),cc=840*(s['T']-293)/(q['m2']*(373-s['T']))),'7-1':lambda:dict(fr=s['F']*q['r']**2,qq=s['F']*q['r']**2/4.5),'7-2':lambda:(lambda e:dict(ee=e,qq=(s['E']-e)*(20-q['x'])**2/90))(round(3600/q['x']**2,1)),
    '7-3':lambda:(lambda z:dict(qq=z,sg=z/.126))(round(s['E']*q['r']**2/90,1)),'7-4':lambda:dict(qq=s['phi']*q['x']/900,aa=2*s['phi']/1000),'7-5':lambda:dict(ee=q['U']/40,uk=160*q['U']/s['y']),'7-6':lambda:dict(cd=s['C']*q['d'],ee=s['C']*q['d']/354),'7-7':lambda:dict(u2=q['U']**2,cc=2*s['W']*1000/q['U']**2),
    '8-1':lambda:(lambda R:dict(R=R,aa=(R-1)/(q['T']-293)*1000))(round(2/s['I'],3)),'8-2':lambda:dict(j=6/s['I'],rr=6/s['I']-q['R']),'8-3':lambda:dict(pp=s['U']*s['I'],pr=(12-s['U'])*s['I']),'8-4':lambda:dict(du=q['E']-s['U'],rr=(q['E']-s['U'])/s['I'])}
    return k[t]() if t in k else {}
