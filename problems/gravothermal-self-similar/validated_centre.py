"""Step 3 (pilot of a computer-assisted proof): validated enclosure of the
centre-side shooting map of the LBE (1980) gas model on a compact interval.

Method: plain Moore-type interval Taylor integrator in Arb ball arithmetic
(python-flint): Picard iteration in power series for the Taylor coefficients,
a priori enclosure by Picard inclusion, Lagrange remainder from the
(N+1)-st coefficient computed on the a priori box.  No Lohner / QR
wrapping control.  Parameters (c1, alpha) enter as balls, so the output
encloses the shooting map over the whole parameter box.

What is NOT validated here (flagged in the report):
  * the start at r0 > 0: initial data come from a truncated centre series
    with a heuristic error radius, not from a validated regular-singular-point
    analysis at r = 0;
  * the outer (infinity) side, which is stiff and is not attempted here.
"""
import sys
import time
from flint import arb, arb_series, ctx

PREC = 128
ctx.prec = PREC


def F(x, y, c1, al):
    """RHS of the ODE in x = ln r for y = [lnM, lnP, lnV, l].  Works for arb or
    arb_series arguments.  Written without division (only exp)."""
    lnM, lnP, lnV, l = y
    a = (3 - al) / (3 - al / 2)
    c2 = a * c1
    e_u = 3 * x + lnP - lnV - lnM           # u = exp(e_u)
    u = e_u.exp()
    inv_u = (-e_u).exp()
    w = (lnM - x - lnV).exp()
    r2v = (2 * x + lnV / 2).exp()
    dl = r2v * (c1 - c2 * (w - arb(5) / 2 * l) * inv_u) - l * (1 - w + l / 2)
    return [u, -w, -l, dl]


def series_solution(x0, y0, c1, al, N):
    """Taylor coefficients (orders 0..N) of the solution through (x0, y0)."""
    ctx.cap = N + 1
    T = arb_series([0, 1], prec=PREC)
    X = x0 + T
    ys = [arb_series([c], prec=PREC) for c in y0]
    for _ in range(N + 1):
        f = F(X, ys, c1, al)
        ys = [y0[i] + f[i].integral() for i in range(4)]
    return [s.coeffs() + [arb(0)] * (N + 1 - len(s.coeffs())) for s in ys]


def hull(a, b):
    return a.union(b)


def apriori(x0, h, y0, c1, al, max_iter=30):
    """Box B with  y0 + [0,h] F([x0,x0+h], B) subset of B."""
    H = arb(h / 2, h / 2) if False else arb(0).union(arb(h))
    X = x0 + H
    f0 = F(x0, y0, c1, al)
    B = [y0[i] + H * f0[i] for i in range(4)]
    B = [b + arb(0, 1e-12 + 0.1 * float(abs(b - y0[i]).upper())) for i, b in enumerate(B)]
    for _ in range(max_iter):
        f = F(X, B, c1, al)
        Bn = [y0[i] + H * f[i] for i in range(4)]
        if all(B[i].contains_interior(Bn[i]) if hasattr(B[i], 'contains_interior') else B[i].contains(Bn[i]) for i in range(4)):
            return Bn
        B = [Bn[i] + arb(0, 2 * float(Bn[i].rad()) + 1e-14) for i in range(4)]
    return None


def step(x0, y0, c1, al, h, N):
    B = apriori(x0, h, y0, c1, al)
    if B is None:
        return None
    coef = series_solution(x0, y0, c1, al, N)
    Xbox = x0 + arb(0).union(arb(h))
    # (N+1)-st Taylor coefficient over the a priori box
    cr = series_solution(Xbox, B, c1, al, N + 1)
    hh = arb(h)
    y1 = []
    for i in range(4):
        s = arb(0)
        for k in range(N, -1, -1):
            s = s * hh + coef[i][k]
        s += cr[i][N + 1] * hh ** (N + 1)
        y1.append(s)
    return y1


def centre_start(r0, c1, al, rad):
    """Truncated centre series (orders r^0, r^2) with a heuristic radius."""
    P2 = arb(-1) / 6
    V2 = -c1 / 6
    rho2 = P2 - V2
    r0 = arb(r0)
    M = r0 ** 3 / 3 + rho2 * r0 ** 5 / 5
    y = [M.log(), (1 + P2 * r0 ** 2).log(), (1 + V2 * r0 ** 2).log(), c1 * r0 ** 2 / 3]
    return [v + arb(0, rad) for v in y]


def integrate(r0, rm, c1, al, h=0.05, N=16, rad0=1e-12, verbose=False):
    x = arb(r0).log()
    xm = arb(rm).log()
    y = centre_start(r0, c1, al, rad0)
    n = 0
    while True:
        rem = float((xm - x).mid())
        if rem <= 1e-15:
            break
        hs = min(h, rem)
        y1 = step(x, y, c1, al, hs, N)
        if y1 is None:
            h /= 2
            continue
        x = x + arb(hs)
        y = y1
        n += 1
        if verbose and n % 20 == 0:
            print(f"  x={float(x.mid()):.3f} rad={[float(v.rad()) for v in y]}", flush=True)
    return y, n


if __name__ == "__main__":
    c1m = 1 / 428.877447
    alm = 2.206376490
    for prad in [0.0, 1e-10, 1e-8, 1e-6]:
        c1 = arb(c1m, prad * c1m)
        al = arb(alm, prad)
        t = time.time()
        y, n = integrate(1e-2, 10.0, c1, al, h=0.05, N=16, rad0=1e-13)
        print(f"param rad {prad:.0e}: steps={n} time={time.time()-t:.1f}s")
        for name, v in zip(["lnM", "lnP", "lnV", "l"], y):
            print(f"   {name} = {v.str(12, radius=True)}")
        sys.stdout.flush()
