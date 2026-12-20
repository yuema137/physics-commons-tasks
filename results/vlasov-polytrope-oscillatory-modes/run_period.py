"""Adaptive rigorous cover of the E = E0 boundary curve -> upper bound on sup_{D0} T."""
import sys, time
sys.path.insert(0, __file__.rsplit("/", 1)[0])
from flint import arb
from steady import SteadyState
from period import PeriodBound


def sup_T(k, target_rel=None, m=4096, n0=64, maxdepth=12, verbose=True):
    t0 = time.time()
    ss = SteadyState(k)
    pb = PeriodBound(ss)
    # q* estimate: grid index maximising Phi_lo
    gstar = max(range(1, pb.ngrid), key=lambda g: float(pb.Phi_lo(g).mid()))
    T00 = pb.Ttilde_upper(arb(0), pb.Rhi**2, m)  # ~ T(E0,0) (upper)
    target = T00 * (1 + arb(target_rel)) if target_rel else None
    # initial a-grid (indices), then bisect intervals whose bound exceeds the target
    idx = sorted(set([0] + [max(1, (gstar * i) // n0) for i in range(1, n0 + 1)]))
    intervals = [(idx[i], idx[i + 1]) for i in range(len(idx) - 1)]
    final_bounds = []
    worst = arb(0)
    stack = intervals[::-1]
    nevals = 0
    while stack:
        ga, gb = stack.pop()
        bu = pb.bbar_up(ga)
        a2 = pb.rg[gb] ** 2
        Tb = pb.Tcirc_upper(bu) if a2 >= bu else pb.Ttilde_upper(a2, bu, m)
        nevals += 1
        assert Tb.is_finite(), "non-finite period bound"   # G2
        if target is not None and Tb > target and gb - ga > 1:
            mid = (ga + gb) // 2
            stack.append((mid, gb)); stack.append((ga, mid))
            continue
        final_bounds.append((ga, gb, Tb))
        if Tb > worst:
            worst = Tb
    # remaining a in [a_last, q*): circular-orbit bound at bbar_up(a_last)
    glast = idx[-1]
    bu = pb.bbar_up(glast)
    Tc = pb.Tcirc_upper(bu)
    assert Tc.is_finite()
    if Tc > worst:
        worst = Tc
    T_up = worst.upper()
    assert T_up.is_finite() and T00.is_finite()
    if verbose:
        print(f"k={k}: T~(0,R^2) upper = {float(T00.mid()):.8f}; sup_D0 T <= {float(T_up.mid()):.8f}"
              f" ({len(final_bounds)} a-intervals, {nevals} evals, last-circ bound {float(Tc.mid()):.6f},"
              f" time {time.time()-t0:.1f}s)")
    return ss, pb, T_up, T00


if __name__ == "__main__":
    k = sys.argv[1] if len(sys.argv) > 1 else "1"
    rel = sys.argv[2] if len(sys.argv) > 2 else "0.002"
    m = int(sys.argv[3]) if len(sys.argv) > 3 else 4096
    sup_T(k, rel, m)
