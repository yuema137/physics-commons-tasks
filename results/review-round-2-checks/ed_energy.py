import numpy as np, itertools, sys
from math import comb
def sector_H(L, nup):
    states = [sum(1 << i for i in c) for c in itertools.combinations(range(L), nup)]
    idx = {s: k for k, s in enumerate(states)}
    H = np.zeros((len(states), len(states)))
    for k, s in enumerate(states):
        for i in range(L):
            j = (i + 1) % L
            bi, bj = (s >> i) & 1, (s >> j) & 1
            if bi == bj: H[k, k] += 0.25
            else:
                H[k, k] -= 0.25
                H[k, idx[s ^ (1 << i) ^ (1 << j)]] += 0.5
    return H
for L in (8, 10, 12, 14, 16):
    E = []; 
    for nup in range(L // 2 + 1):
        w = np.linalg.eigvalsh(sector_H(L, nup))
        E.append((w, 1 if nup == L // 2 else 2))
    def eb(beta):
        e0 = min(w.min() for w, _ in E)
        Z = sum(m * np.exp(-beta * (w - e0)).sum() for w, m in E)
        return sum(m * (w * np.exp(-beta * (w - e0))).sum() for w, m in E) / Z / L
    from scipy.optimize import brentq
    print(f"L={L}: <P_s> at beta=1.26: {0.25 - eb(1.26):.7f}   crossing <P_s> = 1/2 at beta = {brentq(lambda b: 0.25 - eb(b) - 0.5, 1.0, 1.5):.6f}", flush=True)
print("check of the infrared bound <(S^3_tot)^2>/L <= 1/(4 beta):")
for L in (8, 12):
    tot = []
    for nup in range(L + 1):
        w = np.linalg.eigvalsh(sector_H(L, min(nup, L - nup))); tot.append((w, (nup - L / 2) ** 2))
    for beta in (0.3, 0.7, 1.0, 1.5, 3.0, 10.0):
        e0 = min(w.min() for w, _ in tot); Z = sum(np.exp(-beta * (w - e0)).sum() for w, _ in tot)
        c0 = sum(m2 * np.exp(-beta * (w - e0)).sum() for w, m2 in tot) / Z / L
        print(f"  L={L} beta={beta}: {c0:.5f} <= {1/(4*beta):.5f}  {c0 <= 1/(4*beta)}")
