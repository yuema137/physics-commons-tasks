#!/usr/bin/env python3
"""Hostile-referee exact rational check of Lemma 7 (Section 6 of SOLUTION.md)
for p = 131/200, K = 10, phi_hat from cert/certificate.json, and an ARBITRARY
test sequence NOT from the certificate:
    a_1 = w = s^2/p^2,   a_n = w / n^2  (n >= 1).

Compares THREE completely independent exact computations of Nbar_n (n = 1..30):
  1. Brute force over ALL chains 0 < x_1 < ... < x_k < n for n = 1..12.
  2. Direct H_n(x) recursion from Section 6 (proof of Lemma 7) for n = 1..30.
  3. Closed form of Lemma 7 using prefix polynomials J_L, J_e, Lam, Lam0, Gam
     coded strictly from the Definition in Section 6 (NO import from cert/).
"""
from fractions import Fraction as Q
import itertools
import json
import os  # packaging: certificate path made relative
import time


def poly_add(a, b, sign=1):
    n = max(len(a), len(b))
    out = [Q(0)] * n
    for i, v in enumerate(a):
        out[i] += v
    for i, v in enumerate(b):
        out[i] += sign * v
    return out


def poly_mul_trunc(a, b, deg):
    out = [Q(0)] * (deg + 1)
    for i in range(min(len(a), deg + 1)):
        ai = a[i]
        if ai == 0:
            continue
        max_j = min(len(b) - 1, deg - i)
        for j in range(max_j + 1):
            bj = b[j]
            if bj != 0:
                out[i + j] += ai * bj
    return out


def poly_div_trunc(num, den, deg):
    """Exact formal power series num/den through z^deg (requires den[0] != 0)."""
    assert den[0] != 0
    out = [Q(0)] * (deg + 1)
    d0 = den[0]
    for k in range(deg + 1):
        s = num[k] if k < len(num) else Q(0)
        for j in range(1, min(k + 1, len(den))):
            s -= den[j] * out[k - j]
        out[k] = s / d0
    return out


def monomial(deg, coeff):
    p = [Q(0)] * (deg + 1)
    p[deg] = coeff
    return p


