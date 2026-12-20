"""Rigorous upper bound on Tmax = sup_{D0} T(E, L) for isotropic polytropes.

Key identities (q = r^2, L = |x x v|^2, Psi_L = U0 + L/(2r^2)):
  T(E,L) = 2 int dr / sqrt(2(E - Psi_L)) = int_{q-}^{q+} dq / sqrt(F(q)),
  F(q) = Phi_E(q) - L,  Phi_E(q) = 2 q (E - U0(sqrt q)),  -Phi_E''(q) = K(sqrt q),
  K(r) = 2 pi rho0(r) + U0'(r)/(2r)  > 0, nonincreasing in r (rho0 nonincreasing).
  Peano kernel: F(q) = (q-q-)(q+-q) H,  H = 1/2 int_0^1 hat_tau(s) K(sqrt(q- + (q+-q-) s)) ds,
  q = q- + (q+-q-) tau, hat_tau = triangular density on [0,1] with mode tau.
  => T = Ttilde(q-, q+) = int_0^1 dtau / (sqrt(tau(1-tau)) sqrt(H(tau))).
Monotonicity: Ttilde is nondecreasing in a = q- and b = q+ (K nonincreasing), and H(tau) is
nonincreasing in tau (hat_tau stochastically increasing in tau).
Domain: (E,L) in D0  =>  0 <= q- < q+ <= R^2 and Phi_{E0}(q+) - Phi_{E0}(q-) = 2(q+-q-)(E0-E) > 0;
Phi_{E0} concave => q+ <= bbar(q-) := max{q : Phi_{E0}(q) >= Phi_{E0}(q-)}, bbar decreasing on [0,q*].
"""
import sys, time
import numpy as np
from flint import arb, ctx
sys.path.insert(0, __file__.rsplit("/", 1)[0])
from steady import SteadyState, PI, hull

ctx.prec = 128
ctx.cap = 64


class PeriodBound:
    def __init__(self, ss, ngrid=2**15):
        self.ss = ss
        Rhi = ss.R.upper()
        self.Rhi = Rhi
        Rhi = (Rhi * (1 + arb("1e-20"))).upper()  # grid top strictly above R_hi
        # exact grid r_g = Rhi * g / ngrid (dyadic multiples of an exact number)
        self.ngrid = ngrid
        self.rg = [Rhi * arb(g) / ngrid for g in range(ngrid + 1)]
        self.rgf = np.array([float(x.mid()) for x in self.rg])
        self.Klo = [ss.K_lower(r) for r in self.rg]
        self.ylo = [ss.y_bounds(r).lower() for r in self.rg]
        self.yhi = [ss.y_bounds(r).upper() for r in self.rg]

    def idx_ge(self, s_up):
        """smallest grid index g with r_g >= s_up (rigorous)."""
        g = int(np.searchsorted(self.rgf, float(s_up.mid())))
        g = max(0, min(g, self.ngrid))
        while g > 0 and self.rg[g - 1] >= s_up:
            g -= 1
        while not (self.rg[g] >= s_up):
            g += 1
            if g > self.ngrid:
                return None   # beyond the grid top (rounding of sqrt): caller bounds K directly
        return g

    def K_at_least(self, s_up):
        """lower bound of K(s) valid for all s <= s_up (K nonincreasing)."""
        g = self.idx_ge(s_up)
        if g is None:
            assert s_up >= self.ss.r_end
            return self.ss.K_lower(s_up)   # = m_end_lo / (2 s_up^3), valid beyond R as well
        return self.Klo[g]

    def Ttilde_upper(self, a, b, m=4096):
        """Upper bound of Ttilde(a, b), 0 <= a <= b <= Rhi^2 (a, b exact arbs)."""
        K = []
        for i in range(m):
            s_up = (a + (b - a) * arb(i + 1) / m).sqrt().upper()
            K.append(self.K_at_least(s_up))
        sig = [arb(i) / m for i in range(m + 1)]
        wl = [sig[i + 1] ** 2 - sig[i] ** 2 for i in range(m)]
        wr = [(1 - sig[i]) ** 2 - (1 - sig[i + 1]) ** 2 for i in range(m)]
        Lpre = [arb(0)] * (m + 1)
        for i in range(m):
            Lpre[i + 1] = Lpre[i] + wl[i] * K[i]
        Rsuf = [arb(0)] * (m + 1)
        for i in range(m - 1, -1, -1):
            Rsuf[i] = Rsuf[i + 1] + wr[i] * K[i]
        T = arb(0)
        asq = [sig[j].sqrt().asin() for j in range(m + 1)]
        for j in range(m):
            tj = sig[j + 1]
            H = Lpre[j + 1] / tj
            if j + 1 < m:
                H = H + Rsuf[j + 1] / (1 - tj)
            H = (H / 2).lower()
            assert H > 0
            T = T + 2 * (asq[j + 1] - asq[j]) / H.sqrt()
        assert T.is_finite()
        return T.upper()

    def Tcirc_upper(self, b):
        Kl = self.K_at_least(b.sqrt().upper())
        assert Kl > 0
        return (PI * arb(2).sqrt() / Kl.sqrt()).upper()

    def Phi_lo(self, g):
        return 2 * self.rg[g] ** 2 * self.ylo[g]

    def Phi_hi(self, g):
        return 2 * self.rg[g] ** 2 * self.yhi[g]

    def bbar_up(self, ga):
        """upper bound for bbar(a), a = r_ga^2: grid point r_g > r_ga with Phi(r_g^2) < Phi(a)."""
        if ga == 0:
            return self.Rhi ** 2
        target = self.Phi_lo(ga)
        g = self.ngrid
        best = None
        while g > ga and self.Phi_hi(g) < target:
            best = g
            g -= 1
        if best is None:
            return None
        return self.rg[best] ** 2

    def sup_T_upper(self, a_idx, m=4096, verbose=False):
        """a_idx: increasing list of grid indices r-grid starting at 0, covering a in [0, q*).
        Returns rigorous upper bound on sup_{D0} T and the per-interval bounds."""
        out = []
        best = arb(0)
        for i in range(len(a_idx)):
            ga = a_idx[i]
            bu = self.bbar_up(ga)
            if bu is None:
                raise RuntimeError("no bbar bound at grid %d" % ga)
            if i + 1 < len(a_idx):
                a2 = self.rg[a_idx[i + 1]] ** 2
                if a2 > bu:
                    a2 = bu
                if a2 >= bu:
                    Tb = self.Tcirc_upper(bu)
                else:
                    Tb = self.Ttilde_upper(a2, bu, m)
            else:
                Tb = self.Tcirc_upper(bu)  # all remaining a: a <= b <= bu
            out.append((float(self.rg[ga].mid()), float(bu.mid()), float(Tb.mid())))
            if verbose:
                print("a=r^2 r=%.6f  bbar_up=%.6f  Tbound=%.8f" % out[-1])
            best = best.union(Tb) if i else Tb
        return best.upper(), out


if __name__ == "__main__":
    k = sys.argv[1] if len(sys.argv) > 1 else "1"
    m = int(sys.argv[2]) if len(sys.argv) > 2 else 4096
    t0 = time.time()
    ss = SteadyState(k)
    pb = PeriodBound(ss)
    print("setup %.1fs" % (time.time() - t0))
    T0 = pb.Ttilde_upper(arb(0), pb.Rhi**2, m)
    print("upper bound Ttilde(0, R^2) =", T0, " time %.1fs" % (time.time() - t0))
