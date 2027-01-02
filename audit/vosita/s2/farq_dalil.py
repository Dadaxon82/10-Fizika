# 2026-12-27 da tuzatilgan umumiy sahifalarning eski va yangi matni (F10-155, 158, 163–165 dalili): s2/dalil/umumiy_farq.json.  python -m s2.farq_dalil
ILDIZ=__import__('os').environ.get('F10_ILDIZ') or __import__('os').path.abspath(__file__+'/../../../..').replace('\\','/')   # loyiha papkasi
VOSITA=__import__('os').path.abspath(__file__+'/../..').replace('\\','/')
import difflib,glob,json,os,re
R=(ILDIZ+'/'); O=[]
def farq(A,B,i0=0,j0=0):
    """o'zgargan oraliqlar: bosh va oxiri bir xil qismlar kesiladi, oradagi noyob umumiy bo'laklar langar"""
    import collections
    i=0
    while i<min(len(A),len(B)) and A[i]==B[i]: i+=1
    q=0
    while q<min(len(A),len(B))-i and A[-1-q]==B[-1-q]: q+=1
    a,b=A[i:len(A)-q],B[i:len(B)-q]
    if not a and not b: return
    ca,cb=collections.Counter(a),collections.Counter(b); pb={x:n for n,x in enumerate(b) if cb[x]==1}; L=[(n,pb[x]) for n,x in enumerate(a) if ca[x]==1 and x in pb and len(x)>12]; z=[]
    for n,m in L:
        if not z or m>z[-1][1]: z.append((n,m))
    if not z: yield ('replace',i0+i,i0+i+len(a),j0+i,j0+i+len(b)); return
    u=v=0
    for n,m in z+[(len(a),len(b))]:
        yield from farq(a[u:n],b[v:m],i0+i+u,j0+i+v); u,v=n+1,m+1
for d in sorted(glob.glob('s2/dalil/*-oldin')):
    if os.path.basename(d) in('izoh-oldin','karta-oldin','parametr-oldin','sahna-oldin','miqyos-oldin'): continue
    for f in sorted(os.listdir(d)):
        y=next((p for p in(R+f,R+'css/'+f,R+'js/'+f) if os.path.exists(p)),None); a=open(f'{d}/{f}',encoding='utf-8',errors='replace').read().replace('\r\n','\n')
        if not y or f.endswith('.js'): print(os.path.basename(d),f,'-'); continue
        b=open(y,encoding='utf-8').read().replace('\r\n','\n'); A,B=re.split(r'(?=<)',a),re.split(r'(?=<)',b); n=0
        for o,i,j,k,l in farq(A,B):
            if o=='equal': continue
            x,z=''.join(A[max(0,i-1):j+1]),''.join(B[max(0,k-1):l+1]); p=0
            while p<min(len(x),len(z)) and x[p]==z[p]: p+=1
            q=0
            while q<min(len(x),len(z))-p and x[-1-q]==z[-1-q]: q+=1
            s=max(0,p-80); O.append({'fayl':y[len(R):],'eski':x[s:len(x)-max(0,q-80)][:1500],'yangi':z[s:len(z)-max(0,q-80)][:1500]}); n+=1
        print(os.path.basename(d),f,n,'joy')
json.dump(O,open('s2/dalil/umumiy_farq.json','w',encoding='utf-8'),ensure_ascii=False,indent=1); print(len(O),'farq',sum(len(o['eski'])+len(o['yangi']) for o in O))
