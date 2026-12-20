"""Validated enclosure of the isotropic polytropic steady state (python-flint / Arb).

f0 = (E0 - E)_+^k, G = 1, y := E0 - U0, rho0 = g(y) = C_k y_+^n, n = k + 3/2,
C_p := int_{R^3} (1 - |v|^2/2)_+^p dv = 4 sqrt(2) pi Gamma(p+1) Gamma(3/2) / Gamma(p+5/2).
System in (y, m), m(r) = int_{|x|<r} rho0:   y' = -m / r^2,   m' = 4 pi r^2 g(y),
y(0) = kappa = 1, m(0) = 0.  U0' = m / r^2, E0 = -M/R, R = first zero of y, M = m(R).

Rigorous pieces
  * centre [0, r0]: explicit two-sided bounds from the Volterra form (see centre()).
  * [r0, r_end]: interval Taylor method (Moore): Taylor coefficients by Picard iteration
    on truncated Arb power series; a priori enclosure B by a verified Picard inclusion;
    Lagrange remainder = N-th Taylor coefficient evaluated on ([r0,r0+h], B).
  * [r_end, R]: once y <= delta, crude a priori bounds (y in [0, delta], m almost constant).
"""
from flint import arb, arb_series, ctx

ctx.prec = 128
ctx.cap = 64   # F1: python-flint truncates arb_series at ctx.cap terms (default 10!)
PI = arb.pi()


def need_cap(L):
    """Abort if power series of length L would be silently truncated."""
    assert ctx.cap >= L + 1, "ctx.cap=%d too small for series length %d" % (ctx.cap, L)


def hull(a, b):
    return a.union(b)


def C(p):
    p = arb(p)
    return 4 * arb(2).sqrt() * PI * (p + 1).gamma() * arb("1.5").gamma() / (p + arb("2.5")).gamma()


def co(s, L):
    need_cap(L)
    assert s.prec >= L, "series computed to %d < %d terms" % (s.prec, L)
    c = list(s.coeffs())[:L]
    return c + [arb(0)] * (L - len(c))


def powpos(x, e):
    """x^e for an interval x >= 0 (lower end clipped at 0), e > 0, via monotonicity."""
    lo = x.lower()
    hi = x.upper()
    if lo < 0 or lo.is_zero():
        lo_v = arb(0)
    else:
        lo_v = (lo.log() * e).exp()
    hi_v = (hi.log() * e).exp() if hi > 0 else arb(0)
    return hull(lo_v.lower(), hi_v.upper())


