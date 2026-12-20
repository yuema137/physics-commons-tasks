"""Rigorous upper bound for the Rayleigh quotient <Lf,f>_H / ||f||_H^2 of the trial function
f = sum_a k e^{k-1+a} w Psi_a(r),  e = (E0 - E)_+,  Psi_a(r) = r * Bpoly_a(r^2).

Closed-form velocity moments (isotropic, e = y - |v|^2/2):  for p > -1,
  int e_+^p dv = C_p y^{p+3/2} =: m_p,  int e^p w^2 = m_{p+1}/(p+1) =: S_p,
  int e^p w^4 = 3 Q_p,  int e^p w^2 v_t^2 = 2 Q_p,  int e^p v_t^4 = 8 Q_p,  Q_p = m_{p+2}/((p+1)(p+2)),
  int e^p v_t^2 = 2 S_p   (v_t: tangential velocity, |v_t|^2 = L/r^2).
T(w Psi) = w^2 Psi' + (v_t^2/r - U0') Psi;  ||Tf||^2_H = int (1/|phi'|) |Tf|^2,  |phi'| = k e^{k-1};
<Rf,f>_H = 4 pi int |j_f|^2 dx,  j_f = int v f dv = Psi_a k S_{k-1+a} (radial).
numerator density (per dr):  4 pi r^2 [ k sum_ab (3Q A_aA_b + 8Q B_aB_b + 2Q(A_aB_b+B_aA_b) + m0 C_aC_b
                                       + S(A_aC_b+C_aA_b) + 2S(B_aC_b+C_aB_b)) - 4 pi J^2 ]
  with p = k-1+a+b, A = Psi', B = Psi/r, C = -U0' Psi, J = sum_a Psi_a k m_{k+a}/(k+a)
denominator density:  4 pi r^2 k sum_ab S_{k-1+a+b} Psi_a Psi_b.
Quadrature: on each piece, Taylor expansion of the density at the midpoint (series of the ODE
solution, exact recursion) + Lagrange remainder from the N-th coefficient over the piece box.
"""
import sys, json, time
sys.path.insert(0, __file__.rsplit("/", 1)[0])
from flint import arb, arb_series, ctx
from steady import SteadyState, PI, C, powpos, hull, co

ctx.prec = 128
ctx.cap = 64


class Trial:
    def __init__(self, ss, d):
        self.ss = ss
        self.k = ss.k
        self.alphas = [arb(str(a)) if a != int(a) else arb(int(a)) for a in d["alphas"]]
        # exact conversion of float coefficients
        self.B = [[arb(c) for c in d["coeffs"][key]] for key in d["coeffs"]]
        assert len(self.B) == len(self.alphas)
        k = self.k
        self.pairs = []
        for ia, a in enumerate(self.alphas):
            for ib, b in enumerate(self.alphas):
                p = k - 1 + a + b
                self.pairs.append((ia, ib, p))

    # generic polynomial in r^2 evaluation (works for arb and arb_series)
    def _polys(self, r):
        r2 = r * r
        Bp, Ap = [], []
        for d in self.B:
            b = 0 * r + d[-1]
            a = 0 * r + d[-1] * (2 * (len(d) - 1) + 1)
            for j in range(len(d) - 2, -1, -1):
                b = b * r2 + d[j]
                a = a * r2 + d[j] * (2 * j + 1)
            Bp.append(b); Ap.append(a)
        return Bp, Ap

    def densities(self, r, Y, Mu, powf):
        """r, Y = y(r), Mu = m(r)/r^3 as arb or arb_series; powf(Y, e) = Y^e.
        returns (numerator density, denominator density) per unit r."""
        k = self.k
        Bp, Ap = self._polys(r)              # B_a = Psi_a / r, A_a = Psi_a'
        Psi = [r * b for b in Bp]
        Cc = [-(Mu * r * r) * b for b in Bp]  # C_a = -U0' Psi_a, U0' = Mu r
        cache = {}

        def mom(p):
            key = str(p.mid())
            if key not in cache:
                cache[key] = C(p) * powf(Y, p + arb("1.5"))
            return cache[key]

        tot = 0 * r
        den = 0 * r
        for ia, ib, p in self.pairs:
            m0 = mom(p)
            S = mom(p + 1) / (p + 1)
            Q = mom(p + 2) / ((p + 1) * (p + 2))
            Aa, Ab, Ba, Bb, Ca, Cb = Ap[ia], Ap[ib], Bp[ia], Bp[ib], Cc[ia], Cc[ib]
            tot = tot + (3 * Q) * (Aa * Ab) + (8 * Q) * (Ba * Bb) + (2 * Q) * (Aa * Bb + Ba * Ab) \
                + m0 * (Ca * Cb) + S * (Aa * Cb + Ca * Ab) + (2 * S) * (Ba * Cb + Ca * Bb)
            den = den + S * (Psi[ia] * Psi[ib])
        J = 0 * r
        for ia, a in enumerate(self.alphas):
            J = J + Psi[ia] * (k * mom(k + a) / (k + a))
        w = 4 * PI * r * r
        return w * (k * tot - 4 * PI * J * J), w * k * den


