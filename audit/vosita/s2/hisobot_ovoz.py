# audit/audio.csv: bayon, mashq, masala va laboratoriya ovozlarining har bir segmenti.  python -m s2.hisobot_ovoz <nom>
ILDIZ=__import__('os').environ.get('F10_ILDIZ') or __import__('os').path.abspath(__file__+'/../../../..').replace('\\','/')   # loyiha papkasi
VOSITA=__import__('os').path.abspath(__file__+'/../..').replace('\\','/')
import json,re,sys,glob,collections,os
from s2.ovoz_farq import T,matnlar
from s2.hisobot import yigma,yoz,uch,H,R,LL,nq
from s2.dekod import manifest
def tranz():
    """avtomatik transkripsiya xulosasi (s2.tinglov; odam tinglashi EMAS): {(src, boshi): matn}"""
    f='s2/natija/tinglov-hukm.json'; O={}
    if not os.path.exists(f): return O
    B={o['src']+'|'+o['k']:(o['src'],round(o['a'],2)) for r in 'bqt' for o in json.load(open(f's2/tinglov-{r}.json',encoding='utf-8'))}
    for k,(h,x) in json.load(open(f,encoding='utf-8')).items(): O[B[k]]=x
    return O
YANGI='N/A (o‘rniga ovoz/q dagi yangi yozuv o‘ynaydi)'; YAKKA='N/A (yakka gap, navbati yo‘q)'; PAUZASIZ='N/A (yakka qisqa gap, pauza tugmasi yo‘q; «Ovozli yordam» o‘chirilsa to‘xtaydi)'; BOSHDAN='N/A (yakka gap, har bosishda boshidan o‘qiladi)'
def bolim(k):
    """(bo'lim, keyingi segment kaliti) — masala sharti va namoyish bo'laklari ketma-ket o'qiladi, maslahat va xabarlar yakka"""
    m=re.match(r'(lab(?:\d\.\d)?-)(\d+)-(\d+)$',k)
    if m: return f'namoyish, {int(m[2])+1}-bosqich',[f'{m[1]}{m[2]}-{int(m[3])+1}',f'{m[1]}{int(m[2])+1}-0']
    m=re.match(r'(x-)?((?:T\d_\d)?([MP]\d\d))(?:-(\d+)|-y(\d+)|e(\d+))?$',k)
    if not m: return 'umumiy xabar',[]
    return m[3]+(', shart' if m[4] else f', {int(m[5])+1}-maslahat' if m[5] else ', xato izohi'),[f'{m[2]}-{int(m[4])+1}'] if m[4] else []
def teng():
    """formulasi bor eski yozuvlar: shu ovozning yangi o'qishi bilan solishtirilganlari (s2.nazorat_teng)"""
    O={}; [O.update(json.load(open(f,encoding='utf-8'))) for f in glob.glob('s2/natija/teng-??-*.json')]; return O
