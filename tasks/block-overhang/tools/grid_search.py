"""Brick-grid local search for unloaded stacks: fewest blocks for a target reach D.

Development tool (numpy, highspy). Blocks live on a half-offset brick grid: on level k
a block's left end x satisfies 2x = odd if k is even and 2x = even if k is odd, so a
block touches at most two blocks below (offset 1/2 left and right) with overlap 1/2.
Any subset of grid sites may be occupied: rows need not be contiguous or symmetric,
gaps are allowed and any number of blocks may rest on the table.

All candidate sites inside an envelope are put into ONE linear programme (Paterson-
Zwick Thm 2.2 equations, moments about each block's centre, with l1 slack variables).
A site is switched on/off by changing its weight (row bound) and the bounds of its
contact forces; HiGHS re-solves from the previous basis, so one balance test costs
milliseconds. A stack is balanced iff the optimal slack is 0 (tolerance 1e-9).
Every reported stack is later polished and certified by the exact checker.

Usage:
  python3 -I tools/grid_search.py START.json D N OUT.json [--seed S] [--stale K] [--hours H]
START.json: a stack.json of a brick-grid stack (padding blocks at x < -50 are ignored),
or {"rows": [[a, w], ...]}. If D exceeds the start's reach, a principal block is added
at x = D - 1 on top and balance is repaired by adding counterweight sites.
Iterated local search: prune (random sweeps of single removals), kick (random
additions), repair (greedy additions minimising the slack), prune again. The run stops
after K consecutive kicks without improvement (or after H hours). OUT.json records the
best stack and the full improvement history.
"""
import argparse
import json
import random
import sys
import time
from fractions import Fraction as Q

import highspy
import numpy as np

TOL = 1e-9


class Grid:
    def __init__(self, levels, x2min, x2max):
        self.sites = []            # (level, x2)
        self.index = {}
        for k in range(levels):
            par = 1 if k % 2 == 0 else 0
            for x2 in range(x2min, x2max + 1):
                if (x2 - par) % 2 == 0:
                    self.index[(k, x2)] = len(self.sites)
                    self.sites.append((k, x2))
        ns = len(self.sites)
        cols = []                  # (rows dict) for force columns
        self.site_cols = [[] for _ in range(ns)]   # force columns touching site
        self.col_sites = []
        for i, (k, x2) in enumerate(self.sites):
            x = x2 / 2
            c = x + 0.5
            if k == 0:
                if x < 0:
                    for p in (x, min(x + 1, 0.0)):
                        cols.append({2 * i: 1.0, 2 * i + 1: p - c})
                        self.col_sites.append((i,))
                continue
            for y2 in (x2 - 1, x2 + 1):
                j = self.index.get((k - 1, y2))
                if j is None:
                    continue
                y = y2 / 2
                cl = y + 0.5
                for p in (max(x, y), min(x, y) + 1):
                    cols.append({2 * i: 1.0, 2 * i + 1: p - c, 2 * j: -1.0, 2 * j + 1: -(p - cl)})
                    self.col_sites.append((i, j))
        nf = len(cols)
        for ci, s in enumerate(self.col_sites):
            for i in s:
                self.site_cols[i].append(ci)
        # slack columns: 4 per site
        starts, idx, val = [0], [], []
        for col in cols:
            for r, v in sorted(col.items()):
                idx.append(r); val.append(v)
            starts.append(len(idx))
        for i in range(ns):
            for r, v in ((2 * i, 1.0), (2 * i, -1.0), (2 * i + 1, 1.0), (2 * i + 1, -1.0)):
                idx.append(r); val.append(v); starts.append(len(idx))
        lp = highspy.HighsLp()
        lp.num_col_ = nf + 4 * ns
        lp.num_row_ = 2 * ns
        lp.col_cost_ = np.concatenate([np.zeros(nf), np.ones(4 * ns)])
        lp.col_lower_ = np.zeros(nf + 4 * ns)
        lp.col_upper_ = np.concatenate([np.zeros(nf), np.full(4 * ns, highspy.kHighsInf)])
        lp.row_lower_ = np.zeros(2 * ns)
        lp.row_upper_ = np.zeros(2 * ns)
        lp.a_matrix_.format_ = highspy.MatrixFormat.kColwise
        lp.a_matrix_.start_ = np.array(starts, dtype=np.int32)
        lp.a_matrix_.index_ = np.array(idx, dtype=np.int32)
        lp.a_matrix_.value_ = np.array(val)
        self.h = highspy.Highs()
        self.h.setOptionValue('output_flag', False)
        self.h.setOptionValue('solver', 'simplex')
        self.h.setOptionValue('threads', 1)
        self.h.setOptionValue('simplex_strategy', 1)
        self.h.passModel(lp)
        self.on = np.zeros(ns, dtype=bool)
        self.nf = nf
        self.evals = 0

    def set_sites(self, changes):
        """changes: dict site -> bool. Updates weights and force-column bounds."""
        rows, rl = [], []
        touched = set()
        for i, v in changes.items():
            self.on[i] = v
            rows.append(2 * i); rl.append(1.0 if v else 0.0)
            touched.update(self.site_cols[i])
        if rows:
            r = np.array(rows, dtype=np.int32); b = np.array(rl)
            self.h.changeRowsBounds(len(r), r, b, b)
        cols, up = [], []
        for c in touched:
            active = all(self.on[i] for i in self.col_sites[c])
            cols.append(c); up.append(highspy.kHighsInf if active else 0.0)
        if cols:
            c = np.array(cols, dtype=np.int32)
            self.h.changeColsBounds(len(c), c, np.zeros(len(c)), np.array(up))

    def slack(self):
        self.evals += 1
        self.h.run()
        return self.h.getInfo().objective_function_value

    def test(self, changes):
        """Slack after applying changes; the changes are reverted afterwards."""
        old = {i: bool(self.on[i]) for i in changes}
        self.set_sites(changes)
        v = self.slack()
        self.set_sites(old)
        return v


