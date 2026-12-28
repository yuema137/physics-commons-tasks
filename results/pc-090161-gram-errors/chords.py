from localize import rows, cost, F
from functools import lru_cache
from math import comb

D=10**11
target=72307000000
scale=10**12
def density(r):
    a=[-target,D,0]
    for nodes,pure in rows:
        for i,t in zip(nodes,pure):
            if (r==i if nodes[0]!=1 else r>=1+14*i and (r-1)%(2*i)==0):
                a=[x+y for x,y in zip(a,t)]
    return a

def deriv(p):
    q=[0]*(len(p)+1)
    for j in range(1,len(p)):
        q[j-1]+=j*p[j]
        q[j+1]-=j*p[j]
    return q

def check(p,K):
    h=deriv(p)
    v=deriv(h)
    n=len(v)-1
    for j,x in enumerate(h):
        v[j]-=x
    for i in range(n+1):
        assert abs(sum(F(v[j]*comb(i,j),comb(n,j)) for j in range(i+1)))<=D*K

for r in range(1,65,2):
    c,d,e=density(r)
    assert min(2*d,2*d+6*e)>0
    assert c+2*d*F(55,100)+3*e*F(55,100)**2>0
    assert c+2*d*F(2,100)+3*e*F(2,100)**2<0
    p=[0,0,c,0,d,0,e]
    check(p,4)
    check(deriv(p),11)

weights=[density(r) for r in range(1,2002,2)]
@lru_cache(16)
def values(a):
    A,B=a.numerator**2,a.denominator**2
    f=g=0
    suffix={}
    for r in reversed(range(1,int(a)+1,2)):
        c,d,e=weights[r//2]
        x,y=A-r*r*B,A+r*r*B
        X,Y=x*x,y*y
        f-=(-scale*X*(c*Y*Y+d*X*Y+e*X*X))//(D*Y**3)
        g-=(-scale*2*x*(Y-X)*(c*Y*Y+2*d*X*Y+3*e*X*X))//(D*y**7)
        suffix[r]=g
    return f,suffix

def verify(a,b,n,depth=0):
    fa,ga=values(a)
    fb,gb=values(b)
    h=scale*(b-a)**2/(8*a*a)
    if max(fa,fb)+4*n*h<=0 and all(
        max(ga[r],gb[r])*h.denominator+11*(n-r//2)*h.numerator<=0
        for r in range(3,2*n,2) if 10*r*b.denominator<9*b.numerator):
        return 1,depth
    assert depth<25,(a,b)
    m=(a+b)/2
    l,u=verify(a,m,n,depth+1)
    k,v=verify(m,b,n,depth+1)
    return l+k,max(u,v)

results=[verify(F(l),F(l+2),(l+1)//2) for l in range(3,2001,2)]
print('leaves, depth',sum(i for i,j in results),max(j for i,j in results))
eps=F(3,100000)
assert -F(13,1000)+eps*(F(43,100)*2001/2+2)<0
assert F(8,10**6)>eps*F(43,200)
assert F(2001,2)*(F(344,100000)-eps)>F(323,100)
bound=F(3,2)*(F(target,D)+max(cost.values()))-1
assert bound<F(84611052,10**9)
print('alpha <=',bound,'< 0.084611052')
