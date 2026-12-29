"""Exact supplementary checks, not a PDE solver. SymPy 1.14."""
import sympy as s

R,z,b=s.symbols("R z b",positive=True)
B=b**2
d=1-B
D=s.sqrt(B*(1+R**2)+z**2)
S=1+B+R**2+z**2+2*D
u=1/s.sqrt(S)
P=1+d*R**2
lap=s.diff(u,R,2)+s.diff(u,R)/R+s.diff(u,z,2)
rhs=B*(3+6/D+3*P/D**2+2*S/D+S*P/D**3)
assert s.simplify((-lap*S**s.Rational(5,2)-rhs)*D**3)==0
assert s.expand((1+D)**2-S+d*R**2)==0
print("cylindrical Poisson and inversion identities OK")
q=s.Rational
h=q(1,1000)
err=q(1,20)
upper=1+3*h+8*h**2+3*h**3
edge=(1-h**2)/((s.sqrt(q(5,4))+h)**3*s.sqrt(q(5,4)))
assert upper<q(1006,1000)
assert edge>q(63,100)
assert q(63,100)-err>(upper+err)/2
assert q(1,8)+upper-1+err<(q(63,100)-err)/2
assert 2*h*q(11,10)/(q(1,2)*q(9,10))<q(1,200)
print("edge",edge.evalf(),"upper",upper,"aspect bound",44*h/9)
for n in range(4):
    for j in range(4):
        k=4+2*n+j
        a=k-n-q(3,2)
        c=4*s.pi*2**(n+q(1,2))*s.gamma(n+q(3,2))*s.gamma(a+1)/((2*n+1)*s.gamma(k+1))
        assert s.simplify(c-(2*s.pi)**q(3,2)*s.factorial2(2*n-1)*s.gamma(a+1)/s.gamma(k+1))==0
print("velocity moment normalizations OK")
