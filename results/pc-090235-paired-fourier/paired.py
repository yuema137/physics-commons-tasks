"""Exact finite comparisons for the paired Fourier estimate."""
from fractions import Fraction as F

if not __debug__:
    raise RuntimeError("Enable assertions")

def weights(t,r,w):
    c,s=(1-t*t)/(1+t*t),2*t/(1+t*t)
    A,B=F(5,4)-2*s*s,F(3,4)-2*s*s
    assert A>B>0 and (A-B)/(A+B)<=F(3,10)
    def pair(k):
        return F(3,4)/A/(4*k+3),F(3,4)/B/(4*k+5)
    def D(k):
        return sum(pair(k))
    a,b=pair(1)
    assert a<b
    delta=(b-a)/(b+a)
    def first(sign):
        return F(3,4)/B*(c+sign*s)**2+s*s*D(1)*(1+delta**2/r)
    def high(k):
        T=F(3,4*k-1)+sum(F(3,(4*j+1)*(4*k-4*j-1)) for j in range(2,k-1))
        extra=F(3,16)/A/B if k==2 else (1+(r if k==3 else w))*c*c*D(k-2)
        return T+extra+(1+F(9,100)/w)*s*s*D(k)
    return first(-1),first(1),high(2),high(3),high(4)

M=F(679,1000)
lo=F(0)
for t,end in [(106,32),(60,40),(40,43),(30,45),(20,47),(10,49),(0,50)]:
    hi=F(end,100)
    L,U,*h=weights(F(t,1000),F(9,10),F(9,5))
    assert lo<hi and max(h)<=M
    for z in (lo,hi):
        assert max(L*(1-z)+U*z/3,U*z+L*(1-z)/3)<=M
    lo=hi
assert lo==F(1,2) and F('3.14159')**2/(2*M)>F('7.2677')

L,U=F('.857'),F('1.181')
limits=[L,U,L*F('.75'),L*F('.60'),L*F('.48')]
assert all(x<=y for x,y in zip(weights(F('.04'),F('.12'),F('.12')),limits))
P,Q,R,S=map(F,('.461','.204','.303','.077'))
a,b,d=map(F,('.988','.427','.919'))
assert L<F('.926')**2 and U<F('1.087')**2
assert d*F('1.087')<=1 and a*F('1.087')<=2-F('.926') and 4*b*b*U>=L
assert P>=R*b*a
gap=min(2*(P/L-Q),2*P-2*Q+R*d*d-S,2*P-2*Q-S+2*P*R*a*a/(2*P+R))
assert gap>F('.6595')
print("Gaussian > 7.2677; gap >=",gap,"> 0.6595")
