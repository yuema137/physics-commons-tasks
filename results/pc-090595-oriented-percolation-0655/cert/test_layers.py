"""Cross-checks of f_table: (i) against a brute-force enumeration for K <= 5,
(ii) against Eriksson's published integer parts at p = 2627/4000, K = 5,
(iii) symmetry f[h][h'] = f[h'][h]."""
from fractions import Fraction as Q
from exact import f_table, f_table_bruteforce
import time
for (pn, pd, K) in [(2, 3, 3), (131, 200, 4), (2627, 4000, 5)]:
    num, den = f_table(pn, pd, K)
    for h in range(1, K + 1):
        for hp in range(1, K + 1):
            assert num[h][hp] == num[hp][h]
            assert Q(num[h][hp], den) == f_table_bruteforce(pn, pd, K, h, hp), (pn, pd, K, h, hp)
    print("ok brute-force + symmetry", pn, pd, K)
num, den = f_table(2627, 4000, 5)
vals = [num[5][5]] + [num[l][5] for l in range(1, 6)]
print([10**8 * v // den for v in vals], "expected [26188410, 15202226, 21897260, 25030278, 26044058, 26188410]")
t = time.time(); num, den = f_table(131, 200, 10); print("K=10 time", time.time() - t)
print("r =", float(1 - Q(num[10][10], den)))
