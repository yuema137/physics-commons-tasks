from fractions import Fraction as Q
from math import comb

S = sum(Q(1, m**3) for i in range(-12, 13) for j in range(-12, 13)
        if 0 < (m := i*i+i*j+j*j) <= 36)
assert S + 2*Q(13,12)**6/Q(11,2)**4 - Q(4,9) < 6*Q(21,1000)*Q(362,100)**3
T = Q(61,50)
assert Q(7,10)**2 * (Q(272,100)/13)**13*T**6 < Q(5,100000)**2
assert (Q(272,100)/13)**3*T**3*Q(19*18,13*12) < Q(1,20)

# Coefficients of t^2 and higher in the lower bound for the gap.
def conv(a,b):
    return [sum(x*y for i,x in enumerate(a) for j,y in enumerate(b) if i+j==k)
            for k in range(len(a)+len(b)-1)]

for lo,hi,sign in [(0,1,1),(1,T,-1)]:
    A = [1,0,0,Q(211,10000)]
    B = [sign,-sign,0,Q(148,1000),-Q(21,1000)]
    C = [2,-1,Q(892,1000),-Q(294,1000),Q(21,1000)]
    p = [1,1,Q(1,2),Q(1,6),Q(1,24)]+[0]*5
    for v,offset,scale in [(A,1,1),(B,0,1),(C,1,Q(1,2))]:
        for i,x in enumerate(conv(v,v)):
            p[i+offset] -= scale*x
    assert p[:2]==[0,0]
    p=p[2:]
    n=len(p)-1
    q=[sum(p[j]*comb(j,i)*lo**(j-i)*(hi-lo)**i for j in range(i,n+1))
       for i in range(n+1)]
    beta=[sum(q[i]*Q(comb(k,i),comb(n,i)) for i in range(k+1)) for k in range(n+1)]
    print(lo,hi,min(beta))
    assert min(beta)>Q(3,20)
