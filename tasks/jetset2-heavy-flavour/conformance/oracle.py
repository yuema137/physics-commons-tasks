"""Calibration of SCORING.md, section 7, with 40 digits and another method than scoring.py. No code is shared with it.

For fixed beta the loss is strictly convex in the three offsets, and its minimum g(beta) is convex in beta with derivative dF/dbeta at the best offsets.
So the bounded minimum is at beta = 0.01 if this derivative is >= 0 there, at beta = 100 if it is <= 0 there, and otherwise at its only zero, which is
found by bisection and regula falsi. Slow: for the vectors only."""
import mpmath as mp

mp.mp.dps = 40
KAPPA = mp.mpf(1) / 10 ** 6
LAB = {0: 0, 1: 1, 2: 2, 3: 2, 4: 2, 5: 3}


def features(p):
    q = [max(mp.mpf(float(v)), mp.mpf(2) ** -126) for v in p]
    return [mp.log(q[0] / q[2]), mp.log(q[1] / q[2]), mp.log(q[3] / q[2])]


def probs(x, beta, a):
    z = [beta * x[0] + a[0], beta * x[1] + a[1], mp.mpf(0), beta * x[2] + a[2]]
    m = max(z)
    e = [mp.exp(v - m) for v in z]
    t = sum(e)
    return [v / t for v in e]


def offsets(data, beta, a):
    """Best offsets at fixed beta: damped Newton. Returns them and dF/dbeta."""
    def loss(a):
        return KAPPA / 2 * ((beta - 1) ** 2 + sum(v * v for v in a)) - sum(w * mp.log(probs(x, beta, a)[y]) for x, y, w in data)
    f = loss(a)
    for _ in range(200):
        g, h, db = [KAPPA * v for v in a], KAPPA * mp.eye(3), KAPPA * (beta - 1)
        for x, y, w in data:
            P = probs(x, beta, a)
            q = [P[0], P[1], P[3]]
            t = [y == 0, y == 1, y == 3]
            for i in range(3):
                g[i] += w * (q[i] - t[i])
                db += w * (q[i] - t[i]) * x[i]
                for j in range(3):
                    h[i, j] += w * ((q[i] if i == j else 0) - q[i] * q[j])
        if max(abs(v) for v in g) < mp.mpf(10) ** -25:
            return a, db
        d = mp.lu_solve(h, mp.matrix([-v for v in g]))
        s = mp.mpf(1)
        while True:
            b = [a[i] + s * d[i] for i in range(3)]
            fb = loss(b)
            if fb <= f or -sum(u * v for u, v in zip(g, d)) < mp.mpf(10) ** -30:           # below the rounding of the loss: take the full step
                break
            s /= 2
        a, f = b, fb
    raise ArithmeticError("no convergence")


def constants(data):
    """Goes up from beta = 0.01, where no probability is saturated, in steps of a factor 2, each from the offsets of the step before."""
    lo, top = mp.mpf(0.01), mp.mpf(100)
    a, dl = offsets(data, lo, [mp.mpf(0)] * 3)
    if dl >= 0:
        return [lo] + a
    while True:
        hi = min(2 * lo, top)
        a, dh = offsets(data, hi, a)
        if dh > 0:
            break
        if hi == top:
            return [hi] + a
        lo, dl = hi, dh
    for k in range(400):
        b = (lo + hi) / 2 if k % 3 == 2 else (lo * dh - hi * dl) / (dh - dl)
        a, d = offsets(data, b, a)
        if abs(d) < mp.mpf(10) ** -22 or hi - lo < mp.mpf(10) ** -25:
            return [b] + a
        if d > 0:
            hi, dh = b, d
        else:
            lo, dl = b, d
    raise ArithmeticError("no convergence")


def calibration(jets, rows=(0, 1, 40, 100)):
    """jets: [p, flavour_label, group]. Returns None, or constants of both halves, nll_before, nll_after in the given rows, ece_before, ece_after."""
    J = [(features(p), LAB[f], g) for p, f, g in jets]
    n = [[sum(1 for _, y, g in J if g % 2 == h and y == c) for c in range(4)] for h in (0, 1)]
    if 0 in n[0] + n[1] or any(all(g == k for _, y, g in J if y == c) for c in range(4) for k in {g for _, _, g in J}):
        return None
    th = [constants([(x, y, mp.mpf(1) / (4 * n[h][y])) for x, y, g in J if g % 2 == h]) for h in (0, 1)]
    out = {"constants": th}
    for name in ("before", "after"):
        P = [probs(x, *((mp.mpf(1), [mp.mpf(0)] * 3) if name == "before" else (th[1 - g % 2][0], th[1 - g % 2][1:]))) for x, y, g in J]
        nll = []
        for r in rows:
            s = mp.mpf(0)
            for c in range(4):
                v = [-mp.log(p[y]) for p, (x, y, g) in zip(P, J) if y == c and (r == 0 or g != r - 1)]
                s += sum(v) / len(v)
            nll.append(s / 4)
        ece = mp.mpf(0)
        for k in range(4):
            b = [mp.mpf(0)] * 20
            for p, (x, y, g) in zip(P, J):
                b[min(int(mp.floor(20 * p[k])), 19)] += (p[k] - (y == k)) / (4 * (n[0][y] + n[1][y]))
            ece += sum(abs(v) for v in b)
        out["nll_" + name], out["ece_" + name] = nll, ece / 4
        out["edge_" + name] = min(min(abs(20 * p[k] - i) for i in range(1, 20)) for p in P for k in range(4))        # distance to an inner bin edge
    return out