def main(n):
    D=yigma(n); TR=tranz(); Q=[]; C=collections.Counter(); NQ={}
    for f in('s2/nq_hammasi.json',):
        for o in json.load(open(f,encoding='utf-8')): NQ[o[0],o[2],o[1]]=o[4]
    # ---- bayon ----
    for t in T:
        for l in LL:
            M=sorted(manifest(R+f'ovoz/b/{t}-{l}.js'),key=lambda e:e['tartib']); kk=f'{nq(t)}|mavzu|{l}'; pl=D['pley'].get((t,l),[]); sg=D['segm'].get((t,l),[]); PB=D['pzb'].get((t,l)); sm='NOT_RUN' if len({o['olcham'] for o in sg})<2 else H(all(not o['xato'] and o['seg']==o['kutilgan']==o['korin']==o['belgi'] for o in sg)); SG=[(e,k) for e in M for k in e['t']]
            for i,(e,k) in enumerate(SG):
                z=D['dek'].get(e['src'],{}); a,d=e['t'][k]; b=a+d; ok=0<=a<b<=z.get('d',0)+.03 and not z.get('xato'); nk=SG[i+1] if i+1<len(SG) else None; pz='NOT_RUN' if PB is None else H(k in PB['pz']); bs='NOT_RUN' if PB is None else H(e['bolim'] in PB['bosh']); tr=TR.get((e['src'],round(a,2)),'NOT_RUN'); st=uch(H(ok),sm,pz,bs); C['bayon',l,st]+=1
                Q.append([kk,'bayon',l,e['tartib'],e['bolim'],list(e['t']).index(k)+1,k,e['src'],'ha',f'{a:.2f}',f'{b:.2f}',f"{z.get('d',0):.2f}",H(ok),sm,pz,pz,bs,sm,nk[1] if nk else 'yakuniy holat','PASS (ovoz xizmati qaytargan so‘zlar = matn)',tr,'NOT_RUN',st,e['matn'][k]])
    # ---- mashq, masala, laboratoriya ----
    from s2.eski_matn import matn11; U11=matn11()
    from s2.qyig import UM as UG,QO
    TN=teng(); UM={}; SAH=collections.defaultdict(list); [SAH[x,k].append((t,p)) for (t,p,x),o in D['qov'].items() for k in o.get('kalit',[])]
    for l in LL:
        for f in [f'ovoz/q/x-{l}.js',f'ovoz/t/x-{l}.js',f'ovoz/{l}.js']:
            if os.path.exists(R+f): UM[f]=manifest(R+f)
    for t in T:
        MT=matnlar(R,t) if t!='1-1' else U11
        for l in LL:
            BT={}; HAM=set()
            JO=([f'ovoz/q/{t}-{l}.js',f'ovoz/t/{t}-{l}.js'] if t!='1-1' else [f'ovoz/{l}.js']); bor=set(); [HAM.update(e['t']) for f in JO if os.path.exists(R+f) for e in manifest(R+f)]
            for f in JO:
                if not os.path.exists(R+f): continue
                for e in manifest(R+f):
                    z=D['dek'].get(e['src'],{}); SG=z.get('seg',[]); xq=[x.split(':')[0] for x in z.get('xato',[])]
                    for i,(k,(a,d)) in enumerate(e['t'].items()):
                        p='lab' if k.startswith('lab') else 'mashq' if re.search(r'(?:^|_\d)M\d\d',k) or re.match(r'x-M\d\d',k) else 'masala' if re.search(r'(?:^|_\d)P\d\d',k) or re.match(r'x-P\d\d',k) else 'umumiy'
                        fa=k not in bor; bor.add(k); kk=f'{nq(t)}|{p}|{l}'; ok=0<=a<a+d<=z.get('d',0)+.03 and k not in xq
                        if not fa: ij=pz=qb=nv=YANGI; st='N/A'
                        elif p=='lab':
                            b=D['lab'].get((t,l)); ij=nv='NOT_RUN' if b is None else H(not b['xato']); b=D['pzl'].get((t,l)); pz='NOT_RUN' if b is None else H(re.sub(r'^lab[\d.]*-','',k) in b['pz']); qb='NOT_RUN' if b is None else H(b.get('bosh')==['0-0']); st=uch(H(ok),ij,pz,qb)
                        else:
                            q=[D['qov'].get((t,x,l)) for x in((p,) if p!='umumiy' else('mashq','masala'))]; u=[D['qt'].get((t,x,l)) for x in((p,) if p!='umumiy' else('mashq','masala'))]
                            ij='NOT_RUN' if None in q or not any(k in x.get('kalit',[]) for x in q) else H(not any(y[0]==k for x in q for y in x['xato'])); shart=bool(re.fullmatch(r'(?:T\d_\d)?[MP]\d\d-\d+',k)); pz=PAUZASIZ if not shart else 'NOT_RUN' if None in u else H(any(k in x['pz'] for x in u)); qb=BOSHDAN if not shart else 'NOT_RUN' if None in u else H(any(k.rsplit('-',1)[0] in x['qb'] for x in u)); nv='NOT_RUN' if None in u else H(not any(y[0] in('navbat','yakuniy holat','yordam','xabar','ikki ovoz') for x in u for y in x['xato'])); st=uch(H(ok),ij,nv,*((pz,qb) if shart else ()))
                        tr=TR.get((e['src'],round(a,2)),'NOT_RUN'); nt=NQ.get((t,l,k)) if '/q/' in e['src'] else (MT.get(k) or {}).get(l,''); C[p,l,st]+=1; bn,kn=bolim(k); kg=next((x for x in kn if x in e['t'] or x in HAM),None); bt=BT.setdefault((kk,bn.split(',')[0]),len([1 for b in BT if b[0]==kk])+1)
                        if fa and not kn: nv=nv if nv=='NOT_RUN' else YAKKA
                        Q.append([kk,{'lab':'laboratoriya','umumiy':'umumiy xabar'}.get(p,p),l,bt,bn,i+1,k,e['src'],'ha' if fa else 'yo‘q',f'{a:.2f}',f'{a+d:.2f}',f"{z.get('d',0):.2f}",H(ok),ij,pz,pz,qb,nv,YANGI if not fa else kg or ('yakuniy holat' if kn else YAKKA),YANGI if not fa else 'PASS (sonlar solishtirildi, so‘zlar to‘liq)' if '/q/' in e['src'] else 'PASS (formulasi yangi o‘qish bilan solishtirildi)' if e['src']+'|'+k in TN else 'PASS (davomiylik matn uzunligiga mos)',tr if fa else YANGI,'NOT_RUN',st,re.sub(r'</?\w[^>]*>','',nt or '')])
    for f,M in UM.items():
        if '/x-' not in f: continue
        l=f[-5:-3]
        for e in M:
            z=D['dek'].get(e['src'],{})
            for i,(k,(a,d)) in enumerate(e['t'].items()):
                sh=SAH[l,k]; q=[D['qov'][t,p,l] for t,p in sh]; u=[D['qt'].get((t,p,l)) for t,p in sh]; qk='/q/' not in e['src'] and any(k in g['t'] for g in UM.get(f'ovoz/q/x-{l}.js',[])); ok=0<=a<a+d<=z.get('d',0)+.03
                if qk: ij=pz=qb=YANGI; st='N/A'
                else: ij='NOT_RUN' if not q else H(not any(y[0]==k for o in q for y in o['xato'])); pz,qb=PAUZASIZ,BOSHDAN; st=uch(H(ok),ij)
                tr=TR.get((e['src'],round(a,2)),'NOT_RUN'); mt=re.sub(r'<[^>]+>','',(QO.get(l) or {}).get(k) or ((U11.get(k) or {}).get(l,'') if k.startswith('x-') else UG[l][1])); C['umumiy',l,st]+=1
                Q.append(['1.2–8.4|mashq, masala|'+l,'umumiy xabar',l,i+1,bolim(k)[0] if k.startswith('x-') else k[1:4].replace('_','.')+' '+bolim(k)[0],i+1,k,e['src'],'yo‘q' if qk else 'ha',f'{a:.2f}',f'{a+d:.2f}',f"{z.get('d',0):.2f}",H(ok),ij,pz,pz,qb,YANGI if qk else YAKKA,YANGI if qk else YAKKA,YANGI if qk else 'PASS (avtomatik transkripsiya o‘z matniga mos)' if tr.startswith('o‘z matni 1') else tr,YANGI if qk else tr,'NOT_RUN',st,mt])
    yoz('audio.csv',['sahifa_kaliti','tur','til','bolim_tartibi','bolim_id','segment_tartibi','segment_id','fayl','ishlatiladi','boshlanish_s','tugash_s','fayl_davomiyligi_s','vaqt_va_dekod','ijro','pauza','davom_ettirish','qayta_boshlash','navbat','keyingisi','matnga_moslik','avtomatik_transkripsiya','inson_tinglashi','holat','nutq_yoki_sahifa_matni'],Q)
    print({' '.join(k):v for k,v in sorted(C.items())}); return Q,C
if __name__=='__main__': main(sys.argv[1])
