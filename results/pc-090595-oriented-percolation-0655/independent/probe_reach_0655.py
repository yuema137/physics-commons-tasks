#!/usr/bin/env python3
"""Quick FLOAT exploration for PC-090595 (target: p_c <= 0.655):
1. Compute exact (float64) single-vertex T-step extinction probabilities f_0(T) and
   displacement-bounded f_l(T) (1 <= l < T) for T = 5, 6, 7, 8, 9, 10 at p = 0.655 and 0.653.
2. Test paper2's exact quadratic criterion:
      X(z) = q z - d v(z)^2
      Y(z) = 1 - (1-q) w z - 2 (J(z) + d p w) v(z)
      Z(z) = w - d p^2 w^2 - 2 p w J(z)
      P(z) = Y(z)^2 - 4 X(z) Z(z)
   using the exact optimal J_h = delta_h L_h (iteratively fixed-pointed!).
   Check what p_c threshold is reached simply by increasing T = 5 -> 6 -> 7 -> 8 -> 9!
3. Test our INDEPENDENT improvement (left-to-right filtration):
   Replace the crude uniform interior factor q by the gap-dependent factor
      r_h = min(q, r + delta_h)  (for bulk sites at distance >= T from right endpoint j),
   and include the finite right-boundary defect explicitly via exact DP on {1..T-1}.
   Report the smallest p at which the bulk quadratic discriminant + coefficient
   monotonicity (a_1 >= a_2 >= ... > 0, rho > 0) hold!
"""
import numpy as np


def compute_fl(p: float, T: int):
    """Exact (float64) f_0(T) and f_l(T) for l=1..T-1 via forward DP (paper2 eq. 24)."""
    s = 1.0 - p
    q_miss = [1.0, s, s * s]  # P(empty | 0, 1, 2 parents)

    def run(cut: int):
        # State x encodes bits 0..min(cut, t)-1 at depth t
        M = np.array([0.0, 1.0], dtype=np.float64)
        for t in range(T):
            n_next = min(cut, t + 2)
            # Parent count d_j for j in 0..t+1: bit j + bit (j-1) of x
            # Vectorize over x and y using bit tricks? For T<=10, len(M)<=1024,
            # use direct per-child-bit transition (only t+2 steps of 2-way branching!!):
            # Start with array indexed by (parent bits j..t, new child bits 0..j-1)!
            # Actually standard bit-by-bit sweep (same trick as paper1 eq. 21) is O(T * 2^T)!!
            # Wait: at step t, introduce child bits j = 0, 1, ..., t+1 one by one!
            # Before introducing child j, we keep:
            #   child bits 0..j-1 (only up to cut bits; drop if >= cut by setting prob of 1 -> 0!)
            #   parent bits j-1..t (wait: need parent j-1 and parent j to sample child j!)
            # Let state be (child bits 0..min(j,cut)-1, parent bits max(0,j-1)..t).
            # That has AT MOST t+2 bits total = 2^{11} = 2048 floats! Instant for T = 10, 11, 12!
            A = M.copy()  # bits 0..n_in-1 are parent bits
            n_in = int(np.log2(len(A)))
            # Pad with dummy high bit 0 if n_in < t+1
            if n_in < t + 1:
                new_A = np.zeros(1 << (t + 1), dtype=np.float64)
                new_A[: len(A)] = A
                A = new_A
            # Now A has bits 0..t (all parent bits). Introduce child j = 0..t+1 in place!
            # Order of bits during sweep:
            #   bits 0..j-1 = new child bits (discarding child bits >= cut!)
            #   bits j..t   = remaining parent bits (plus we need old parent j-1!)
            # Simpler: keep bits: (old_parent_{j-1} at bit t+2), (remaining parents j..t at bits j..t), (children 0..j-1 at bits 0..j-1)
            # Even simpler: shift parent bits up by 1 so parents sit at bits 1..t+1, old_prev = bit 0!
            cur = np.zeros(1 << (t + 2), dtype=np.float64)
            # Index mapping: bits 0..t are parents p_0..p_t. Put p_j at bit j+1, with dummy p_{-1}=0 at bit 0.
            cur[::2] = A  # shift left by 1 (bit 0 = 0 = p_{-1})
            # Wait: after processing child j (using p_{j-1} at bit j and p_j at bit j+1),
            # we replace bit j (which was p_{j-1}, no longer needed!) with child c_j!
            # Bit j+1 (p_j) stays for child j+1!
            for j in range(t + 2):
                # In cur (size 2^{t+2}):
                #   bit j   = p_{j-1}
                #   bit j+1 = p_j (for j == t+1, p_{t+1} = 0 always)
                half = 1 << j
                # Reshape into blocks where bit j and bit j+1 are explicit axes
                if j < t + 1:
                    # shape: (high, bit_{j+1}, bit_j, low)
                    arr = cur.reshape(-1, 2, 2, half)
                    nxt = np.zeros_like(arr)
                    for pj in (0, 1):
                        for pjm1 in (0, 1):
                            pm = q_miss[pj + pjm1]
                            if j < cut:
                                # c_j = 0 goes to (bit_{j+1}=pj, bit_j=0)
                                nxt[:, pj, 0, :] += arr[:, pj, pjm1, :] * pm
                                # c_j = 1 goes to (bit_{j+1}=pj, bit_j=1)
                                nxt[:, pj, 1, :] += arr[:, pj, pjm1, :] * (1.0 - pm)
                            else:
                                # discard c_j = 1; keep only c_j = 0
                                nxt[:, pj, 0, :] += arr[:, pj, pjm1, :] * pm
                    cur = nxt.reshape(-1)
                else:
                    # j == t + 1: p_{t+1} is implicitly 0; bit t+1 is p_t
                    arr = cur.reshape(-1, 2, half)
                    nxt = np.zeros_like(arr)
                    for pjm1 in (0, 1):
                        pm = q_miss[pjm1]
                        if j < cut:
                            nxt[:, 0, :] += arr[:, pjm1, :] * pm
                            nxt[:, 1, :] += arr[:, pjm1, :] * (1.0 - pm)
                        else:
                            nxt[:, 0, :] += arr[:, pjm1, :] * pm
                    cur = nxt.reshape(-1)
            # If cut < t+2, children >= cut are guaranteed 0, so restrict to lower 2^cut entries
            if cut < t + 2:
                M = cur[: 1 << cut].copy()
            else:
                M = cur
        return float(M[0])

    f0 = run(T + 1)
    deltas = [0.0] + [f0 - run(l) for l in range(1, T)]
    return f0, deltas


