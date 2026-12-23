#!/usr/bin/env python3
"""Independent exact rational verification of paper2 (Eriksson, 2026-12-21)
Section 2 drift identity, eqs. (1)-(9):

    (TF - F)(B) = sum_{i < j in B} l_i * (G_{j-i} - (N_B)_{ij}) * g_j

Verified by EXACT rational arithmetic (fractions.Fraction) for EVERY nonempty
subset B of {0, ..., 7} (all 255 subsets), for both p = 2/3 and p = 13/20,
using a strictly decreasing, non-geometric rational sequence:
    a_1 = w = (1-p)^2 / p^2,   a_k = w / k^2  (k >= 1),
which satisfies a_1 > a_2 > ... > 0 and sum_{k>=1} a_k < w * pi^2/6 < 1/2 < 1.

Left-hand side (LHS):
  - F(B) = 1^T W_B^{-1} 1 computed directly by exact Gaussian elimination / forward
    substitution on W_B (with (W_B)_{ij} = u_{j-i} for i <= j, 0 otherwise, where
    u_0 = 1, u_h = 1 - sum_{k=1}^h a_k).
  - (TF)(B) = E_p[F(B_1)] computed directly by enumerating ALL 2^{2|B|} bond
    configurations (each i in B sends bonds to i and i+1, each open independently
    with probability p).

Right-hand side (RHS):
  - l^T = 1^T W_B^{-1} (from direct solve of W_B^T l = 1).
  - G_h = p^2 a_{h+1} - s^2 a_h, L_h = s a_h + p a_{h+1}, e_h = a_h - a_{h+1}, m = 1/p^2.
  - N_B = L_B (m I - E_B)^{-1} L_B (matrix inverse of exact upper-triangular m I - E_B).
  - g from the block equation (m I - E_B) b' = L_B g, (W_B - G_B) g + L_B b' = 1
    (and cross-checked against g_j = v_{j,1} + v_{j,2} from the direct 2-slot system K v = 1!).
  - Also cross-checks (N_B)_{ij} against the explicit chain sum (9).
"""
from fractions import Fraction as Q
import itertools
import time


def solve_lower_tri(L, b):
    """Exact forward substitution for lower-triangular L x = b."""
    n = len(b)
    x = [Q(0)] * n
    for i in range(n):
        s = b[i]
        for j in range(i):
            s -= L[i][j] * x[j]
        x[i] = s / L[i][i]
    return x


def solve_upper_tri(U, b):
    """Exact back substitution for upper-triangular U x = b."""
    n = len(b)
    x = [Q(0)] * n
    for i in range(n - 1, -1, -1):
        s = b[i]
        for j in range(i + 1, n):
            s -= U[i][j] * x[j]
        x[i] = s / U[i][i]
    return x


def build_sequence(p: Q, max_idx: int):
    """Return a[1..max_idx] and u[0..max_idx] for a_k = w / k^2."""
    s = 1 - p
    w = (s * s) / (p * p)
    a = [Q(0)] + [w / (k * k) for k in range(1, max_idx + 1)]
    # Check strictly decreasing and sum < 1
    for k in range(1, max_idx):
        assert a[k] > a[k + 1] > 0
    assert a[1] == w
    # Exact upper bound on infinite sum: sum_{k=1}^inf 1/k^2 = pi^2/6 < 5/3 < 2
    assert w * Q(5, 3) < 1, "Infinite sum bound check failed"
    assert sum(a[1:]) < 1
    u = [Q(1)]
    for k in range(1, max_idx + 1):
        u.append(u[-1] - a[k])
    assert u[-1] > 0
    return s, w, a, u


def compute_F_and_ell(B, u):
    """Given sorted list B, compute F(B) = 1^T W_B^{-1} 1 and ell^T = 1^T W_B^{-1}."""
    k = len(B)
    if k == 0:
        return Q(0), []
    # W_B^T ell = 1 (lower triangular, unit diagonal)
    Wt = [[u[B[i] - B[j]] if j <= i else Q(0) for j in range(k)] for i in range(k)]
    ell = solve_lower_tri(Wt, [Q(1)] * k)
    return sum(ell), ell


