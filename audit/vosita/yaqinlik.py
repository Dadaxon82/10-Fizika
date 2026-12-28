# Zaif modelda ham ishlaydigan tekshiruv: har bir bo'lakning transkripsiyasi shu tildagi 117 matn ichida qaysi biriga eng yaqin (harf uchliklari bo'yicha)?
# To'g'ri matn 1-o'rinda chiqsa, o'sha vaqtda aynan o'sha matn o'qilgani tasdiqlanadi. So'z xatosini aniqlamaydi.
import json,glob,re,collections,math,random
SON={'uz':{},'ru':{},'en':{}}
def norm(t):
    t=t.lower().replace('ё','е'); t=re.sub(r"[‘’'`ʻʼ]",'',t)
    for a,b in(('sh','š'),('ch','č'),('ş','š'),('ç','č'),('ı','i'),('ğ','g'),('ö','o'),('ü','u'),('ə','a'),('q','k'),('x','h'),('w','v'),('y','i')): t=t.replace(a,b)
    return re.sub(r'[^\w]+',' ',t)
def tri(t): t=norm(t); return collections.Counter(t[i:i+3] for i in range(len(t)-2))
def cos(a,b,idf):
    s=sum(a[k]*b[k]*idf.get(k,1)**2 for k in a if k in b); n=math.sqrt(sum((v*idf.get(k,1))**2 for k,v in a.items()))*math.sqrt(sum((v*idf.get(k,1))**2 for k,v in b.items())); return s/n if n else 0
Z={}
for l in('uz','ru','en'):
    s=open(__import__('os').path.abspath(__file__+'/../../..').replace('\\','/')+f'/ovoz/b/1-1-{l}.js',encoding='utf-8').read(); i=s.index('.push(')+6; E=json.loads('['+s[i:s.rindex(')')].rstrip().rstrip(',')+']'); REF={k:t for e in E for k,t in e['matn'].items()}
    H={}; [H.update({b['k']:b['eshitildi'] for b in json.load(open(f,encoding='utf-8'))['bolak']}) for f in glob.glob(f'natija/tr/{l}-*.json')]
    T={k:tri(t) for k,t in REF.items()}; df=collections.Counter(g for t in T.values() for g in t); idf={g:math.log(len(T)/v)+.2 for g,v in df.items()}; rk=[]; past=[]
    for k in REF:
        h=tri(H.get(k,'')); q=sorted(((cos(h,T[j],idf),j) for j in T),reverse=True); r=[j for _,j in q].index(k)+1; rk.append(r); 
        if r>1: past.append((k,r,q[0][1],round(q[0][0],2),round(dict((j,x) for x,j in q)[k],2),H.get(k,'')[:70]))
    Z[l]={'bolak':len(REF),'birinchi':sum(r==1 for r in rk),'uchtalik':sum(r<=3 for r in rk),'chetda':past,'orin':dict(zip(REF,rk))}; print(l,'1-o‘rinda',Z[l]['birinchi'],'/',len(REF),'| dastlabki 3 talikda',Z[l]['uchtalik']); [print('    ',x) for x in past[:12]]
json.dump(Z,open('natija/yaqinlik.json','w',encoding='utf-8'),ensure_ascii=False,indent=1)
b=json.load(open('natija/tr/uz-shart.json',encoding='utf-8')); [print(x['k'],'|',x['eshitildi'][:200]) for x in b['bolak']]