def test_paper2_criterion(p: float, r: float, deltas: list, n_terms: int = 80, verbose: bool = False):
    """Test paper2 eq. (14)-(15) by solving the exact fixed-point J_h = delta_h L_h!
    Returns (ok, rho, min_P_01, max_a_diff, min_a, a[:8]).
    """
    s = 1.0 - p
    q = 1.0 - s * s
    w = (s * s) / (p * p)
    d = q - r
    if d <= 0:
        return False, -1.0, -1.0, 1.0, -1.0, []
    T = len(deltas)  # deltas[0]=0, deltas[1..T-1] >= 0

    # Iterate fixed point for J_h = delta_h * L_h (only h = 1..T-1)
    a = np.zeros(n_terms + 1)
    a[1] = w
    L = np.zeros(n_terms + 1)
    J = np.zeros(T)
    for n in range(2, n_terms + 1):
        # Compute L_{n-1} = s*a_{n-1} + p*a_n (WAIT: L_{n-1} uses a_n, so J_{n-1} depends on a_n!)
        # Exact fixed point for a_n: when n <= T, J_{n-1} = delta_{n-1} * (s a_{n-1} + p a_n)
        # In eq. (15):
        #   a_n = q sum_{i=1}^{n-1} a_i a_{n-i} + (1-q) w a_{n-1} + sum_{i=1}^{n-2} (2 J_i - d L_i) L_{n-1-i}
        # Notice for i <= n-2, BOTH i <= n-2 AND n-1-i <= n-2 use only L_1..L_{n-2}, which use ONLY a_1..a_{n-1}!!
        # NO circularity at all!
        conv_aa = float(np.dot(a[1:n], a[n - 1 : 0 : -1]))
        conv_JL = 0.0
        for i in range(1, n - 1):
            ji = J[i] if i < T else 0.0
            conv_JL += (2.0 * ji - d * L[i]) * L[n - 1 - i]
        a[n] = q * conv_aa + (1.0 - q) * w * a[n - 1] + conv_JL
        L[n - 1] = s * a[n - 1] + p * a[n]
        if n - 1 < T:
            J[n - 1] = deltas[n - 1] * L[n - 1]

    # Build exact polynomials X, Y, Z, P from J[1..T-1]
    X = np.array([-d * p * p, q - 2.0 * d * p * s, -d * s * s])
    v = np.array([p, s])
    K = np.zeros(T)
    K[0] = d * p * w
    K[1:] = J[1:]
    Y = np.zeros(T + 1)
    Y[0] = 1.0
    Y[1] = -(1.0 - q) * w
    Kv = np.convolve(K, v)
    Y -= 2.0 * Kv[: T + 1]
    Z = np.zeros(T)
    Z[0] = w - d * p * p * w * w
    Z[1:] = -2.0 * p * w * J[1:]
    P = np.convolve(Y, Y)
    XZ = 4.0 * np.convolve(X, Z)
    if len(XZ) > len(P):
        P = np.pad(P, (0, len(XZ) - len(P)))
    else:
        XZ = np.pad(XZ, (0, len(P) - len(XZ)))
    P = P - XZ

    zs = np.linspace(0.0, 1.0, 501)
    Pvals = np.polyval(P[::-1], zs)
    min_P = float(Pvals.min())
    P1 = float(P.sum())
    Y1 = float(Y.sum())
    rho = 1.0 - (Y1 - np.sqrt(max(0.0, P1))) / (2.0 * r) if P1 >= 0 else -1.0
    diffs = a[2:] - a[1:-1]  # want <= 0
    ok = (min_P > 0) and (Y1 > 0) and (rho > 0) and (np.all(a[1:] > 0)) and (np.all(diffs <= 0))
    if verbose:
        print(f"    P(1)={P1:+.6e}, min_P={min_P:+.6e}, Y(1)={Y1:.6f}, rho={rho:.6f}, min_a={a[1:].min():+.3e}, max(a[n]-a[n-1])={diffs.max():+.3e}")
    return ok, rho, min_P, float(diffs.max()), float(a[1:].min()), a[1:7].tolist()


