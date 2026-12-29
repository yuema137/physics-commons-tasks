"""Independent projection for the Zhang-Cui 20-cusp example, level one."""
from sympy import I, Poly, prod, resultant, symbols

t, y = symbols("t y", real=True)
z = t-y+I*y
sites = [-20, 1+3*I, 20]
mass = [45, 704, 50]
B = prod(z-p for p in sites).expand()
A = sum(m*prod((z-q)**2 for q in sites if q != p)
        for m, p in zip(mass, sites)).expand()
D = (B*B.conjugate()).expand()**2
U, V = (A*B.conjugate()**2).expand().as_real_imag()
F = (A*A.conjugate()-D).expand()
Fx = F.diff(t)
Fy = F.diff(y)+Fx
P = ((D+U-V)*Fy+(V-D+U)*Fx).expand()
H = Poly(resultant(F, P, y), t)
if H.degree() != 108 or H.gcd(H.diff()).degree() != 0:
    raise ValueError("projection not certified")
roots = sum(m for _, m in H.intervals())
if roots != 26:
    raise ValueError("unexpected real count", roots)
print("degree 108; squarefree; real roots", roots, "cusps", roots-6)
