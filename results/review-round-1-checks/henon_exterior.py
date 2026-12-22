"""Bounded full orbits of the Henon map outside Henon's trapping quadrilateral S.
Conjugate form F(x, y) = (7/5 + 3/10 y - x^2, x). Every bounded full orbit lies in [-2, 2]^2
(R = 2 solves R^2 = 1.3 R + 1.4). Boxes of side 1/64; a box is kept only if it is not contained in S;
then boxes with no possible image box or no possible preimage box among the kept ones are removed repeatedly.
Floating point with outward padding (not interval arithmetic)."""
import numpy as np
from matplotlib.path import Path
h = 1 / 64; n = int(4 / h); PAD = 1e-9
V = np.array([(-931/500, 49/25), (231/125, 931/1500), (1743/1000, -49/75), (-371/250, -7/3)])
poly = Path(V)
xs = -2 + h * np.arange(n + 1)
# a box is inside S if its 4 corners are inside the convex quadrilateral
C = np.array([[x, y] for x in xs for y in xs]); inside = poly.contains_points(C, radius=-1e-12).reshape(n + 1, n + 1)
box_in_S = inside[:-1, :-1] & inside[1:, :-1] & inside[:-1, 1:] & inside[1:, 1:]
keep = ~box_in_S
print('boxes', n * n, 'not contained in S:', keep.sum(), '| S convex check (cross products):',
      [float(np.cross(V[(i+1)%4]-V[i], V[(i+2)%4]-V[(i+1)%4])) for i in range(4)])
def image_range(i, j):
    x0, x1 = xs[i], xs[i + 1]; y0, y1 = xs[j], xs[j + 1]
    sq = (0.0 if x0 <= 0 <= x1 else min(x0 * x0, x1 * x1), max(x0 * x0, x1 * x1))
    a0, a1 = 1.4 + 0.3 * y0 - sq[1] - PAD, 1.4 + 0.3 * y1 - sq[0] + PAD      # new x range
    return a0, a1, x0 - PAD, x1 + PAD                                         # new y range = old x range
succ = {}
for i in range(n):
    for j in range(n):
        if not keep[i, j]: continue
        a0, a1, b0, b1 = image_range(i, j)
        ia0, ia1 = int(np.floor((a0 + 2) / h)), int(np.floor((a1 + 2) / h))
        jb0, jb1 = int(np.floor((b0 + 2) / h)), int(np.floor((b1 + 2) / h))
        succ[(i, j)] = [(p, q) for p in range(max(ia0, 0), min(ia1, n - 1) + 1) for q in range(max(jb0, 0), min(jb1, n - 1) + 1)]
alive = set(succ)
it = 0
while True:
    it += 1
    has_pred = set()
    dead = set()
    for b in alive:
        s = [c for c in succ[b] if c in alive]
        if not s: dead.add(b)
        else: has_pred.update(s)
    dead |= {b for b in alive if b not in has_pred}
    if not dead: break
    alive -= dead
print('iterations', it, 'surviving boxes', len(alive))
if alive:
    I = np.array(sorted(alive)); print('x range', xs[I[:, 0].min()], xs[I[:, 0].max() + 1], 'y range', xs[I[:, 1].min()], xs[I[:, 1].max() + 1])
qm = (-0.7 - np.sqrt(0.49 + 5.6)) / 2
print('q- =', qm, ' in S?', poly.contains_point((qm, qm)))
