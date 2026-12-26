import numpy as np
# x = tan(t) grid on [0,inf)
t,wt=np.polynomial.legendre.leggauss(4000); 
def integ(f,sc):
    a=(t+1)*np.pi/4; x=sc*np.tan(a); return (wt*np.pi/4*sc/np.cos(a)**2*f(x)).sum()
def psi(z):
    s=0*z
    for _ in range(14): s=s-1/z; z=z+1
    return s+np.log(z)-1/(2*z)-1/(12*z**2)+1/(120*z**4)-1/(252*z**6)
tau,wc,G,T=.1,2.,1.,.05
cases={
 'free, w_c=2, tau=.1 (r>1)':lambda w:1/(1/(1+w/wc)+tau*w),
 'alpha=2, T=0':lambda w:1-G/w*np.log(1+w/G),
 'alpha=2, T=.05':lambda w:1-G/w*(psi(.5+(G+w)/(2*np.pi*T))-psi(.5+G/(2*np.pi*T))),
 'alpha=1/2, T=.05':lambda w:G/w*(psi(.5+(G+w)/(2*np.pi*T))-psi(.5+G/(2*np.pi*T)))}
for n,r in cases.items():
    dens=lambda x:np.real(r(-1j*x+0j)); xs=np.logspace(-3,3,400)
    err=max(abs(2/np.pi*integ(lambda x:w/(w*w+x*x)*dens(x),max(w,1))/r(w+0j).real-1) for w in 2*np.pi*T*np.array([1,2,5,20,200]))
    m=lambda W:(lambda g:(wt/2*dens(g)).sum())((t+1)*W/2)
    q=max(m(W)/(2.5*np.pi*r((2*np.pi*T*np.floor(W/(2*np.pi*T)))+0j).real) for W in 2*np.pi*T*np.linspace(1,40,300))
    print(f"{n:30s} min dens {dens(xs).min():.2e} max r {max(r(xs+0j).real):.3f} rel err of (1) {err:.1e}  max m/[(5pi/2) r] {q:.3f}  m(.32),m(1),m(3) {m(.32):.4f} {m(1):.4f} {m(3):.4f}")
