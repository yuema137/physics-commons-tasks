"""Independent adversarial numerical audit of PC-090621 certificate (cert_d1_k38.npz).

Does NOT import any module from schur/; reads only the .npz/.json files.
Checks:
  (i)   Normalization: int K^(1)(x, y) f0(y) rho' drho' dz' == nu(|x|) f0(x) at 3 points.
  (ii)  For k=38 and s-interval with largest theta (s in [9.526513, 9.776513]), evaluate
        I(x, s) = int |K^(1)(x, y)| w_s(y) q(y) dm(y) by independent quadrature at 8 points x
        and 3 values of s, and check I(x, s) / q(x) <= theta (0.95473).
  (iii) Spot-check 8 entries of Abar[i, j] (including mnear=0 and mnear>0 pairs) against
        independent sampling over the 4-d box pair.
  (iv)  Spot-check 6 entries of om[n, ir, iz] against independent quadrature of sup_s int_cell w_s dm.
  (3)   Confirm best float estimate of ||w_s^{1/2} K w_s^{1/2}||_S at k = 20, 30, 38, 40.
"""
import json
import numpy as np
from scipy.special import erf

import os
SCHUR = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "schur")
C1 = 1.0 / np.sqrt(2.0 * np.pi)
C2 = 4.0 / np.sqrt(2.0 * np.pi)
NU0 = 4.0 * np.sqrt(2.0 * np.pi)


def nu_scalar(r):
    if r < 1e-7:
        return NU0 * (1.0 + r * r / 6.0)
    return 2.0 * np.pi * (np.sqrt(2.0 / np.pi) * np.exp(-0.5 * r * r) + (r + 1.0 / r) * erf(r / np.sqrt(2.0)))


def nu_arr(r):
    r = np.asarray(r, dtype=float)
    out = np.empty_like(r)
    sm = r < 1e-7
    rs = r[~sm]
    out[~sm] = 2.0 * np.pi * (np.sqrt(2.0 / np.pi) * np.exp(-0.5 * rs * rs) + (rs + 1.0 / rs) * erf(rs / np.sqrt(2.0)))
    out[sm] = NU0 * (1.0 + r[sm] * r[sm] / 6.0)
    return out


def make_d1_edges():
    # Hardcoded from reading grids.py: make_pw([(0.1, 4.0), (0.2, 7.0), (0.25, 10.0)], 32, 12)
    e = [0.0]
    for h, upto in [(0.1, 4.0), (0.2, 7.0), (0.25, 10.0)]:
        n = int(round((upto - e[-1]) / h))
        base = e[-1]
        for i in range(1, n + 1):
            e.append(round(base + i * h, 10))
    re = np.array(e)
    ze = np.array([-x for x in e[:0:-1]] + e)
    return re, ze


