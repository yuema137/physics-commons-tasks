"""Certificate for PC-090597 (k = 2): rigorous enclosures along the extreme radial orbit.

Everything is computed in Arb ball arithmetic (python-flint). See SOLUTION.md for the mathematics.

Objects (normalisation y(0) = 1, y = E0 - U0, rho0 = C2 y^{7/2}, C2 = 64 sqrt2 pi/105):
  extreme radial orbit (E = E0, L = 0) in orbit time:  r' = w, w' = -m/r^2, m' = cm r^2 w^8,
  cm = 32 pi^2/105  (on this orbit y = w^2/2 and 4 pi rho0 = cm w^7; valid while w >= 0).
  t1 = first zero of w (half period), omega0 = pi/t1, lam = omega0^2, s(t) = sin(omega0 t).
  P = r w, q = r^2, kap2 = cm w^7 + m/r^3,
  chi = s/P, J = P^3 chi_q, J2 = P^5 chi_qq, J3 = r^5 (m/r^3)_q   (derivatives with respect to q):
     J'  = (1/2) P (kap2 - lam) s
     J3' = -(7/2) cm r m w^6
     J2' = (1/2) [ (4 kap2 - lam) P J + ( -(7/2) cm m w^8 + J3 w^3/r^2 ) s ]
Functions to certify on 0 < r < R (alpha, beta fixed rationals):
     Ar = 4 (2 q chi_qq + 3 chi_q) + alpha (kap2 - lam)      > 0
     Br = 4 chi_qq + beta (kap2 - lam)                        >= 0
     Cb = (32 pi^2/15) w^5 [chi + (alpha/7) w^2 + (2 beta/7) q w^2] / Ar   <= 1

Time bookkeeping: the integration variable is tau = t - toff, where toff = t(r0) is the (interval
valued, fixed) orbit time at which r = r0; all tau nodes are exact dyadic numbers.
"""
import sys, time, json
import flint
from flint import arb, arb_series, fmpq, ctx

PREC = 256
ctx.prec = PREC
ctx.cap = 80          # python-flint truncates arb_series at ctx.cap terms; all lengths are checked
PI = arb.pi()
CM = 32 * PI**2 / 105
C2 = 64 * arb(2).sqrt() * PI / 105
ZERO = arb(0)


def hull(a, b):
    return a.union(b)


def need_cap(L):
    assert ctx.cap >= L + 2, "ctx.cap too small"


def co(s, L):
    """first L Taylor coefficients of an arb_series that is known to at least L terms"""
    need_cap(L)
    assert s.prec >= L, "series known to %d < %d terms" % (s.prec, L)
    c = list(s.coeffs())[:L]
    return c + [arb(0)] * (L - len(c))


def ser(c0, tail, L):
    return arb_series([c0] + list(tail), prec=L)


def finite(*xs):
    return all(x.is_finite() for x in xs)


