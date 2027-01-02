# Commit qilingan nusxani vaqtinchalik papkaga chiqarib, ishchi papka bilan solishtirish: commitga kirmay qolgan yoki farq qiladigan fayl bormi.
#   python -m s2.chiqarish <commit> <papka>      (papka ichida «10-Fizika» yaratiladi)
ILDIZ=__import__('os').environ.get('F10_ILDIZ') or __import__('os').path.abspath(__file__+'/../../../..').replace('\\','/')   # loyiha papkasi
VOSITA=__import__('os').path.abspath(__file__+'/../..').replace('\\','/')
import hashlib,json,os,subprocess,sys,tarfile,time
R=ILDIZ
def main(c,D):
    c=subprocess.run(['git','-C',R,'rev-parse',c],capture_output=True,text=True).stdout.strip()
    t0=time.time(); P=D.rstrip('/')+'/10-Fizika'; assert not os.path.exists(P),P; os.makedirs(P)
    p=subprocess.Popen(['git','-C',R,'-c','core.autocrlf=false','archive','--format=tar',c],stdout=subprocess.PIPE)
    with tarfile.open(fileobj=p.stdout,mode='r|') as z: z.extractall(P,filter='data')
    assert p.wait()==0
    T=[x for x in subprocess.run(['git','-C',R,'-c','core.quotepath=false','ls-tree','-r','-z','--name-only',c],capture_output=True,text=True,encoding='utf-8').stdout.split('\0') if x]
    sha=lambda f:hashlib.sha256(open(f,'rb').read()).hexdigest(); F=[]; yoq=[]
    for f in T:
        if not os.path.exists(R+'/'+f): yoq.append(f); continue
        a,b=P+'/'+f,R+'/'+f
        if os.path.getsize(a)!=os.path.getsize(b) or sha(a)!=sha(b):
            x,y=open(a,'rb').read(),open(b,'rb').read(); F.append([f,'faqat qator oxiri' if x.replace(b'\r\n',b'\n')==y.replace(b'\r\n',b'\n') else 'mazmun'])
    W=[os.path.relpath(os.path.join(d,x),R).replace('\\','/') for d,_,X in os.walk(R) if '.git' not in d.split(os.sep) and 'graphify-out' not in d and '.git' not in os.path.relpath(d,R).split(os.sep)[:1] for x in X]; kirmagan=sorted(set(W)-set(T))
    o={'commit':c,'fayl':len(T),'farqli':F,'papkada yo‘q':yoq,'commitda yo‘q':kirmagan[:40],'s':round(time.time()-t0)}; print(json.dumps(o,ensure_ascii=False)[:1800]); json.dump(o,open('s2/natija/chiqarish.json','w',encoding='utf-8'),ensure_ascii=False)
main(sys.argv[1],sys.argv[2])
