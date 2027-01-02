# Eski yozuvni shu matnning yangi (bir xil ovozdagi) o'qilishi bilan solishtirish: to'lqin korrelyatsiyasi va mel-spektr bo'yicha DTW masofasi
ILDIZ=__import__('os').environ.get('F10_ILDIZ') or __import__('os').path.abspath(__file__+'/../../../..').replace('\\','/')   # loyiha papkasi
VOSITA=__import__('os').path.abspath(__file__+'/../..').replace('\\','/')
import numpy as np
FLOOR=1e-2      # eng baland tovushga nisbatan shovqin chegarasi: sokin kadrlardagi kodlash shovqini masofani oshirmasin
def kes(y,sr=16000):
    n=160; m=len(y)//n; e=np.sqrt((y[:m*n].reshape(m,n)**2).mean(1)); k=np.where(e>.01)[0]
    return y[k[0]*n:(k[-1]+1)*n] if len(k) else y
def korr(a,b):
    """eng yaxshi siljishdagi normallashgan korrelyatsiya"""
    n=1<<int(np.ceil(np.log2(len(a)+len(b)))); c=np.fft.irfft(np.fft.rfft(a,n)*np.conj(np.fft.rfft(b,n)),n); return float(abs(c).max()/(np.linalg.norm(a)*np.linalg.norm(b)+1e-9))
def mel(y,sr=16000,nf=40):
    w=400; h=160; y=np.pad(y,(0,w)); F=np.stack([y[i:i+w]*np.hanning(w) for i in range(0,len(y)-w,h)]); S=abs(np.fft.rfft(F,512))**2; f=np.linspace(0,2595*np.log10(1+sr/2/700),nf+2); f=700*(10**(f/2595)-1); b=np.floor(513*f/sr).astype(int); H=np.zeros((nf,257))
    for i in range(nf):
        for j in range(b[i],b[i+1]): H[i,j]=(j-b[i])/max(1,b[i+1]-b[i])
        for j in range(b[i+1],b[i+2]): H[i,j]=(b[i+2]-j)/max(1,b[i+2]-b[i+1])
    E=S@H.T; M=np.log(E+FLOOR*np.percentile(E.sum(1),95)/nf); return M-M.mean(0)
def dtw(A,B):
    """o'rtacha mahalliy masofa va yo'ldagi to'xtashlar: (masofa, A dagi eng uzun qo'shimcha bo'lak s, B dagi eng uzun qo'shimcha bo'lak s)"""
    D=np.sqrt(((A[:,None]-B[None])**2).mean(2)); n,m=D.shape; C=np.full((n+1,m+1),1e9); C[0,0]=0; P=np.zeros((n+1,m+1),np.int8)
    for i in range(1,n+1):
        for j in range(1,m+1):
            a=(C[i-1,j-1],C[i-1,j]+.15,C[i,j-1]+.15); k=int(np.argmin(a)); C[i,j]=a[k]+D[i-1,j-1]; P[i,j]=k
    i,j=n,m; L=0; rA=rB=mA=mB=0
    while i and j:
        L+=1; k=P[i,j]
        if k==0: i-=1; j-=1; rA=rB=0
        elif k==1: i-=1; rA+=1; rB=0; mA=max(mA,rA)
        else: j-=1; rB+=1; rA=0; mB=max(mB,rB)
    return round(float(C[n,m]/L),3),round(mA*.01,2),round(mB*.01,2)