def verify_for_p(p: Q, n_sites: int = 8):
    t0 = time.perf_counter()
    # For B subset {0..7}, B_1 subset {0..8} has max gap 8, so need u[0..8], a[1..8]
    s, w, a, u = build_sequence(p, max_idx=n_sites)
    m = Q(1) / (p * p)
    G = [Q(0)] + [p * p * a[h + 1] - s * s * a[h] for h in range(1, n_sites)]
    L = [Q(0)] + [s * a[h] + p * a[h + 1] for h in range(1, n_sites)]
    e = [Q(0)] + [a[h] - a[h + 1] for h in range(1, n_sites)]

    # Precompute F(S) for all 2^{n_sites + 1} subsets S of {0, ..., n_sites}
    F_cache = [Q(0)] * (1 << (n_sites + 1))
    for mask in range(1, 1 << (n_sites + 1)):
        S = [i for i in range(n_sites + 1) if (mask >> i) & 1]
        F_val, _ = compute_F_and_ell(S, u)
        F_cache[mask] = F_val

    n_checked = 0
    max_chain_checks = 0
    for bmask in range(1, 1 << n_sites):
        B = [i for i in range(n_sites) if (bmask >> i) & 1]
        k = len(B)

        # --- LHS: direct definition (TF)(B) - F(B) ---
        F_B, ell = compute_F_and_ell(B, u)
        TF_B = Q(0)
        # Enumerate all 2^{2k} bond configurations (bit 2*idx: i->i, bit 2*idx+1: i->i+1)
        p_pow = [p ** c for c in range(2 * k + 1)]
        s_pow = [s ** c for c in range(2 * k + 1)]
        for omask in range(1 << (2 * k)):
            n_open = bin(omask).count("1")
            child_mask = 0
            for idx, i in enumerate(B):
                if (omask >> (2 * idx)) & 1:
                    child_mask |= (1 << i)
                if (omask >> (2 * idx + 1)) & 1:
                    child_mask |= (1 << (i + 1))
            TF_B += p_pow[n_open] * s_pow[2 * k - n_open] * F_cache[child_mask]
        lhs = TF_B - F_B

        # --- Cross-check direct 2-slot linear system K v = 1 (eq. (4)) ---
        slots = []
        for i in B:
            slots.append(i)
            slots.append(i + 1)
        ns = len(slots)
        K = [[Q(0)] * ns for _ in range(ns)]
        for alpha in range(ns):
            K[alpha][alpha] = Q(1) / p
            for beta in range(alpha + 1, ns):
                K[alpha][beta] = u[slots[beta] - slots[alpha]]
        v = solve_upper_tri(K, [Q(1)] * ns)
        assert sum(v) == TF_B, f"eq. (4) failed at B={B}"

        # --- RHS: eq. (8) ---
        # Build strictly upper-triangular matrices G_B, L_B, E_B
        GB = [[G[B[b] - B[a]] if a < b else Q(0) for b in range(k)] for a in range(k)]
        LB = [[L[B[b] - B[a]] if a < b else Q(0) for b in range(k)] for a in range(k)]
        EB = [[e[B[b] - B[a]] if a < b else Q(0) for b in range(k)] for a in range(k)]

        # Solve (mI - E_B) b' = L_B g, where g_j = v_{2j} + v_{2j+1}
        g = [v[2 * j] + v[2 * j + 1] for j in range(k)]
        # Verify block transform S^{-1} (v_{2j}, v_{2j+1})^T = (g_j, b'_j)^T with S = [[s, 1], [p, -1]]
        # Inverting S: det = -1 => S^{-1} = [[1, 1], [p, -s]]
        bp = [p * v[2 * j] - s * v[2 * j + 1] for j in range(k)]

        # Check (mI - E_B) b' == L_B g and (W_B - G_B) g + L_B b' == 1
        for a_idx in range(k):
            lhs_bp = m * bp[a_idx] - sum(EB[a_idx][b] * bp[b] for b in range(k))
            rhs_bp = sum(LB[a_idx][b] * g[b] for b in range(k))
            assert lhs_bp == rhs_bp, f"block eq 2 failed at B={B}, a={a_idx}"

            lhs_g = sum((u[B[b] - B[a_idx]] - GB[a_idx][b]) * g[b] for b in range(a_idx, k)) + sum(LB[a_idx][b] * bp[b] for b in range(k))
            assert lhs_g == Q(1), f"block eq 1 failed at B={B}, a={a_idx}"
        assert sum(g) == TF_B, f"(TF)(B) = 1^T g failed at B={B}"

        # Compute N_B = L_B (mI - E_B)^{-1} L_B explicitly
        M_mat = [[(m if a_idx == b else Q(0)) - EB[a_idx][b] for b in range(k)] for a_idx in range(k)]
        # Invert M_mat column by column using upper-triangular back substitution
        Minv_LB = [[Q(0)] * k for _ in range(k)]
        for col in range(k):
            rhs_col = [LB[row][col] for row in range(k)]
            sol_col = solve_upper_tri(M_mat, rhs_col)
            for row in range(k):
                Minv_LB[row][col] = sol_col[row]
        NB = [[sum(LB[a_idx][c] * Minv_LB[c][b] for c in range(k)) for b in range(k)] for a_idx in range(k)]

        # Cross-check eq. (9) chain formula for every pair a < b on a sample of full/large sets
        if k >= 5 and (bmask == (1 << n_sites) - 1 or n_checked % 40 == 0):
            for a_idx in range(k):
                for b_idx in range(a_idx + 1, k):
                    mid = list(range(a_idx + 1, b_idx))
                    chain_sum = Q(0)
                    for r_len in range(1, len(mid) + 1):
                        for ch in itertools.combinations(mid, r_len):
                            term = (m ** (-r_len)) * L[B[ch[0]] - B[a_idx]] * L[B[b_idx] - B[ch[-1]]]
                            for t_i in range(r_len - 1):
                                term *= e[B[ch[t_i + 1]] - B[ch[t_i]]]
                            chain_sum += term
                    assert chain_sum == NB[a_idx][b_idx], f"eq. (9) failed at B={B}, ({a_idx},{b_idx})"
                    max_chain_checks += 1

        # Compute RHS of eq. (8)
        rhs = Q(0)
        for a_idx in range(k):
            for b_idx in range(a_idx + 1, k):
                rhs += ell[a_idx] * (G[B[b_idx] - B[a_idx]] - NB[a_idx][b_idx]) * g[b_idx]

        assert lhs == rhs, f"DRIFT IDENTITY FAILED at p={p}, B={B}: lhs={lhs}, rhs={rhs}"
        assert all(x >= 0 for x in ell) and all(x >= 0 for x in g)
        n_checked += 1

    dt = time.perf_counter() - t0
    print(f"p = {p} ({float(p):.4f}), w = {w}, a_k = w/k^2 (sum_1^{n_sites} = {float(sum(a[1:])):.6f} < 1):")
    print(f"  EXACT MATCH for all {n_checked} / 255 nonempty B subset {{0..7}} in {dt:.2f}s")
    print(f"  Also verified eq. (4), block equations, 1^T g = TF(B), ell>=0, g>=0 on all {n_checked} subsets,")
    print(f"  and explicit chain sum eq. (9) on {max_chain_checks} endpoint pairs (including full B={{0..7}}).")
    # Show one nontrivial example B={0..7}
    print(f"  Sample B={{0..7}}: exact LHS == RHS = {lhs} ({float(lhs):+.8f})\n")


def main():
    print("=== Exact Rational Check of paper2 Eqs. (1)-(9) Drift Identity ===\n")
    verify_for_p(Q(2, 3), n_sites=8)
    verify_for_p(Q(13, 20), n_sites=8)
    print("ALL CHECKS PASSED EXACTLY.")


if __name__ == "__main__":
    main()
