# independent: 70-digit Taylor (order 40), adaptive step, unstable manifold of 0; no code shared
from mpmath import mp, mpf, sqrt
mp.dps=70
s,r,b=mpf(10),mpf(28),mpf(8)/3
lam=(-(s+1)+sqrt((s+1)**2+4*s*(r-1)))/2
e=mpf(10)**-25; X=[e,e*(1+lam/s),mpf(0)]     # O(e^2) error is transverse or a time shift
N=40
def co(X):
    x,y,z=[X[0]],[X[1]],[X[2]]
    for n in range(N):
        xz=sum(x[i]*z[n-i] for i in range(n+1)); xy=sum(x[i]*y[n-i] for i in range(n+1))
        x.append(s*(y[n]-x[n])/(n+1)); y.append((r*x[n]-y[n]-xz)/(n+1)); z.append((xy-b*z[n])/(n+1))
    return x,y,z
ev=lambda c,h: mp.polyval(c[::-1],h)
out=[];h=mpf(1)/50
while len(out)<40:
    c=co(X); Y=[ev(q,h) for q in c]
    if X[2]>27>=Y[2]:
        lo,hi=mpf(0),h
        for _ in range(60):
            m=(lo+hi)/2
            if ev(c[2],m)>27: lo=m
            else: hi=m
        out.append('R' if ev(c[0],lo)>ev(c[1],lo) else 'L')
    X=Y
print(''.join(out)); w=''.join(out); print(w[:29]=='R'+'L'*25+'RRL')