class Search:
    def __init__(self, grid, D, rng, principal):
        self.g = grid
        self.D2 = int(round(2 * D))
        self.rng = rng
        self.principal = principal

    def on_list(self):
        return [int(i) for i in np.flatnonzero(self.g.on)]

    def nblocks(self):
        return int(self.g.on.sum())

    def removable(self):
        return [i for i in self.on_list() if i != self.principal]

    def addable(self):
        g = self.g
        out = []
        for i, (k, x2) in enumerate(g.sites):
            if g.on[i] or x2 + 2 > self.D2:
                continue
            if k == 0:
                if x2 < 0:
                    out.append(i)
                continue
            if any(g.on[g.index[(k - 1, y2)]] for y2 in (x2 - 1, x2 + 1) if (k - 1, y2) in g.index):
                out.append(i)
        return out

    def prune(self, deadline):
        improved = True
        while improved and time.time() < deadline:
            improved = False
            cand = self.removable()
            self.rng.shuffle(cand)
            for i in cand:
                if self.g.test({i: False}) < TOL:
                    self.g.set_sites({i: False})
                    improved = True
        return self.nblocks()

    def repair(self, max_add=3000, sample=30):
        v = self.g.slack()
        added = 0
        while v > TOL:
            cand = self.addable()
            self.rng.shuffle(cand)
            best = None
            for i in cand[:sample]:
                s = self.g.test({i: True})
                if best is None or s < best[0]:
                    best = (s, i)
            if best is None:
                return False
            self.g.set_sites({best[1]: True})
            v = best[0]
            added += 1
            if added > max_add:
                return False
        return True

    def kick(self, k):
        for _ in range(k):
            cand = self.addable()
            if not cand:
                return
            self.g.set_sites({self.rng.choice(cand): True})

    def snapshot(self):
        return self.g.on.copy()

    def restore(self, snap):
        diff = np.flatnonzero(snap != self.g.on)
        self.g.set_sites({int(i): bool(snap[i]) for i in diff})


def load_blocks(path):
    d = json.loads(open(path).read())
    if 'rows' in d:
        out = []
        for lev, (a, w) in enumerate(d['rows']):
            for j in range(int(w)):
                out.append((Q(a) + j, lev))
        return out
    return [(Q(x), int(l)) for x, l in d['blocks'] if not (int(l) == 0 and Q(x) < -50)]


