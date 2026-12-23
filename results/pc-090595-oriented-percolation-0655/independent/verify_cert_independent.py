#!/usr/bin/env python3
"""Independent exact rational verification of cert/certificate.json
(Request 3, parts (a)-(d)). Uses ONLY stdlib json, fractions.Fraction, and math/time.
Does NOT import cert/exact.py or cert/verify.py.
"""
from fractions import Fraction as Q
import json
import os  # packaging: certificate path made relative
import time


def compute_exact_f_table(pn: int, pd: int, K: int):
    """Exact integer DP for f_{h, h'} with p = pn/pd, depth K, h, h' in 1..K.
    Single vertex at (b=0, a=0); each occupied site (b, a) sends bonds to
    (b, a+1) and (b+1, a+1), open independently with prob p = pn/pd.
    f_{h, h'} = P(no occupied site at depth K, and no occupied site with
                  b >= h or a - b >= h' at any depth 1 <= a <= K-1).
    Uses exact integers: D = pd^2, C = (D, (pd-pn)*pd, (pd-pn)^2).
    """
    sn = pd - pn
    D = pd * pd
    C = (D, sn * pd, sn * sn)
    # Total children across depths a = 1..K is sum_{a=1}^K (a+1) = K*(K+3)/2
    total_children = K * (K + 3) // 2
    denom = D ** total_children

    table = [[None] * K for _ in range(K)]

    for h in range(1, K + 1):
        for hp in range(h, K + 1):
            # Active allowed range at depth a (1 <= a <= K-1):
            #   0 <= b <= a, b < h, a - b < hp  <==>  max(0, a - hp + 1) <= b <= min(a, h - 1)
            # At depth a = K, NO occupied site is allowed.
            # State representation: dict mapping bitmask (over [alo, ahi]) -> exact integer mass.
            # At depth a = 0: alo=0, ahi=0, bit 0 occupied.
            M = [0, 1]
            alo, ahi = 0, 0
            # Track exact exponent of D accumulated so far for sanity check
            d_exp = 0
            for t in range(K):
                a_next = t + 1
                if a_next < K:
                    nlo = max(0, a_next - hp + 1)
                    nhi = min(a_next, h - 1)
                else:
                    nlo, nhi = 1, 0  # empty allowed set at depth K

                # Sweep children j = 0 .. a_next one at a time in place!
                # Maintain a flat list `cur` indexed by:
                #   bits for already-created allowed children in [nlo, j-1]
                #   bits for still-needed parents in [max(alo, j), ahi]
                #   plus 1 bit for p_{j-1} when alo <= j-1 <= ahi.
                # Simpler and super fast (since width <= 10, len(M) <= 1024):
                #   First multiply by C[d_j] for all forbidden children j in [0..a_next] outside [nlo, nhi].
                #   Then introduce allowed children j in [nlo, nhi] one by one via a clean list!
                w_in = ahi - alo + 1
                # Apply forbidden children (and trivial d=0 children multiply by D)
                n_forb = 0
                for j in range(a_next + 1):
                    if nlo <= j <= nhi:
                        continue
                    n_forb += 1
                    has_p0 = (alo <= j <= ahi)
                    has_p1 = (alo <= j - 1 <= ahi)
                    if not has_p0 and not has_p1:
                        M = [v * D for v in M]
                        continue
                    b0 = (j - alo) if has_p0 else -1
                    b1 = (j - 1 - alo) if has_p1 else -1
                    new_M = [0] * len(M)
                    for mask, v in enumerate(M):
                        if v:
                            cnt = ((mask >> b0) & 1 if b0 >= 0 else 0) + ((mask >> b1) & 1 if b1 >= 0 else 0)
                            new_M[mask] = v * C[cnt]
                    M = new_M
                d_exp += n_forb

                if nlo > nhi:
                    # Extinction probability is sum of all remaining masses
                    M = [sum(M)]
                    break

                # Now process allowed children j = nlo .. nhi sequentially!
                # Keep a dictionary or array where we maintain:
                #   parent bits from [p_lo, ahi] where p_lo starts at max(alo, nlo - 1)
                #   child bits added one by one.
                # Use compact bit positions:
                #   First drop any parent bit < nlo - 1 (not needed by any j >= nlo).
                p_drop = max(0, (nlo - 1) - alo)
                if p_drop > 0:
                    # Sum over dropped low bits!
                    stride = 1 << p_drop
                    new_len = len(M) >> p_drop
                    M = [sum(M[i * stride : (i + 1) * stride]) for i in range(new_len)]
                    alo = nlo - 1

                # Now alo >= nlo - 1 (or alo > nlo - 1). For each j from nlo to nhi:
                # Shift in child bit c_j, and immediately marginalize out parent bit p_{j-1}
                # (which is no longer needed for any j' > j)!
                # Wait: represent state as (remaining_parents, created_children):
                #   bit index 0 .. c_len-1 : created children [nlo, j-1]
                #   bit index c_len .. c_len+p_len-1 : remaining parents [p_cur_lo, p_cur_hi]
                # Even simpler: maintain dict is slow? No, max 1024 entries! Actually flat list
                # with explicit bit mapping is 10x faster and crystal clear:
                #   Track `cur_parents` range [p_lo, p_hi] and `c_len` (number of created children).
                p_lo, p_hi = alo, ahi
                # Re-index so children occupy low bits (initially 0 bits) and parents occupy high bits:
                cur = M  # c_len = 0, p_lo..p_hi occupies bits 0..(p_hi-p_lo)
                c_len = 0
                for j in range(nlo, nhi + 1):
                    # Needs parents j-1 and j (if inside [p_lo, p_hi]).
                    # After emitting child j, parent j-1 (if == p_lo) can be marginalized out!
                    has_p_prev = (p_lo <= j - 1 <= p_hi)
                    has_p_curr = (p_lo <= j <= p_hi)
                    # Determine if p_lo is dropped right after this step
                    drop_prev = (p_lo == j - 1)
                    p_len = p_hi - p_lo + 1
                    new_p_lo = p_lo + (1 if drop_prev else 0)
                    new_p_len = p_hi - new_p_lo + 1
                    new_c_len = c_len + 1
                    nxt = [0] * (1 << (new_c_len + new_p_len))
                    c_mask = (1 << c_len) - 1
                    b_prev = (j - 1 - p_lo) if has_p_prev else -1
                    b_curr = (j - p_lo) if has_p_curr else -1
                    c_new_bit = 1 << c_len
                    for st, v in enumerate(cur):
                        if not v:
                            continue
                        p_bits = st >> c_len
                        c_bits = st & c_mask
                        cnt = ((p_bits >> b_prev) & 1 if b_prev >= 0 else 0) + ((p_bits >> b_curr) & 1 if b_curr >= 0 else 0)
                        c0 = C[cnt]
                        c1 = D - c0
                        new_p_bits = (p_bits >> 1) if drop_prev else p_bits
                        base = c_bits | (new_p_bits << new_c_len)
                        nxt[base] += v * c0
                        nxt[base | c_new_bit] += v * c1
                    cur = nxt
                    c_len = new_c_len
                    p_lo = new_p_lo
                    d_exp += 1

                # Drop any remaining parent bits above c_len (not needed for next layer)
                keep_mask = (1 << c_len) - 1
                if len(cur) > (1 << c_len):
                    new_M = [0] * (1 << c_len)
                    for st, v in enumerate(cur):
                        if v:
                            new_M[st & keep_mask] += v
                    M = new_M
                else:
                    M = cur
                alo, ahi = nlo, nhi

            val = Q(M[0], D ** d_exp)
            table[h - 1][hp - 1] = val
            table[hp - 1][h - 1] = val
    return table


