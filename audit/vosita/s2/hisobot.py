# audit/pages.csv (612), views.csv (2448), audio.csv — sinov natijalaridan yig'iladi; bajarilmagan sinov NOT_RUN bo'lib qoladi.  python -m s2.hisobot <nom>
ILDIZ=__import__('os').environ.get('F10_ILDIZ') or __import__('os').path.abspath(__file__+'/../../../..').replace('\\','/')   # loyiha papkasi
VOSITA=__import__('os').path.abspath(__file__+'/../..').replace('\\','/')
import csv,glob,json,os,re,sys,collections
from s2.ovoz_farq import T
R=(ILDIZ+'/'); A=os.environ.get('F10_AUDIT',R+'audit/'); LL=('uz','ru','en'); TUR=('mavzu','mashq','masala','lab'); PRE={'uz':'','ru':'ru-','en':'en-'}; EK=('390x844','1366x768'); RJ=('light','dark'); RN={'light':'yorug‘','dark':'qorong‘i'}
nq=lambda t:t.replace('-','.')
def yoz(nom,bosh,Q):
    with open(A+nom,'w',encoding='utf-8-sig',newline='') as f: w=csv.writer(f); w.writerow(bosh); w.writerows(Q)
    print(nom,len(Q),'qator',round(os.path.getsize(A+nom)/1e6,2),'MB')
def jl(p):
    o=[]
    for f in sorted(glob.glob('s2/natija/'+p)): o+=[json.loads(x) for x in open(f,encoding='utf-8')]
    return o
def uch(*S):
    """FAIL → BLOCKED → NOT_RUN → PASS; N/A hisobga kirmaydi"""
    S=[s for s in S if s!='N/A']
    for h in('FAIL','BLOCKED','NOT_RUN'):
        if h in S: return h
    return 'PASS' if S else 'NOT_RUN'
H=lambda b:'PASS' if b else 'FAIL'
XS=lambda o:'NOT_RUN' if o is None else H(not o['xato'])      # bitta sinov qatorining holati
def yigma(n):
    D={}
    D['kor']={(o['mavzu'],o['sahifa'],o['til'],o['olcham'],o['rejim']):o for o in jl(f'kor-{n}.jsonl')}
    D['ot']={(o['mavzu'],o['sahifa'],o['til']):o for o in jl(f'tilotish-{n}.jsonl')}
    D['til']={(o['mavzu'],o['sahifa'],o['til']):o for o in jl(f'til-{n}.jsonl')}; D['tilx']=json.load(open(f's2/natija/tilx-{n}.json',encoding='utf-8')) if os.path.exists(f's2/natija/tilx-{n}.json') else None
    D['dars']={}
    for pg in('mavzu','mashq'):
        for f in sorted(glob.glob(f's2/natija/dars-{pg}-{n}-*.json')):
            for z in json.load(open(f,encoding='utf-8'))['Z']: D['dars'][z['mavzu'],pg,z['til']]=z
    D['masq']={(o['mavzu'],o['sahifa'],o['til']):o for pg in('mashq','masala') for o in jl(f'masq-{pg}-{n}.jsonl')}
    D['qov']={(o['mavzu'],o['sahifa'],o['til']):o for o in jl(f'qov-{n}.jsonl')}; D['qt']={(o['mavzu'],o['sahifa'],o['til']):o for o in jl(f'qtugma-{n}.jsonl')}
    D['lab']={(o['t'],o['l']):o for o in jl(f'lab-{n}.jsonl')}
    D['pzb']={(o['mavzu'],o['til']):o for o in jl(f'pauza-bayon-{n}.jsonl')}; D['pzl']={(o['mavzu'],o['til']):o for o in jl(f'pauza-lab-{n}.jsonl')}; D['gl']={(o['mavzu'],o['sahifa'],o['til']):o for o in jl(f'webglsiz-{n}.jsonl')}; D['er']={(o['mavzu'],o['til']):o for o in jl(f'erta-bosish-{n}.jsonl')}; D['su']={(o['mavzu'],o['sahifa'],o['til']):{'xato':o['X']} for o in jl(f'surgich-{n}.jsonl')}
    D['pley']=collections.defaultdict(list); [D['pley'][o['mavzu'],o['til']].append(o) for o in jl(f'pley-{n}.jsonl')]
    D['segm']=collections.defaultdict(list); [D['segm'][o['mavzu'],o['til']].append(o) for o in jl(f'segm-{n}.jsonl')]
    D['sah']=collections.defaultdict(list); [D['sah'][o['mavzu'],o['sahifa'],o['til']].append(o) for l in LL for o in jl(f'sahna-{n}-{l}.jsonl')]
    D['hav']=json.load(open('s2/natija/havola.json',encoding='utf-8')); D['havx']=collections.defaultdict(list); [D['havx'][x[0]].append(x) for x in D['hav']['xato']]
    D['dek']={z['src']:z for z in json.load(open(f's2/natija/dekod-{n}.json',encoding='utf-8'))}
    D['bosh']={(o['mavzu'],o['sahifa'],o['til']):o for o in jl(f'bosh-{n}.jsonl')}; D['demo']={(o['t'],o['l']):o for o in jl(f'demo1x-{n}.jsonl')}
    D['ichma']={(o['mavzu'],o['til']):o['ok'] for o in jl(f'ichma-{n}.jsonl')}
    F=collections.defaultdict(lambda:[0,0])
    for t in T:
        for r in json.load(open(f'fiz/natija/{t}.json',encoding='utf-8')): F[t,r['sahifa']][0]+=1; F[t,r['sahifa']][1]+=r.get('mos') is False
    D['fiz']=F; return D
