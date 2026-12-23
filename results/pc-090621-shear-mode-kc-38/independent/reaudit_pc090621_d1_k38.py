"""Independent re-audit of regenerated PC-090621 d1/k=38 certificate.

Zero imports from schur/ (reads only .npz/.json).
Checks:
  (2) Dense check of formerly broken entries Abar[0, 66] and Abar[0, 67].
  (3) Full scan of tab_d1_{0,1,2}_3.npz (dtype, zero/subnormal/nonfinite/mnear)
      + 3000+ sampled box pairs (1500 global + 1500 neighbors within 3 cells)
      + near-origin touching-axis pairs (rho<=0.4, z<=0.4) vs |K^(1)_reg|.
  (4) Full independent recomputation of Prop. 11 (I) for all 4489 x-boxes and (II)
      exterior row for s-interval indices [0, 24, 30], comparing against check_d1_k38.json.
"""
import json, math, time
import numpy as np

import os
SCHUR = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "schur")
PI = math.pi
C1 = 1.0 / math.sqrt(2.0 * PI)
C2 = 4.0 / math.sqrt(2.0 * PI)
NU0 = 4.0 * math.sqrt(2.0 * PI)


def nu_scalar(r):
    if r == 0.0:
        return NU0
    return 2.0 * PI * (math.sqrt(2.0 / PI) * math.exp(-0.5 * r * r) + (r + 1.0 / r) * math.erf(r / math.sqrt(2.0)))


def make_d1_edges():
    e = [0.0]
    for h, upto in [(0.1, 4.0), (0.2, 7.0), (0.25, 10.0)]:
        n = int(round((upto - e[-1]) / h))
        base = e[-1]
        for i in range(1, n + 1):
            e.append(round(base + i * h, 10))
    re = np.array(e, dtype=float)
    ze = np.array([-x for x in e[:0:-1]] + e, dtype=float)
    return re, ze


def K1_reg_batch(r1, z1, r2, z2, pstar, n_phi_panel=12):
    """Evaluate K^(1)_reg(x, y) = 2 int_0^pi (k2 * 1_{phi>=pstar} - k1) cos(phi) dphi
    for arrays r1, z1, r2, z2 and scalar/array pstar (in [0, pi])."""
    r1 = np.asarray(r1, dtype=float)
    z1 = np.asarray(z1, dtype=float)
    r2 = np.asarray(r2, dtype=float)
    z2 = np.asarray(z2, dtype=float)
    pstar = np.asarray(pstar, dtype=float)
    xg, wg = np.polynomial.legendre.leggauss(n_phi_panel)
    out = np.empty(r1.shape, dtype=float)
    base_breaks = [0.0, 1e-4, 2e-3, 0.02, 0.1, 0.4, PI / 2.0, PI]
    for idx in range(r1.size):
        a1, b1, a2, b2, ps = float(r1[idx]), float(z1[idx]), float(r2[idx]), float(z2[idx]), float(pstar[idx] if pstar.ndim > 0 else pstar)
        dr2 = (a1 - a2) ** 2 + (b1 - b2) ** 2
        D = abs((a1 * a1 + b1 * b1) - (a2 * a2 + b2 * b2))
        e1 = math.exp(-0.25 * (a1 * a1 + b1 * b1 + a2 * a2 + b2 * b2))
        breaks = sorted(set(base_breaks + ([ps] if 0.0 < ps < PI else [])))
        acc = 0.0
        for a, b in zip(breaks[:-1], breaks[1:]):
            if b - a <= 1e-15:
                continue
            phi = 0.5 * (b + a) + 0.5 * (b - a) * xg
            w = 0.5 * (b - a) * wg
            u2 = dr2 + 4.0 * a1 * a2 * (np.sin(0.5 * phi) ** 2)
            u = np.sqrt(np.maximum(u2, 1e-300))
            k1 = C1 * u * e1
            if ps > 0.0 and b <= ps + 1e-15:
                integ = -k1 * np.cos(phi)
            else:
                k2 = np.where(u2 > 1e-30, C2 * np.exp(-u2 / 8.0 - (D * D) / (8.0 * np.maximum(u2, 1e-30))) / u, 0.0)
                integ = (k2 - k1) * np.cos(phi)
            acc += 2.0 * float(np.sum(integ * w))
        out[idx] = acc
    return out


