from flint import fmpz_mpoly_ctx
from math import prod
from itertools import combinations
ctx=fmpz_mpoly_ctx.get(('r','s','u','j'))
r,s,u,j=ctx.gens()
one=r**0
l=r*s*u
x=[l,s*u,u,one]
y=[one,r,r*s,l]
H=sum(y)
S=sum(x)
K=H-2*l*S
# j = -it; reduce mod j^2 = -K/H
def red(p):
    n=p.degrees()[3]//2
    ans=[one*0,one*0]
    for i in range(2*n+2):
        q=ctx.from_dict({(*m[:3],0):v for m,v in p.terms() if m[3]==i})
        ans[i%2]+=q*(-K)**(i//2)*H**(n-i//2)
    return *ans,H**n
def cancel(a,b,h):
    g=a.gcd(b).gcd(h)
    return a/g,b/g,h/g
d=[l*xi+j*yi for xi,yi in zip(x,y)]
C=l*l*(1+j)**2
D=sum(d)
W=[C-z*z for z in d]
F,_,_=red(2*sum(w*w for w in W)-sum(W)**2)
def primitive(p):
    return p/p.term_content()
F=primitive(F)
Z=sum(z*z*w for z,w in zip(d,W))+sum(d[i]*d[k]*(2*W[3-i-k]-sum(W)) for i,k in combinations(range(3),2))
e2=sum(prod(z) for z in combinations(d,2))
e3=sum(prod(z) for z in combinations(d,3))
P=(e2-3*C)*D**2+sum(z*z for z in d)*sum(W)-Z
Br,Bi,Bh=cancel(*red(P*(l*S-j*H)**2))
Br,Bi,Bh=cancel(Br,Bi,Bh*(H-l*S)**4)
Er,Ei,Eh=red(8*(H*prod(d)-l*l*e3)*(l*S-j*H))
Er,Ei,Eh=cancel(Er,Ei,Eh*H*(H-l*S)**2)
a,b,c=S*H-8*l,-Bi/l,-(Er*H/(l*K))
e,f,g,h=K,-K*H,-Br,Ei
a,b,c,e,f,g,h=(a*Bh*Eh,b*H*Eh,c*H*Bh,e*Bh*Eh,f*Bh*Eh,g*H*Eh,h*H*Bh)
div=a.gcd(b).gcd(c).gcd(e).gcd(f).gcd(g).gcd(h)
a,b,c,e,f,g,h=[p/div for p in (a,b,c,e,f,g,h)]
assert e == -H*K*(H-l*S)**3
U=a*a*g-a*c*e-b*(a*f-b*e)
V=a*a*h-c*(a*f-b*e)
R=primitive((a*V**2-b*U*V+c*U**2)/a**2)
for z in (H,H-l*S,K):
    while not R%z:
        R=R/z
import numpy as np
from math import comb
from functools import lru_cache
def transform(v,m,i):
    w=np.moveaxis(v,i,0)
    return np.moveaxis((m@w.reshape(w.shape[0],-1)).reshape(w.shape),0,i)
def bern(p):
    shape=tuple(int(v)+1 for v in p.degrees()[:3])
    z=np.zeros(shape,dtype=object)
    for m,v in p.terms(): z[tuple(map(int,m[:3]))]=int(v)
    for i,n in enumerate(shape):
        m=np.array([[comb(n-1-k,j-k) if j>=k else 0 for k in range(n)] for j in range(n)],dtype=object)
        z=transform(z,m,i)
    return z
@lru_cache(None)
def mats(n):
    m=np.array([[comb(n-1-k,j-k) << (n-1-j) if j>=k else 0 for k in range(n)] for j in range(n)],dtype=object)
    return m,m[::-1,::-1].copy()
def split(z,i):
    return [transform(z,m,i) for m in mats(z.shape[i])]
def pos(z,t=1):
    return np.all(z>0) if t==1 else np.all(z<0)
counts=[0,0,0,0]
def visit(box,level):
    counts[3]=max(counts[3],level)
    k,q,p,w=box
    if pos(k,-1): counts[0]+=1;return
    if pos(q) or pos(q,-1): counts[1]+=1;return
    if pos(p,-1) or pos(w,-1): counts[2]+=1;return
    if level>=20: raise ValueError('depth')
    i=level%3
    for v in zip(*(split(z,i) for z in box)):
        visit(v,level+1)
if __name__=='__main__':
    visit([bern(p) for p in (K,F,R,U)],0)
    print(counts)
