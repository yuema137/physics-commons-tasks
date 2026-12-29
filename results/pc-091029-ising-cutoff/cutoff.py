"""Rational one-sided checks for the explicit Ising cutoff."""
from fractions import Fraction as F
from math import factorial

if not __debug__:
    raise RuntimeError("Enable assertions")

def lower_exp(x):
    term = total = F(1)
    for k in range(1,121):
        term *= F(x)/k
        total += term
    return total

N=4096
assert lower_exp(10)>2*N
assert (4*10+2)**2 < F('.69')*N
assert F('2.71')<lower_exp(1)
assert lower_exp(F('4.4'))+2*F('4.4')**121/factorial(121) < 1/F('.012')
assert 2*F('.012')*F('5.4')**2>F('.697')
assert lower_exp(F('4.47'))>F(N,47)
assert lower_exp(F('8.32'))>N
for a,b,logbound,cap in [('1','1.2','8.14','.05'),('1.2','2','7.63','.073'),
                         ('2','8','6.24','.205'),('8','47','4.47','.687')]:
    a,b,h,c=map(F,(a,b,logbound,cap))
    assert lower_exp(h)>N/b
    assert 2*b*(1+h)**2/N<c
    assert c+(2*c+1)/(lower_exp(a)-1)<F('.695')
assert 4*F('10.32')**2/N<F('.105')
assert 4*F('10.32')**2*64/(N*lower_exp(8))<F('.003')
assert (13*47)**2/lower_exp(47)<F(2,10**15)
assert 3*N/(lower_exp(47)-1)<F(2,10**15)
assert 6*N**3*10**36*F(7,10)**N<1
print("All cutoff comparisons pass.")