def main():
    t0 = time.perf_counter()
    with open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "cert", "certificate.json")) as f:
        cert = json.load(f)

    p = Q(cert["pn"], cert["pd"])
    s = 1 - p
    w = (s * s) / (p * p)
    m = Q(1) / (p * p)
    K = cert["K"]
    phi_tab = [[Q(x) for x in row] for row in cert["phi"]]

    def phi_hat(h, hp):
        return phi_tab[min(h, K) - 1][min(hp, K) - 1]

    N_MAX = 30
    # Arbitrary test sequence: a_n = w / n^2 (strictly decreasing, non-geometric, sum < 1)
    a = [Q(0)] + [w / (n * n) for n in range(1, N_MAX + 2)]
    L = [Q(0)] + [s * a[h] + p * a[h + 1] for h in range(1, N_MAX + 1)]
    e = [Q(0)] + [a[h] - a[h + 1] for h in range(1, N_MAX + 1)]

    # ------------------------------------------------------------------
    # Method 1: Brute force over ALL chains 0 < x_1 < ... < x_k < n (n = 1..12)
    # ------------------------------------------------------------------
    Nbar_bf = [Q(0)] * 13
    for n in range(1, 13):
        total = Q(0)
        pts = list(range(1, n))
        for k in range(1, len(pts) + 1):
            for ch in itertools.combinations(pts, k):
                # x_{k+1} := n
                term = (m ** (-k)) * L[ch[0]] * L[n - ch[-1]]
                for idx in range(k - 1):
                    term *= e[ch[idx + 1] - ch[idx]]
                for idx in range(k):
                    nxt = ch[idx + 1] if idx + 1 < k else n
                    term *= phi_hat(ch[idx], nxt - ch[idx])
                total += term
        Nbar_bf[n] = total

    # ------------------------------------------------------------------
    # Method 2: Direct H_n(x) recursion (n = 1..30)
    # ------------------------------------------------------------------
    Nbar_rec = [Q(0)] * (N_MAX + 1)
    for n in range(1, N_MAX + 1):
        H = [Q(0)] * n
        for x in range(n - 1, 0, -1):
            val = phi_hat(x, n - x) * L[n - x]
            acc = Q(0)
            for y in range(x + 1, n):
                acc += phi_hat(x, y - x) * e[y - x] * H[y]
            H[x] = val + acc / m
        Nbar_rec[n] = sum(L[x] * H[x] for x in range(1, n)) / m

    for n in range(1, 13):
        assert Nbar_bf[n] == Nbar_rec[n], f"BF != H-rec at n={n}"
    print(f"Method 1 (brute force, n=1..12) == Method 2 (H_n(x) rec, n=1..12): EXACT PASS")

    # ------------------------------------------------------------------
    # Method 3: Closed form of Lemma 7 from Definition in Section 6
    # ------------------------------------------------------------------
    r = phi_hat(K, K)
    R = [Q(0)] + [phi_hat(K, g) for g in range(1, K)]

    # J_L(z) = sum_{g=1}^{K-1} (R_g - r) L_g z^g
    # J_e(z) = sum_{g=1}^{K-1} (R_g - r) e_g z^g
    JL = [Q(0)] + [(R[g] - r) * L[g] for g in range(1, K)]
    Je = [Q(0)] + [(R[g] - r) * e[g] for g in range(1, K)]

    alpha = {}
    alpha_p = {}
    gamma = {}
    for x in range(K - 1, 0, -1):
        # alpha_x = phi_hat(x, K) + (1/m) * sum_{g=1}^{K-1-x} phi_hat(x, g) e_g z^g alpha_{x+g}
        ax = [phi_hat(x, K)]
        for g in range(1, K - x):  # 1 <= g <= K - 1 - x
            coef = phi_hat(x, g) * e[g] / m
            term = [Q(0)] * g + [c * coef for c in alpha[x + g]]
            ax = poly_add(ax, term)
        alpha[x] = ax

        # alpha'_x = sum_{g=1}^{K-1} (phi_hat(x,g) - phi_hat(x,K)) L_g z^g
        #          + (1/m) * sum_{g=1}^{K-1-x} phi_hat(x,g) e_g z^g alpha'_{x+g}
        apx = [Q(0)] * K
        for g in range(1, K):
            apx[g] = (phi_hat(x, g) - phi_hat(x, K)) * L[g]
        for g in range(1, K - x):
            coef = phi_hat(x, g) * e[g] / m
            term = [Q(0)] * g + [c * coef for c in alpha_p[x + g]]
            apx = poly_add(apx, term)
        alpha_p[x] = apx

        # gamma_x = -phi_hat(x,K) sum_{g=1}^{K-1-x} e_g z^g
        #         + sum_{g=K-x}^{K-1} (phi_hat(x,g) - phi_hat(x,K)) e_g z^g
        #         + (1/m) sum_{g=1}^{K-1-x} phi_hat(x,g) e_g z^g gamma_{x+g}
        gx = [Q(0)] * K
        for g in range(1, K - x):
            gx[g] -= phi_hat(x, K) * e[g]
        for g in range(K - x, K):
            gx[g] += (phi_hat(x, g) - phi_hat(x, K)) * e[g]
        for g in range(1, K - x):
            coef = phi_hat(x, g) * e[g] / m
            term = [Q(0)] * g + [c * coef for c in gamma[x + g]]
            gx = poly_add(gx, term)
        gamma[x] = gx

    Lam = [Q(0)]
    Lam0 = [Q(0)]
    Gam = [Q(0)]
    for x in range(1, K):
        Lam = poly_add(Lam, [Q(0)] * x + [c * L[x] for c in alpha[x]])
        Lam0 = poly_add(Lam0, [Q(0)] * x + [c * L[x] for c in alpha_p[x]])
        gterm = [Q(0)] * x + [c * L[x] / m for c in gamma[x]]
        Gam = poly_add(Gam, gterm)
        Gam = poly_add(Gam, monomial(x, L[x]), sign=-1)

    # Check zero constant terms & exact polynomial degrees!
    assert JL[0] == 0 and Je[0] == 0 and Lam[0] == 0 and Lam0[0] == 0 and Gam[0] == 0
    while len(Lam) > 1 and Lam[-1] == 0: Lam.pop()
    while len(Lam0) > 1 and Lam0[-1] == 0: Lam0.pop()
    while len(Gam) > 1 and Gam[-1] == 0: Gam.pop()
    print(f"Prefix polynomial degrees: deg(JL)={len(JL)-1}, deg(Je)={len(Je)-1}, deg(Lam)={len(Lam)-1}, deg(Lam0)={len(Lam0)-1}, deg(Gam)={len(Gam)-1}")

    # Evaluate closed form of Lemma 7 through z^{N_MAX}:
    #   Nbar = (1/m)(Lam * L + Lam0) + (Lam * e / m + Gam + L) * (r * L + J_L) / (m - r * e - J_e)
    L_ser = L[: N_MAX + 1]
    e_ser = e[: N_MAX + 1]

    t1 = poly_add(poly_mul_trunc(Lam, L_ser, N_MAX), Lam0[: N_MAX + 1])
    t1 = [c / m for c in t1]

    pref = poly_add(poly_add([c / m for c in poly_mul_trunc(Lam, e_ser, N_MAX)], Gam[: N_MAX + 1]), L_ser)
    num = poly_add([r * c for c in L_ser], JL[: N_MAX + 1])
    den = poly_add(poly_add([m], [r * c for c in e_ser], sign=-1), Je[: N_MAX + 1], sign=-1)
    frac = poly_div_trunc(num, den, N_MAX)
    t2 = poly_mul_trunc(pref, frac, N_MAX)
    Nbar_cf = poly_add(t1, t2)[: N_MAX + 1]

    # Compare ALL n = 1..30!
    mismatches = []
    for n in range(1, N_MAX + 1):
        if Nbar_rec[n] != Nbar_cf[n]:
            mismatches.append((n, Nbar_rec[n], Nbar_cf[n]))
    assert not mismatches, f"MISMATCHES: {mismatches[:3]}"

    # Also check coefficientwise nonnegativity of the prefactor Pi = Lam*e/m + Gam + L (item 5!)
    neg_pref = [(i, float(c)) for i, c in enumerate(pref) if c < 0]
    dt = time.perf_counter() - t0
    print(f"Method 2 (H_n(x) rec, n=1..{N_MAX}) == Method 3 (Lemma 7 closed form, n=1..{N_MAX}): EXACT PASS ({dt:.2f}s)")
    print(f"Sample values: Nbar_1={Nbar_cf[1]}, Nbar_2={float(Nbar_cf[2]):.12e}, Nbar_12={float(Nbar_cf[12]):.12e}, Nbar_30={float(Nbar_cf[30]):.12e}")
    print(f"Prefactor Pi = Lam*e/m + Gam + L: min coeff (n<=30) = {float(min(pref)):.6e}, negative count = {len(neg_pref)}")
    # Also check C_x >= 0 for every x = 1..9!
    neg_Cx = []
    for x in range(1, K):
        Cx = poly_add(poly_mul_trunc(alpha[x], e_ser, N_MAX), gamma[x][: N_MAX + 1])
        Cx = [c / m for c in Cx]
        bad = [(i, c) for i, c in enumerate(Cx) if c < 0]
        if bad:
            neg_Cx.append((x, bad[:3]))
    print(f"Individual C_x = (alpha_x * e + gamma_x)/m for x=1..9: negative cases = {neg_Cx}")


if __name__ == "__main__":
    main()
