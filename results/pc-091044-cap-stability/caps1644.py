from fractions import Fraction as Q
from math import factorial

w = Q(9,50)
a = Q(1,10)
e = sum(Q(1,factorial(i)) for i in range(15)) + Q(2,factorial(15))

def log_lower(x):
    z = (x-1)/(x+1)
    return 2*sum(z**i/i for i in range(1,62,2))

N = 5000
def correction(x):
    z = w*a*(1-x)**2/(w+(1-w)*x)
    return z-z*z/2

# Round each right sum term down, keeping denominators small.
extra = Q(sum(int(correction(Q(i,N))*10**10) for i in range(1,N+1)), N*10**10)
L = w/(1-w)*log_lower(1/w)+extra
bound = sum(L**i/factorial(i) for i in range(10))/(1+w*(e-1+Q(1,9)))
assert bound > Q(11157,10000)
assert (Q(9,8)**3) < (bound*Q(10696,10000))**2
print("Theta >",float(bound))

S = sum(Q(1,m**3) for i in range(-12,13) for j in range(-12,13)
        if 0 < (m := i*i+i*j+j*j) <= 36)
assert S + 2*Q(13,12)**6/Q(11,2)**4 - Q(4,9) < 6*Q(21,1000)*Q(362,100)**3
T = Q(61,50)
assert (Q(272,100)/13)**13 < Q(39,10**6)**2
assert (Q(272,100)/19)**19*T**6 < Q(18,10**9)**2
assert (Q(272,100)/19)**3*T**3*Q(25*24,19*18) < Q(1,100)
for k,M in [(0,40),(1,520),(2,6300)]:
    assert Q(39,10**6)*[1,13,156][k]+Q(18,10**9)*[1,19,342][k]*Q(100,99)<Q(M,10**6)
u,v,d=Q(40,10**6),Q(520,10**6),Q(6300,10**6)
c=Q(21,1000)
E=7*c*c+2*v*(1+7*c*T**3)+v*v*T**6+d*(1+c*T**3+u*T**6)+42*c*T**3*u
assert E+T*(c*c+2*u*(1+c*T**3)+u*u*T**6)<Q(13,1000)
assert Q(1,2)+T/6+T*T/24-(28-2*T)*c*T-Q(13,1000)*T**4>Q(7,100)
print("supercell bounds OK")