def shakl_farqi(z):
    """surilgan va yangidan ochilgan sahna farqi: jism, strelka, burchak — xato; faqat kamera masofasi 1 birlikkacha farq qilsa — xato emas (kadr alohida tekshiriladi)"""
    return bool(set(z)-{'kamera'}) or max(map(abs,z.get('kamera',[0])[:6]))>1
def sahna3d():
    """(mavzu, tur) → {tekshiruv: holat}: surgichga moslik, kadr, qatordagi strelkalar (o'zbekcha sahifada o'lchanadi, skript va ma'lumot uch tilda bitta fayl)"""
    from s2.qayta2 import tash
    Z=collections.defaultdict(dict)
    for e in('f','f390'):
        for w in('lab','mashq','masala'):
            for x in jl(f'qayta2-{e}-{w}.jsonl'):
                k=(x['t'],w); K=[{'O':x['O'],'kor':[]}] if 'O' in x else x.get('K',[]); Z[k]['surgich '+e]=H(not x.get('XATO') and not x['log'] and not any(shakl_farqi(z) for c in K for o in c['O'] for z in o['F'])); Z[k]['kadr '+e]=H(not x.get('XATO') and not any(tash(o['nd'],o.get('oq') or c['kor']) for c in K for o in c['O']))
    for e in('q','q390'):
        for x in jl(f'qatoroq-{e}-[123].jsonl'):
            w,t=x['s'].split('-',1); Z[t,w]['qator '+e]=H(not x.get('XATO') and not x['log'] and not any(r['tq'] or r['yoq'] or r['nan'] or (r['so'] and not r['chiq'] and not r['yoy']) for c in x.get('K',[]) for r in c['Q']))
        for x in jl(f'blok-{e}.jsonl'): Z[x['t'],'lab']['namoyish '+e]=H(not x.get('XATO') and not x['log'] and not any(b['tq'] or b['nan'] for b in x.get('B',[])))
    for e,f in(('f','karta11-f.json'),('f390','karta11-f390.json')):
        if os.path.exists('s2/natija/'+f):
            from s2.karta11 import hukm
            for w,b in(('mashq','M'),('masala','P')): Z['1-1',w]['kadr '+e]=H(not any(v for k,v in hukm(f[8:-5]).items() if k[0]==b))
    return Z
