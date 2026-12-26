# saturation of the site-to-cell constant under f_R (power iteration), N=4, R=400
import numpy as np
pi=np.pi; N=4; R=400
def fR(s): return np.arctan((R/pi)*np.tan(pi*s/R))/pi
for la in (4,16,64,256,512):
    Np=R*la; K=int(4*N/pi*la); k=np.arange(-K,K+1); s=k/la; M=N
    while M*4<=pi*la: M*=4
    c=np.floor(fR(s)*M).astype(int)%M; n=len(k)
    ev=-np.log(Np/pi*np.sin(pi*np.arange(1,n)/Np)); ker=np.concatenate([ev[::-1],[1.],ev])
    L=2**int(np.ceil(np.log2(3*n))); Fk=np.fft.rfft(np.roll(np.pad(ker,(0,L-len(ker))),-(n-1)))
    D=np.ones(M); D[1:]=M/pi*np.sin(pi*np.arange(1,M)/M); C=-np.log(D); C[0]=1; Fc=np.fft.fft(C)
    def A(u):
        u=u-u.mean(); v=np.fft.irfft(np.fft.rfft(u,L)*Fk,L)[:n]
        ub=np.bincount(c,weights=u,minlength=M); w=v-np.fft.ifft(np.fft.fft(ub)*Fc).real[c]; return w-w.mean()
    rng=np.random.default_rng(1); u=rng.normal(size=n)
    for _ in range(1500): u=A(u)+0*u; u/=np.sqrt((u*u).sum())
    e=(u*A(u)).sum(); assert np.isfinite(e); print(la,M,n,"sites/cell max",np.bincount(c,minlength=M).max(),"largest |eig|",round(e,2),flush=True)