def to_stack(grid, comment):
    blocks = [(Q(x2, 2), k) for (k, x2), on in zip(grid.sites, grid.on) if on]
    blocks.sort(key=lambda b: (b[1], b[0]))
    return {'schema': 1, 'n': len(blocks), 'comment': comment,
            'blocks': [[str(x), l] for x, l in blocks]}


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument('start'); ap.add_argument('D'); ap.add_argument('N', type=int); ap.add_argument('out')
    ap.add_argument('--seed', type=int, default=0)
    ap.add_argument('--stale', type=int, default=60)
    ap.add_argument('--hours', type=float, default=1.5)
    ap.add_argument('--extra-levels', type=int, default=12)
    ap.add_argument('--left', type=float, default=4.0, help='extra envelope width on the left')
    a = ap.parse_args()
    t0 = time.time()
    deadline = t0 + 3600 * a.hours
    D = Q(a.D)
    rng = random.Random(a.seed)
    blocks = load_blocks(a.start)
    for x, l in blocks:
        assert (2 * x).denominator == 1 and ((2 * x) - (1 if l % 2 == 0 else 0)) % 2 == 0, \
            'start stack is not on the brick grid'
    levels = max(l for _, l in blocks) + 1 + a.extra_levels
    x2min = int(2 * (min(x for x, _ in blocks) - Q(a.left)))
    x2max = int(2 * D) - 2
    g = Grid(levels, x2min, x2max)
    print('grid sites', len(g.sites), 'force columns', g.nf, 'build', round(time.time() - t0, 1), 's', flush=True)
    g.set_sites({g.index[(l, int(2 * x))]: True for x, l in blocks if int(2 * x) <= x2max})
    reach2 = max(int(2 * x) for x, _ in blocks) + 2
    if reach2 < int(2 * D):
        # add a principal block at x = D - 1 above the highest block that can support it
        target = int(2 * D) - 2
        best = None
        for (k, x2), on in zip(g.sites, g.on):
            if on and abs(x2 - target) == 1 and (k + 1, target) in g.index:
                if best is None or k > best[0]:
                    best = (k, x2)
        assert best is not None, 'no support for the principal block'
        p = g.index[(best[0] + 1, target)]
        g.set_sites({p: True})
    else:
        cands = [i for i, ((k, x2), on) in enumerate(zip(g.sites, g.on)) if on and x2 + 2 == int(2 * D)]
        p = min(cands, key=lambda i: g.sites[i][0])
    S = Search(g, D, rng, p)
    ok = S.repair()
    print('start blocks', S.nblocks(), 'repair', ok, flush=True)
    if not ok:
        sys.exit(1)
    S.prune(deadline)
    best = S.snapshot()
    nbest = S.nblocks()
    hist = [{'iter': 0, 'blocks': nbest, 'seconds': round(time.time() - t0)}]

    def save(final=False):
        doc = to_stack(g if final else g, '')
        cur = S.snapshot()
        S.restore(best)
        doc = to_stack(g, f'grid_search D={D} seed={a.seed}')
        S.restore(cur)
        open(a.out, 'w').write(json.dumps(doc) + '\n')
        open(a.out + '.history.json', 'w').write(json.dumps({'history': hist, 'evals': g.evals, 'final': final}) + '\n')
    save()
    print('pruned', nbest, flush=True)
    stale, it = 0, 0
    while stale < a.stale and time.time() < deadline:
        it += 1
        S.restore(best)
        S.kick(rng.randint(3, 25))
        if not S.repair():
            stale += 1
            continue
        n = S.prune(deadline)
        if n < nbest:
            best, nbest = S.snapshot(), n
            stale = 0
            hist.append({'iter': it, 'blocks': nbest, 'seconds': round(time.time() - t0)})
            save()
            print(it, 'blocks', nbest, round(time.time() - t0), 's evals', g.evals, flush=True)
        else:
            stale += 1
    hist.append({'iter': it, 'blocks': nbest, 'seconds': round(time.time() - t0), 'stopped':
                 'stale' if stale >= a.stale else 'time'})
    save(final=True)
    print('FINAL', nbest, 'iters', it, 'evals', g.evals, round(time.time() - t0), 's', flush=True)


if __name__ == '__main__':
    main()