def K1_reg_single(a1, b1, a2, b2, ps, n_p=24):
    return float(K1_reg_batch(np.array([a1]), np.array([b1]), np.array([a2]), np.array([b2]), np.array([ps]), n_phi_panel=n_p)[0])


def main():
    t0 = time.time()
    re, ze = make_d1_edges()
    nr, nz = len(re) - 1, len(ze) - 1
    nzh = nz // 2
    Rlo = np.repeat(re[:-1], nz); Rhi = np.repeat(re[1:], nz)
    Zlo = np.tile(ze[:-1], nr); Zhi = np.tile(ze[1:], nr)

    parts = [np.load(f"{SCHUR}/tab_d1_{p}_3.npz") for p in range(3)]
    print("=== (3a) Full scan of tab_d1_{0,1,2}_3.npz ===")
    for p_i, p in enumerate(parts):
        ab = p["Abar"]
        mn = p["mnear"]
        print(f"  part {p_i}: Abar shape={ab.shape} dtype={ab.dtype}, mnear dtype={mn.dtype}, phi_hi dtype={p['phi_hi'].dtype}")
        print(f"    nonfinite={int((~np.isfinite(ab)).sum())}, neg={int((ab<0).sum())}, zero={int((ab==0).sum())}, "
              f"f32_subnormal={int(((ab>0)&(ab<np.finfo(np.float32).tiny)).sum())}, min={float(ab.min()):.3e}, max={float(ab.max()):.3e}, max_mnear={int(mn.max())}")
    xs = np.concatenate([p["xs"] for p in parts]); o = np.argsort(xs); xs = xs[o]
    Abar = np.concatenate([p["Abar"] for p in parts])[o].astype(np.float64)
    mnear = np.concatenate([p["mnear"] for p in parts])[o]
    phi_hi = parts[0]["phi_hi"].astype(np.float64)
    M = len(phi_hi) - 1
    assert np.array_equal(xs, np.where(Zlo >= 0)[0])
    assert int(mnear.max()) <= M and M == 44
    print(f"  Merged: {Abar.shape}, total entries={Abar.size}, mnear==44 count={int((mnear==44).sum())}, "
          f"min(Abar[mnear==44])={float(Abar[mnear==44].min()):.6e}, max(Abar[mnear==44])={float(Abar[mnear==44].max()):.6e}")

    # Quick center-point check on a broad sweep? Instead check centers for 4000 pairs + near-origin axis pairs.
    # (2) Check formerly broken entries Abar[0, 66] and Abar[0, 67] densely!
    print("\n=== (2) Dense check of formerly broken entries (ix=0, jy=66) and (ix=0, jy=67) ===")
    rng = np.random.default_rng(2026)
    for jy in [66, 67]:
        gi = int(xs[0])
        ab = float(Abar[0, jy])
        mn = int(mnear[0, jy])
        ps = float(phi_hi[mn])
        # 400 random interior + 16*16 extreme corner combos (r1,r2 in {lo,hi}, z1,z2 in {lo,hi})
        r1 = rng.uniform(Rlo[gi], Rhi[gi], 400)
        z1 = rng.uniform(Zlo[gi], Zhi[gi], 400)
        r2 = rng.uniform(Rlo[jy], Rhi[jy], 400)
        z2 = rng.uniform(Zlo[jy], Zhi[jy], 400)
        corners = np.array([(a, b, c, d)
                            for a in (Rlo[gi], Rhi[gi])
                            for b in (Zlo[gi], Zhi[gi])
                            for c in (Rlo[jy], Rhi[jy])
                            for d in (Zlo[jy], Zhi[jy])])
        r1 = np.concatenate([r1, corners[:, 0]])
        z1 = np.concatenate([z1, corners[:, 1]])
        r2 = np.concatenate([r2, corners[:, 2]])
        z2 = np.concatenate([z2, corners[:, 3]])
        vals = np.abs(K1_reg_batch(r1, z1, r2, z2, np.full_like(r1, ps), n_phi_panel=16))
        mx = float(vals.max())
        imax = int(np.argmax(vals))
        print(f"  (ix=0, jy={jy}) x=[{Rlo[gi]},{Rhi[gi]}]x[{Zlo[gi]},{Zhi[gi]}] y=[{Rlo[jy]},{Rhi[jy]}]x[{Zlo[jy]},{Zhi[jy]}] "
              f"mnear={mn} Abar={ab:.6f} max_sample={mx:.6f} ratio={mx/ab:.4f} (worst at ({r1[imax]:.3f},{z1[imax]:.3f})-({r2[imax]:.3f},{z2[imax]:.3f})) "
              f"-> {'PASS' if mx <= ab else 'FAIL!'}")

    # (3b) Sample 3000 random pairs (1500 global + 1500 neighbors within 3 cells) + near-origin axis-touching pairs!
    print("\n=== (3b) Sampled lower-bound check on |K^(1)_reg| / Abar ===")
    n_x = len(xs); n_y = nr * nz
    pairs = []
    # 1500 global random
    for _ in range(1500):
        ix = int(rng.integers(0, n_x))
        jy = int(rng.integers(0, n_y))
        pairs.append((ix, jy, "global"))
    # 1500 neighbor random (within ±3 in ir and iz)
    for _ in range(1500):
        ix = int(rng.integers(0, n_x))
        gi = int(xs[ix])
        ir0, iz0 = gi // nz, gi % nz
        ir1 = int(np.clip(ir0 + rng.integers(-3, 4), 0, nr - 1))
        iz1 = int(np.clip(iz0 + rng.integers(-3, 4), 0, nz - 1))
        pairs.append((ix, ir1 * nz + iz1, "neigh"))
    # Near-origin touching-axis pairs: x-boxes with rho_lo==0, z_hi<=0.4 OR z_lo==0, rho_hi<=0.4
    # paired with all y-cells having rho_hi<=0.4 and |z|<=0.4
    x_axis = [ix for ix in range(n_x)
              if (Rlo[xs[ix]] == 0.0 and Zhi[xs[ix]] <= 0.4 + 1e-9) or (Zlo[xs[ix]] == 0.0 and Rhi[xs[ix]] <= 0.4 + 1e-9)]
    y_axis = [jy for jy in range(n_y) if Rhi[jy] <= 0.4 + 1e-9 and max(abs(Zlo[jy]), abs(Zhi[jy])) <= 0.4 + 1e-9]
    for ix in x_axis:
        for jy in y_axis:
            pairs.append((ix, jy, "origin"))
    print(f"  Testing {len(pairs)} pairs (1500 global + 1500 neighbor + {len(x_axis)*len(y_axis)} origin-axis pairs)...")

    worst_ratio = 0.0
    worst_info = None
    violations = 0
    for kind_check in ["global", "neigh", "origin"]:
        sub = [p for p in pairs if p[2] == kind_check]
        ixs = np.array([p[0] for p in sub])
        jys = np.array([p[1] for p in sub])
        gis = xs[ixs]
        # Box centers
        r1 = 0.5 * (Rlo[gis] + Rhi[gis])
        z1 = 0.5 * (Zlo[gis] + Zhi[gis])
        r2 = 0.5 * (Rlo[jys] + Rhi[jys])
        z2 = 0.5 * (Zlo[jys] + Zhi[jys])
        mns = mnear[ixs, jys]
        pss = phi_hi[mns]
        abs_ab = Abar[ixs, jys]
        vals = np.abs(K1_reg_batch(r1, z1, r2, z2, pss, n_phi_panel=10))
        ratios = vals / np.maximum(abs_ab, 1e-300)
        k_max = int(np.argmax(ratios))
        bad = int(np.sum(vals > abs_ab * (1.0 + 1e-6)))
        violations += bad
        print(f"  [{kind_check:6s}] n={len(sub):4d}: max(sample/Abar)={ratios[k_max]:.4f} "
              f"(at ix={ixs[k_max]}, jy={jys[k_max]}, mnear={mns[k_max]}, val={vals[k_max]:.4e}, Abar={abs_ab[k_max]:.4e}), violations={bad}")
        if ratios[k_max] > worst_ratio:
            worst_ratio = float(ratios[k_max])
            worst_info = (kind_check, int(ixs[k_max]), int(jys[k_max]), int(mns[k_max]), float(vals[k_max]), float(abs_ab[k_max]))
    print(f"  OVERALL worst ratio={worst_ratio:.4f} {worst_info}, total violations={violations}")

    # (4) Independent full verification of Proposition 11 (I) and (II) for indices [0, 24, 30]!
    print("\n=== (4) Full independent verification of Prop. 11 (I) and (II) on cert_d1_k38.npz ===")
    cert = np.load(f"{SCHUR}/cert_d1_k38.npz")
    jres = json.load(open(f"{SCHUR}/check_d1_k38.json"))
    R0 = 10.0; Rc = 5.0
    # Mirror mapping: y-cell j = ir*nz + iz -> mirror x-box index ir*nzh + izh
    iz_all = np.tile(np.arange(nz), nr)
    ir_all = np.repeat(np.arange(nr), nz)
    izh = np.where(iz_all >= nzh, iz_all - nzh, nzh - 1 - iz_all)
    xmap = ir_all * nzh + izh

    # Near-part factor Sfac = C2 * 2 * sqrt(2 pi phi_hi)
    Sfac = C2 * 2.0 * np.sqrt(2.0 * PI * phi_hi)

    # Exterior constants from Lemma 10 / Prop. 11 (float64)
    WE = 1.0 / (nu_scalar(R0) - NU0)
    Cinf = 4.0 * PI * math.sqrt(8.0 * PI) * C2
    I1 = 8.0 * PI * (R0 * R0 + 4.0) * math.exp(-R0 * R0 / 4.0)
    I0 = I1 / R0

    Zalo = np.minimum(np.abs(Zlo), np.abs(Zhi))
    Zahi = np.maximum(np.abs(Zlo), np.abs(Zhi))
    yr_lo = np.hypot(Rlo, Zalo)
    yr_hi = np.hypot(Rhi, Zahi)
    xr_lo = yr_lo[xs]
    xr_hi = yr_hi[xs]
    d_i = np.minimum(R0 - Rhi[xs], R0 - Zhi[xs])
    T = np.empty(len(xs), dtype=float)
    for i in range(len(xs)):
        b1 = 16.0 * PI * C2 * math.exp(-d_i[i] ** 2 / 8.0)
        if xr_lo[i] > 0.0:
            b1 = min(b1, Cinf / xr_lo[i])
        T[i] = WE * (b1 + C1 * (xr_hi[i] * I0 + I1))

    core = yr_lo < Rc
    Rcp = float(yr_hi[core].max())
    WO = 1.0 / (nu_scalar(Rc) - NU0)
    outfac = WO * (Cinf / R0 + C1 * math.exp(-R0 * R0 / 4.0) * (R0 * (4.0 * PI) ** 1.5 + 32.0 * PI))
    gap = R0 - Rcp
    corefac = (C2 * math.exp(-gap * gap / 4.0) / gap + C1 * (R0 + Rcp) * math.exp(-R0 * R0 / 4.0)) * 2.0 * PI
    outer_x = ~core[xs]

    for n_idx in [0, 24, 30]:
        q = cert["q"][n_idx].astype(np.float64)
        qE = float(cert["qE"][n_idx])
        omy = cert["om"][n_idx].reshape(-1)[xmap].astype(np.float64)
        sgy = cert["sg"][n_idx].reshape(-1)[xmap].astype(np.float64)
        qy = q[xmap]
        assert np.all(q > 0) and qE > 0
        # Compute rows chunked
        rows = np.empty(len(xs), dtype=float)
        for c0 in range(0, len(xs), 512):
            c1 = min(c0 + 512, len(xs))
            Ab = Abar[c0:c1] * omy[None, :] + Sfac[mnear[c0:c1]] * sgy[None, :]
            rows[c0:c1] = Ab @ qy + T[c0:c1] * qE
        th_int = float((rows / q).max())
        imax = int(np.argmax(rows / q))
        qO = max(qE, float(q[outer_x].max()))
        MC = float(np.sum(omy[core] * qy[core]))
        th_ext = (qO * outfac + corefac * MC) / qE
        j_int = jres[n_idx]["theta_int"]
        j_ext = jres[n_idx]["theta_ext"]
        sa, sb = cert["sints"][n_idx]
        print(f"  idx={n_idx:2d} s=[{sa:.6f},{sb:.6f}]:")
        print(f"    theta_int: indep={th_int:.10f}  json={j_int:.10f}  diff={th_int-j_int:+.3e} (worst row ix={imax}, row0={rows[0]/q[0]:.6f})")
        print(f"    theta_ext: indep={th_ext:.10f}  json={j_ext:.10f}  diff={th_ext-j_ext:+.3e} (Rcp={Rcp:.6f}, qO={qO:.6f})")
        assert th_int <= j_int and th_ext <= j_ext, "independent exceeded certified!"

    print(f"\nDone in {time.time()-t0:.1f}s.")


if __name__ == "__main__":
    main()
