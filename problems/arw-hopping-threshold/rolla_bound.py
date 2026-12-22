"""Explicit lower bound zeta_c(lambda) >= 1/E[Z] of Rolla (Probab. Surveys 17 (2020), arXiv:1906.05037, Remark 4.3) for
activated random walk on Z with simple symmetric jumps: X is the simple random walk conditioned to stay positive
(h-transform with h(x) = x, X_1 = 1), N is geometric with parameter s = lambda/(1+lambda) (P(N = n) = s (1-s)^(n-1)),
Z = max(X_1, ..., X_N). Floating point; the truncation error is below 1e-12."""
import numpy as np
def EZ(lam, M=600):
    s = lam / (1 + lam)
    P = {(1, 1): 1.0}; ez = 0.0; n = 1
    while (1 - s) ** (n - 1) > 1e-15:
        ez += s * (1 - s) ** (n - 1) * sum(pr * m for (x, m), pr in P.items())
        Q = {}
        for (x, m), pr in P.items():
            up = (x + 1) / (2 * x)
            k = (x + 1, max(m, x + 1)); Q[k] = Q.get(k, 0.0) + pr * up
            if x > 1:
                k = (x - 1, m); Q[k] = Q.get(k, 0.0) + pr * (1 - up)
        P = Q; n += 1
    return ez
if __name__ == "__main__":
    for p in (0.5, 0.55, 0.56, 0.565, 0.57, 0.6, 0.7, 0.8, 0.85, 0.87835):
        lam = (1 - p) / p
        print(f"p = {p}: lambda = {lam:.5f}, lambda/(1+lambda) = {lam/(1+lam):.5f}, 1/E[Z] = {1/EZ(lam):.5f}")
    lo, hi = 0.5, 0.6
    for _ in range(40):
        mid = (lo + hi) / 2
        lo, hi = (mid, hi) if 1 / EZ((1 - mid) / mid) > 0.5 else (lo, mid)
    print("1/E[Z] = 1/2 at p =", lo, " lambda =", (1 - lo) / lo)
