"""Check of the combinatorial step in the separability bound beta_1 >= (4/3) log(4 - 2 sqrt 2) for the Heisenberg ring
(review of physics-commons#4198). Weights Q(S) = sum_{U subset S} (-1)^{c(U)} t^{|U|} for a path of n bonds and for
the full cycle, t = exp(3 beta / 4) - 1: brute force against the recurrence q_{n+1} = (1 + t) q_n - 2 t q_{n-1}
and against tr M^L - 2 t^L, M = [[1, 1], [-t, t]]; exact rational recurrence on both sides of t* = 3 - 2 sqrt 2."""
import itertools, math
from fractions import Fraction as F
import numpy as np
def comps(U, n, cyc):
    s = set(U)
    if not s: return 0
    if cyc and len(s) == n: return 1
    return sum(1 for i in s if (((i - 1) % n) not in s if cyc else (i == 0 or i - 1 not in s)))
def Q(n, t, cyc): return sum((-1) ** comps(U, n, cyc) * t ** len(U) for k in range(n + 1) for U in itertools.combinations(range(n), k))
ts = 3 - 2 * math.sqrt(2)
print("t* =", ts, " beta* =", 4 / 3 * math.log(1 + ts))
for t in (ts, 0.5 * ts):
    M = np.array([[1, 1], [-t, t]]); q0, q1 = 1.0, 1 - t; bad = []
    for n in range(1, 15):
        if n >= 2: q0, q1 = q1, (1 + t) * q1 - 2 * t * q0
        if abs(Q(n, t, False) - q1) > 1e-9 or Q(n, t, False) < 0: bad.append(("path", n))
        if n >= 3 and (abs(Q(n, t, True) - (np.trace(np.linalg.matrix_power(M, n)) - 2 * t**n)) > 1e-9 or Q(n, t, True) < 0): bad.append(("cycle", n))
    print("t/t* =", t / ts, "mismatches or negative weights for n <= 14:", bad)
for t in (F(1715, 10000), F(1716, 10000), F(1720, 10000)):
    q0, q1 = F(1), 1 - t; neg = None
    for n in range(2, 3001):
        q0, q1 = q1, (1 + t) * q1 - 2 * t * q0
        if q1 < 0 and neg is None: neg = n
    print("t =", float(t), "below t*" if float(t) < ts else "above t*", "first negative path weight, n <= 3000:", neg)