class Orbit:
    def __init__(self, N=24, r0_exp=14, hfrac=1.0 / 12, hmax=1.0 / 16, omega=None, toff=None, verbose=False,
                 nodes=None):
        self.N = N
        self.r0 = arb(2) ** (-r0_exp)
        self.hfrac, self.hmax = hfrac, hmax
        self.omega = omega          # None: pass 1 (r, w, m only)
        self.verbose = verbose
        self.steps = []
        self.nodes_in = nodes
        self._centre()
        if toff is not None:
            # the same real number t(r0); pass 2 reuses the enclosure of pass 1
            assert self.toff.overlaps(toff)
        self._integrate()

    # ------------------------------------------------------------------ centre box
    def _centre(self):
        """0 < r <= r0.  y'' + 2y'/r = -4 pi g(y), g(y) = C2 y^{7/2}, y(0) = 1, y decreasing.
        m(r) = 4 pi int_0^r s^2 g(y(s)) ds <= (4pi/3) g(1) r^3, so y >= 1 - a r^2, a = (2pi/3) g(1).
        g convex increasing: g(y(s)) >= g(1) - g'(1)(1 - y(s)) >= g(1) - D s^2, D = g'(1) a.
        Hence m(r) in (4pi/3) g(1) r^3 - [0, (4pi/5) D r^5],  y(r) in 1 - a r^2 + [0, (pi/5) D r^4],
        m/r^3 in (4pi/3) g(1) - [0, (4pi/5) D r^2].
        Orbit time t(r) = int_0^r ds/sqrt(2 y(s)):  r/sqrt2 <= t(r) <= r/sqrt(2 y(r))."""
        r0 = self.r0
        g1 = C2
        gp1 = arb(7) / 2 * C2
        a = 2 * PI / 3 * g1
        D = gp1 * a
        self.a, self.D = a, D
        y0 = 1 - a * r0**2 + hull(ZERO, PI / 5 * D * r0**4)
        m0 = 4 * PI / 3 * g1 * r0**3 - hull(ZERO, 4 * PI / 5 * D * r0**5)
        assert y0 > 0 and m0 > 0
        self.y_r0, self.m_r0 = y0, m0
        self.w_r0 = (2 * y0).sqrt()
        self.toff = hull(r0 / arb(2).sqrt(), r0 / (2 * y0.lower()).sqrt())
        # ranges over (0, r0]
        self.Yc = hull(1 - a * r0**2, arb(1))
        self.Wc = (2 * self.Yc).sqrt()
        self.MUc = hull(4 * PI / 3 * g1 - 4 * PI / 5 * D * r0**2, 4 * PI / 3 * g1)
        self.Qc = hull(ZERO, r0**2)

    def centre_hulls(self):
        """Enclosures valid for every r in (0, r0] (needs omega).  Returns dict of intervals."""
        om = self.omega
        lam = om * om
        W, MU, Q = self.Wc, self.MUc, self.Qc
        kap2 = CM * W**7 + MU
        Phiq = W * W - MU * Q                      # Phi_q = 2y - (m/r^3) q
        assert Phiq > 0
        # chi = sin(om t)/(r w) = om (t/r) sinc(om t)/w ; t/r in [1/sqrt2, 1/sqrt(2 y(r0))]
        tr = hull(1 / arb(2).sqrt(), 1 / (2 * self.y_r0.lower()).sqrt())
        x = om * self.toff.upper()
        assert x < 1
        sinc = hull(1 - x * x / 6, arb(1))          # 1 - x^2/6 <= sin(x)/x <= 1 for 0 < x
        chi = om * tr * sinc / W
        chiq = (kap2 - lam) * chi / (6 * Phiq)       # weighted mean of this quantity over (0, q]
        rhoq4pi = -arb(7) / 2 * CM * W**5 * MU       # (4 pi rho0)_q
        muq = rhoq4pi / 5                            # weighted mean of (4 pi rho0)_q / 5
        kap2q = rhoq4pi + muq
        chiqq = ((4 * kap2 - lam) * chiq + kap2q * chi) / (10 * Phiq)
        return dict(W=W, MU=MU, Q=Q, kap2=kap2, chi=chi, chiq=chiq, chiqq=chiqq, muq=muq)

    # ------------------------------------------------------------------ series
    def series_rwm(self, r0, w0, m0, L):
        need_cap(L)
        R, W, M = ser(r0, [], L), ser(w0, [], L), ser(m0, [], L)
        for _ in range(L):
            W2 = W * W
            W4 = W2 * W2
            R2 = R * R
            dW = -(M * R2.inv())
            dM = CM * R2 * (W4 * W4)
            Rn = ser(r0, co(W.integral(), L)[1:L], L)
            Wn = ser(w0, co(dW.integral(), L)[1:L], L)
            Mn = ser(m0, co(dM.integral(), L)[1:L], L)
            R, W, M = Rn, Wn, Mn
        return R, W, M

    def series_quad(self, R, W, M, tau, J0, J20, J30, L):
        """Taylor series (length L) of J, J2, J3 at base time tau (arb, point or interval) from the
        series of r, w, m at the same base time and base values J0, J20, J30."""
        om = self.omega
        lam = om * om
        S = arb_series([om * (tau + self.toff), om], prec=L).sin()
        P = R * W
        W2 = W * W
        W3 = W2 * W
        W6 = W3 * W3
        R2 = R * R
        Rinv2 = R2.inv()
        kap2 = CM * (W6 * W) + M * (R2 * R).inv()
        gJ = P * (kap2 - lam) * S / 2
        gJ3 = -(arb(7) / 2) * CM * R * M * W6
        J = ser(J0, co(gJ.integral(), L)[1:L], L)
        J3 = ser(J30, co(gJ3.integral(), L)[1:L], L)
        gJ2 = ((4 * kap2 - lam) * P * J + (-(arb(7) / 2) * CM * M * (W6 * W2) + J3 * W3 * Rinv2) * S) / 2
        J2 = ser(J20, co(gJ2.integral(), L)[1:L], L)
        return J, J2, J3

    @staticmethod
    def rhs_rwm(r, w, m):
        return w, -m / (r * r), CM * r * r * w**8

    def _apriori(self, X0, Xp, h):
        """Box B with X0 + [0,h] f(B) inside int(B) (Picard-Lindelof) for the (r, w, m) system."""
        tint = hull(ZERO, h)
        B = [hull(a, b) for a, b in zip(X0, Xp)]
        B = [b + arb(0, 1) * (b.rad() + abs(b).upper() * arb("1e-40") + abs(xp - x0).upper() * arb("0.25"))
             for b, x0, xp in zip(B, X0, Xp)]
        for _ in range(40):
            if not (B[0] > 0):
                return None
            f = self.rhs_rwm(*B)
            Nw = [x0 + tint * fi for x0, fi in zip(X0, f)]
            if not finite(*Nw):
                return None
            if all(b.contains_interior(n) for b, n in zip(B, Nw)):
                return B
            B = [hull(b, n) + arb(0, 1) * b.rad() * arb("0.5") for b, n in zip(B, Nw)]
        return None

    def _step(self, tau, X0, Q0, h):
        """One validated Taylor step.  X0 = (r, w, m) boxes at tau, Q0 = (J, J2, J3) boxes or None."""
        N = self.N
        R, W, M = self.series_rwm(X0[0], X0[1], X0[2], N)
        pc = [co(R, N), co(W, N), co(M, N)]
        Xp = [sum(p[j] * h**j for j in range(N)) for p in pc]
        B = self._apriori(X0, Xp, h)
        if B is None:
            return None
        tint = tau + hull(ZERO, h)
        RI, WI, MI = self.series_rwm(B[0], B[1], B[2], N + 1)
        rem = [co(RI, N + 1)[N], co(WI, N + 1)[N], co(MI, N + 1)[N]]
        hN = h**N
        X1 = [xp + a * hN for xp, a in zip(Xp, rem)]
        if not finite(*X1):
            return None
        st = dict(tau=tau, h=h, pc=pc, rem=rem, B=B, X1=X1)
        if Q0 is not None:
            J, J2, J3 = self.series_quad(R, W, M, tau, Q0[0], Q0[1], Q0[2], N)
            qc = [co(J, N), co(J2, N), co(J3, N)]
            # remainders: J and J3 are quadratures of functions of (r,w,m,t); their N-th coefficient
            # at an intermediate time does not depend on the base value.  J2 needs ranges of J, J3.
            Jd, _, J3d = self.series_quad(RI, WI, MI, tint, ZERO, ZERO, ZERO, N + 1)
            remJ, remJ3 = co(Jd, N + 1)[N], co(J3d, N + 1)[N]
            xs = hull(ZERO, h)
            BJ = sum(qc[0][j] * xs**j for j in range(N)) + remJ * xs**N
            BJ3 = sum(qc[2][j] * xs**j for j in range(N)) + remJ3 * xs**N
            _, J2d, _ = self.series_quad(RI, WI, MI, tint, BJ, ZERO, BJ3, N + 1)
            remJ2 = co(J2d, N + 1)[N]
            qrem = [remJ, remJ2, remJ3]
            Q1 = [sum(p[j] * h**j for j in range(N)) + a * hN for p, a in zip(qc, qrem)]
            if not finite(*Q1):
                return None
            st.update(qc=qc, qrem=qrem, Q1=Q1)
        return st

    def _integrate(self):
        N = self.N
        tau = arb(0)
        X = [self.r0, self.w_r0, self.m_r0]
        Q = None
        if self.omega is not None:
            ch = self.centre_hulls()
            P0 = self.r0 * self.w_r0
            Q = [P0**3 * ch["chiq"], P0**5 * ch["chiqq"], self.r0**5 * ch["muq"]]
        k = 0
        while True:
            if self.nodes_in is not None:
                if k >= len(self.nodes_in):
                    break
                h = self.nodes_in[k]
            else:
                tphys = float((tau + self.toff).mid())
                h = arb(min(self.hmax, self.hfrac * tphys))     # exact double
            while True:
                st = self._step(tau, X, Q, h)
                ok = st is not None
                if ok and self.nodes_in is None:
                    # step-size heuristic of pass 1 only (rigour does not depend on it)
                    hN = h**N
                    for a, x in zip(st["rem"], st["X1"]):
                        if not (abs(a * hN).upper() < arb("1e-30") * (abs(x).upper() + arb("1e-3"))):
                            ok = False
                if ok:
                    break
                assert self.nodes_in is None, "pass-2 step rejected on the pass-1 grid"
                h = arb(float(h.mid()) / 2)
                assert float(h.mid()) > 1e-12
            self.steps.append(st)
            k += 1
            tau = tau + h
            X = st["X1"]
            if Q is not None:
                Q = st["Q1"]
            if self.verbose and k % 20 == 0:
                print("  step %d tau=%.6f r=%.6f w=%.6f wid(r)=%.1e" % (k, float(tau.mid()), float(X[0].mid()),
                                                                       float(X[1].mid()), float(X[0].rad())))
            if self.nodes_in is None and X[1] < 0:
                break
        assert self.steps[-1]["X1"][1] < 0, "apocentre not crossed"

    # ------------------------------------------------------------------ Taylor-model evaluation
    def eval_poly(self, coeffs, rem, x):
        """Taylor model value at x (arb point or interval inside [0, h])."""
        N = self.N
        v = arb(0)
        for j in range(N - 1, -1, -1):
            v = v * x + coeffs[j]
        return v + rem * x**N

    def eval_range(self, coeffs, rem, a, b):
        """Range enclosure over [a, b] by the mean value form (for the polynomial part)."""
        N = self.N
        c = (a + b) / 2
        X = hull(a, b)
        v = arb(0)
        d = arb(0)
        for j in range(N - 1, -1, -1):
            v = v * c + coeffs[j]
        for j in range(N - 1, 0, -1):
            d = d * X + j * coeffs[j]
        return v + d * (X - c) + rem * X**N

    def state_at(self, st, x):
        vals = [self.eval_poly(p, a, x) for p, a in zip(st["pc"], st["rem"])]
        if "qc" in st:
            vals += [self.eval_poly(p, a, x) for p, a in zip(st["qc"], st["qrem"])]
        return vals

    def state_range(self, st, a, b):
        vals = [self.eval_range(p, r_, a, b) for p, r_ in zip(st["pc"], st["rem"])]
        if "qc" in st:
            vals += [self.eval_range(p, r_, a, b) for p, r_ in zip(st["qc"], st["qrem"])]
        return vals

    # ------------------------------------------------------------------ apocentre
    def apocentre(self):
        """Enclosure of tau1 (first zero of w).  w' = -m/r^2 < 0, so the zero in the last step is
        unique; w > 0 before (checked step by step via the boxes)."""
        for st in self.steps[:-1]:
            # r, m > 0 on the step, so w' = -m/r^2 < 0 there: w >= w(end of step) > 0
            assert st["B"][0] > 0 and st["B"][2] > 0
            assert st["X1"][1] > 0, "w not certified positive at the end of an earlier step"
        st = self.steps[-1]
        assert st["B"][0] > 0 and st["B"][2] > 0          # r, m > 0 on the last step => w' < 0
        h = float(st["h"].mid())
        assert st["h"].is_exact() and st["h"] == arb(h)     # the step length is an exact double
        lo, hi = 0.0, h
        wf = lambda x: self.eval_poly(st["pc"][1], st["rem"][1], arb(x))
        assert wf(lo) > 0 and wf(hi) < 0
        for _ in range(200):
            mid = 0.5 * (lo + hi)
            v = wf(mid)
            if v > 0:
                lo = mid
            elif v < 0:
                hi = mid
            else:
                break
        # push the two ends outward until the signs are certain
        a, b = lo, hi
        for _ in range(200):
            if wf(a) > 0:
                break
            a = a - (hi - lo + 1e-300) * 2
        for _ in range(200):
            if wf(b) < 0:
                break
            b = b + (hi - lo + 1e-300) * 2
        assert wf(a) > 0 and wf(b) < 0 and 0 <= a < b <= h
        self.x1_lo, self.x1_hi = arb(a), arb(b)
        self.tau1 = st["tau"] + hull(arb(a), arb(b))
        self.t1 = self.tau1 + self.toff
        r1 = self.eval_range(st["pc"][0], st["rem"][0], arb(a), arb(b))
        m1 = self.eval_range(st["pc"][2], st["rem"][2], arb(a), arb(b))
        self.R, self.M = r1, m1
        return self.t1


