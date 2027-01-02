# dalil/kontrast.json: gradient fon va bosilgandan keyingi holatlarda matn kontrasti, oldin va keyin.  python -m s2.kontrast_dalil
ILDIZ=__import__('os').environ.get('F10_ILDIZ') or __import__('os').path.abspath(__file__+'/../../../..').replace('\\','/')   # loyiha papkasi
VOSITA=__import__('os').path.abspath(__file__+'/../..').replace('\\','/')
import json,os
J=lambda f:[json.loads(x) for x in open('s2/natija/'+f,encoding='utf-8')]
def yig(f):
    O=J(f); X={}; bor=lambda v:v[8] if len(v)>8 and v[8] is not None else v[0]
    for o in O:
        for k,v in o['x'].items():
            if bor(v)>=v[7]-.005: continue
            z=X.setdefault(f"{k} | {o['rejim']}",{'eng past':99,'rang':v[1],'fon':v[2],'namuna':v[6],'ko‘rinish':0}); z['ko‘rinish']+=1; z['eng past']=min(z['eng past'],bor(v))
    return {'ko‘rinish':len(O),'matn':sum(o['n'] for o in O),'xatoli ko‘rinish':sum(bool(o.get('xato')) for o in O),'yetarsiz':dict(sorted(X.items(),key=lambda z:z[1]['eng past']))}
if __name__=='__main__':
    D={'usul':'WCAG: oddiy matn 4,5:1, yirik matn 3:1. Gradientning har bir rang nuqtasi bilan hisoblanadi, shubhali joy piksel bo‘yicha qayta o‘lchanadi (matn shaffof qilinib, ostidagi fon suratga olinadi). Bosishdan keyin: javob, izoh, maslahat, yechim va 3D paneli holatlari.'}
    for k,f in(('F10-202 oldin (namuna)','kontrast2-oldin.jsonl'),('F10-203 oldin (namuna, bosilgandan keyin)','kontrast2-bos-oldin.jsonl'),('keyin: hamma sahifa','kontrast2-f.jsonl'),('keyin: bosilgandan keyingi holatlar','kontrast2-bos.jsonl')):
        if os.path.exists('s2/natija/'+f): D[k]=yig(f)
    for nm,ff in(('F10-204 oldin: sichqoncha ustida (namuna)','kontrast-hover-oldin.json'),('keyin: sichqoncha ustida (namuna)','kontrast-hover-f.json')):
        H=json.load(open('s2/natija/'+ff,encoding='utf-8')); D[nm]={'ko‘rinish':len(H),'element':sum(o['element'] for o in H),'yetarsiz':{f"{o['f']} {o['rejim']} {z}":v for o in H for z,v in o['x'].items()}}
    json.dump(D,open('s2/dalil/kontrast.json','w',encoding='utf-8'),ensure_ascii=False,indent=1); print({k:(v.get('ko‘rinish'),v.get('matn',v.get('element')),len(v['yetarsiz'])) for k,v in D.items() if k!='usul'})