def yangi3d(n):
    """{(mavzu,tur,til): {sinov: holat}}: asbob sonlari, chizg‘ich va grafik, kamera kadrlari (uch tilda), harakat yo‘nalishi (o‘zbekchada, skript bitta), sahna yozuvlarining tili, son izohi"""
    Z=collections.defaultdict(dict); o=lambda f:json.load(open('s2/natija/'+f,encoding='utf-8')) if os.path.exists('s2/natija/'+f) else None
    for nom,f in(('asbob',f'asbob-{n}'),('shkala',f'shkala-{n}'),('kamera',f'kamera-sub-{n}'),('kamera390',f'kamera-sub-{n}390'),('harakat',f'yonalish-{n}')):
        J=o(f+'.json')
        if J is None: continue
        X=set(J['xato_sahifa'])
        for x in jl(f+'.jsonl'):
            for l in([x['til']] if 'til' in x else LL): Z[x['mavzu'],x['sahifa'],l][nom]=H('|'.join((x['mavzu'],x['sahifa'],x.get('til','uz'))) not in X)
    E=o(f'ekran-son-{n}.json')
    for l in LL:
        Y=o(f'sahna-til-{n}-{l}.json')
        for t in T:
            for w in('mashq','masala'):
                if Y is not None: Z[t,w,l]['yozuv']=H(f'{t}|{w}' not in Y.get(l,{}).get('sahifa',[]))
                if E is not None: Z[t,w,l]['son izohi']=H(not any(x.startswith(l+' ') and (f'T{t}' in x.replace('_','-') or f' {t} ' in x) and bool(re.search(r'\d[MP]\d\d|\b[MP]\d\d',x)) and ('M' if w=='mashq' else 'P') in re.sub(r'^.*?(T\d_\d)?([MP])\d\d.*$',r'\2',x) for x in E['xato']))
    return Z
def sahna_xato(o):
    """ekran sonida tilga mos vergul/minus chiqqani xato emas (F10-142)"""
    q=[]
    for z in o.get('xato') or []:
        m=re.match(r'surgich \S+ (\S+) (\S+)$',z)
        if m and float(m[1].replace('−','-').replace(',','.'))==float(m[2]): continue
        q.append(z)
    return q+([f"NaN {o['bad'][:2]}"] if o.get('bad') else [])
MUAM=json.load(open('s2/muammo_sahifa.json',encoding='utf-8')) if os.path.exists('s2/muammo_sahifa.json') else {}
def dars_javob(z):
    y=[]
    for o in z['O']:
        if o['maydon']<0: y.append('maydonsiz'); continue
        if o['togri'][0]!='ok' or o['bosh'][0]!='no' or o['xato'][0]!='no' or (o['birliksiz'] and o['birliksiz'][0]!='no') or (o['boshqa'] and o['boshqa'][0]!='no'): y.append(str(o['javob']))
    return y
