# Avtomatik transkripsiya bo'yicha har segmentning yakuniy hukmi (odam tinglashi EMAS): s2/natija/tinglov-hukm.json.  python -m s2.tinglov_hukm
ILDIZ=__import__('os').environ.get('F10_ILDIZ') or __import__('os').path.abspath(__file__+'/../../../..').replace('\\','/')   # loyiha papkasi
VOSITA=__import__('os').path.abspath(__file__+'/../..').replace('\\','/')
import collections,glob,json,os
J=lambda f:json.load(open(f,encoding='utf-8')) if os.path.exists(f) else {}
v=lambda x:f'{x:.2f}'.replace('.',',')
def main():
    O={}; C=collections.Counter(); QOL=J('s2/tinglov_qol.json'); UZ={o['k']:o for r in 'bqt' for o in (J(f's2/natija/tinglov-uzun-{r}.json') or [])}
    for nom in('tb','tq','tt'):
        Z=J(f's2/natija/tinglov-{nom}.json'); U2=J(f's2/natija/tinglov-{nom}-uz2.json'); AY=J(f's2/natija/tinglov-{nom}-ayt.json'); AY2=J(f's2/natija/tinglov-{nom}-ayt2.json')
        for l,z in Z.items():
            yk=J(f's2/tr/zich/{nom}-{l}-q.json')
            for k,t,o,e,ek,u,h,m in z['B']:
                s='; qisqa bo‘laklarga bo‘lib oxirigacha eshittirildi: '+v(UZ[k]['umumiy'])+', oxiri '+v(UZ[k]['oxiri']) if k in UZ else ''; w=f'; topilgan so‘zlar {v(u)}' if u is not None else ''; r=f'({v(o)}; eng yaqin boshqasi {v(e)}{w}{s})'; T=U2.get(k)
                if o>e: x=('mos','o‘z matni 1-o‘rinda '+('(yakka eshittirilganda) ' if k in yk else '')+r)
                elif T and any(q[0]>q[1] and q[0]>.08 for q in T.values()): a,q=max(T.items(),key=lambda i:i[1][0]-i[1][1]); x=('mos',f"o‘z matni 1-o‘rinda ({'turk' if a=='tr' else 'ozarbayjon'} tili rejimida {v(q[0])}; eng yaqin boshqasi {v(q[1])}{s})")
                elif k in AY and AY[k][0]>AY[k][1]: x=('mos',f"o‘z matni 1-o‘rinda (formula, son va birliklar so‘z bilan yozilib solishtirilganda {v(AY[k][0])}; eng yaqin boshqasi {v(AY[k][1])})")
                elif any(q[1]>q[2] for q in AY2.get(k,[])): q=max(AY2[k],key=lambda q:q[1]-q[2]); x=('mos',f"o‘z matni 1-o‘rinda (boshqa rejimda qayta eshittirilganda {v(q[1])}; eng yaqin boshqasi {v(q[2])})")
                elif k in QOL: x=('mos',QOL[k]+' '+r)
                elif h<12: x=('qisqa','matn 12 harfdan qisqa, bu usulda aniqlanmadi '+r)
                else: x=('noaniq','aniqlanmadi '+r)
                O[k]=[x[0],x[1]]; C[nom,l,x[0]]+=1
    json.dump(O,open('s2/natija/tinglov-hukm.json','w',encoding='utf-8'),ensure_ascii=False); json.dump([[*k,n] for k,n in sorted(C.items())],open('s2/natija/tinglov-hukm-son.json','w',encoding='utf-8'),ensure_ascii=False); print(len(O),dict(C)); [print('  noaniq',k,x[1]) for k,x in O.items() if x[0]=='noaniq'][:40]
if __name__=='__main__': main()