def test_filtration_improvement(p: float, r: float, deltas: list, n_terms: int = 80):
    """Test our INDEPENDENT left-to-right filtration idea (bulk only, neglecting finite right-wall defect
    first to see the exact upper bound on potential gain; then with a conservative right-wall defect!).
    In bulk, replace q * e_h by r_h * e_h, where r_h = min(q, r + delta_h).
    Equivalently:
      (m - sum r_h e_h z^h) G(z) >= r L(z)^2 + 2 J_L(z) L(z) + 2 J_R(z) L(z)
    Notice in exact recursion for a_n:
      G_{n-1} = p^2 a_n - s^2 a_{n-1} = m^{-1} [ a_n - w a_{n-1} ]
      So a_n = w a_{n-1} + r L^2 + 2 J L + sum_{h=1}^{n-2} r_h e_h G_{n-1-h}!
      (Wait: G_h is computed from a_1..a_{h+1}, so h <= n-2 uses ONLY a_1..a_{n-1} — explicit recursion!!)
    """
    s = 1.0 - p
    q = 1.0 - s * s
    w = (s * s) / (p * p)
    T = len(deltas)
    r_h = [0.0] + [min(q, r + deltas[h]) for h in range(1, T)]
    # Helper: for h >= T, r_h = r.
    def rh(h):
        return r_h[h] if h < T else r

    def run_variant(include_right_defect: bool, n_terms: int = n_terms):
        # Conservative right-wall defect: when d = j - x_a < T, the factor min(q, r + delta_h + delta_d)
        # exceeds r_h by at most delta_d (for each d in 1..T-1). Notice that in ANY chain ending at j,
        # the total multiplicative excess across the last T-1 sites is bounded by replacing
        # the tail sum of L_{h_k} by L_{h_k} + delta_{h_k} * ... (exact DP over d=1..T-1!).
        # Here we compute the EXACT recursion for the chain upper bound B_k (coefficient of z^k)!
        # Exact definition:
        #   Let U(h, d) = exact upper bound on sum over chains starting at x_1 = j - d (with h_1 = ?).
        #   Define S(d) = max contribution of chain starting at site (j - d) (so d >= 1) WITHOUT first L_{h_0},
        #   normalized by 1/m:
        #     S(d) = (1/m) * [ L_d + sum_{h=1}^{d-1} e_h * min(q, r + delta_h + delta_{d-h}) * S(d-h) ]!
        #   WAIT A SECOND!! CHECK THAT!!
        #   For any chain i < x_1 < x_2 < ... < x_k < j with d_1 = j - x_1 >= 1:
        #     Chain weight = L_{x_1-i} * (1/m) * [ if k=1: L_{d_1}; if k>=2: e_{x_2-x_1} * (1/m) * ... * L_{d_k} ]
        #     And filtration prob <= (r + delta_{x_1-i} + delta_{d_1}) * prod_{a=2}^k min(q, r + delta_{h_{a-1}} + delta_{d_a})!
        #   SO:
        #     E[(N_B)_{ij} | D] <= sum_{d=1}^{j-i-1} L_{j-i-d} * (r + delta_{j-i-d} + delta_d) * S(d)  !!
        #   THAT IS 100.000% EXACT — ZERO RELAXATION, PURE EXACT DP, O(T * n_terms)!!
        #   CHECK: when min(q, r+dh+dd) is replaced by q, S(d) satisfies S(d) = (1/m)[L_d + q sum e_h S(d-h)],
        #   which is EXACTLY L(z)/(m - q e(z))!!
        a = np.zeros(n_terms + 1)
        a[1] = w
        L = np.zeros(n_terms + 1)
        e = np.zeros(n_terms + 1)
        S = np.zeros(n_terms + 1)
        for n in range(2, n_terms + 1):
            # At step n, we need G_{n-1} >= RHS_{n-1}, where h = n-1 >= 1.
            # Notice RHS_{n-1} = sum_{d=1}^{n-2} L_{n-1-d} * (r + delta_{n-1-d} + delta_d) * S(d)
            # (empty sum for n=2 => G_1 >= 0 => a_2 = w^2!! EXACT!)
            h_tot = n - 1
            rhs = 0.0
            for d in range(1, h_tot):
                h0 = h_tot - d
                dl0 = deltas[h0] if h0 < T else 0.0
                dld = deltas[d] if d < T else 0.0
                fac = min(q, r + dl0 + dld)
                rhs += L[h0] * fac * S[d]
            # G_{n-1} = p^2 a_n - s^2 a_{n-1} = rhs => a_n = w a_{n-1} + rhs / p^2
            a[n] = w * a[n - 1] + rhs / (p * p)
            L[n - 1] = s * a[n - 1] + p * a[n]
            e[n - 1] = a[n - 1] - a[n]
            # Now compute S[n-1] using L[1..n-1], e[1..n-2], S[1..n-2]!
            ssum = L[n - 1]
            for h in range(1, n - 1):
                dd = (n - 1) - h
                if include_right_defect:
                    dlh = deltas[h] if h < T else 0.0
                    dld = deltas[dd] if dd < T else 0.0
                    rfac = min(q, r + dlh + dld)
                else:
                    rfac = rh(h)
                ssum += e[h] * rfac * S[dd]
            S[n - 1] = (p * p) * ssum
        sum_a = float(a[1:].sum())
        diffs = a[2:] - a[1:-1]
        # Check tail ratio a[n]/a[n-1] near n_terms to detect convergence (< 1) vs blowup!
        ratio = a[-1] / a[-2] if a[-2] > 0 else np.inf
        return sum_a, ratio, float(diffs.max()), float(a[1:].min()), a[1:6].tolist()

    return run_variant(False), run_variant(True)