def dars_test(z): return [q['tid'] for q in z['Q'] if q['togri']!=q['savol'] or q['xatoda_togri'] or not q['qayta'] or q['izoh_korindi']!=q['savol'] or q['harf_farq'] or len(q['variant'])!=1]
def main(n):
    D=yigma(n); S3=sahna3d(); Y3=yangi3d(n); V=[]; P=[]; C=collections.Counter(); nom=json.load(open('s2/nomlar_mavzu.json',encoding='utf-8')) if os.path.exists('s2/nomlar_mavzu.json') else {}
    for t in T:
        for tur in TUR:
            for l in LL:
                k=(t,tur,l); kk=f'{nq(t)}|{tur}|{l}'; f=f'{PRE[l]}{tur}-{t}.html'; bor=os.path.exists(R+f); X=[]; ek={}; kor=[D['kor'].get(k+(e,r)) for e in EK for r in RJ]
                for e in EK:
                    s=[]
                    for r in RJ:
                        o=D['kor'].get(k+(e,r))
                        if o is None: st,kuz,da='NOT_RUN','sinalmadi',''
                        else:
                            x=[y for y in o['x'] if not(k[:2]==('1-1','lab') and y[0]=='mavzu raqami')]; st=H(not x and o.get('http')==200); da=f"natija.zip: kor-{n}.jsonl"; kuz=(f"HTTP {o.get('http')}; matn {o['kontrast']} joyda kontrasti yetarli; formula {o['katex'][0]}, xatosi {o['katex'][1]}; rasm {o['rasm'][0]}, singani {o['rasm'][1]}; boshqaruv {o['tugma']}; eni {o['en'][0]}/{o['en'][1]} px; fokus {o['fokus'][1]}/{o['fokus'][0]}" if not x and 'kontrast' in o else '; '.join(f'{a}: {str(b)[:90]}' for a,b in x)[:300])
                        s.append(st); V.append([kk,e,RN[r],f"Microsoft Edge {o['brauzer']}"+(' (mobil emulyatsiya, sensorli)' if e[0]=='3' else '') if o else '','HTTP 200, til va rang rejimi to‘g‘ri, matn kesilmagan, tugmalar ustma-ust emas, gorizontal siljish yo‘q, formula va rasmlar chizilgan, kontrast ≥ 4,5 (yirik matn 3), fokus ko‘rinadi, konsol va tarmoq xatosi yo‘q',kuz,st,da]); C['korinish',st]+=1
                    ek[e]=uch(*s)
                kb=[o for o in kor if o]; kx=lambda *N:[o for o in kb if any(a in N for a,_ in o['x'])]; to=len(kb)==4
                formula='NOT_RUN' if not to else H(not kx('formula xatosi','xom formula yoki matn')) ; rasm='NOT_RUN' if not to else 'N/A' if all(o.get('rasm',[0])[0]==0 for o in kb) else H(not kx('singan rasm','alt yo‘q','cho‘zilgan rasm'))
                tug0='NOT_RUN' if not to else H(not kx('nomsiz tugma','ustma-ust tugma','24 px dan kichik tugma','fokus ko‘rinmaydi'))
                bo=D['bosh'].get(k); bq='NOT_RUN' if bo is None else H(not bo['xato'] and all('ERR_ABORTED' in x for q in bo['log'].values() for x in q))
                til=uch('NOT_RUN' if not to else H(not kx('til')),'N/A' if l=='uz' else ('NOT_RUN' if k not in D['til'] or D['tilx'] is None else H(not D['til'][k].get('xato') and kk not in D['tilx'])))
                ot=D['ot'].get(k); hav=uch(H(not D['havx'].get(f)),'NOT_RUN' if ot is None else H(not ot['xato'] and len(ot['otish'])==2))
                fz=D['fiz'].get((t,tur),[0,0]); maz=H(not fz[1]); test=javob=audio=tug='NOT_RUN'; da=[]; z3=S3.get((t,tur),{}); kutil=('kadr f','kadr f390','qator q','qator q390') if t=='1-1' else ('surgich f','surgich f390','kadr f','kadr f390','qator q','qator q390') if tur!='lab' else ('surgich f','surgich f390','kadr f','kadr f390','namoyish q','namoyish q390'); s3='N/A' if tur=='mavzu' or (t,tur)==('1-1','lab') else uch(*[z3.get(x,'NOT_RUN') for x in kutil],*[Y3.get(k,{}).get(x,'NOT_RUN') for x in('asbob','kamera','kamera390','harakat')+(('shkala',) if t!='1-1' else ())+(('yozuv','son izohi') if tur!='lab' else ())])
                if tur=='mavzu':
                    z=D['dars'].get(k); pl=D['pley'].get((t,l),[]); sg=D['segm'].get((t,l),[]); man=[v for v in D['dek'].values() if v['tur']=='bayon' and v['src'].startswith(f'ovoz/b/{t}/{l}-')]
                    if z: test=H(not dars_test(z) and not z['log']); javob=H(not dars_javob(z)) if z['O'] else 'N/A'
                    if man: audio=uch(H(not any(v['xato'] for v in man)),'NOT_RUN' if len({o['olcham'] for o in pl})<2 else H(all(q['ok'] for o in pl for q in o['tekshiruv'].values())),'NOT_RUN' if len({o['olcham'] for o in sg})<2 else H(all(not o['xato'] and o['seg']==o['kutilgan']==o['korin']==o['belgi'] for o in sg)),XS(D['pzb'].get((t,l))))
                    tug=uch(tug0,bq,'NOT_RUN' if len(pl)<2 else H(all(q['ok'] for o in pl for q in o['tekshiruv'].values())),'NOT_RUN' if (t,l) not in D['ichma'] else H(D['ichma'][t,l])); da=[f'kor-{n}',f'dars-mavzu-{n}',f'pley-{n}',f'segm-{n}',f'pauza-bayon-{n}',f'dekod-{n}',f'bosh-{n}']
                elif tur in('mashq','masala'):
                    m=D['masq'].get(k); q=D['qov'].get(k); u=D['qt'].get(k); s=D['sah'].get(k,[]); ss=[o for o in s if o['id'] not in('SUDRASH','KONSOL','VAQT')]
                    if m: javob=H(not any(o['xato'] for o in m['out']) and not m['log'] and len(m['out'])>0)
                    if tur=='mashq': z=D['dars'].get(k); test='NOT_RUN' if not z else H(not dars_test(z) and not z['log'])
                    else: test=javob      # masalalardagi «xulosa» va tanlov savollari shu sinovda: to'g'ri, xato va bo'sh javob
                    if q and u: audio=uch(H(not q['xato'] and q['yangradi']==q['jami']),H(not u['xato']),H(not any(v['xato'] for v in D['dek'].values() if v['src'] in(f'ovoz/t/{t}-{l}.mp3',f'ovoz/q/{t}-{l}.mp3',f'ovoz/t/x-{l}.mp3',f'ovoz/q/x-{l}.mp3',f'ovoz/{l}-{tur}.mp3',f'ovoz/{l}-xabar.mp3') and (t=='1-1' or '/' in v['src'][5:]))))
                    sx=[z for o in s for z in sahna_xato(o)]; tug=uch(tug0,bq,'NOT_RUN' if not any(o['id']=='VAQT' for o in s) else H(not sx and all(o.get('och') for o in ss)),javob if m else 'NOT_RUN',XS(D['gl'].get(k)),XS(D['su'].get(k))); da=[f'kor-{n}',f'masq-{tur}-{n}',f'sahna-{n}-{l}',f'qov-{n}',f'qtugma-{n}',f'bosh-{n}',f'webglsiz-{n}',f'surgich-{n}']
                else:
                    b=D['lab'].get((t,l))
                    dm=D['demo'].get((t,l))
                    if b: ok=not b['xato']; test=javob=H(ok); audio=uch(H(ok),'N/A' if not b.get('kech') and not dm else 'NOT_RUN' if not dm else H(not dm['xato']),XS(D['pzl'].get((t,l)))); tug=uch(tug0,bq,H(ok),XS(D['gl'].get(k)),XS(D['er'].get((t,l))))
                    da=[f'kor-{n}',f'lab-{n}',f'pauza-lab-{n}',f'bosh-{n}',f'webglsiz-{n}',f'erta-bosish-{n}']+([f'demo1x-{n}'] if (t,l) in D['demo'] else [])
                S=dict(mavjudlik=H(bor),til=til,mazmun=maz,audio=audio,test=test,tugma=tug,sahna_3d=s3,formula=formula,rasm=rasm,havola=hav,javob=javob,mobil=ek['390x844'],desktop=ek['1366x768']); um=uch(*S.values()); C['sahifa',tur,l,um]+=1; C['umumiy',um]+=1
                izoh=[];
                if s3=='N/A': izoh.append('sahna_3d: laboratoriya sahifasida sinalgan (bu yerda o‘sha sahifa ochiladi)' if tur=='mavzu' else 'sahna_3d: 1.1 laboratoriyasining sahnasi alohida sinovda (lab ustunlari)')
                if S['rasm']=='N/A': izoh.append('rasm: sahifada rasm fayli yo‘q, sahna 3D chiziladi')
                if S['javob']=='N/A': izoh.append('javob: sahifada javob maydoni yo‘q')
                if k[:2]==('1-1','lab'): izoh.append('sarlavhada mavzu raqami yo‘q: tasdiqlangan namunadagi nom, xato emas')
                P.append([kk,nq(t),tur,l,nom.get(kk,''),f,'/10-Fizika/'+f]+list(S.values())+[um,'NOT_RUN',' '.join(MUAM.get(kk,{}).get('t',[])),' '.join(MUAM.get(kk,{}).get('o',[])),'; '.join(izoh),' '.join(da)])
    yoz('pages.csv',['sahifa_kaliti','mavzu_id','sahifa_turi','til','mavzu_nomi','fayl','url','mavjudlik','til_mosligi','mazmun','audio','test','tugma','sahna_3d','formula','rasm','havola','javob','mobil_390x844','desktop_1366x768','umumiy_holat','inson_tinglashi','tuzatilgan_muammolar','ochiq_muammolar','izoh','dalil'],P)
    yoz('views.csv',['sahifa_kaliti','ekran','rang_rejimi','brauzer','kutilgan','kuzatilgan','holat','dalil'],V)
    assert len(P)==612 and len({p[0] for p in P})==612 and len(V)==2448
    print({' '.join(map(str,k)):v for k,v in sorted(C.items()) if k[0]!='sahifa'}); print('PASS / 51:',{f'{l} {u}':C['sahifa',u,l,'PASS'] for l in LL for u in TUR}); return D,P,V,C
if __name__=='__main__': main(sys.argv[1])