def K1_kernel_point(rho, z, rhop, zp, n_phi=160, phi_start=0.0, drop_k2_below=0.0):
    """Independent high-accuracy evaluation of K^(1)(x, y) = 2 int_0^pi (k2 - k1) cos(phi) dphi.
    Uses substitution phi = pi * t^3 to resolve the integrable 1/u singularity at phi=0 cleanly.
    If drop_k2_below > 0, removes the k2 contribution on [0, drop_k2_below] (K^(1)_reg).
    """
    rhop = np.asarray(rhop, dtype=float)
    zp = np.asarray(zp, dtype=float)
    dr2 = (rho - rhop)**2 + (z - zp)**2
    D = np.abs((rho * rho + z * z) - (rhop * rhop + zp * zp))
    e1 = np.exp(-0.25 * (rho * rho + z * z + rhop * rhop + zp * zp))
    # Split [0, pi] at 0.05 and 0.3 and pi/2 if phi_start==0; also split at drop_k2_below if >0
    breaks = sorted(set([0.0, 1e-4, 2e-3, 0.02, 0.1, 0.4, np.pi / 2, np.pi]
                        + ([drop_k2_below] if 0.0 < drop_k2_below < np.pi else [])))
    xg, wg = np.polynomial.legendre.leggauss(n_phi // 4)
    total = np.zeros_like(rhop)
    for a, b in zip(breaks[:-1], breaks[1:]):
        phi = 0.5 * (b + a) + 0.5 * (b - a) * xg
        w = 0.5 * (b - a) * wg
        # shape (..., n_p)
        u2 = dr2[..., None] + 4.0 * rho * rhop[..., None] * (np.sin(0.5 * phi)**2)
        u = np.sqrt(np.maximum(u2, 1e-300))
        k1 = C1 * u * e1[..., None]
        if drop_k2_below > 0.0 and b <= drop_k2_below + 1e-15:
            integrand = -k1 * np.cos(phi)
        else:
            k2 = np.where(u2 > 1e-30, C2 * np.exp(-u2 / 8.0 - (D[..., None]**2) / (8.0 * np.maximum(u2, 1e-30))) / u, 0.0)
            integrand = (k2 - k1) * np.cos(phi)
        total += 2.0 * np.sum(integrand * w, axis=-1)
    return total


def check_2i_normalization():
    print("=== (2)(i) Normalization check: int K^(1)(x, y) f0(y) dm(y) == nu(|x|) f0(x) ===")
    f0 = lambda r, z: r * np.exp(-0.25 * (r * r + z * z))
    # Build 2D quadrature on [0, 8] x [-8, 8] with panels concentrated around test point (rho, z)
    for (rho, z) in [(0.7, 0.3), (1.5, 0.8), (2.2, 0.0)]:
        r_breaks = sorted(set([0.0, max(0.0, rho - 0.5), max(0.0, rho - 0.1), rho, rho + 0.1, rho + 0.5, 3.0, 5.5, 8.5]))
        z_breaks = sorted(set([-8.5, -5.0, z - 0.5, z - 0.1, z, z + 0.1, z + 0.5, 5.0, 8.5]))
        xg, wg = np.polynomial.legendre.leggauss(12)
        rs, wrs = [], []
        for a, b in zip(r_breaks[:-1], r_breaks[1:]):
            if b - a < 1e-12:
                continue
            rs.append(0.5 * (b + a) + 0.5 * (b - a) * xg)
            wrs.append(0.5 * (b - a) * wg)
        zs, wzs = [], []
        for a, b in zip(z_breaks[:-1], z_breaks[1:]):
            if b - a < 1e-12:
                continue
            zs.append(0.5 * (b + a) + 0.5 * (b - a) * xg)
            wzs.append(0.5 * (b - a) * wg)
        R = np.concatenate(rs); WR = np.concatenate(wrs)
        Z = np.concatenate(zs); WZ = np.concatenate(wzs)
        RR, ZZ = np.meshgrid(R, Z, indexing="ij")
        WW = (WR * R)[:, None] * WZ[None, :]
        # Evaluate in row chunks to keep RAM tiny
        lhs = 0.0
        for i in range(0, RR.shape[0], 8):
            kv = K1_kernel_point(rho, z, RR[i:i+8], ZZ[i:i+8], n_phi=96)
            lhs += float(np.sum(kv * f0(RR[i:i+8], ZZ[i:i+8]) * WW[i:i+8]))
        rhs = nu_scalar(np.hypot(rho, z)) * f0(rho, z)
        print(f"  x=({rho:.1f}, {z:.1f}): LHS={lhs:.8f}, RHS={rhs:.8f}, relerr={abs(lhs-rhs)/rhs:.2e}")


def check_2ii_schur_samples(re, ze, cert, jres):
    print("\n=== (2)(ii) Independent evaluation of I(x, s) / q(x) for k=38 ===")
    k = 38.0
    th_all = np.array([[d["theta_int"], d["theta_ext"]] for d in jres])
    worst_idx = int(np.argmax(np.max(th_all, axis=1)))
    sa, sb = cert["sints"][worst_idx]
    th_cert = float(np.max(th_all[worst_idx]))
    print(f"  worst interval index = {worst_idx}: s in [{sa:.10f}, {sb:.10f}], certified theta = {th_cert:.6f}")
    assert abs(sa - jres[worst_idx]["s"][0]) < 1e-12
    assert abs(sb - jres[worst_idx]["s"][1]) < 1e-12
    assert np.allclose(cert["theta"][worst_idx], th_all[worst_idx])
    print("  cert_d1_k38.npz matches check_d1_k38.json EXACTLY on worst interval.")
    nr = len(re) - 1; nz = len(ze) - 1; nzh = nz // 2
    q_row = cert["q"][worst_idx].reshape(nr, nzh)
    qE = float(cert["qE"][worst_idx])

    def eval_q(rho, z):
        if rho > 10.0 or abs(z) > 10.0:
            return qE
        ir = min(int(np.searchsorted(re, rho, side="right")) - 1, nr - 1)
        az = abs(z)
        iz = min(int(np.searchsorted(ze[nzh:], az, side="right")) - 1, nzh - 1)
        return float(q_row[max(ir, 0), max(iz, 0)])

    def eval_q_arr(RR, ZZ):
        out = np.full(RR.shape, qE, dtype=float)
        inside = (RR <= 10.0) & (np.abs(ZZ) <= 10.0)
        if np.any(inside):
            ir = np.clip(np.searchsorted(re, RR[inside], side="right") - 1, 0, nr - 1)
            iz = np.clip(np.searchsorted(ze[nzh:], np.abs(ZZ[inside]), side="right") - 1, 0, nzh - 1)
            out[inside] = q_row[ir, iz]
        return out

    # Sample points x (including near origin, rho~1-2 z~0, mid-field, outer box)
    samples = [
        (0.05, 0.05),
        (0.55, 0.02),
        (1.05, 0.02),
        (1.55, 0.02),
        (1.85, 0.15),
        (2.55, 0.05),
        (1.25, 1.25),
        (4.50, 0.05),
    ]
    s_vals = [sa, 0.5 * (sa + sb), sb]
    # Build 2D quadrature on [0, 12] x [-12, 12] covering core + tail; refine around z=0!
    r_br = [0.0, 0.25, 0.6, 1.0, 1.4, 1.8, 2.3, 3.0, 4.0, 5.5, 7.5, 10.0, 12.5]
    # Fine z panels near 0 because w_s has width (nu-s)/k ~ 0.01..0.05!
    zp_br = [0.0, 0.002, 0.008, 0.025, 0.07, 0.18, 0.4, 0.8, 1.5, 2.5, 4.0, 6.5, 10.0, 12.5]
    z_br = sorted(set([-x for x in zp_br] + zp_br))
    xg, wg = np.polynomial.legendre.leggauss(8)
    rs = np.concatenate([0.5 * (b + a) + 0.5 * (b - a) * xg for a, b in zip(r_br[:-1], r_br[1:])])
    wrs = np.concatenate([0.5 * (b - a) * wg for a, b in zip(r_br[:-1], r_br[1:])])
    zs = np.concatenate([0.5 * (b + a) + 0.5 * (b - a) * xg for a, b in zip(z_br[:-1], z_br[1:])])
    wzs = np.concatenate([0.5 * (b - a) * wg for a, b in zip(z_br[:-1], z_br[1:])])
    RR, ZZ = np.meshgrid(rs, zs, indexing="ij")
    WW = (wrs * rs)[:, None] * wzs[None, :]
    Q_grid = eval_q_arr(RR, ZZ)
    NU_grid = nu_arr(np.hypot(RR, ZZ))

    max_ratio = 0.0
    for (rho, z) in samples:
        qx = eval_q(rho, z)
        # Compute |K^(1)(x, y)| once per x!
        absK = np.empty_like(RR)
        for i in range(0, RR.shape[0], 12):
            absK[i:i+12] = np.abs(K1_kernel_point(rho, z, RR[i:i+12], ZZ[i:i+12], n_phi=64))
        ratios = []
        for sv in s_vals:
            a = NU_grid - sv
            ws = a / (a * a + (k * ZZ)**2)
            Ixs = float(np.sum(absK * ws * Q_grid * WW))
            ratios.append(Ixs / qx)
            max_ratio = max(max_ratio, Ixs / qx)
        print(f"  x=({rho:4.2f},{z:4.2f}) q(x)={qx:.5f} | I/q at s=[sa,mid,sb]: {[round(r,4) for r in ratios]}  (slack vs {th_cert:.3f}: {th_cert - max(ratios):+.4f})")
    print(f"  MAX sampled I(x,s)/q(x) = {max_ratio:.5f} vs certified theta = {th_cert:.5f} -> {'OK' if max_ratio <= th_cert else 'VIOLATION!'}")


def check_2iii_ktab(re, ze):
    print("\n=== (2)(iii) Spot-check 8 entries of tab_d1_{0,1,2}_3.npz (Abar >= sup |K^(1)_reg|) ===")
    parts = [np.load(f"{SCHUR}/tab_d1_{p}_3.npz") for p in range(3)]
    xs = np.concatenate([p["xs"] for p in parts]); o = np.argsort(xs)
    xs = xs[o]
    Abar = np.concatenate([p["Abar"] for p in parts])[o]
    mnear = np.concatenate([p["mnear"] for p in parts])[o]
    phi_hi = parts[0]["phi_hi"]
    # Verify mnear is bounded and phi_hi sorted
    assert np.all(np.diff(phi_hi) >= 0), "phi_hi not sorted!"
    nr = len(re) - 1; nz = len(ze) - 1
    Rlo = np.repeat(re[:-1], nz); Rhi = np.repeat(re[1:], nz)
    Zlo = np.tile(ze[:-1], nr); Zhi = np.tile(ze[1:], nr)

    rng = np.random.default_rng(123)
    # Pick mix of mnear==0 (separated, near, far) and mnear>0 (diagonal & adjacent)
    n_x = len(xs)
    test_pairs = [
        (0, int(xs[0])),                        # diagonal near origin (mnear > 0)
        (n_x // 4, int(xs[n_x // 4])),          # diagonal mid-grid (mnear > 0)
        (n_x // 4, int(xs[n_x // 4]) + 1),      # adjacent in z (mnear >= 0)
        (n_x // 4, int(xs[n_x // 4]) + 3),      # slightly separated
        (n_x // 4, int(xs[n_x // 4]) + nz),     # adjacent in rho
        (100, 1000),                            # well-separated
        (500, 2000),                            # well-separated
        (1200, 2500),                           # outer region
    ]
    for (ix, jy) in test_pairs:
        gi = int(xs[ix])
        ab = float(Abar[ix, jy])
        mn = int(mnear[ix, jy])
        pstar = float(phi_hi[mn]) if mn > 0 else 0.0
        # Sample 120 random points + corners inside box_i x cell_j
        r1 = rng.uniform(Rlo[gi], Rhi[gi], 120)
        z1 = rng.uniform(Zlo[gi], Zhi[gi], 120)
        r2 = rng.uniform(Rlo[jy], Rhi[jy], 120)
        z2 = rng.uniform(Zlo[jy], Zhi[jy], 120)
        # Note phi* in exact code is nodes[mn], which is <= phi_hi[mn] (tiny difference ~1e-16)
        # Check exact K^(1)_reg with drop_k2_below = pstar
        vals = np.abs([K1_kernel_point(a, b, c, d, n_phi=64, drop_k2_below=pstar) for a, b, c, d in zip(r1, z1, r2, z2)])
        mx = float(np.max(vals))
        ratio = mx / ab if ab > 0 else np.inf
        print(f"  pair (ix={ix:4d}, jy={jy:4d}) mnear={mn:2d} (phi*={pstar:.4e}): max_sample={mx:.6e}, Abar={ab:.6e}, ratio={ratio:.4f} {'OK' if mx <= ab * 1.001 else 'CHECK!'}")


def check_2iv_om(re, ze, cert):
    print("\n=== (2)(iv) Spot-check 6 entries of om (om[n, ir, iz] >= sup_s int_cell w_s rho drho dz) ===")
    k = 38.0
    sints = cert["sints"]
    om = cert["om"]
    nzh = (len(ze) - 1) // 2
    zp = ze[nzh:]
    tests = [
        (0, 0, 0),       # s near 0, origin corner z=0
        (30, 0, 0),      # s -> nu0, origin corner z=0
        (24, 10, 0),     # worst s-interval, rho~1.05, z=0
        (24, 15, 0),     # worst s-interval, rho~1.55, z=0
        (24, 15, 5),     # worst s-interval, rho~1.55, z~0.55
        (30, 45, 20),    # s -> nu0, outer cell
    ]
    xg, wg = np.polynomial.legendre.leggauss(24)
    for (n, ir, iz) in tests:
        sa, sb = sints[n]
        r1, r2 = re[ir], re[ir + 1]
        z1, z2 = zp[iz], zp[iz + 1]
        # Geometric z panels if z1 == 0
        if z1 == 0.0:
            zbr = [0.0] + [z2 * 2.0**(-m) for m in range(12, -1, -1)]
        else:
            zbr = [z1, z2]
        rs = 0.5 * (r2 + r1) + 0.5 * (r2 - r1) * xg
        wrs = 0.5 * (r2 - r1) * wg * rs
        zs = np.concatenate([0.5 * (b + a) + 0.5 * (b - a) * xg for a, b in zip(zbr[:-1], zbr[1:])])
        wzs = np.concatenate([0.5 * (b - a) * wg for a, b in zip(zbr[:-1], zbr[1:])])
        RR, ZZ = np.meshgrid(rs, zs, indexing="ij")
        WW = wrs[:, None] * wzs[None, :]
        NU = nu_arr(np.hypot(RR, ZZ))
        # Test 9 s values inside [sa, sb) (clip strictly below NU0)
        hi_s = min(sb, NU0 - 1e-9)
        s_grid = np.linspace(sa, hi_s, 9)
        mx = 0.0
        for sv in s_grid:
            a = NU - sv
            ws = a / (a * a + (k * ZZ)**2)
            mx = max(mx, float(np.sum(ws * WW)))
        cert_val = float(om[n, ir, iz])
        print(f"  (n={n:2d}, ir={ir:2d}, iz={iz:2d}) s=[{sa:.3f},{sb:.3f}] cell=[{r1:.2f},{r2:.2f}]x[{z1:.2f},{z2:.2f}]: max_true={mx:.6e}, om={cert_val:.6e}, ratio={mx/cert_val:.4f} {'OK' if mx <= cert_val else 'VIOLATION!'}")


def check_3_criterionB_norm():
    print("\n=== (3) Independent mu-exact estimate of ||w_s^{1/2} K w_s^{1/2}||_S at k=18, 20, 30, 38, 40 ===")
    from scipy.special import lpmv
    ss, ws = [], []
    for a, b, n in [(0.0, 0.5, 6), (0.5, 1.8, 8), (1.8, 3.8, 8), (3.8, 6.5, 4)]:
        x, w = np.polynomial.legendre.leggauss(n)
        ss.append(0.5 * (b + a) + 0.5 * (b - a) * x)
        ws.append(0.5 * (b - a) * w)
    s = np.concatenate(ss); w = np.concatenate(ws); wt = np.sqrt(w) * s
    N_r = len(s); L_max = 12; dim = N_r * L_max; nu_s = nu_arr(s)

    x, wx = np.polynomial.legendre.leggauss(36)
    K = np.zeros((dim, dim))
    for i in range(L_max):
        ell = i + 1
        S1, S2 = s[:, None], s[None, :]
        rlo, rhi = np.abs(S1 - S2), S1 + S2
        r = 0.5 * (rhi + rlo)[:, :, None] + 0.5 * (rhi - rlo)[:, :, None] * x[None, None, :]
        dr = 0.5 * (rhi - rlo)[:, :, None] * wx[None, None, :]
        mu = np.clip((S1[:, :, None]**2 + S2[:, :, None]**2 - r**2) / (2 * S1[:, :, None] * S2[:, :, None]), -1.0, 1.0)
        r_safe = np.maximum(r, 1e-30)
        rk1 = C1 * np.exp(-0.25 * (S1[:, :, None]**2 + S2[:, :, None]**2)) * r**2
        rk2 = C2 * np.exp(-0.125 * r**2 - 0.125 * (S1[:, :, None]**2 - S2[:, :, None]**2)**2 / r_safe**2)
        kl = (2 * np.pi / (S1 * S2)) * np.sum((rk2 - rk1) * lpmv(0, ell, mu) * dr, axis=2)
        sl = slice(i * N_r, (i + 1) * N_r)
        K[sl, sl] = wt[:, None] * kl * wt[None, :]
    ek, vk = np.linalg.eigh(K)
    Khalf = vk @ (np.sqrt(np.maximum(ek, 0.0))[:, None] * vk.T)

    edges = [0.0, 1e-4, 1e-3, 1e-2, 0.05, 0.2, 0.5, 1.0]
    xm, wm = np.polynomial.legendre.leggauss(24)
    mu_pos = np.concatenate([0.5 * (b + a) + 0.5 * (b - a) * xm for a, b in zip(edges[:-1], edges[1:])])
    w_pos = np.concatenate([0.5 * (b - a) * wm for a, b in zip(edges[:-1], edges[1:])])
    Y = np.array([np.sqrt((2 * l + 1) / (2 * l * (l + 1))) * lpmv(1, l, mu_pos) for l in range(1, L_max + 1)])
    idx = np.arange(L_max); mask = ((idx[:, None] - idx[None, :]) % 2) == 0

    for k in [18.0, 20.0, 30.0, 38.0, 40.0]:
        W = np.zeros((dim, dim))
        for j, sj in enumerate(s):
            a = nu_s[j] - (NU0 - 0.001)
            wj = (a / (a * a + (k * sj * mu_pos)**2)) * (2.0 * w_pos)
            Mloc = ((Y * wj[None, :]) @ Y.T) * mask
            for p in range(L_max):
                for q in range(L_max):
                    if mask[p, q]:
                        W[p * N_r + j, q * N_r + j] = Mloc[p, q]
        top = float(np.linalg.eigvalsh(Khalf @ W @ Khalf)[-1])
        print(f"  k={k:4.1f} (s=nu0-0.001): top eig = {top:.5f}")


def main():
    re, ze = make_d1_edges()
    cert = np.load(f"{SCHUR}/cert_d1_k38.npz")
    jres = json.load(open(f"{SCHUR}/check_d1_k38.json"))
    check_2i_normalization()
    check_2ii_schur_samples(re, ze, cert, jres)
    check_2iii_ktab(re, ze)
    check_2iv_om(re, ze, cert)
    check_3_criterionB_norm()


if __name__ == "__main__":
    main()