# ---------------------------------------------------------------------- certificate
def outputs(r, w, m, J, J2, J3, sn, lam, alpha, beta):
    """Ar, Br, Cb, chi, chi_q, chi_qq for arb or arb_series arguments."""
    P = r * w
    q = r * r
    P2 = P * P
    P3inv = 1 / (P2 * P) if isinstance(P, arb) else (P2 * P).inv()
    P5inv = 1 / (P2 * P2 * P) if isinstance(P, arb) else (P2 * P2 * P).inv()
    r3inv = 1 / (q * r) if isinstance(r, arb) else (q * r).inv()
    w2 = w * w
    w5 = w2 * w2 * w
    kap2 = CM * (w5 * w2) + m * r3inv
    chi = sn * (1 / P if isinstance(P, arb) else P.inv())
    chiq = J * P3inv
    chiqq = J2 * P5inv
    Ar = 4 * (2 * q * chiqq + 3 * chiq) + alpha * (kap2 - lam)
    Br = 4 * chiqq + beta * (kap2 - lam)
    Arinv = 1 / Ar if isinstance(Ar, arb) else Ar.inv()
    Cb = (32 * PI**2 / 15) * w5 * (chi + (alpha / 7) * w2 + (2 * beta / 7) * q * w2) * Arinv
    return Ar, Br, Cb, chi, chiq, chiqq


