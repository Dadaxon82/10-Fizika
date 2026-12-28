import hashlib,os,sys,json
from concurrent.futures import ThreadPoolExecutor
root,out=sys.argv[1],sys.argv[2]
fs=[]
for d,ds,ff in os.walk(root):
    if '.git' in ds: ds.remove('.git')
    fs+= [os.path.join(d,f) for f in ff]
def h(p):
    m=hashlib.sha256()
    with open(p,'rb') as f:
        for b in iter(lambda:f.read(1<<20),b''): m.update(b)
    return os.path.relpath(p,root).replace('\\','/'),m.hexdigest(),os.path.getsize(p)
with ThreadPoolExecutor(8) as ex: r=sorted(ex.map(h,fs))
json.dump({a:[b,c] for a,b,c in r},open(out,'w',encoding='utf-8'),indent=0)
print(len(r),'fayl',sum(c for _,_,c in r)/1e6,'MB')
