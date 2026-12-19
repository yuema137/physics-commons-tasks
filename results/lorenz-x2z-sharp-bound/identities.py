"""Exact averaging identities for bounded Lorenz trajectories: mean(d/dt g) = 0.
Also writes V of the x^2 z certificate in original coordinates to V_x2z.txt."""
import json, sympy as sp
x, y, z = sp.symbols("x y z")
b = sp.Rational(8, 3)
f = (10 * (y - x), 28 * x - y - x * z, x * y - b * z)
L = lambda g: sp.expand(sum(fi * sp.diff(g, v) for fi, v in zip(f, (x, y, z))))
for g, claim in ((z, x*y - b*z), (x**2 / 2, 10*(x*y - x**2)), (z**2 / 2, x*y*z - b*z**2), (z**3 / 3, x*y*z**2 - b*z**3)):
    assert sp.expand(L(g) - claim) == 0
    print(f"d/dt({g}) = {claim}")
print("=> mean(xy)=b mean(z), mean(x^2)=mean(xy), mean(xyz)=b mean(z^2), mean(xyz^2)=b mean(z^3)")
c = json.load(open("certificate_8.json"))
s = [sp.Rational(t) for t in c["scale"]]
V = sp.expand(sum(sp.Rational(int(p), int(q)) * (x/s[0])**i * (y/s[1])**j * (z/s[2])**k
                  for (p, q), (i, j, k) in zip(c["V_coeffs"], c["V_monomials"])))
open("V_x2z.txt", "w").write(str(V) + "\n")
print("V_x2z.txt: degree", sp.Poly(V, x, y, z).total_degree(), "terms", len(V.args))
