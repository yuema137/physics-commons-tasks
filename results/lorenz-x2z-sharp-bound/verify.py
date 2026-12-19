"""Independent exact verification of the certificate (pure sympy, no SDP code reused).

Checks, in exact rational arithmetic:
  U - phi - f . grad V   (phi = moment, U = its value at the nonzero equilibria)  ==  m_e^T Q_e m_e + m_o^T Q_o m_o
with Q_e = B_e W_e B_e^T, Q_o = B_o W_o B_o^T, where m_e, m_o are monomial vectors in
X = x/sx, Y = y/sy, Z = z/sz, and W_e, W_o are positive definite (exact LDL^T, all pivots > 0).
f = Lorenz field with sigma=10, rho=28, beta=8/3.
Usage: python verify.py certificate_8.json
"""
import sys, json
import sympy as sp

cert = json.load(open(sys.argv[1]))
R = lambda pq: sp.Rational(int(pq[0]), int(pq[1]))
x, y, z = sp.symbols("x y z")
sx, sy, sz = [sp.Rational(s) for s in cert["scale"]]
X, Y, Z = x / sx, y / sy, z / sz

V = sum(R(c) * X**i * Y**j * Z**k for c, (i, j, k) in zip(cert["V_coeffs"], cert["V_monomials"]))
f = (10 * (y - x), 28 * x - y - x * z, x * y - sp.Rational(8, 3) * z)
phi = sp.sympify(cert.get("moment", "x**2*z"), locals=dict(x=x, y=y, z=z))
U = sp.Integer(cert["bound"])
print("moment:", phi, " bound:", U)
S = sp.expand(U - phi - (f[0] * sp.diff(V, x) + f[1] * sp.diff(V, y) + f[2] * sp.diff(V, z)))


def block(name):
    M = cert[f"monomials_{name}"]
    Bm = sp.Matrix([[R(v) for v in r] for r in cert[f"B_{name}"]])
    W = sp.Matrix([[R(v) for v in r] for r in cert[f"W_{name}"]])
    assert W == W.T
    m = sp.Matrix([X**i * Y**j * Z**k for (i, j, k) in M])
    return m, Bm, W


total = 0
for name in ("even", "odd"):
    m, Bm, W = block(name)
    # exact LDL^T positivity: all pivots of Gaussian elimination without pivoting > 0
    A = W.copy()
    n = A.shape[0]
    pivots = []
    for k in range(n):
        d = A[k, k]
        pivots.append(d)
        assert d > 0, f"{name}: non-positive pivot {d} at {k}"
        for i in range(k + 1, n):
            fac = A[i, k] / d
            if fac != 0:
                for j in range(k + 1, n):
                    A[i, j] -= fac * A[k, j]
    print(f"{name}: W is {n}x{n}, positive definite (min pivot ~ {float(min(pivots)):.4g})")
    v = Bm.T * m  # polynomials; S = sum over blocks v^T W v
    total += sp.expand((v.T * W * v)[0, 0])

diff = sp.expand(S - total)
print("S - Gram form == 0 :", diff == 0)
assert diff == 0
# sanity: S vanishes at the nonzero equilibria
for s in (1, -1):
    pt = {x: s * 6 * sp.sqrt(2), y: s * 6 * sp.sqrt(2), z: 27}
    print("S at equilibrium", s, "=", sp.simplify(S.subs(pt)))
print("deg V =", sp.Poly(sp.expand(V), x, y, z).total_degree(), " deg S =", sp.Poly(S, x, y, z).total_degree())
print(f"VERIFIED: {U} - ({phi}) - f.grad V is a sum of squares, so mean({phi}) <= {U} on every trajectory.")
