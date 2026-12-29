"""SymPy checks of identities in PC3940-v1, not a proof of regularity."""
import sympy as s

x,z,y,k=s.symbols("x z y k",positive=True)
a=(k*x-z)/(k-1)
R2=k*((x-a)**2+y**2)
assert s.simplify(a+R2*(x-a)/((x-a)**2+y**2)-z)==0
assert s.simplify(R2*y/((x-a)**2+y**2)-k*y)==0
print("inversion in center-line coordinates OK")
r,w,H,F,m,A,D,P,c,Ric,E=s.symbols("r w H F m A D P c Ric E",positive=True)
l=s.sinh(r)
dl=s.diff(l,r)
tangent=s.simplify(dl**2/l)
assert s.simplify(tangent-l-1/l)==0
trace=s.diff(l,r,2)*(1-w**2)+tangent*(m-1+w**2)
assert s.simplify(trace-m*l-(m-1+w**2)/l)==0
assert s.simplify((H**2/m+trace/l-2*H*w*dl/l).subs({w:1,H:m*dl/l}))==0
print("Hessian and exact sphere check OK")
LF=F**3*(A**2+Ric)
LP=F**2*(A**2*P+E)-P/m
assert s.simplify((LF*D-F*LP-F*(P/m+F**2*(D*Ric-c*A**2-E))).subs(D,P-c))==0
print("shifted support quotient reaction OK")
for n in range(4,8):
    q=n-1
    assert s.expand(A**2+q-s.Rational(6,5)*s.sqrt(q)*A
                    -(A-s.Rational(3,5)*s.sqrt(q))**2)==s.Rational(16,25)*q
print("angle barrier margin for coth(r)<=6/5, n=4..7 OK")
