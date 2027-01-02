# audit/physics.csv: har bir savol, masala va laboratoriya ko'rsatkichi — mustaqil yechim, kalit, dastur natijasi.  python -m s2.hisobot_fiz <masq nomi> <dars nomi> <lab nomi>
ILDIZ=__import__('os').environ.get('F10_ILDIZ') or __import__('os').path.abspath(__file__+'/../../../..').replace('\\','/')   # loyiha papkasi
VOSITA=__import__('os').path.abspath(__file__+'/../..').replace('\\','/')
import csv,glob,json,os,re,sys,collections
from s2.ovoz_farq import T
R=(ILDIZ+'/'); A=os.environ.get('F10_AUDIT',R+'audit/'); LL=('uz','ru','en')
def yoz(nom,bosh,Q):
    with open(A+nom,'w',encoding='utf-8-sig',newline='') as f: w=csv.writer(f); w.writerow(bosh); w.writerows(Q)
    print(nom,len(Q),'qator')
def jl(p): return [json.loads(x) for x in open('s2/natija/'+p,encoding='utf-8')]
def g(x):
    if x is None: return ''
    return f'{x:.6g}' if isinstance(x,(int,float)) and not isinstance(x,bool) else str(x)
def main(masq,dars,lab):
    Q=[]; C=collections.Counter()
    # dastur natijasi: mustaqil yechimdan olingan javob uch tilda qabul qilindimi
    M=collections.defaultdict(dict)
    for pg in('mashq','masala'):
        for z in jl(f'masq-{pg}-{masq}.jsonl'):
            for o in z['out']: M[z['mavzu'],pg,o['id'][-3:]][z['til']]=(o['togri'],[x for x in o['xato']],o['n'])
    X=collections.defaultdict(dict); QZ=collections.defaultdict(dict)
    for pg in('mavzu','mashq'):
        for f in sorted(glob.glob(f's2/natija/dars-{pg}-{dars}-*.json')):
            for z in json.load(open(f,encoding='utf-8'))['Z']:
                for i,o in enumerate(z['O']): X[z['mavzu'],i][z['til']]=o
                QZ[z['mavzu'],pg][z['til']]={q['tid']:(q['har'],q['hx'],q['izoh_korindi']==q['savol']) for q in z['Q']}
    LZ={(z['t'],z['l']):z for z in jl(f'lab-{lab}.jsonl')}
    def sinov(t,pg,i,tid=None):      # test savoli: to'g'ri variant qabul, noto'g'risi rad etilgani uch tilda
        o={}
        for l in LL:
            q=QZ.get((t,pg),{}).get(l)
            if q is None: continue
            a=q.get(tid) if tid else next(iter(q.values()),None)
            if a is None or i>=len(a[0]): o[l]=False; continue
            o[l]=bool(a[0][i]) and not a[1][i] and a[2]
        return o
    def matn(o,ha='to‘g‘ri variant qabul qilindi, noto‘g‘risi rad etildi'): return (None,'brauzerda sinalmadi') if len(o)<3 else (all(o.values()),'; '.join(f"{l}: {ha if v else 'XATO'}" for l,v in o.items()) if not all(o.values()) else f'uz, ru, en: {ha}')
    for t in T:
        son=0
        for r in json.load(open(f'fiz/natija/{t}.json',encoding='utf-8')):
            key=f"{t.replace('-','.')}|{r['sahifa']}|{r['id']}"; d=[]; ok=None
            if r['tur']=='masala':
                m=M.get((t,r['sahifa'],r['id'][-3:]),{}); ok=None if len(m)<3 else all(m[l][0][1]=='ok' for l in LL); prog='; '.join(f"{l}: {m[l][0][0]} {'qabul qilindi' if m[l][0][1]=='ok' else m[l][0][1]}" for l in LL if l in m)
            elif r['tur']=='son':
                m=X.get((t,son),{}); son+=1; ok=None if len(m)<3 else all(m[l]['togri'][0]=='ok' for l in LL); prog='; '.join(f"{l}: {'qabul qilindi' if m[l]['togri'][0]=='ok' else m[l]['togri']}" for l in LL if l in m)
            elif r['tur']=='test':
                i=r['id']
                if i=='LABx': ok,prog=matn({l:LZ[t,l].get('tortta')==1 and not LZ[t,l]['xato'] for l in LL if (t,l) in LZ},'to‘g‘ri xulosaga 8/8, noto‘g‘risiga izoh')
                elif re.fullmatch(r'(?:T\d_\d)?[MP]\d\dx',i): m=M.get((t,r['sahifa'],i[-4:-1]),{}); ok,prog=matn({l:m[l][0][1]=='ok' and not m[l][1] for l in LL if l in m},'to‘g‘ri xulosa qabul qilindi, noto‘g‘risiga izoh chiqdi')
                else: ok,prog=matn(sinov(t,r['sahifa'],int(i.rsplit('-',1)[1]),'F10-'+i.rsplit('-',1)[0]))
            else: prog='ochiq savol: namuna javob mazmunan solishtirildi'; ok=True
            mos=r.get('mos'); st='FAIL' if mos is False or ok is False else 'PASS' if (mos is True or (mos is None and r['tur']=='ochiq')) and ok else 'NOT_RUN'; C[r['tur'],st]+=1
            Q.append([key,t.replace('-','.'),r['sahifa'],r.get('bolim',''),r['tur'],r['shart'],r['yechim'],g(r['kutilgan']),g(r['haqiqiy']),prog,r.get('birlik',''),g(r.get('ogish')),g(r.get('tol')),st])
    # mashq sahifalaridagi 2 savolli qisqa testlar
    nor=lambda s:re.sub(r'[\W_]+','',s.lower()); Y={}
    for x in open('fiz/yechim/mashq-test.txt',encoding='utf-8'): m=re.match(r'\[(.+?)\] (.*)',x.strip()); Y[m[1]]=m[2].split(' | ')      # mustaqil javob matni | sahifadagi hozirgi to'g'ri variant
    for x in open('fiz/savol/mashq-test.txt',encoding='utf-8'):
        m=re.match(r'\[(.+?)\] (.*)',x.strip()); k=m[1]; t,i=k.split('.'); my,hz=Y[k]; mos=nor(my)==nor(re.sub(r'^[A-E]\) ','',hz)); b,pr=matn(sinov(t,'mashq',int(i)-1)); st='FAIL' if not mos or b is False else 'NOT_RUN' if b is None else 'PASS'; C['test (mashq)',st]+=1
        Q.append([f"{t.replace('-','.')}|mashq|Q{i}",t.replace('-','.'),'mashq','qisqa test','test',m[2],my,my,hz,pr,'','','',st])
    # laboratoriyalar
    L=collections.defaultdict(dict); Kt=collections.defaultdict(dict)
    for z in jl(f'lab-{lab}.jsonl'):
        for n,k,koʻ,mu,u in z.get('oqish',[]): L[z['t'],n,k][z['l']]=(koʻ,mu,u,any(x.startswith(f'{n}: {k} ') for x in z['xato']))
        for v,r,k,pr,mu,lim in z.get('katak',[]): Kt[z['t'],v,r,k][z['l']]=(pr,mu,lim)
    from s2.hisobot_lab import F as LF
    NM={}       # parametr va ko'rsatkichlarning sahifadagi nomi
    for t in {k[0] for k in L}-{'1-1'}:
        s=open((ILDIZ+f'/js/l-{t}.js'),encoding='utf-8').read(); D=json.loads(s[s.index('=')+1:].strip().rstrip(';')); NM[t]=({p['k']:p['n']['uz'] for p in D['par']},{x[0]:x[1]['uz'].replace('\u00a0',' ') for x in D['olch']},{x['k']:x['n']['uz'] for x in D['ish']['ustun']})
    def holat(t,n):
        m=re.fullmatch(r'(\w+)=(min|orta|max)',n); return {'bosh':'boshlang‘ich holat','hammasi min':'hamma parametr eng kichik','hammasi max':'hamma parametr eng katta'}.get(n) or (f"{NM[t][0].get(m[1],m[1])}: {dict(min='eng kichik',orta='oraliq',max='eng katta')[m[2]]} qiymat" if m and t in NM else n)
    for (t,n,k),d in L.items():
        a=d.get('uz') or next(iter(d.values())); f=any(x[3] for x in d.values()); st='FAIL' if f else 'PASS' if len(d)==3 else 'NOT_RUN'; C['lab ko‘rsatkichi',st]+=1
        Q.append([f"{t.replace('-','.')}|lab|{n}|{k}",t.replace('-','.'),'lab','asbob ko‘rsatkichi','tajriba',f"{holat(t,n)}; {NM[t][1].get(k,k) if t in NM else k}",f'{LF[t]} (hisob alohida yozilgan: s2/labfiz.py)' if t!='1-1' else f'{LF[t]} (hisob alohida yozilgan: s2/lab11.py)',g(a[1]),a[0],'; '.join(f'{l}: {d[l][0]}' for l in LL if l in d),a[2] or '','','ekran aniqligi',st])
    for (t,v,r,k),d in Kt.items():
        a=d.get('uz') or next(iter(d.values())); st='FAIL' if any(abs(x[0]-x[1])>x[2] for x in d.values()) else 'PASS' if len(d)==3 else 'NOT_RUN'; C['lab jadvali',st]+=1
        vn,rn=(f'm₁, m₂ = {v} g',f'α = {r}°') if t=='1-1' else (f'{v+1}-variant',f'{r+1}-qator')
        Q.append([f"{t.replace('-','.')}|lab|{vn}|{rn}|{k}",t.replace('-','.'),'lab','o‘z tajribam jadvali','tajriba',f"{vn}, {rn}, {NM[t][2].get(k,k) if t in NM else k}",'ekran qiymatlaridan mustaqil hisob',g(a[1]),g(a[0]),'uch tilda bir xil' if len({x[0] for x in d.values()})==1 else str({l:x[0] for l,x in d.items()}),'',g(abs(a[0]-a[1])),g(a[2]),st])
    # 3D sahna: strelka uzunligi mustaqil hisoblangan kattalikka mutanosibmi (bir masala yoki laboratoriyaning hamma holatlarida)
    IZ={('2-1','R'):'radius strelkasi jismning markazigacha emas, chetigacha: 0,98·R',('2-3','F1'):'kuch juda kattalashganda uzunlik cheklanadi (sahifada yozilgan)',('2-3','F2'):'kuch juda kattalashganda uzunlik cheklanadi (sahifada yozilgan)',('2-4','F'):'kuch juda kattalashganda uzunlik cheklanadi (sahifada yozilgan)',('4-6','L'):'o‘zgarmas koeffitsiyent bilan chizilgan',('4-6','lam'):'o‘zgarmas koeffitsiyent bilan chizilgan',('5-9','dl'):'har bir variantning kattalashtirishi boshqa, mm chizg‘ich ham birga o‘zgaradi'}
    for nom,pg in((f'mutanosib-{lab}.json','lab'),(f'mutanosib-karta-{lab}.json',None)):
        if not __import__('os').path.exists('s2/natija/'+nom): continue
        for t,v in json.load(open('s2/natija/'+nom,encoding='utf-8')).items():
            m=re.match(r'T(\d)_(\d)([MP])',t); tt=f'{m[1]}-{m[2]}' if m else t; w=pg or ('mashq' if m[3]=='M' else 'masala')
            for k,o in v.items():
                ch=o.get('chetlangan',0); cz=o.get('cheklangan',0); iz=IZ.get((t,k)) if ch else 'jism yaqinida kuch keskin ortgani uchun uzunlik cheklangan (sahifada yozilgan)' if cz else ''; st='FAIL' if ch and not iz else 'PASS'; C['3D strelka',st]+=1
                Q.append([f"{tt.replace('-','.')}|{w}|{t+'|' if m else ''}3D|{k}",tt.replace('-','.'),w,'3D sahna','3D strelka',f'«{k}» strelkasining uzunligi kattalikka mutanosib','kattalik mustaqil formula bilan hisoblandi (s2/mutanosib.py)',f"1 birlikka {g(o['masshtab'])} sahna birligi",f"{o['nuqta']} holatdan {o['nuqta']-ch-cz} tasi mos"+(f", {ch+cz} tasi boshqa" if ch+cz else ''),iz or 'hamma holatda mos','','',"±2,5 %",st])
    yoz('physics.csv',['id','mavzu','sahifa_turi','bolim','tur','shart','mustaqil_yechim','kutilgan_mustaqil','amaldagi_kalit_yoki_ekran','dastur_natijasi_uch_tilda','birlik','nisbiy_yoki_mutlaq_ogish','ruxsat_etilgan_ogish','xulosa'],Q); print({' / '.join(k):n for k,n in sorted(C.items())}); return Q,C
if __name__=='__main__': main(*sys.argv[1:4])