def main():
    print("=== PC-090595 Quick Float Exploration (NOT rigorous; float64 only) ===\n")

    print("1. Single-vertex T-step survival r(T) = 1 - f_0(T) and delta_l(T) at p = 0.655:")
    for T in [5, 6, 7, 8, 9, 10]:
        f0, deltas = compute_fl(0.655, T)
        r = 1.0 - f0
        ok, rho, minP, md, ma, _ = test_paper2_criterion(0.655, r, deltas, n_terms=100)
        dstr = ", ".join(f"{x:.5f}" for x in deltas[1 : min(T, 6)])
        print(f"  T={T:2d}: r={r:.6f}, deltas[1..]={dstr}  | paper2: ok={ok}, rho={rho:+.4f}, minP={minP:+.3e}")

    print("\n2. Threshold scan for paper2 criterion vs depth T (float64):")
    for T in [5, 6, 7, 8, 9]:
        best_p = None
        for p in np.arange(0.6580, 0.6480, -0.0005):
            f0, deltas = compute_fl(float(p), T)
            ok, rho, minP, _, _, _ = test_paper2_criterion(float(p), 1.0 - f0, deltas, n_terms=120)
            if ok:
                best_p = float(p)
            else:
                break
        print(f"  T={T:2d}: paper2 criterion holds down to p ~ {best_p}")

    print("\n3. INDEPENDENT left-to-right filtration improvement at T=5, 6, 7, 8 (float64, n_terms=150):")
    print("   (Check sum(a_n) < 1, monotonic a_n, and asymptotic tail ratio a_n/a_{n-1} < 1)")
    for T in [5, 6, 7, 8]:
        print(f"\n  --- Depth T = {T} ---")
        for p in [0.6570, 0.6550, 0.6540, 0.6530, 0.6520, 0.6510, 0.6500]:
            f0, deltas = compute_fl(p, T)
            r = 1.0 - f0
            (sb, rb, db, mb, _), (sf, rf, df, mf, _) = test_filtration_improvement(p, r, deltas, n_terms=150)
            print(f"    p={p:.4f} (r={r:.5f}): bulk-only sum={sb:.5f} rat={rb:.4f} | FULL exact-DP sum={sf:.5f} rat={rf:.4f} max_da={df:+.2e}")


if __name__ == "__main__":
    main()