def poly_add(a, b, sign=1):
    n = max(len(a), len(b))
    out = [Q(0)] * n
    for i, v in enumerate(a):
        out[i] += v
    for i, v in enumerate(b):
        out[i] += sign * v
    while len(out) > 1 and out[-1] == 0:
        out.pop()
    return out


def poly_mul(a, b):
    out = [Q(0)] * (len(a) + len(b) - 1)
    for i, x in enumerate(a):
        if x == 0:
            continue
        for j, y in enumerate(b):
            if y != 0:
                out[i + j] += x * y
    while len(out) > 1 and out[-1] == 0:
        out.pop()
    return out


def poly_scale(a, c):
    if c == 0:
        return [Q(0)]
    return [x * c for x in a]


def fmt_15(x: Q) -> str:
    # Exact rounded decimal string to 15 decimal digits (truncation-safe via scaled integer)
    scale = 10 ** 15
    n = (x.numerator * scale + x.denominator // 2) // x.denominator
    return f"{n // scale}.{n % scale:015d}"


def main():
    cert_path = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "cert", "certificate.json")
    with open(cert_path) as f:
        cert = json.load(f)

    p = Q(cert["pn"], cert["pd"])
    s = 1 - p
    w = (s * s) / (p * p)
    m = Q(1) / (p * p)
    K_depth = cert["K"]
    phi_hat = [[Q(x) for x in row] for row in cert["phi"]]
    hats = {k: [Q(x) for x in v] for k, v in cert["hats"].items()}

    print("=== Independent Exact Verification of PC-090595 Certificate ===")
    print(f"p = {p} ({float(p)}), s = {s}, K = {K_depth}, w = {w}, m = {m}\n")

    # ------------------------------------------------------------------
    # (a) Exact recomputation of f_{h, h'} and comparison to phi_hat
    # ------------------------------------------------------------------
    t0 = time.perf_counter()
    f_tab = compute_exact_f_table(cert["pn"], cert["pd"], K_depth)
    dt_a = time.perf_counter() - t0

    tol = Q(1, 10 ** 12)
    min_diff = Q(1)
    max_diff = Q(-1)
    all_a_ok = True
    for i in range(K_depth):
        for j in range(K_depth):
            diff = phi_hat[i][j] - (1 - f_tab[i][j])
            if diff < min_diff:
                min_diff = diff
            if diff > max_diff:
                max_diff = diff
            if not (Q(0) <= diff < tol):
                all_a_ok = False
                print(f"  FAIL (a) at ({i+1},{j+1}): diff = {float(diff):.6e}")

    # Extra check: symmetry of phi_hat and monotonicity in h, h'
    sym_ok = all(phi_hat[i][j] == phi_hat[j][i] for i in range(K_depth) for j in range(K_depth))
    f_sym_ok = all(f_tab[i][j] == f_tab[j][i] for i in range(K_depth) for j in range(K_depth))
    print(f"(a) Table f_{{h,h'}} recomputed in {dt_a:.2f}s: {'PASS' if (all_a_ok and sym_ok and f_sym_ok) else 'FAIL'}")
    print(f"    symmetry(phi_hat)={sym_ok}, symmetry(f)={f_sym_ok}")
    print(f"    min(phi_hat - (1 - f)) = {float(min_diff):.6e} (>= 0)")
    print(f"    max(phi_hat - (1 - f)) = {float(max_diff):.6e} (< 1e-12)")
    print(f"    1 - f_{{10,10}} = {fmt_15(1 - f_tab[9][9])}  (phi_hat = {fmt_15(phi_hat[9][9])})")
    print(f"    1 - f_{{1,1}}   = {fmt_15(1 - f_tab[0][0])}  (phi_hat = {fmt_15(phi_hat[0][0])})")
    print(f"    1 - f_{{3,7}}   = {fmt_15(1 - f_tab[2][6])}  (phi_hat = {fmt_15(phi_hat[2][6])})\n")

    # ------------------------------------------------------------------
    # (b) Build Y, Z of r z U^2 - Y U + Z = 0 directly from defining identity
    # ------------------------------------------------------------------
    r = phi_hat[K_depth - 1][K_depth - 1]
    J = hats["J"]
    K_poly = hats["K"]
    Lam = hats["Lam"]
    Lam0 = hats["Lam0"]
    Gam = hats["Gam"]

    # Express L, e, G as A(z)*U + B(z)
    LU, LC = [p, s], [-p * w]
    eU, eC = [Q(-1), Q(1)], [w]
    GU, GC = [p * p, -s * s], [-s * s]

    def lin_add(t1, t2, sign=1):
        return (poly_add(t1[0], t2[0], sign), poly_add(t1[1], t2[1], sign))

    def lin_mul_poly(t, poly):
        return (poly_mul(t[0], poly), poly_mul(t[1], poly))

    def lin_mul_lin(t1, t2):
        # (A1 U + B1)(A2 U + B2) = (A1 A2) U^2 + (A1 B2 + B1 A2) U + (B1 B2)
        u2 = poly_mul(t1[0], t2[0])
        u1 = poly_add(poly_mul(t1[0], t2[1]), poly_mul(t1[1], t2[0]))
        u0 = poly_mul(t1[1], t2[1])
        return u2, u1, u0

    # LHS = G * (m - r e - K)
    m_minus_K = poly_add([m], K_poly, -1)
    fac_m = lin_add(([Q(0)], m_minus_K), (poly_scale(eU, r), poly_scale(eC, r)), -1)
    lhs_u2, lhs_u1, lhs_u0 = lin_mul_lin((GU, GC), fac_m)

    # RHS = (1/m) * [Lam * (m L - K L + e J) + Lam0 * (m - r e - K)] + (Gam + L) * (r L + J)
    m_minus_K_L = lin_mul_poly((LU, LC), m_minus_K)
    eJ = lin_mul_poly((eU, eC), J)
    bracket = lin_add(m_minus_K_L, eJ, +1)
    term1 = lin_mul_poly(bracket, poly_scale(Lam, Q(1) / m))
    term2 = lin_mul_poly(fac_m, poly_scale(Lam0, Q(1) / m))
    rhs_lin = lin_add(term1, term2, +1)

    gam_plus_L = lin_add(([Q(0)], Gam), (LU, LC), +1)
    rL_plus_J = lin_add((poly_scale(LU, r), poly_scale(LC, r)), ([Q(0)], J), +1)
    t3_u2, t3_u1, t3_u0 = lin_mul_lin(gam_plus_L, rL_plus_J)

    rhs_u2 = t3_u2
    rhs_u1 = poly_add(rhs_lin[0], t3_u1, +1)
    rhs_u0 = poly_add(rhs_lin[1], t3_u0, +1)

    # Equation: (RHS - LHS) = 0  <==>  X U^2 - Y U + Z = 0
    X = poly_add(rhs_u2, lhs_u2, -1)
    Y = poly_add(lhs_u1, rhs_u1, +1)  # Wait: coeff of U in (RHS - LHS) is (rhs_u1 - lhs_u1) = -Y => Y = lhs_u1 - rhs_u1!
    Y = poly_add(lhs_u1, rhs_u1, -1)
    Z = poly_add(rhs_u0, lhs_u0, -1)

    X_expected = [Q(0), r]
    x_ok = (X == X_expected)
    y0_ok = (Y[0] == 1)
    z0_ok = (Z[0] == w)
    # Solve r z U^2 - Y U + Z = 0 formally for U[0..44] (so a[1..45])
    # At degree d >= 0:  r * sum_{i=0}^{d-1} U_i U_{d-1-i} - sum_{i=0}^d Y_i U_{d-i} + Z_d = 0
    # Since Y_0 = 1:  U_d = Z_d + r * sum_{i=0}^{d-1} U_i U_{d-1-i} - sum_{i=1}^d Y_i U_{d-i}
    N_A = 45
    U = []
    for d in range(N_A):
        val = Z[d] if d < len(Z) else Q(0)
        for i in range(d):
            val += r * U[i] * U[d - 1 - i]
        for i in range(1, min(d + 1, len(Y))):
            val -= Y[i] * U[d - i]
        U.append(val)
    assert U[0] == w
    a = [Q(0)] + U  # a[1..45]

    print(f"(b) Quadratic extraction & a_1..a_45: {'PASS' if (x_ok and y0_ok and z0_ok) else 'FAIL'}")
    print(f"    X == [0, r]: {x_ok}  (X = {X})")
    print(f"    deg Y = {len(Y)-1}, deg Z = {len(Z)-1}, Y[0]={Y[0]}, Z[0]={Z[0]} (w={w})")
    print(f"    a_1  = {float(a[1]):.12f}, a_2  = {float(a[2]):.12f}, a_10 = {float(a[10]):.12f}")
    print(f"    a_44 = {float(a[44]):.12e}, a_45 = {float(a[45]):.12e}\n")

    # ------------------------------------------------------------------
    # (c) Independent left-to-right DP for Nb_n <= G_n (n = 1..40)
    # ------------------------------------------------------------------
    def ph(h, hp):
        return phi_hat[min(h, K_depth) - 1][min(hp, K_depth) - 1]

    G_seq = [Q(0)] + [p * p * a[n + 1] - s * s * a[n] for n in range(1, 41)]
    L_seq = [Q(0)] + [s * a[n] + p * a[n + 1] for n in range(1, 41)]
    e_seq = [Q(0)] + [a[n] - a[n + 1] for n in range(1, 41)]

    # Left-to-right DP: S[d] = p^2 * (L_d + sum_{h=1}^{d-1} e_h * ph(h, d-h) * S[d-h])
    # Nb[n] = sum_{d=1}^{n-1} L_{n-d} * ph(n-d, d) * S[d]
    # Note: here n = j - i in 1..40 (for n=1, empty sum => Nb[1] = 0).
    S_dp = [Q(0)] * 41
    Nb = [Q(0)] * 41
    all_c_ok = True
    min_rel_margin = None
    min_rel_n = None
    for n in range(1, 41):
        # Compute Nb[n] using S_dp[1..n-1]
        nb = Q(0)
        for d in range(1, n):
            nb += L_seq[n - d] * ph(n - d, d) * S_dp[d]
        Nb[n] = nb
        if nb > G_seq[n]:
            all_c_ok = False
            print(f"  FAIL (c) at n={n}: Nb_n - G_n = {float(nb - G_seq[n]):+.6e}")
        if n >= 2:
            rel = (G_seq[n] - nb) / G_seq[n]
            if min_rel_margin is None or rel < min_rel_margin:
                min_rel_margin = rel
                min_rel_n = n
        # Compute S_dp[n]
        ssum = L_seq[n]
        for h in range(1, n):
            ssum += e_seq[h] * ph(h, n - h) * S_dp[n - h]
        S_dp[n] = (p * p) * ssum

    print(f"(c) Left-to-right DP Nb_n <= G_n for n=1..40: {'PASS' if all_c_ok else 'FAIL'}")
    print(f"    n=1: Nb_1 = {Nb[1]}, G_1 = {float(G_seq[1]):.12e} (exact G_1 >= 0: {G_seq[1] >= 0})")
    print(f"    min_{{2<=n<=40}} (G_n - Nb_n) / G_n = {float(min_rel_margin):.12e}  (at n={min_rel_n})")
    print(f"    n=2:  (G-Nb)/G = {float((G_seq[2]-Nb[2])/G_seq[2]):.12e}")
    print(f"    n=10: (G-Nb)/G = {float((G_seq[10]-Nb[10])/G_seq[10]):.12e}")
    print(f"    n=20: (G-Nb)/G = {float((G_seq[20]-Nb[20])/G_seq[20]):.12e}")
    print(f"    n=40: (G-Nb)/G = {float((G_seq[40]-Nb[40])/G_seq[40]):.12e}\n")

    # ------------------------------------------------------------------
    # (d) Exact monotonicity of a_1..a_45, polynomial P = Y^2 - 4 r z Z, Y(1) < 2r
    # ------------------------------------------------------------------
    mono_ok = all(a[n] > a[n + 1] > 0 for n in range(1, 45))
    P = poly_add(poly_mul(Y, Y), poly_mul([Q(0), 4 * r], Z), -1)
    P0_ok = (P[0] == 1)
    P1_neg = (P[1] < 0)
    Pi_nonneg = all(P[i] >= 0 for i in range(2, len(P)))
    sum_i_Pi = sum(i * P[i] for i in range(2, len(P)))
    dom_ok = (-P[1] > sum_i_Pi)
    P_at_1 = sum(P)
    P_at_1_pos = (P_at_1 > 0)
    Y_at_1 = sum(Y)
    Y_ok = (Y_at_1 < 2 * r)
    rho_lower = 1 - Y_at_1 / (2 * r)

    # Also check the exact tail lemma hypotheses on b_1..b_46 for completeness (quick check)
    all_d_ok = mono_ok and P0_ok and P1_neg and Pi_nonneg and dom_ok and P_at_1_pos and Y_ok
    print(f"(d) Exact polynomial & monotonicity checks: {'PASS' if all_d_ok else 'FAIL'}")
    print(f"    a_n > a_{{n+1}} > 0 for 1 <= n <= 44: {mono_ok}")
    print(f"    deg P = {len(P) - 1}")
    print(f"    P(0) = {P[0]} (==1: {P0_ok})")
    print(f"    P_1  = {float(P[1]):.15f} (<0: {P1_neg})")
    print(f"    min_{{i>=2}} P_i = {float(min(P[2:])):.6e} (>=0: {Pi_nonneg})")
    print(f"    -P_1 - sum_{{i>=2}} i P_i = {float(-P[1] - sum_i_Pi):.15f} (>0: {dom_ok})")
    print(f"    P(1) = {float(P_at_1):.15f} (>0: {P_at_1_pos})")
    print(f"    Y(1) = {float(Y_at_1):.15f}, 2r = {float(2*r):.15f} (Y(1) < 2r: {Y_ok})")
    print(f"    1 - Y(1)/(2r) = {float(rho_lower):.15f}")

    # Also print exact base coefficients needed to check the tail lemma (e) if informative
    D_deg = len(P) - 1
    c1 = -P[1]
    sum_2_ci = sum(P[i] * (2 ** (i - 1)) for i in range(2, D_deg + 1))
    print(f"\n    [Extra info for (e)] D={D_deg}, c1={float(c1):.12f}, sum_{{i>=2}} 2^{{i-1}} c_i = {float(sum_2_ci):.12f}")
    # Check smallest n0 >= ceil(3*D/2) where (1 - 3/(2*n0))*c1 - sum_2_ci >= 1/2
    n0_min = (3 * D_deg + 1) // 2
    lhs_n0 = (1 - Q(3, 2 * n0_min)) * c1 - sum_2_ci
    print(f"    At n0 = {n0_min}: (1 - 3/(2*n0))*c1 - sum 2^{{i-1}} c_i = {float(lhs_n0):.12f}")
    # Also compute b_1..b_46 from S^2 = P to inspect the base window
    # Wait: check at n0 = 46!
    print(f"    At n0 = 46: (1 - 3/92)*c1 - sum 2^{{i-1}} c_i = {float((1 - Q(3, 92))*c1 - sum_2_ci):.12f}")


if __name__ == "__main__":
    main()