def certify(alpha, beta, N=24, r0_exp=20, zone=0.25, sub_rel=0.005, sub_abs=1.0 / 256, verbose=True, out=None, samples=None):
    alpha = arb(fmpq(*[int(x) for x in (str(alpha).split("/") + ["1"])[:2]]))   # exact rationals
    beta = arb(fmpq(*[int(x) for x in (str(beta).split("/") + ["1"])[:2]]))
    T0 = time.time()
    log = []

    def say(*a):
        s = " ".join(str(x) for x in a)
        log.append(s)
        if verbose:
            print(s, flush=True)

    say("PC-090597 certificate, k = 2, alpha =", alpha.str(8), "beta =", beta.str(8), " prec", PREC, "order", N,
        "r0 = 2^-%d" % r0_exp, "zone", zone, "sub_rel", sub_rel, " python-flint", flint.__version__)
    o1 = Orbit(N=N, r0_exp=r0_exp)
    t1 = o1.apocentre()
    om = PI / t1
    lam = om * om
    say("pass 1: steps", len(o1.steps), " time %.1fs" % (time.time() - T0))
    say("  t1 (half period)      =", t1.str(30), " rad %.2e" % float(t1.rad()))
    say("  T* = 2 t1             =", (2 * t1).str(30))
    say("  omega0 = pi/t1        =", om.str(30))
    say("  lambda* = omega0^2    =", lam.str(30), " rad %.2e" % float(lam.rad()))
    say("  R                     =", o1.R.str(30), " rad %.2e" % float(o1.R.rad()))
    say("  M                     =", o1.M.str(30), " rad %.2e" % float(o1.M.rad()))
    nodes = [st["h"] for st in o1.steps]
    o = Orbit(N=N, r0_exp=r0_exp, omega=om, toff=o1.toff, nodes=nodes)
    # pass 2 recomputes (r, w, m) on the same grid; its own apocentre enclosure is used below.
    # omega0 = pi/t1 was computed from the pass-1 enclosure of the same real number t1.
    t1b = o.apocentre()
    assert t1b.overlaps(t1)
    for a, b in zip(o.steps, o1.steps):
        assert all(x.overlaps(y) for x, y in zip(a["X1"], b["X1"]))
    say("pass 2: steps", len(o.steps), " time %.1fs" % (time.time() - T0))

    res = dict(minAr=None, minBr=None, maxCb=None)

    def upd(Ar, Br, Cb, where):
        assert finite(Ar, Br, Cb), "non-finite enclosure at %s" % where
        assert Ar > 0, "A/r not certified positive at %s: %s" % (where, Ar)
        assert Br > 0, "Bb/r not certified positive at %s: %s" % (where, Br)
        assert Cb < 1, "Cbar not certified < 1 at %s: %s" % (where, Cb)
        for key, val, pick in (("minAr", Ar.lower(), min), ("minBr", Br.lower(), min), ("maxCb", Cb.upper(), max)):
            cur = res[key]
            if cur is None or (pick is min and val < cur) or (pick is max and val > cur):
                res[key] = val
                res[key + "_at"] = where

    # ---- zone I: centre, 0 < r <= r0
    ch = o.centre_hulls()
    q, W = ch["Q"], ch["W"]
    Ar = 4 * (2 * q * ch["chiqq"] + 3 * ch["chiq"]) + alpha * (ch["kap2"] - lam)
    Br = 4 * ch["chiqq"] + beta * (ch["kap2"] - lam)
    Cb = (32 * PI**2 / 15) * W**5 * (ch["chi"] + (alpha / 7) * W * W + (2 * beta / 7) * q * W * W) / Ar
    say("zone I  (0 < r <= r0 = %.3e):" % float(o.r0.mid()))
    say("  chi in", ch["chi"].str(15), " chi_q in", ch["chiq"].str(15), " chi_qq in", ch["chiqq"].str(15))
    say("  A/r in", Ar.str(15), " Bb/r in", Br.str(15), " Cbar in", Cb.str(15))
    upd(Ar, Br, Cb, "zone I")

    # ---- locate the start of zone III (apocentre zone): first step boundary with tau1 - tau <= zone
    tau1_lo = float(o.tau1.lower().mid())
    i3 = None
    for i, st in enumerate(o.steps):
        if tau1_lo - float(st["tau"].mid()) <= zone:
            i3 = i
            break
    assert i3 is not None and i3 >= 1
    tau_e = o.steps[i3]["tau"]

    # ---- zone II: r0 <= r <= r(tau_e), sub-cells with the mean value form
    ncell = 0
    worstw = 0.0
    for st in o.steps[:i3]:
        h = float(st["h"].mid())
        tau0 = st["tau"]
        assert st["h"].is_exact() and st["h"] == arb(h) and tau0.is_exact()     # step nodes are exact doubles
        tphys = float((tau0 + o.toff).mid())
        # sub-cell width: relative to physical time near the centre, and to the distance to tau1
        # cell boundaries are exact doubles 0 = x_0 < x_1 < ... < x_n = h (h itself, never beyond)
        cells = []
        x = 0.0
        while x < h:
            dist1 = tau1_lo - (float(tau0.mid()) + x)
            dx = min(sub_abs, sub_rel * (tphys + x), sub_rel * dist1)
            xn = x + dx
            if xn >= h or h - xn < 1e-3 * dx:
                xn = h
            assert x < xn <= h
            cells.append((x, xn))
            x = xn
        assert cells[0][0] == 0.0 and cells[-1][1] == h
        assert all(cells[i][1] == cells[i + 1][0] for i in range(len(cells) - 1))
        stack = list(reversed(cells))
        while stack:
            a, b = stack.pop()
            aa, bb = arb(a), arb(b)
            c = (aa + bb) / 2
            assert c.is_exact()                              # exact midpoint of the cell
            # point values at the cell centre
            vc = o.state_at(st, c)
            snc = (om * (tau0 + c + o.toff)).sin()
            Fc = outputs(*vc, snc, lam, alpha, beta)
            # ranges and time derivatives over the cell
            vr = o.state_range(st, aa, bb)
            r_, w_, m_, J_, J2_, J3_ = vr
            ok = (r_ > 0) and (w_ > 0) and (m_ > 0) and finite(*vr)
            F = None
            if ok:
                ang = om * (tau0 + hull(aa, bb) + o.toff)
                sn_, cs_ = ang.sin(), ang.cos()
                P_ = r_ * w_
                kap2_ = CM * w_**7 + m_ / r_**3
                d = [w_, -m_ / (r_ * r_), CM * r_ * r_ * w_**8,
                     P_ * (kap2_ - lam) * sn_ / 2,
                     ((4 * kap2_ - lam) * P_ * J_ + (-(arb(7) / 2) * CM * m_ * w_**8 + J3_ * w_**3 / (r_ * r_)) * sn_) / 2,
                     -(arb(7) / 2) * CM * r_ * m_ * w_**6]
                S = [arb_series([v, dv], prec=2) for v, dv in zip(vr, d)]
                Ssn = arb_series([sn_, om * cs_], prec=2)
                try:
                    Fs = outputs(*S, Ssn, lam, alpha, beta)
                    half = (bb - aa) / 2
                    assert half.is_exact()                       # exact half-width of the cell
                    # co(fs, 2) asserts that the derivative coefficient is known (series precision >= 2);
                    # a missing coefficient then means an exact zero, never an unknown one.
                    F = [fc + co(fs, 2)[1] * arb(0, 1) * half for fc, fs in zip(Fc, Fs)]
                    ok = finite(*F) and (F[0] > 0) and (F[1] > 0) and (F[2] < 1)
                except (ZeroDivisionError, ValueError):
                    ok = False
            if not ok:
                assert b - a > 1e-9, "bisection failed near tau=%s" % (float(tau0.mid()) + a)
                mid = 0.5 * (a + b)
                stack.append((mid, b))
                stack.append((a, mid))
                continue
            ncell += 1
            if samples is not None:
                samples.append(((tau0 + c + o.toff), Fc, F))
            rr = float(r_.mid())
            worstw = max(worstw, float(F[0].rad()) / float(abs(F[0]).mid()))
            upd(F[0], F[1], F[2], "zone II r~%.6f" % rr)
    say("zone II: %d cells, r up to" % ncell, o.steps[i3]["B"][0].lower().str(10),
        " max relative radius of A/r enclosure %.2e" % worstw, " time %.1fs" % (time.time() - T0))

    # ---- zone III: tau_e <= tau < tau1 (apocentre), hull formulas
    Rz = Wz = Mz = None
    for i in range(i3, len(o.steps)):
        st = o.steps[i]
        b = st["h"] if i < len(o.steps) - 1 else o.x1_hi
        vr = o.state_range(st, arb(0), b)
        Rz = vr[0] if Rz is None else hull(Rz, vr[0])
        Mz = vr[2] if Mz is None else hull(Mz, vr[2])
    st3 = o.steps[i3]
    v_e = o.state_at(st3, arb(0))
    w_e = v_e[1]
    assert w_e > 0
    Wz = hull(ZERO, w_e.upper())                 # w decreases from w(tau_e) to 0
    assert Rz > 0 and Mz > 0
    Gz = Mz / (Rz * Rz)                          # U0' = m/r^2 on the zone
    s_e = (o.tau1 - tau_e).upper()               # sbar = t1 - t in (0, s_e]
    xz = om * s_e
    assert xz < 1
    sincz = hull(1 - xz * xz / 6, arb(1))
    chi = om * sincz / (Rz * Gz)                 # chi = sin(om sbar)/(r w), w = sbar * mean(U0')
    kap2 = CM * Wz**7 + Mz / Rz**3
    Phiq = Wz * Wz - Mz / Rz
    assert Phiq < 0, "Phi_q not negative on the apocentre zone"
    chiq = (kap2 - lam) * chi / (6 * Phiq)
    kap2q = -(arb(7) / 2) * CM * Wz**5 * Mz / Rz**3 + (CM * Wz**7 - 3 * Mz / Rz**3) / (2 * Rz * Rz)
    chiqq = ((4 * kap2 - lam) * chiq + kap2q * chi) / (10 * Phiq)
    q = Rz * Rz
    Ar = 4 * (2 * q * chiqq + 3 * chiq) + alpha * (kap2 - lam)
    Br = 4 * chiqq + beta * (kap2 - lam)
    Cb = (32 * PI**2 / 15) * Wz**5 * (chi + (alpha / 7) * Wz * Wz + (2 * beta / 7) * q * Wz * Wz) / Ar
    say("zone III (t1 - t <= %.4f, r in" % float(s_e.mid()), Rz.str(10), "):")
    say("  chi in", chi.str(12), " chi_q in", chiq.str(12), " chi_qq in", chiqq.str(12))
    say("  A/r in", Ar.str(12), " Bb/r in", Br.str(12), " Cbar in", Cb.str(12))
    upd(Ar, Br, Cb, "zone III")
    # consistency of the two representations at tau_e (not needed for the proof)
    Pe = v_e[0] * v_e[1]
    cq_e, cqq_e = v_e[3] / Pe**3, v_e[4] / Pe**5
    say("  check at tau_e: chi_q =", cq_e.str(12), "(hull", chiq.str(8), ")  chi_qq =", cqq_e.str(12), "(hull", chiqq.str(8), ")")
    assert cq_e.overlaps(chiq) and cqq_e.overlaps(chiqq), "integrated values outside the hull enclosures"

    say("RESULT: for all 0 < r < R:")
    say("  A(r)/r   >=", res["minAr"].str(12), "  (", res["minAr_at"], ")")
    say("  Bb(r)/r  >=", res["minBr"].str(12), "  (", res["minBr_at"], ")")
    say("  Cbar(r)  <=", res["maxCb"].str(12), "  (", res["maxCb_at"], ")")
    default_numerics = (N == 24 and r0_exp == 20 and zone == 0.25 and sub_rel == 0.005 and sub_abs == 1.0 / 256)
    if alpha == 25 and beta == 1 and default_numerics:
        # the constants stated in Proposition 8 of SOLUTION.md (proved by the run with the default
        # numerical parameters; coarser cells give wider enclosures, e.g. Cbar <= 0.78780)
        assert res["minAr"] > arb("8.0414") and res["minBr"] > arb("0.38208") and res["maxCb"] < arb("0.78760")
        say("Proposition 8 constants asserted: A/r > 8.0414, Bb/r > 0.38208, Cbar < 0.78760")
    elif alpha == 25 and beta == 1:
        say("Proposition 8 constants not asserted (non-default numerical parameters)")
    say("CERTIFIED: A > 0, Bb > 0, sup Cbar < 1.   total time %.1fs" % (time.time() - T0))
    if out:
        json.dump(dict(alpha=str(alpha), beta=str(beta), t1=t1.str(40), lam=lam.str(40), R=o1.R.str(40), M=o1.M.str(40),
                       minAr=res["minAr"].str(20), minBr=res["minBr"].str(20), maxCb=res["maxCb"].str(20),
                       log=log), open(out, "w"), indent=1)
    return res, o


if __name__ == "__main__":
    import argparse

    ap = argparse.ArgumentParser(description="PC-090597 certificate (k = 2)")
    ap.add_argument("--alpha", default="25")
    ap.add_argument("--beta", default="1")
    ap.add_argument("--order", type=int, default=24, help="Taylor order N")
    ap.add_argument("--r0exp", type=int, default=20, help="centre radius r0 = 2^-r0exp")
    ap.add_argument("--zone", type=float, default=0.25, help="length in orbit time of the apocentre zone")
    ap.add_argument("--subrel", type=float, default=0.005, help="relative sub-cell width")
    ap.add_argument("--out", default=None, help="write a JSON summary")
    a = ap.parse_args()
    certify(a.alpha, a.beta, N=a.order, r0_exp=a.r0exp, zone=a.zone, sub_rel=a.subrel, out=a.out)
