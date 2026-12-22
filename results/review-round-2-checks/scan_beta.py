import numpy as np, sys, io, contextlib
sys.argv=['x']; 
with contextlib.redirect_stdout(io.StringIO()):
    import bond_norms as B
np.seterr(all='ignore')
def shifts(beta, M=7):
    A = (3 * np.exp(-beta / 4) + np.exp(3 * beta / 4)) / 4; Bc = (np.exp(3 * beta / 4) - np.exp(-beta / 4)) / 4
    t = np.exp(3 * beta / 4) - 1
    r = [3 * Bc - (A - 1)] + [B.Dnorm(m, beta, 1.0) for m in range(2, M + 1)]
    return r, t
def path_ok(r, t, nmax=4000):
    R = lambda m: r[m - 1] if m <= len(r) else t**m
    q = {-1: 1.0, 0: 1.0}
    for n in range(1, nmax + 1):
        q[n] = q[n - 1] - sum(R(m) * q[n - m - 1] for m in range(1, min(n, 60) + 1))
        if q[n] <= 0: return False, n, q
    return True, None, q
def rho_star(r, t):
    R = lambda m: r[m - 1] if m <= len(r) else t**m
    best = None
    for rho in np.linspace(0.3, 0.99, 700):
        if t / rho >= 1: continue
        val = 1 - sum(R(m) * rho**-m for m in range(1, 400))
        if val >= rho: best = (rho, val)
    return best
def cycle_margin(r, t, rho):
    R = lambda m: r[m - 1] if m <= len(r) else t**m
    return 1 - sum(m * R(m) * rho**-(m + 1) for m in range(1, 400))
for beta in (0.25, 0.27, 0.28, 0.29, 0.30, 0.31, 0.32):
    r, t = shifts(beta)
    ok, n, q = path_ok(r, t)
    rs = rho_star(r, t)
    print(f"beta={beta}: r1..r4={np.round(r[:4],5).tolist()} t={t:.4f} | path weights positive up to 4000: {ok} (first neg {n}) | induction rho*: {None if rs is None else round(rs[0],3)} | cycle margin: {None if rs is None else round(cycle_margin(r,t,rs[0]),4)}")
