# checks of estimates in theorem-full.md (dense linear algebra, small sizes)
import numpy as np
pi=np.pi
def Csv(N):
    r=np.arange(N); D=np.ones(N); D[1:]=N/pi*np.sin(pi*r[1:]/N)
    c=-np.log(D); c[0]=1.; return c
def Cs(N):
    c=Csv(N); i=np.arange(N); return c[(i[:,None]-i[None,:])%N]
def gmax(A,B):   # largest |generalised eigenvalue| and signed max of A rel. B>0
    L=np.linalg.cholesky(B); Y=np.linalg.solve(L,A); Z=np.linalg.solve(L,Y.T); Z=(Z+Z.T)/2
    e=np.linalg.eigvalsh(Z); assert np.isfinite(e).all(); return e[0],e[-1]
print("1. least eig of T; max|p-pbar| for T e; max entry of T e")
for b in (4,8,16,32,64,128,256):
    y=np.arange(b//4,3*b//4); d=abs(y[:,None]-y[None,:]); T=np.where(d==0,1+np.log(b),np.log(b/np.maximum(d,1)))
    p=T.mean(1); print(b,round(np.linalg.eigvalsh(T)[0],4),round(abs(p-p.mean()).max(),4),round(p.max(),4))
print("2. one level: (Delta - T) relative to K1, signed extremes; K=cos(2pi x)cos(2pi y)+-")
for b in (4,8,16,32):
    for N1 in (4,8,16):
        if b*N1>512: continue
        y=np.arange(b//4,3*b//4); x=(b*np.arange(N1)[:,None]+y).ravel(); i=x//b; s=((x%b)+.5)/b
        C0=Csv(b*N1)[(x[:,None]-x[None,:])%(b*N1)]+np.log(b); C1=Csv(N1)[(i[:,None]-i[None,:])%N1]
        same=i[:,None]==i[None,:]; dd=abs(x[:,None]-x[None,:])
        T=np.where(same,np.where(dd==0,1+np.log(b),np.log(b/np.maximum(dd,1))),0.)
        K1=np.where(same,1+np.minimum(s[:,None],s[None,:]),0.)
        e=gmax(C0-C1-T,K1)
        g=np.cos(2*pi*x/(b*N1)); h=np.cos(2*pi*i/N1); k=gmax(np.outer(g,g)-np.outer(h,h),K1)
        print(b,N1,np.round(e,3),np.round(k,3))
print("3. sites under f_R, region |s|<=4N/pi: extremes of E(u)-ubar Cs ubar over |u|^2, neutral u")
def fR(s,R):
    t=s/R; t=t-np.round(t); return np.arctan((R/pi)*np.tan(pi*t))/pi
for N in (4,8):
    for la in (16,64):
        for R in (4,2*pi,40,400,10000):
            Np=int(round(R*la)); Reff=Np/la; k=np.arange(-(Np//2)+1,Np//2); s=k/la
            sel=abs(s)<=4*N/pi; k=k[sel]; s=s[sel]
            if len(k)>1800: continue
            x=fR(s,Reff); D=k[:,None]-k[None,:]
            E=np.where(D==0,1.,-np.log(np.maximum(abs(Np/pi*np.sin(pi*D/Np)),1e-300)))
            M=N
            while M*4<=pi*la: M*=4
            c=np.floor(x*M).astype(int)%M; C=Csv(M)[(c[:,None]-c[None,:])%M]
            A=E-C; P=np.eye(len(k))-1./len(k); A=P@A@P if False else np.einsum('ij,jk,kl->il',P,A,P,optimize=False) if len(k)<200 else P.dot(A).dot(P)
            e=np.linalg.eigvalsh((A+A.T)/2); assert np.isfinite(e).all(); print(N,la,round(Reff,2),M,len(k),round(e[0],2),round(e[-1],2))
print("4. alias inequality: sup_k of excess, a=1, M=1")
for al in (.3,.6,.9):
    for Np in (8,64,1024,8192):
        k=2*pi*np.arange(1,Np//2+1)/Np; ck=np.fft.fft(Csv(Np)).real[1:Np//2+1]
        j=np.arange(-2000,2001); w=abs(k[:,None]+2*pi*j[None,:]); inv=(1/(al/2/pi*w+w*w)).sum(1)
        ex=16*al**2*np.sin(k/2)**2*ck**2*inv-8*pi**2*al*ck; print(al,Np,round(ex.max(),2),"min C(k)",round(ck.min(),4))
