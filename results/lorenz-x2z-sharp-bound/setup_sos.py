"""Build the SOS program for the Lorenz x^2 z auxiliary-function bound.

S(X,Y,Z) = U - x^2 z - f . grad V, written in scaled coordinates
x = sx*X, y = sy*Y, z = sz*Z (all rational).  V is invariant under
(X,Y) -> (-X,-Y), so S is too and the Gram matrix splits into an
"even" block (monomials with i+j even) and an "odd" block.
"""
import itertools, os
import sympy as sp

X, Y, Z = sp.symbols("X Y Z")
x, y, z = sp.symbols("x y z")
sigma, rho, beta = sp.Integer(10), sp.Integer(28), sp.Rational(8, 3)


# moment to bound: name -> (expression in x,y,z, value at the nonzero equilibria)
MOMENT = os.environ.get("MOMENT", "x2z")
_m = {"x2z": "x**2*z", "xyz": "x*y*z", "xyz2": "x*y*z**2", "z3": "z**3", "z2": "z**2",
      "z": "z", "x2": "x**2", "xy": "x*y"}
PHI = sp.sympify(_m[MOMENT], locals=dict(x=x, y=y, z=z))
UVAL = PHI.subs({x: 6 * sp.sqrt(2), y: 6 * sp.sqrt(2), z: 27})
assert UVAL.is_Integer
TAG = "" if MOMENT == "x2z" else MOMENT + "_"


def fvec(xx, yy, zz):
    return (sigma * (yy - xx), rho * xx - yy - xx * zz, xx * yy - beta * zz)


def monos(maxdeg, parity=None, mindeg=0):
    out = []
    for d in range(mindeg, maxdeg + 1):
        for i in range(d, -1, -1):
            for j in range(d - i, -1, -1):
                k = d - i - j
                if parity is None or (i + j) % 2 == parity:
                    out.append((i, j, k))
    return out


def build(dV, scale=(1, 1, 1), U=None):
    U = UVAL if U is None else U
    sx, sy, sz = [sp.nsimplify(s) for s in scale]
    # Lorenz field in scaled coords: X' = f_x/sx etc.
    fx, fy, fz = fvec(sx * X, sy * Y, sz * Z)
    F = (sp.expand(fx / sx), sp.expand(fy / sy), sp.expand(fz / sz))
    Vmon = monos(dV, parity=0, mindeg=1)
    Lcols = []
    for (i, j, k) in Vmon:
        m = X**i * Y**j * Z**k
        L = sp.expand(F[0] * sp.diff(m, X) + F[1] * sp.diff(m, Y) + F[2] * sp.diff(m, Z))
        Lcols.append(sp.Poly(L, X, Y, Z).as_dict())
    S0 = sp.Poly(sp.Integer(U) - PHI.subs({x: sx * X, y: sy * Y, z: sz * Z}, simultaneous=True), X, Y, Z).as_dict()
    half = dV // 2
    Me = monos(half, parity=0)
    Mo = monos(half, parity=1)
    return dict(F=F, Vmon=Vmon, Lcols=Lcols, S0=S0, Me=Me, Mo=Mo,
                scale=(sx, sy, sz), U=sp.Integer(U))


def kernel_vectors(B):
    """Monomial vectors at the equilibrium (a,a,27) in scaled coords.
    Even block: rational.  Odd block: a * rational; return rational direction."""
    sx, sy, sz = B["scale"]
    a2 = sp.Integer(72)
    Xa2, Ya2 = a2 / sx**2, a2 / sy**2  # X^2, Y^2 at equilibrium
    Zv = sp.Integer(27) / sz
    # X = a/sx, Y = a/sy ; product X^i Y^j with i+j even is rational
    def val(i, j, k, odd):
        # returns X^i Y^j Z^k / (a/sx) if odd else exact
        # X^i Y^j = (a/sx)^i (a/sy)^j
        if not odd:
            return (a2 ** ((i + j) // 2)) / (sx**i * sy**j) * Zv**k
        # divide by (a/sx): a^(i+j-1) / (sx^(i-1) sy^j)
        return (a2 ** ((i + j - 1) // 2)) / (sx ** (i - 1) * sy**j) * Zv**k
    ve = [val(*m, False) for m in B["Me"]]
    vo = [val(*m, True) for m in B["Mo"]]
    return ve, vo
