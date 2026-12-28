import json,glob,sys
D=json.load(open('natija/toliq-uz-ru-en.json',encoding='utf-8')); QISM=[(0,6),(6,13),(13,19)]; print(D['brauzer'])
for r in D['natija']:
    if isinstance(r,str): print('XATO',r); continue
    a,b=QISM[r['qism']]; M=r['manifest']; kut=[k for m in M[a:b] for k in m['t']]+([list(M[b]['t'])[0]] if b<19 else []); L=r['log']; ket=[x['seg'] for x in L if x.get('seg') and x.get('h')=='ijro']
    uz=[]; [uz.append(s) for s in ket if not uz or uz[-1]!=s]
    st={k:v for m in M for k,v in m['t'].items()}; bir={}; [bir.setdefault(x['seg'],x) for x in L if x.get('seg')]; f=[(round(x['ct']-st[k][0],2),k) for k,x in bir.items()]; ijr={}; [ijr.setdefault(x['seg'],x) for x in L if x.get('seg') and x.get('h')=='ijro']; hk=max((round(x['ct']-st[k][0],2),k) for k,x in ijr.items()); bel=[x['seg'] for x in L if x.get('seg') and x['bel']!=[x['seg']]]; kor=[x['seg'] for x in L if x.get('seg') and x.get('kor') is False]; tol=[x['seg'] for x in L if x.get('seg') and x.get('toliq') is False]
    e=[x for x in L if x.get('ev')]; ot=[(round(y['t']-x['t']),x['src'],y['src']) for x,y in zip(e,e[1:]) if x['ev']=='ended' and y['ev']=='playing']; en=[x for x in e if x['ev']=='ended']; kes=[(x['src'],round(x['dur']-x['ct'],2)) for x in en if abs(x['dur']-x['ct'])>.05]
    uz=uz[:len(kut)]   # sinov oxirgi bo'lakdan keyin 1,7 s kuzatadi, shu orada boshlangan keyingi bo'lak hisobga olinmaydi
    print('PASS' if uz==kut and r['tugadi'] is True and not bel and not r['xato'] and not kes and max(f)[0]<=.6 and min(f)[0]>=-.11 and not kor and max(o[0] for o in ot)<=1000 else 'FAIL',r['til'],'qism',r['qism'],'| bo‘lak',len(uz),'/',len(kut),'tartib',uz==kut,'| belgi farqi',min(f)[0],'…',max(f),'| tugma holati eng ko‘p kechikishi',hk,'| belgi xato',bel,'| ekranda emas',kor,'| to‘liq sig‘magan',len(tol),'| fayl tugashi',len(en),'kesilgan',kes,'| o‘tish ms',[o[0] for o in ot],'| oxirgi holat',[x['h'] for x in L if 'h' in x][-1],r['xabar'],r['xato'])