class SteadyState:
    def __init__(self, k, kappa=1, N=14, r0="1e-4", delta="1e-9", hmax="0.02", verbose=False):
        self.k = arb(k)
        self.n = self.k + arb("1.5")
        self.c = C(self.k)
        self.kappa = arb(kappa)
        self.N = N
        self.r0 = arb(r0)
        self.delta = arb(delta)
        self.hmax = arb(hmax)
        self.verbose = verbose
        self.steps = []
        self._centre()
        self._integrate()
        self._final()

    # ---- g and series -------------------------------------------------
    def g(self, y):
        return self.c * powpos(y, self.n)

    def series(self, rc, yc, mc, L):
        """Taylor coefficients (length L) of (y, m) at r = rc with (y, m)(rc) = (yc, mc).
        All arguments may be intervals; the result encloses the true coefficients for every
        point value in the inputs (inclusion isotonicity). Requires yc > 0."""
        need_cap(L)
        r = arb_series([rc, arb(1)], prec=L)
        rinv2 = (r * r).inv()
        r2 = r * r
        Y = arb_series([yc], prec=L)
        M = arb_series([mc], prec=L)
        four_pi = 4 * PI
        for _ in range(L):
            G = self.c * (Y.log() * self.n).exp()
            dY = -(M * rinv2)
            dM = four_pi * r2 * G
            Y = arb_series([yc] + co(dY.integral(), L)[1:L], prec=L)
            M = arb_series([mc] + co(dM.integral(), L)[1:L], prec=L)
        return Y, M

    def rhs(self, r, y, m):
        return -m / (r * r), 4 * PI * r * r * self.g(y)

    # ---- centre --------------------------------------------------------
    def _centre(self):
        """On [0, r]: y = kappa - 4 pi int_0^r s (1 - s/r) g(y(s)) ds, m = 4 pi int_0^r s^2 g.
        Since y is decreasing and g <= g(kappa): y(s) >= kappa - (2pi/3) g(kappa) s^2.
        g convex increasing => g(y(s)) in g(kappa) - [0, D s^2], D = g'(kappa)(2pi/3)g(kappa).
        Hence y(r) in kappa - (2pi/3) g(kappa) r^2 + [0, (pi/5) D r^4],
              m(r) in (4pi/3) g(kappa) r^3 - [0, (4pi/5) D r^5]."""
        r = self.r0
        gk = self.c * self.kappa ** 3  # placeholder, replaced below
        gk = self.c * (self.kappa.log() * self.n).exp()
        gpk = self.c * self.n * (self.kappa.log() * (self.n - 1)).exp()
        D = gpk * (2 * PI / 3) * gk
        self.gk, self.D = gk, D
        y = self.kappa - (2 * PI / 3) * gk * r**2 + arb(0).union((PI / 5) * D * r**4)
        m = (4 * PI / 3) * gk * r**3 - arb(0).union((4 * PI / 5) * D * r**5)
        self.y_r0, self.m_r0 = y, m

    def centre_box(self):
        """Enclosures valid for all r in [0, r0]: y, and mu = m/r^3."""
        r = self.r0
        y = hull(self.kappa - (2 * PI / 3) * self.gk * r**2, self.kappa)
        mu = hull((4 * PI / 3) * self.gk - (4 * PI / 5) * self.D * r**2, (4 * PI / 3) * self.gk)
        return y, mu

    # ---- Taylor steps ----------------------------------------------------
    def _apriori(self, r0, h, y0, m0, yp, mp):
        tint = arb(0).union(h)
        rint = r0 + tint
        By = hull(y0, yp)
        Bm = hull(m0, mp)
        wy = (By.rad() + y0.rad() + abs(yp - y0).upper() * arb("0.2")) + arb("1e-30")
        wm = (Bm.rad() + m0.rad() + abs(mp - m0).upper() * arb("0.2")) + arb("1e-30")
        By = By + arb(0, 1) * wy
        Bm = Bm + arb(0, 1) * wm
        for _ in range(30):
            if not (By.lower() > 0):
                return None
            fy, fm = self.rhs(rint, By, Bm)
            Ny = y0 + tint * fy
            Nm = m0 + tint * fm
            if By.contains_interior(Ny) and Bm.contains_interior(Nm):
                return By, Bm
            By = hull(By, Ny) + arb(0, 1) * By.rad() * arb("0.5")
            Bm = hull(Bm, Nm) + arb(0, 1) * Bm.rad() * arb("0.5")
        return None

    def _step(self, r0, y0, m0, h):
        N = self.N
        Y, M = self.series(r0, y0, m0, N)
        py, pm = co(Y, N), co(M, N)
        yp = sum(py[j] * h**j for j in range(N))
        mp = sum(pm[j] * h**j for j in range(N))
        box = self._apriori(r0, h, y0, m0, yp, mp)
        if box is None:
            return None
        By, Bm = box
        rint = r0 + arb(0).union(h)
        YR, MR = self.series(rint, By, Bm, N + 1)
        Ay, Am = co(YR, N + 1)[N], co(MR, N + 1)[N]
        y1 = yp + Ay * h**N
        m1 = mp + Am * h**N
        return dict(r0=r0, h=h, py=py, pm=pm, Ay=Ay, Am=Am, By=By, Bm=Bm, y1=y1, m1=m1)

    def _integrate(self):
        r, y, m = self.r0, self.y_r0, self.m_r0
        h = r / 2
        tol = arb("1e-28")
        while True:
            if y.lower() < 8 * y.rad():   # enclosure too wide relative to y: go to final segment
                break
            h = min(h, self.hmax, key=lambda a: float(a.mid()))
            h = min(h, r / 2, key=lambda a: float(a.mid()))
            # keep y positive: limit h by y / |y'|
            slope = abs(m / (r * r)).upper()
            h = min(h, arb("0.5") * y.lower() / slope, key=lambda a: float(a.mid()))
            h = arb(float(h.mid()))  # exact dyadic step
            st = self._step(r, y, m, h)
            thr = tol * 1e6 + y.rad() * arb("0.05")
            ok = st is not None
            if ok:
                rem = (st["Ay"] * h**self.N).rad() + abs(st["Ay"] * h**self.N).upper() \
                    + (st["Am"] * h**self.N).rad() * 0
                ok = all(x.is_finite() for x in (st["Ay"], st["Am"], st["y1"], st["m1"], rem)) \
                    and rem < thr   # G2: NaN never accepted
            if not ok:
                h = h / 2
                if float(h.mid()) < 1e-14:
                    raise RuntimeError("step size underflow at r=%s" % r)
                continue
            self.steps.append(st)
            r, y, m = r + h, st["y1"], st["m1"]
            h = h * arb("1.5")
            if y.upper() < self.delta:
                break
        self.r_end, self.y_end, self.m_end = r, y, m
        if self.verbose:
            print("steps:", len(self.steps), "r_end", r, "y_end", y, "m_end", m)

    def _final(self):
        """On [r_end, R]: 0 <= y <= y_end_hi, y decreasing; m nondecreasing.
        R - r_end = int_0^{y(r_end)} r^2/m dy <= y_hi R_hi^2 / m_lo  (fixed point check),
        R - r_end >= y_lo r_end^2 / m_hi,  m_hi = m_end_hi + 4pi R_hi^2 g(y_hi) (R_hi - r_end)."""
        re, ye, me = self.r_end, self.y_end, self.m_end
        yhi, ylo, mlo = ye.upper(), ye.lower(), me.lower()
        # find X > r_end with r_end + y_hi X^2 / m_lo < X (then R <= X by a continuity argument)
        Rhi = None
        for j in range(40, 0, -1):
            X = re * (1 + arb(2) ** (-j))
            if re + yhi * X**2 / mlo < X:
                Rhi = X
                break
        assert Rhi is not None
        for _ in range(5):
            cand = re + yhi * Rhi**2 / mlo
            assert cand < Rhi
            Rhi = cand.upper() * (1 + arb("1e-12"))
        assert re + yhi * Rhi**2 / mlo < Rhi
        mhi = me.upper() + 4 * PI * Rhi**2 * self.g(yhi.union(arb(0))).upper() * (Rhi - re)
        mhi = mhi.upper()
        Rlo = (re + (ylo if ylo > 0 else arb(0)) * re**2 / mhi).lower()
        self.R = hull(Rlo, Rhi)
        self.M = hull(mlo, mhi)
        self.E0 = -self.M / self.R
        self.final_box = dict(r=hull(re, Rhi), y=hull(arb(0), yhi), m=hull(mlo, mhi))

    # ---- evaluation -----------------------------------------------------------
    def _find(self, rf):
        lo, hi = 0, len(self.steps) - 1
        while lo < hi:
            mid = (lo + hi + 1) // 2
            if float(self.steps[mid]["r0"].mid()) <= rf:
                lo = mid
            else:
                hi = mid - 1
        return lo

    def eval_in_step(self, st, t):
        """t: arb (point or interval) within [0, h]."""
        N = self.N
        y = arb(0)
        m = arb(0)
        for j in range(N - 1, -1, -1):
            y = y * t + st["py"][j]
            m = m * t + st["pm"][j]
        tN = t**N
        return y + st["Ay"] * tN, m + st["Am"] * tN

    def eval_point(self, r):
        """Enclosure of (y, m) at an exact point r in [r0, r_end]; r: arb exact.
        G4: the Taylor model of a step is only used for t in [0, h] (checked, then clamped)."""
        i = self._find(float(r.mid()))
        for j in (i, i - 1, i + 1):
            if 0 <= j < len(self.steps):
                st = self.steps[j]
                t = r - st["r0"]
                if t.lower() >= 0 and t.upper() <= st["h"]:
                    t = t.intersection(arb(0).union(st["h"]))
                    return self.eval_in_step(st, t)
        raise AssertionError("point %s not inside a validated step" % r)

    def K_lower(self, r):
        """Lower bound of K(r) = 2 pi rho0(r) + m(r)/(2 r^3) at an exact point r >= 0."""
        if r <= self.r0:
            y, mu = self.centre_box()
            return (2 * PI * self.g(y) + mu / 2).lower()
        if r >= self.r_end:
            fb = self.final_box
            return (fb["m"].lower() / (2 * (r.upper()) ** 3)).lower()
        y, m = self.eval_point(r)
        return (2 * PI * self.g(y) + m / (2 * r**3)).lower()

    def y_bounds(self, r):
        if r <= self.r0:
            return self.centre_box()[0]
        if r >= self.r_end:
            # y <= y_end_hi on [r_end, inf); lower bound not tracked (y < 0 beyond R)
            # y' = -m/s^2 <= -m_end_lo / r^2 on [r_end, r]  (m nondecreasing)
            yu = self.y_end.upper() - (r - self.r_end) * self.m_end.lower() / r**2
            return hull(arb(-1), yu.upper())
        return self.eval_point(r)[0]


if __name__ == "__main__":
    import sys, time
    k = sys.argv[1] if len(sys.argv) > 1 else "1"
    t0 = time.time()
    s = SteadyState(k, verbose=True)
    print("k =", k, "time %.1fs" % (time.time() - t0))
    print("R  =", s.R)
    print("M  =", s.M)
    print("E0 =", s.E0)
    print("rho0(0) = g(kappa) =", s.gk)