def series_pow(Y, e):
    return (Y.log() * e).exp()


def scalar_pow(Y, e):
    return powpos(Y, e)


def integrate(ss, tr, nsub=8, Nq=8, verbose=False):
    assert Nq % 2 == 0
    num = arb(0)
    den = arb(0)
    # centre [0, r0]
    y, mu = ss.centre_box()
    rb = hull(arb(0), ss.r0)
    a, b = tr.densities(rb, y, mu, scalar_pow)
    num += ss.r0 * a
    den += ss.r0 * b
    c_num, c_den = ss.r0 * a, ss.r0 * b
    # Taylor steps
    L = Nq + 1
    for st in ss.steps:
        h = st["h"]
        for s in range(nsub):
            t1 = h * s / nsub
            t2 = h * (s + 1) / nsub
            hp = t2 - t1
            tm = (t1 + t2) / 2
            rm = st["r0"] + tm
            ym, mm = ss.eval_in_step(st, tm)
            Y, M = ss.series(rm, ym, mm, L)
            r = arb_series([rm, arb(1)], prec=L)
            Mu = M * (r * r * r).inv()
            fn, fd = tr.densities(r, Y, Mu, series_pow)
            cn, cd = co(fn, L), co(fd, L)
            # interval box over the piece for the remainder
            tI = t1.union(t2)
            yI, mI = ss.eval_in_step(st, tI)
            rI = st["r0"] + tI
            YI, MI = ss.series(rI, yI, mI, L)
            rS = arb_series([rI, arb(1)], prec=L)
            MuI = MI * (rS * rS * rS).inv()
            gn, gd = tr.densities(rS, YI, MuI, series_pow)
            rn, rd = co(gn, L)[Nq], co(gd, L)[Nq]
            half = hp / 2
            In = arb(0); Id = arb(0)
            for j in range(0, Nq, 2):
                fac = 2 * half ** (j + 1) / (j + 1)
                In += cn[j] * fac
                Id += cd[j] * fac
            facN = 2 * half ** (Nq + 1) / (Nq + 1)
            In += rn * facN
            Id += rd * facN
            num += In
            den += Id
    # final segment [r_end, R_hi]
    fb = ss.final_box
    rb = fb["r"]
    mu = hull(fb["m"].lower() / rb.upper() ** 3, fb["m"].upper() / rb.lower() ** 3)
    a, b = tr.densities(rb, fb["y"], mu, scalar_pow)
    wlen = rb.upper() - rb.lower()
    num += wlen * a
    den += wlen * b
    if verbose:
        print("  centre contrib num/den:", c_num, c_den)
        print("  final  contrib num/den:", wlen * a, wlen * b)
    return num, den


if __name__ == "__main__":
    kstr, jf = sys.argv[1], sys.argv[2]
    nsub = int(sys.argv[3]) if len(sys.argv) > 3 else 8
    t0 = time.time()
    ss = SteadyState(kstr)
    d = json.load(open(jf))
    tr = Trial(ss, d)
    num, den = integrate(ss, tr, nsub=nsub, verbose=True)
    lam = num / den
    print("numerator   =", num)
    print("denominator =", den)
    print("Rayleigh quotient in", lam, " upper:", lam.upper(), " (float Ritz %.8f)" % d["lam_float"])
    print("time %.1fs" % (time.time() - t0))
