"""Exact-arithmetic building blocks for the certificate of p_c <= 131/200.

Everything here uses Python integers and fractions.Fraction only.
Polynomials in z are lists of Fractions, constant term first.
"""
from fractions import Fraction as Q

# ----------------------------------------------------------------------------
# 1. The K-layer single-vertex process and the table f[h][h'].
# ----------------------------------------------------------------------------

def f_table(pn, pd, K):
    """Exact f[h][h'] for h, h' in 1..K (the value K stands for 'no restriction').

    Single-vertex process: depth a = 0..K; the site reached by a path with b moves of type 1
    and a-b moves of type 2 is 'site b at depth a'.  Site b at depth a has two outgoing bonds,
    to site b (type 2) and site b+1 (type 1) at depth a+1, open independently with probability
    p = pn/pd.  f[h][h'] = probability that no site is occupied at depth K and that no site
    with b >= h or a-b >= h' is occupied at any depth 1 <= a <= K-1.

    Returns (num, den): num[h][h'] integers, common denominator den = (pd^2)^(K(K+3)/2).
    """
    D = pd * pd
    sn = pd - pn
    C = (D, sn * pd, sn * sn)          # numerators of (1-p)^k over D, k = 0, 1, 2
    num = [[None] * (K + 1) for _ in range(K + 1)]
    for h in range(1, K + 1):
        for hp in range(1, K + 1):
            arr = {1: 1}               # depth 0: site 0 occupied; key = mask of occupied sites
            for a in range(K):
                depth = a + 1
                # combined state: after processing target c, bit c holds the new site c;
                # before that, bit c holds old site c-1 and bit c+1 holds old site c.
                z = {x << 1: v for x, v in arr.items()}
                for c in range(a + 2):
                    if depth == K:
                        allowed = False       # only the empty final state is needed
                    else:
                        allowed = (c < h) and (depth - c < hp)
                    out = {}
                    bit = 1 << c
                    for key, val in z.items():
                        npar = ((key >> c) & 1) + ((key >> (c + 1)) & 1)
                        cleared = key & ~bit
                        out[cleared] = out.get(cleared, 0) + val * C[npar]
                        if allowed and npar:
                            k2 = cleared | bit
                            out[k2] = out.get(k2, 0) + val * (D - C[npar])
                    z = out
                # after the last target, bit a+2 still holds old site a+1 = nothing (zero)
                arr = z
            assert set(arr.keys()) <= {0} or K == 0
            num[h][hp] = arr.get(0, 0)
    den = D ** (K * (K + 3) // 2)
    return num, den


def f_table_bruteforce(pn, pd, K, h, hp):
    """Independent slow implementation (explicit enumeration of the next layer for each
    current mask) used only to cross-check f_table for small K."""
    p = Q(pn, pd)
    s = 1 - p
    cur = {1: Q(1)}
    for a in range(K):
        depth = a + 1
        nxt = {}
        for x, mass in cur.items():
            # each target c in 0..a+1 occupied independently w.p. 1 - s^(#parents)
            probs = []
            for c in range(a + 2):
                npar = ((x >> c) & 1) + (((x >> (c - 1)) & 1) if c >= 1 else 0)
                probs.append(1 - s ** npar)
            for y in range(1 << (a + 2)):
                pr = mass
                ok = True
                for c in range(a + 2):
                    if (y >> c) & 1:
                        if depth < K and not (c < h and depth - c < hp):
                            ok = False
                            break
                        pr *= probs[c]
                    else:
                        pr *= 1 - probs[c]
                    if pr == 0:
                        break
                if ok and pr:
                    nxt[y] = nxt.get(y, 0) + pr
        cur = nxt
    return cur.get(0, Q(0))


# ----------------------------------------------------------------------------
# 2. Polynomial helpers (lists of Fractions, constant term first).
# ----------------------------------------------------------------------------

def ptrim(a):
    a = list(a)
    while len(a) > 1 and a[-1] == 0:
        a.pop()
    return a or [Q(0)]

def padd(*ps):
    n = max(len(a) for a in ps)
    out = [Q(0)] * n
    for a in ps:
        for i, c in enumerate(a):
            out[i] += c
    return ptrim(out)

def pscale(c, a):
    return ptrim([c * x for x in a])

def psub(a, b):
    return padd(a, pscale(-1, b))

def pmul(a, b):
    out = [Q(0)] * (len(a) + len(b) - 1)
    for i, x in enumerate(a):
        if x == 0:
            continue
        for j, y in enumerate(b):
            if y:
                out[i + j] += x * y
    return ptrim(out)

def pmono(c, k):
    return [Q(0)] * k + [Q(c)]

def pcoef(a, i):
    return a[i] if 0 <= i < len(a) else Q(0)

def peval(a, x):
    out = Q(0)
    for c in reversed(a):
        out = out * x + c
    return out


# ----------------------------------------------------------------------------
# 3. The 'true' prefix polynomials computed from phi and a_1..a_K.
# ----------------------------------------------------------------------------

def true_polys(p, K, phi, a):
    """phi[h][h'] for h,h' in 1..K (K = infinity), a[1..K] Fractions.
    Returns the polynomials J, Kp, Lam, Lam0, Gam defined in SOLUTION.md, Section 6."""
    s = 1 - p
    m = 1 / (p * p)
    r = phi[K][K]
    L = [None] + [s * a[g] + p * a[g + 1] for g in range(1, K)]
    e = [None] + [a[g] - a[g + 1] for g in range(1, K)]
    J = [Q(0)] + [(phi[K][g] - r) * L[g] for g in range(1, K)]
    Kp = [Q(0)] + [(phi[K][g] - r) * e[g] for g in range(1, K)]
    al, alp, gam = {}, {}, {}
    for x in range(K - 1, 0, -1):
        A = [phi[x][K]]
        Ap = [Q(0)] + [(phi[x][g] - phi[x][K]) * L[g] for g in range(1, K)]
        Gm = [Q(0)] * K
        for g in range(1, K - x):
            Gm[g] -= phi[x][K] * e[g]
        for g in range(K - x, K):
            Gm[g] += (phi[x][g] - phi[x][K]) * e[g]
        for g in range(1, K - x):
            mon = pmono(phi[x][g] * e[g] / m, g)
            A = padd(A, pmul(mon, al[x + g]))
            Ap = padd(Ap, pmul(mon, alp[x + g]))
            Gm = padd(Gm, pmul(mon, gam[x + g]))
        al[x], alp[x], gam[x] = A, Ap, Gm
    Lam, Lam0, Gam0 = [Q(0)], [Q(0)], [Q(0)]
    for x in range(1, K):
        mon = pmono(L[x], x)
        Lam = padd(Lam, pmul(mon, al[x]))
        Lam0 = padd(Lam0, pmul(mon, alp[x]))
        Gam0 = padd(Gam0, pmul(mon, gam[x]))
    Gam = psub(pscale(1 / m, Gam0), [Q(0)] + L[1:])
    return dict(J=ptrim(J), K=ptrim(Kp), Lam=Lam, Lam0=Lam0, Gam=Gam)


# ----------------------------------------------------------------------------
# 4. The quadratic  X U^2 - Y U + Z = 0  from the hatted polynomials.
# ----------------------------------------------------------------------------

def quadratic(p, r, hats):
    """Expand  G (m - r e - K) - (1/m)[Lam (m L - K L + e J) + Lam0 (m - r e - K)]
               - (Gam + L)(r L + J)   =   -X U^2 + Y U - Z
    with L = (p + s z) U - p w,  e = w + (z - 1) U,  G = (p^2 - s^2 z) U - s^2.
    Returns (X, Y, Z)."""
    s = 1 - p
    w = s * s / (p * p)
    m = 1 / (p * p)
    J, Kp, Lam, Lam0, Gam = hats["J"], hats["K"], hats["Lam"], hats["Lam0"], hats["Gam"]
    ZERO = [Q(0)]

    def E(c0=ZERO, c1=ZERO, c2=ZERO):
        return [list(c0), list(c1), list(c2)]

    def emul(A, B):
        out = [ZERO] * 5
        for i in range(3):
            for j in range(3):
                out[i + j] = padd(out[i + j], pmul(A[i], B[j]))
        assert out[3] == ZERO and out[4] == ZERO, "degree in U exceeds 2"
        return out[:3]

    def eadd(*As):
        return [padd(*[A[k] for A in As]) for k in range(3)]

    def esc(c, A):
        return [pscale(c, x) for x in A]

    Ge = E([-s * s], [p * p, -s * s])
    Ee = E([w], [Q(-1), Q(1)])
    Le = E([-p * w], [p, s])
    Pp = lambda poly: E(poly)
    Den = eadd(Pp([m]), esc(-r, Ee), esc(-1, Pp(Kp)))            # m - r e - K
    lhs = emul(Ge, Den)
    t1 = emul(Pp(Lam), eadd(esc(m, Le), esc(-1, emul(Pp(Kp), Le)), emul(Ee, Pp(J))))
    t2 = emul(Pp(Lam0), Den)
    t3 = emul(eadd(Pp(Gam), Le), eadd(esc(r, Le), Pp(J)))
    rhs = eadd(esc(1 / m, eadd(t1, t2)), t3)
    diff = eadd(lhs, esc(-1, rhs))
    return pscale(-1, diff[2]), diff[1], pscale(-1, diff[0])


def solve_U(r, Y, Z, n):
    """First n coefficients U_0..U_{n-1} of the formal solution of r z U^2 - Y U + Z = 0
    (requires Y_0 = 1):  U_k = Z_k + r [U^2]_{k-1} - sum_{i>=1} Y_i U_{k-i}."""
    assert Y[0] == 1
    U = []
    for k in range(n):
        v = pcoef(Z, k)
        if k >= 1:
            v += r * sum(U[i] * U[k - 1 - i] for i in range(k))
            v -= sum(pcoef(Y, i) * U[k - i] for i in range(1, min(k, len(Y) - 1) + 1))
        U.append(v)
    return U


def sqrt_coeffs(P, n):
    """b_1..b_n with sqrt(P) = 1 - sum b_k z^k (requires P_0 = 1):
    2 b_k = sum_{i=1}^{k-1} b_i b_{k-i} - P_k."""
    assert P[0] == 1
    b = [Q(0)]
    for k in range(1, n + 1):
        b.append((sum(b[i] * b[k - i] for i in range(1, k)) - pcoef(P, k)) / 2)
    return b
