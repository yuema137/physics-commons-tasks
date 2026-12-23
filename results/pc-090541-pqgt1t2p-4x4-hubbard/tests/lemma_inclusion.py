"""Exact check of the inclusion-matrix ranks used in Lemma 1 of SOLUTION.md.

W_{t,K}(v): rows = K-subsets C of a v-set, columns = t-subsets T, entry 1 if T subset of C.
(W^T W)[T,T'] = number of K-sets containing T u T' = C(v - |T u T'|, K - |T u T'|).
Full column rank  <=>  det(W^T W) != 0  (exact integer determinant).
Cases needed for k-body operators on Lambda^8(C^16), k <= 2:  (t,K,v) = (k-m, 8-m, 16-2m), 0 <= m <= k."""
from itertools import combinations
from math import comb
from flint import fmpz_mat
for (t, K, v) in [(2, 8, 16), (1, 7, 14), (0, 6, 12), (1, 8, 16), (0, 7, 14)]:
    subs = list(combinations(range(v), t))
    G = [[comb(v - len(set(a) | set(b)), K - len(set(a) | set(b))) for b in subs] for a in subs]
    det = fmpz_mat(G).det()
    print('W_{%d,%d}(%d): %d columns, det(W^T W) = %s  -> full column rank: %s' % (t, K, v, len(subs), det, det != 0))
    assert det != 0
print('ALL OK')
