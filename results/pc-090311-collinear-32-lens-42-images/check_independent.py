"""Floating-point image count written directly from the recursion in the statement; independent of search.cpp and verify.py."""
import numpy as np
P1=[(-2.5111,.0643),(.9819,4.1102),(-1.688,.8101)];P2=[(.3743,.1283),(-.2053,.2073)];e=.0463
def G(z):
    d1=[1/(np.conj(z)-x) for x,_ in P1]; z2=z-sum(m*u for (_,m),u in zip(P1,d1)); A=sum(m*u*u for (_,m),u in zip(P1,d1))
    d2=[1/(np.conj(z2)-x) for x,_ in P2]; g=(1+e)*z2-e*z-sum(m*u for (_,m),u in zip(P2,d2)); B=sum(m*u*u for (_,m),u in zip(P2,d2))
    # z2_z=1, z2_zbar=A ; g_z=(1+e)-e+B*conj(A), g_zbar=(1+e)A+B
    return g,1+B*np.conj(A),(1+e)*A+B
rng=np.random.default_rng(1); z=np.concatenate([(rng.uniform(-5,5,300000)+1j*rng.uniform(-4,4,300000)),(rng.uniform(-3,3,300000)+1j*rng.normal(0,.3,300000))])
with np.errstate(all='ignore'):
    for k in range(150):
        g,p,q=G(z); J=abs(p)**2-abs(q)**2; s=(np.conj(p)*g-q*np.conj(g))/J; s=np.where(abs(s)>.5,s/abs(s)*.5,s); z=z-s
    g,p,q=G(z); ok=(abs(g)<1e-10)&(abs(s)<1e-10); z=z[ok]
u=[]
for w in z[np.lexsort((z.imag,z.real))]:
    if all(abs(w-v)>1e-6 for v in u[-40:]) : u.append(w)
u=[w for i,w in enumerate(u) if all(abs(w-v)>1e-6 for v in u[:i])]
J=[abs(G(w)[1])**2-abs(G(w)[2])**2 for w in u]
print('images',len(u),'real',sum(abs(w.imag)<1e-8 for w in u),'min|J|',min(map(abs,J)),'sum sign',sum(np.sign(J)))
