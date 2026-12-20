# Pilot: shear-branch eigenvalue of linearized hard-sphere Boltzmann B_k = L - i k xi_z,
# restricted to azimuthal sector m=1 about k (contains shear mode). Nystrom on (rho,z) grid.
# Units: n=m=kT=1, Maxwellian unit variance, B=|u.omega| on full sphere  (diameter^2 = 2).
import numpy as np, sys, time
from scipy.special import erf
import scipy.linalg as sla
C2=4/np.sqrt(2*np.pi)
def nu(s):
    s=np.maximum(np.asarray(s,float),1e-12)
    return 2*np.pi*(np.sqrt(2/np.pi)*np.exp(-s**2/2)+(s+1/s)*erf(s/np.sqrt(2)))
NU0=4*np.sqrt(2*np.pi)
def grid(Nr,Nz,R,Z):
    # rho: Gauss-Legendre on [0,R] after map rho=R*t^2 (clusters near 0); z: GL on [-Z,Z] with sinh-type clustering near 0
    t,wt=np.polynomial.legendre.leggauss(Nr); t=(t+1)/2; wt=wt/2
    rho=R*t**2; wr=R*2*t*wt
    s,ws=np.polynomial.legendre.leggauss(Nz)  # s in [-1,1]
    a=3.0
    z=Z*np.sinh(a*s)/np.sinh(a); wz=Z*a*np.cosh(a*s)/np.sinh(a)*ws
    RR,ZZ=np.meshgrid(rho,z,indexing='ij'); W=np.outer(wr,wz)*RR
    return RR.ravel(),ZZ.ravel(),W.ravel()
def kernel_m1(r,z,Nphi=128):
    # K^(1)(i,j) = int_0^{2pi} k_sym(xi_i,eta_j(phi)) cos(phi) dphi ; k = k2 - k1
    x,w=np.polynomial.legendre.leggauss(Nphi); x=(x+1)/2; w=w/2
    phi=np.pi*x**2; wphi=np.pi*2*x*w*2   # [0,pi] clustered at 0, times 2 for symmetry
    n=len(r); K=np.zeros((n,n))
    xi2=r**2+z**2
    for i0 in range(0,n,64):
        i1=min(n,i0+64)
        ri=r[i0:i1,None,None]; zi=z[i0:i1,None,None]; x2=xi2[i0:i1,None,None]
        rj=r[None,:,None]; zj=z[None,:,None]; e2=xi2[None,:,None]
        c=np.cos(phi)[None,None,:]
        u2=ri**2+rj**2-2*ri*rj*c+(zi-zj)**2
        u2=np.maximum(u2,1e-14); u=np.sqrt(u2)
        k2=C2*np.exp(-u2/8-(x2-e2)**2/(8*u2))/u
        k1=2*np.pi*(2*np.pi)**-1.5*u*np.exp(-(x2+e2)/4)
        K[i0:i1]=np.einsum('ijp,p->ij',(k2-k1)*c,wphi)
    return K
def build(Nr,Nz,R=7.0,Z=7.0,Nphi=128):
    r,z,W=grid(Nr,Nz,R,Z)
    K=kernel_m1(r,z,Nphi)
    ref=r*np.exp(-(r**2+z**2)/4)       # m=1 collision invariant (transverse momentum)
    # conservative diagonal: enforce (-nu+K) ref = 0 discretely
    Kw=K*W[None,:]
    diag=-(Kw@ref)/ref
    return r,z,W,Kw,diag
if __name__=='__main__':
    Nr,Nz=int(sys.argv[1]),int(sys.argv[2])
    t0=time.time(); r,z,W,Kw,diag=build(Nr,Nz)
    nuv=nu(np.sqrt(r**2+z**2))
    print('build',time.time()-t0,'s; max|diag+nu|/nu =',np.max(np.abs(diag+nuv)/nuv), 'diag at smallest |xi|:',diag[np.argmin(r**2+z**2)],'nu0=',NU0)
    # symmetrize with sqrt(W)
    sW=np.sqrt(W)
    for mode in ['cons','raw']:
        D=diag if mode=='cons' else -nuv
        A=(sW[:,None]*Kw/sW[None,:])  # similarity transform -> symmetric
        L=A+np.diag(D)
        ks=[float(a) for a in sys.argv[3:]] or [0.0]
        for k in ks:
            B=L-1j*k*np.diag(z)
            ev=sla.eigvals(B)
            # shear candidate: largest real part among (near-)real eigenvalues
            real=ev[np.abs(ev.imag)<1e-6*max(1,k)]
            top=np.sort(real.real)[::-1][:3]
            print(mode,'k=%.3f'%k,'top real eigs',np.round(top,5),' -lam/k^2=',(-top[0]/k**2 if k>0 else None))
