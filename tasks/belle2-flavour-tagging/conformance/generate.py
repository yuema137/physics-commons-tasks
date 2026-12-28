"""How the conformance files were made (needs numpy, scipy, pyarrow and mpmath). Not needed to use them.

The committed files are authoritative. They need not be regenerated, and another version of a library may give other inputs.
The expected answers come from oracle.py, a separate implementation with 40-digit arithmetic, and not from check.py. For each case
the property it was made for is asserted.
"""
import itertools
import json
import math
import multiprocessing
import os
import re
import shutil
import sys

import mpmath as mp
import numpy as np
import pyarrow as pa
import pyarrow.parquet as pq
from scipy.special import betaincinv

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import oracle  # noqa: E402
from run import check  # noqa: E402

N = 2000
ONE = {"networks_per_seed": 1, "training_events_per_seed": 1000}
OK = {"submission": ONE, "reference": ONE, "outside_information": [], "recipe_only": False}
SAME = {**OK, "equal_runs_explained": "test case"}
CASES = []


def write(name, truth, groups, man=None, expect=None, prove=None):
    """expect: the milestone ("" for none above L1). prove: function of the expected report that must be true."""
    CASES.append((name, [np.asarray(t, np.uint8) for t in truth], ([[np.asarray(q, float) for q in g] for g in groups] + [[]])[:4],
                  json.loads(json.dumps(man or OK)), expect, prove and prove.__name__))
    if prove:
        PROOFS[prove.__name__] = prove


PROOFS = {}


def finish(job):
    name, truth, groups, man, expect, _ = job
    rep = oracle.report(truth, groups, man)
    d = os.path.join(HERE, "cases", name)
    os.makedirs(d, exist_ok=True)
    heads = [f"{t}{k + 1}" for g, t in zip(groups, "SRTU") for k in range(len(g))]
    cols = [q for g in groups for q in g]
    with open(os.path.join(d, "events.csv"), "w") as f:
        f.write(",".join(["row", "y", "content", "tracks"] + heads) + "\n")
        for i in range(len(truth[0])):
            f.write(",".join([str(i)] + [str(int(t[i])) for t in truth] + [float(q[i]).hex() for q in cols]) + "\n")
    with open(os.path.join(d, "case.json"), "w") as f:
        json.dump(man, f, indent=1)
    with open(os.path.join(d, "expected.json"), "w") as f:
        json.dump(oracle.as_json(rep), f, indent=0)
    lowest = "L1" if rep.get("L1.pass") and not man.get("outside_information") else None
    good = expect is None or rep["milestone"] == (expect or lowest)
    print(name, rep["status"], rep.get("milestone"), "" if good else f"WRONG, expected {expect or lowest}; failed: {[k for k, v in rep.items() if k.endswith('.pass') and v is False]}", flush=True)
    return {**{k: float(v) if isinstance(v, mp.mpf) else v for k, v in rep.items()}, "near": sorted(oracle.NEAR), "as expected": good}


# ---------------------------------------------------------------- calibrated synthetic taggers

rng = np.random.default_rng(1)
Y = np.repeat([1, 0], N // 2)
SHUFFLE = rng.permutation(N)
CONTENT, TRACKS = rng.integers(0, 3, N), rng.integers(0, 3, N)
PERM = [rng.permutation(N // 2) for _ in range(2)]


def tagger(lam, seed):
    """Calibrated predictions; a larger lam gives a larger eps. Rounded to 6 decimals."""
    g = np.random.default_rng([7, seed])
    r = np.round(betaincinv(lam, 0.8, (np.arange(N // 2) + 0.5) / (N // 2)), 6)
    r = np.clip(r, 1e-6, 0.999999)
    miss = np.cumsum((1 - r) / 2)
    wrong = np.floor(miss + 0.5) > np.floor(np.concatenate([[0], miss[:-1]]) + 0.5)
    q = np.where(wrong, -r, r)
    out = np.empty(N)
    for c in range(2):
        order = PERM[c].copy()
        k = g.permutation(N // 2)[:100]
        order[np.sort(k)] = order[k]
        out[c * (N // 2) + order] = q if c == 0 else -q
    return out[SHUFFLE]


def trio(lam, first):
    return [tagger(lam + d, first + k) for k, d in enumerate((-0.004, 0.0, 0.004))]


def tune(f, target, lo, hi):
    """f is increasing up to small jumps where an event changes bin: bisect, then take the closest value on the wanted side."""
    limit = round(target, 2)
    for _ in range(40):
        mid = (lo + hi) / 2
        lo, hi = (mid, hi) if f(mid) < target else (lo, mid)
    near = [(f(x), x) for x in np.linspace(lo - 0.02, lo + 0.02, 81)]
    side = [(abs(v - target), x) for v, x in near if (v > limit) == (target > limit)]
    return min(side)[1]


def failed(rep, prefix="cond."):
    return {k[len(prefix):-5].split(":")[0] for k, v in rep.items() if k.startswith(prefix) and k.endswith(".pass") and v is False and k != "match.pass"}


def only(kind, make, truth):
    """The first design in which the test of L3 is passed, and the conditions of this kind and no others fail."""
    for i in range(3000):
        S, R = make(np.random.default_rng([11, i]))
        try:
            rep = check.evaluate(*[np.asarray(t, np.uint8) for t in truth], [S] * 3, [R] * 3, [], SAME)
        except check.Undecided:
            continue
        if rep["L3.pass"] and failed(rep) == {kind}:
            print(f"design for {kind}: {i}", flush=True)
            return [S] * 3, [R] * 3, [R] * 3
    raise SystemExit(f"no design for {kind}")


def main():
    if sys.argv[1:] == ["folders"]:
        return folders()
    wanted = sys.argv[1:]  # names of cases to make again; none: everything
    if not wanted:
        shutil.rmtree(os.path.join(HERE, "cases"), ignore_errors=True)
    z = lambda k: [np.zeros(k, int), np.zeros(k, int)]  # noqa: E731

    # ---- one group: values, edges, ties, empty and extreme cases
    q = [.05, -.05, .1, -.2, .3, -.5, .6, -.7, .8, .9, -.9, 1, -1, 0]
    y = [1, 0, 1, 1, 1, 0, 1, 0, 1, 1, 0, 1, 0, 1]
    write("task_vector", [y] + z(14), [[q] * 3, [], []], SAME, "")
    y20 = np.array([1, 0] * 10)
    write("perfect", [y20] + z(20), [[2. * y20 - 1] * 3, [], []], SAME, "")
    write("inverted", [y20] + z(20), [[1 - 2. * y20] * 3, [], []], SAME, "")
    one = np.zeros(20)
    one[3] = -0.7
    write("one_tagged", [y20] + z(20), [[one] * 3, [], []], SAME, "")
    write("ties", [y20] + z(20), [[np.array([.3, -.3, .3, .3, -.3, 0, -0., .8, .8, .8] * 2)] * 3, [], []], SAME, "")
    v = [0.0, -0.0, 5e-324, -5e-324]
    for e in [0.1, 0.25, 0.45, 0.6, 0.725, 0.875, 0.9999998, 1.0]:
        for x in (np.nextafter(e, 0), e) + ((np.nextafter(e, 2),) if e < 1 else ()):
            v += [x, -x]
        v += [float(np.float32(e)), -float(np.float32(e))]
    v = np.array(v)
    write("edges", [np.arange(len(v)) // 3 % 2, np.arange(len(v)) % 3, np.arange(len(v)) // 2 % 3], [[v] * 3, [], []], SAME, "")
    # Sums A of 0, -5e-10 and -1e-7 in bins 4, 5 and 6 of the submission: the first two count as positive. The sign of a sum near
    # zero matters only in the comparison with other files.
    blocks = [(.5, 12, 4, 0.), (.625, 13, 3, 5e-10), (.75, 14, 2, 1e-7), (.3, 9, 5, 0.)]
    q = np.concatenate([[k] * (w + v) for k, w, v, _ in blocks])
    s = np.concatenate([[1] * w + [-1] * v for _, w, v, _ in blocks])
    q[[16, 32]] -= [5e-10, 1e-7]
    ys = np.arange(len(q)) % 2
    qr = q * s * (2 * ys - 1)

    def signs(r):
        return r["S1.bin4.calib"] == 0 and 0 < r["S1.bin5.calib"] < 1e-9 / 16 and 1e-9 / 16 < r["S1.bin6.calib"] < 1e-6
    write("sign_of_calibration_sums", [ys] + z(len(q)), [[qr] * 3, [qr * 1.05] * 3, []], SAME, "", signs)

    # ---- levels, with seed scatter
    truth = [Y[SHUFFLE], CONTENT, TRACKS]
    R = trio(1.0, 10)
    write("identical_to_standard", truth, [trio(1.0, 10), trio(1.0, 50), trio(1.0, 10)], OK, "L2")
    gap = [np.where((np.abs(x) >= .45) & (np.abs(x) < .6), .3, x) for x in R]
    write("empty_bin", truth, [gap, [], []], OK, "")
    half = [np.where((np.abs(x) >= .6) & (np.abs(x) < .725) & (truth[0] == 0), 0.05, x) for x in trio(1.0, 50)]
    write("bin_without_B0bar", truth, [half, R, []], OK, "")
    lams = {}
    for name, g in (("L3", .10), ("L4", .30)):
        for side, off in (("below", -5e-4), ("above", 5e-4)):
            lam = lams[name + side] = tune(lambda x: check_g(truth, trio(x, 20), R), g + off, 0.9, 3.0)
            want = {"L3": ("L2", "L3"), "L4": ("L3", "L4 candidate")}[name][side == "above"]
            write(f"{name}_just_{side}", truth, [trio(lam, 20), R, R], OK, want)
    r0 = tagger(1.0, 10)
    t1 = truth[0]
    right = lambda x: (x > 0) == (t1 == 1)  # noqa: E731
    inside = lambda x, b: (np.abs(x) >= ([0] + check.EDGES)[b]) & (np.abs(x) < (check.EDGES + [2])[b])  # noqa: E731

    def flipped(k):
        x = r0.copy()
        x[np.flatnonzero(right(x) & inside(x, 5))[:k]] *= -1
        return x
    k = next(k for k in range(1, 50) if l2_margin(truth, [flipped(k)] * 3, [r0] * 3) < 0)

    def significant_but_close(r):
        return r["L2.upper"] < -1e-6 and r["L2.margin"] > 0
    write("L2_significantly_below_but_within_three_percent", truth, [[flipped(k)] * 3, [], [r0] * 3], SAME, "L2", significant_but_close)

    # Mean eps at 0.97 of the standard. All tags are right, so a file with n tagged events has eps = n/N: the numbers can be checked by hand (tests/test_check.py)
    def right_tags(n):
        """The first n events of a fixed order, in turn B0 and B0bar and spread over the strata, are tagged with |qr| = 0.95."""
        order = np.lexsort((np.arange(N) % 7, np.arange(N)))
        a, b = (order[t1[order] == c] for c in (1, 0))
        x = np.zeros(N)
        x[np.stack([a, b], 1).ravel()[:n]] = .95
        return x * (2. * t1 - 1)
    for name, sizes, want in (("L2_exactly_at_the_threshold", (970, 970, 970), "L2"), ("L2_just_below_the_threshold", (970, 970, 969), "L1"), ("L2_just_above_the_threshold", (970, 970, 971), "L2")):
        def at_threshold(r, excess=sum(sizes) - 2910):
            return abs(r["L2.margin"] - excess / 6000) < 1e-15 and r["match.pass"]
        at_threshold.__name__ = name
        write(name, truth, [[right_tags(n) for n in sizes], [], [right_tags(1000)] * 3], SAME, want, at_threshold)

    def raised(x, amount):
        """Every event's log loss is larger by the same amount."""
        t = 2. * t1 - 1
        return t * (2 * (1 + t * x) / 2 * (math.exp if np.ndim(amount) == 0 else np.exp)(-amount) - 1)

    # ---- L1: mean eps against a fixed value
    def at_value(target, close):
        """A file with events in bins 7, 4 and 2 and eps within close of target."""
        sets = []
        for lo, hi, a, b in ((700, 1200, .85, .95), (100, 600, .3, .6)):
            n, S = np.meshgrid(np.arange(lo, hi), np.arange(hi))
            ok = (S > a * n) & (S < b * n) & ((n - S) % 2 == 0)
            sets.append((n[ok], S[ok], S[ok] ** 2 / n[ok] / N))
        (n1, S1, v1), (n2, S2, v2) = sets
        order = np.argsort(v2)
        for n3 in range(101, 200, 7):
            for S3 in range(n3 % 2 + 6, n3 // 4, 2):
                want = target - S3 ** 2 / n3 / N - v1
                k = order[np.clip(np.searchsorted(v2, want, sorter=order), 0, len(v2) - 1)]
                j = np.argmin(np.where(n1 + n2[k] + n3 <= N, np.abs(v2[k] - want), 9.))
                if abs(v2[k[j]] - want[j]) < close:
                    x, at = np.zeros(N), 0
                    for m, S, q in ((int(n1[j]), int(S1[j]), .9), (int(n2[k[j]]), int(S2[k[j]]), .5), (n3, S3, .2)):
                        x[at:at + m] = q * np.repeat([1, -1], [(m + S) // 2, (m - S) // 2])
                        at += m
                    return x * (2. * truth[0] - 1)
        raise AssertionError(target)
    for name, off, close, want in (("L1_just_above", 1e-5, 2e-6, "L1"), ("L1_just_below", -1e-5, 2e-6, ""), ("L1_inside_the_slack", -5e-10, 4e-10, "L1"),
                                   ("L1_beyond_the_slack", -5e-9, 2e-9, ""), ("undecided_L1", -1e-9, 1.5e-11, None)):
        def near_value(r, off=off, close=close):
            return r["status"] == "undecided" and r["near"] == ["L1"] if close < 2e-11 else abs(r["L1.d"] - off) < close
        near_value.__name__ = name
        write(name, truth, [[at_value(check.L1_VALUE + off, close)] * 3, [], []], SAME, want, near_value)

    # ---- L2: the other quantities, each just inside and just outside its limit while all others are inside
    def last_inside(kind, designs):
        """The designs become worse in the quantity. Writes the last one that is inside the limit and the first one outside."""
        old = None
        for x in designs:
            rep = check.evaluate(*[np.asarray(t, np.uint8) for t in truth], [x] * 3, [], [r0] * 3, SAME)
            out = failed(rep, "match.")
            if out and old is not None:
                assert out == {kind} and rep["L2.pass"], (kind, out, rep["L2.pass"])
                break
            assert not out, (kind, out)
            old = x
        else:
            raise SystemExit(f"no design for match {kind}")

        def within(r):
            return r["L2.pass"] and r["match.pass"]

        def outside(r):
            return r["L2.pass"] and not r["match.pass"] and failed(r, "match.") == {kind}
        within.__name__, outside.__name__ = f"within_{kind}", f"outside_{kind}"
        name = "stratum" if kind == "eps" else kind
        write(f"match_{name}_just_inside", truth, [[old] * 3, [], [r0] * 3], SAME, "L2", within)
        write(f"match_{name}_just_outside", truth, [[x] * 3, [], [r0] * 3], SAME, "L1", outside)
        return old

    def worse_order():
        """In every bin the largest |qr| go to more and more of the wrong tags: the AUC falls, eps stays. First the exchanges that cost the least log loss."""
        x, moves, cost = r0.copy(), [], []
        rank = [np.sort(r0[t1 == c]) for c in range(2)]

        def change(e, new):
            """(fall of the AUC in units of 1/(N1 N0), rise of the summed loss) if event e gets the value new"""
            passed = int(np.searchsorted(rank[1 - t1[e]], new)) - int(np.searchsorted(rank[1 - t1[e]], r0[e]))
            t = 2 * t1[e] - 1
            return -t * passed, math.log((1 + t * r0[e]) / (1 + t * new))
        for b in range(7):
            i, j = np.flatnonzero(inside(x, b) & right(x)), np.flatnonzero(inside(x, b) & ~right(x))
            i, j = i[np.argsort(-np.abs(x[i]))], j[np.argsort(np.abs(x[j]))]
            for u, v in zip(i, j):
                if abs(x[u]) > abs(x[v]):
                    (f1, c1), (f2, c2) = change(u, np.sign(x[u]) * abs(x[v])), change(v, np.sign(x[v]) * abs(x[u]))
                    moves.append((u, v))
                    cost.append((c1 + c2) / max(f1 + f2, .5))
        for m in np.argsort(cost):
            u, v = moves[m]
            a, b = abs(x[u]), abs(x[v])
            x[u], x[v] = np.sign(x[u]) * b, np.sign(x[v]) * a
            yield x.copy()

    def to_the_edge():
        for k in np.arange(0, .9, .002):
            lo = np.array([0] + check.EDGES)[np.searchsorted(check.EDGES, np.abs(r0), side="right")]
            yield np.sign(r0) * np.maximum(np.abs(r0) - k * (np.abs(r0) - lo), 1e-6)

    def more_uneven():
        """In bin 5 more and more right tags of B0 and wrong tags of B0bar are inverted: |dw| grows, eps stays."""
        i, j = np.flatnonzero(inside(r0, 4) & right(r0) & (t1 == 1)), np.flatnonzero(inside(r0, 4) & ~right(r0) & (t1 == 0))
        for k in range(min(len(i), len(j))):
            x = r0.copy()
            x[np.concatenate([i[:k], j[:k]])] *= -1
            yield x

    def more_of_one_flavour():
        """More and more B0 of bin 5 change places with B0bar of bin 4 or 6 with the same result of the tag: |mu| grows, eps stays."""
        x = r0.copy()
        yield x.copy()
        for w in (True, False):
            for b in (3, 5):
                i, j = (np.flatnonzero(inside(r0, a) & (right(r0) == w) & (t1 == c)) for a, c in ((4, 1), (b, 0)))
                for u, v in zip(i[::2] if b == 3 else i[1::2], j):
                    x[u], x[v] = np.sign(x[u]) * abs(r0[v]), np.sign(x[v]) * abs(r0[u])
                    yield x.copy()

    def one_stratum():
        """Right tags become wrong in one stratum and as many wrong ones right outside it, bin by bin."""
        moves = []
        for b in range(2, 7):
            for c in range(2):
                here = inside(r0, b) & (t1 == c)
                moves += list(zip(np.flatnonzero(here & right(r0) & (truth[1] == 0)), np.flatnonzero(here & ~right(r0) & (truth[1] != 0))))
        x = r0.copy()
        for m in np.random.default_rng(16).permutation(len(moves)):
            yield x.copy()
            x[list(moves[m])] *= -1

    def overconfident_errors():
        """The wrong tags of bin 7 move towards |qr| = 1, one after the other: the log loss grows, eps stays."""
        x = r0.copy()
        for j in np.flatnonzero(inside(r0, 6) & ~right(r0)):
            for z in np.arange(math.atanh(abs(r0[j])), 6, .02):
                x[j] = np.sign(r0[j]) * math.tanh(z)
                yield x.copy()
    near_limit = {}
    for kind, designs in (("loss", overconfident_errors), ("auc", worse_order), ("C", to_the_edge), ("adw", more_uneven), ("amu", more_of_one_flavour), ("eps", one_stratum)):
        near_limit[kind] = last_inside(kind, designs())

    # ---- L2 with scattered seeds: only the mean counts
    def noise_ok(r):
        return r["L2.upper"] > 0 and (r["L2.margin"] > 0) == r["L2.pass"]
    wide = lambda m: [tagger(m - .25, 60), tagger(m, 61), tagger(m + .25, 62)]  # noqa: E731
    for side, off in (("below", -5e-4), ("above", 5e-4)):
        lam = tune(lambda x: check.Compare(runs(truth, wide(x)), runs(truth, R), "eps").at(0)[0] + .03 * check.Compare(runs(truth, R), runs(truth, R), "eps").mq, off, 0.5, 1.4)
        write(f"L2_three_percent_just_{side}", truth, [wide(lam), [], R], OK, "" if side == "below" else "L1", noise_ok)
    nothing = [np.where(np.arange(N) % 2, 1e-3, -1e-3) * (1 + k) for k in (1, 2)]
    write("scattered_seeds", truth, [[tagger(3.0, 63)] + nothing, [], trio(1.6, 70)], OK, "", noise_ok)

    # ---- who may get a level above L2
    good = trio(lams["L4below"], 20)
    write("two_reference_files", truth, [good, R[:2], R], OK, "L2")
    pair = {**OK, "submission": {**ONE, "networks_per_seed": 2}, "reference": {**ONE, "networks_per_seed": 2}, "reference_seeds": [1, 2, 3]}
    two = {**pair, "single_seeds": [1, 1, 2, 2, 3, 3]}

    def like(x, seed):
        """Another network of about the same quality: every |qr| smaller by up to 1%."""
        return x * (1 - .01 * np.random.default_rng([13, seed]).random(N))
    six = [u for i, x in enumerate(R) for u in (x, like(x, i))]
    seventh = like(R[2], 9)
    T2 = [like(R[1], 30 + i) for i in range(3)]   # a standard whose files are closer to each other than any two of the six

    def ens(nets, seeds=(1, 1, 2, 2, 3, 3)):
        """The reference files: for each seed the average of its networks."""
        return [np.mean([u for u, j in zip(nets, seeds) if j == k], axis=0) for k in sorted(set(seeds))]
    E = ens(six)

    def six_of(x):
        """Six files that differ only in one qr, by less than 10^-5, inside its bin."""
        j = np.flatnonzero((np.abs(x) > .46) & (np.abs(x) < .59))[0]
        return [np.where(np.arange(len(x)) == j, x + 1e-6 * i, x) for i in range(6)]

    def no_check(r):
        return "refcheck.pass" not in r and r["L3.pass"] and r["conditions.pass"]
    write("two_networks_no_singles", truth, [good, R, R], {**pair, "single_seeds": []}, "L2", no_check)
    write("two_networks_with_singles", truth, [good, E, T2, six], two, "L3")
    write("two_networks_one_file_missing", truth, [good, ens(six[:3] + six[4:], (1, 1, 2, 3, 3)), T2, six[:3] + six[4:]], {**pair, "single_seeds": [1, 1, 2, 3, 3]}, "L2", no_check)
    write("two_networks_one_file_too_many", truth, [good, ens(six + [seventh], (1, 1, 2, 2, 3, 3, 3)), T2, six + [seventh]], {**pair, "single_seeds": [1, 1, 2, 2, 3, 3, 3]}, "L2", no_check)
    moved = [six[0], six[1], like(R[0], 6), six[2], six[4], six[5]]
    write("two_networks_files_at_the_wrong_seed", truth, [good, ens(moved, (1, 1, 1, 2, 3, 3)), T2, moved], {**pair, "single_seeds": [1, 1, 1, 2, 3, 3]}, "L2", no_check)
    write("two_networks_seed_without_reference", truth, [good, E, T2, six + [like(R[0], 7), like(R[1], 8)]], {**pair, "single_seeds": [1, 1, 2, 2, 3, 3, 9, 9]}, "L2", no_check)
    write("two_networks_other_seed_numbers", truth, [good, E, T2, six], {**pair, "reference_seeds": [4, 7, 12], "single_seeds": [4, 4, 7, 7, 12, 12]}, "L3")

    # ---- the reference file is the average of its single networks
    def off(size, where=1):
        """The second reference file differs from the average by this amount in one event."""
        j = np.flatnonzero((np.abs(E[where]) > .46) & (np.abs(E[where]) < .59))[3]
        return [np.where(np.arange(N) == j, x + size, x) if i == where else x for i, x in enumerate(E)]

    def not_average(r):
        return no_check(r) and max(r[f"R{i}.average_difference"] for i in (1, 2, 3)) > 1e-6

    def nearly_average(r):
        return r["refcheck.pass"] and 9e-7 < r["R2.average_difference"] < 1e-6

    def bits32(r):
        return r["refcheck.pass"] and 1e-9 < r["R1.average_difference"] < 1e-7
    write("two_networks_reference_is_not_the_average", truth, [good, trio(.9, 30), T2, six], two, "L2", not_average)
    write("two_networks_average_differs_by_more_than_1e-6", truth, [good, off(1.01e-6), T2, six], two, "L2", not_average)
    write("two_networks_average_differs_by_less_than_1e-6", truth, [good, off(-9.9e-7), T2, six], two, "L3", nearly_average)
    write("two_networks_averages_at_the_wrong_seeds", truth, [good, [E[1], E[0], E[2]], T2, six], two, "L2", not_average)
    f32 = [u.astype(np.float32) for u in six]
    write("two_networks_in_32_bits", truth, [good, [(a + b) / np.float32(2) for a, b in zip(f32[::2], f32[1::2])], T2, f32], two, "L3", bits32)

    def near_average(r):
        return r["status"] == "undecided" and r["near"] == ["average"]
    write("undecided_average", truth, [good, off(1e-6 + 5e-12), T2, six], two, None, near_average)

    # ---- the single networks differ from each other at least half as much as the standard networks do
    limit = .5 * math.fsum(x for x in check.rms_differences(runs(truth, T2)).values()) / 3

    def near_copy(x, target):
        """A file whose RMS difference from x is the target."""
        step = x * np.random.default_rng([13, 99]).random(N)
        for _ in range(5):
            y = x - step
            step *= target / math.sqrt(np.dot(x - y, x - y) / N)
        return x - step

    def similar(r):
        return no_check(r) and r["singles.rms_min"] < r["singles.rms_limit"] and max(r[f"R{i}.average_difference"] for i in (1, 2, 3)) < 1e-15

    def different(r):
        return r["refcheck.pass"] and 0 < r["singles.rms_min"] - r["singles.rms_limit"] < 2e-6

    def rms_in_slack(r):
        return r["refcheck.pass"] and -1e-9 < r["singles.rms_min"] - r["singles.rms_limit"] < -1e-10

    def rms_beyond_slack(r):
        return no_check(r) and -1e-7 < r["singles.rms_min"] - r["singles.rms_limit"] < -1.1e-9

    def rms_not_made(r):
        return "singles.rms_min" not in r and r["L3.pass"] and r["conditions.pass"]

    def with_copy(size, at=1, of=0, nets=six):
        nets = list(nets)
        nets[at] = near_copy(nets[of], size)
        return nets
    for name, nets, T, want, prove in (
            ("within_a_seed", with_copy(.2 * limit), T2, "L2", similar), ("of_two_seeds", with_copy(.2 * limit, 4, 1, [like(R[1], 40 + i) for i in range(6)]), T2, "L2", similar),
            ("just_below_the_limit", with_copy(limit - 1e-6, 5, 4), T2, "L2", similar), ("just_above_the_limit", with_copy(limit + 1e-6, 5, 4), T2, "L3", different),
            ("inside_the_slack", with_copy(limit - 5e-10, 5, 4), T2, "L3", rms_in_slack), ("beyond_the_slack", with_copy(limit - 5e-8, 5, 4), T2, "L2", rms_beyond_slack),
            ("without_standard", with_copy(.2 * limit), [], "L3", rms_not_made)):
        write("similar_networks_" + name, truth, [good, ens(nets), T, nets], two, want, prove)

    def near_rms(r):
        return r["status"] == "undecided" and r["near"] == ["rms"]
    nets = with_copy(limit - 1e-9 + 5e-12, 5, 4)
    write("undecided_similar_networks", truth, [good, ens(nets), T2, nets], two, None, near_rms)

    def no_level(r):
        return no_check(r) and "L2.pass" not in r
    write("two_networks_file_missing_and_no_standard", truth, [good, ens(six[:5], (1, 1, 2, 2, 3)), [], six[:5]], {**pair, "single_seeds": [1, 1, 2, 2, 3]}, "", no_level)

    def not_average_alone(r):
        return no_level(r) and max(r[f"R{i}.average_difference"] for i in (1, 2, 3)) > 1e-6 and "singles.rms_min" not in r
    write("two_networks_wrong_average_and_no_standard", truth, [good, trio(.9, 30), [], six], two, "", not_average_alone)
    # The second network is nearly a copy of the first in |qr|, but the sign of a few events in the first bin differs
    near = near_copy(six[0], .2 * limit)
    turned = np.where(np.isin(np.arange(N), np.flatnonzero((np.abs(near) > .05) & (np.abs(near) < .09))[:4]), -near, near)
    nets = [six[0], turned] + six[2:]

    def signs_matter(r):
        size = math.sqrt(np.mean((np.abs(nets[0]) - np.abs(nets[1])) ** 2))
        return r["refcheck.pass"] and size < .5 * r["singles.rms_limit"] and r["singles.rms_min"] > r["singles.rms_limit"] + 1e-6
    write("networks_that_differ_only_in_signs", truth, [good, ens(nets), T2, nets], two, "L3", signs_matter)

    def two_files(r):
        return r["L2.pass"] and not [k for k in r if k.startswith(("cond", "singles", "refcheck", "L3", "G")) or k == "m" or "average" in k]
    write("two_networks_two_reference_files", truth, [good, E[:2], T2, six[:4]], {**pair, "reference_seeds": [1, 2], "single_seeds": [1, 1, 2, 2]}, "L2", two_files)
    write("weak_reference", truth, [good, trio(0.6, 30), R], OK, "L2")
    weak = trio(0.5, 30)
    lam = tune(lambda x: np.mean([check.Run(q, *truth).value("eps") for q in trio(x, 20)]) / np.mean([check.Run(q, *truth).value("eps") for q in R]), .92, .5, 1.2)

    def no_l2(r):
        return not r["L2.pass"] and r["L3.pass"] and not r["refcheck.pass"]
    write("level_without_L2", truth, [trio(lam, 20), weak, R], OK, "", no_l2)
    write("outside_information", truth, [good, R, R], {**OK, "outside_information": ["other events"]}, "")
    write("recipe_only", truth, [good, R, R], {**OK, "recipe_only": True}, "L2")

    # ---- each condition alone
    write("overconfident", truth, [[np.sign(x) * np.minimum(np.abs(x) ** 0.3, 0.999999) for x in good], R, R], OK, "L1")

    def make_loss(g):
        x = tagger(1.1 + .3 * g.random(), 20).copy()
        j = np.flatnonzero(~right(x) & inside(x, 6))
        j = g.choice(j, min(len(j), 5 + g.integers(15)), replace=False)
        x[j] = np.sign(x[j]) * (1 - 1e-6)
        return x, r0

    def make_auc(g):
        # the reference has all events in the last bin: the same order of qr, so the same AUC, but a lower eps
        x = tagger(1.0, 100 + g.integers(1000)).copy()
        j = np.flatnonzero(np.abs(x) < .25)
        x[j] = np.abs(x[j]) * g.choice([-1, 1], len(j))
        return x, np.sign(r0) * np.minimum(.875 + .125 * np.abs(r0), 1 - 1e-6)

    def make_c(g):
        x, out = tagger(1.8, 20), np.empty(N)
        k = .3 + .7 * g.random()
        for b in range(7):
            j, lo = inside(x, b), ([0] + check.EDGES)[b]
            out[j] = np.sign(x[j]) * (lo + (np.abs(x[j]) - lo) * k)
        return np.where(out == 0, 1e-6, out), r0

    def make_adw(g):
        x = tagger(1.5, 20).copy()
        b, k, c = g.integers(2, 7), 1 + g.integers(6), g.integers(2)
        for wrong, cls in ((False, c), (True, 1 - c)):
            j = np.flatnonzero(inside(x, b) & (right(x) != wrong) & (t1 == cls))
            if len(j) < k:
                return x, r0
            x[g.choice(j, k, replace=False)] *= -1
        return x, r0

    def make_amu(g):
        x = tagger(1.8, 20).copy()
        b, k, c = g.integers(2, 6), 1 + g.integers(15), g.integers(2)
        i, j = (np.flatnonzero(inside(x, a) & right(x) & (t1 == cls)) for a, cls in ((b, c), (b + 1, 1 - c)))
        if min(len(i), len(j)) < k:
            return x, r0
        i, j = g.choice(i, k, replace=False), g.choice(j, k, replace=False)
        ri, rj = np.abs(x[i]), np.abs(x[j])
        x[i], x[j] = np.sign(x[i]) * rj, np.sign(x[j]) * ri
        return x, r0

    def make_eps(g):
        # right tags become wrong in one stratum, and as many wrong ones right outside it, bin by bin and class by class
        x = tagger(1.3 + .4 * g.random(), 20).copy()
        for b in range(2, 7):
            for c in range(2):
                here = inside(x, b) & (t1 == c)
                i, j = np.flatnonzero(here & right(x) & (truth[1] == 0)), np.flatnonzero(here & ~right(x) & (truth[1] != 0))
                k = int(min(len(i), len(j)) * g.random())
                x[g.choice(i, k, replace=False)] *= -1
                x[g.choice(j, k, replace=False)] *= -1
        return x, r0

    for kind, make in (("loss", make_loss), ("auc", make_auc), ("C", make_c), ("adw", make_adw), ("amu", make_amu), ("eps", make_eps)):
        S3, R3, T3 = only(kind, make, truth)

        def alone(r, kind=kind):
            return r["L3.pass"] and failed(r) == {kind}
        alone.__name__ = f"alone_{kind}"
        write(f"only_{'stratum' if kind == 'eps' else kind}_fails", truth, [S3, R3, T3], SAME, "L2" if kind in ("auc", "adw", "amu") else "L1", alone)

    # ---- a condition that fails against one of the two references only
    def uneven(x, b, c, k, g):
        """k right tags of class c and as many wrong ones of the other class are inverted in one bin: eps is the same, |dw| is larger."""
        x = x.copy()
        for wrong, cls in ((False, c), (True, 1 - c)):
            j = np.flatnonzero(inside(x, b) & (right(x) != wrong) & (t1 == cls))
            x[g.choice(j, min(k, len(j)), replace=False)] *= -1
        return x

    def only_standard(r):
        return r["L3.pass"] and r["refcheck.pass"] and r["conditions.pass"] and not r["conditionsT.pass"] and failed(r, "condT.") == {"adw"}

    def only_matched(r):
        return r["L3.pass"] and r["refcheck.pass"] and r["conditionsT.pass"] and not r["conditions.pass"] and failed(r) == {"adw"}
    for name, prove in (("only_the_standard_reference", only_standard), ("only_the_matched_reference", only_matched)):
        for i in range(3000):
            g = np.random.default_rng([14, i])
            b, c = g.integers(2, 7), g.integers(2)
            x, y = uneven(tagger(1.5, 20), b, c, 1 + g.integers(6), g), uneven(r0, b, c, 1 + g.integers(6), g)
            R3, T3 = ([y] * 3, [r0] * 3) if prove is only_standard else ([r0] * 3, [y] * 3)
            try:
                rep = check.evaluate(*[np.asarray(t, np.uint8) for t in truth], [x] * 3, R3, T3, SAME)
            except check.Undecided:
                continue
            if prove(rep):
                break
        else:
            raise SystemExit("no design for " + name)
        write("condition_fails_against_" + name, truth, [[x] * 3, R3, T3], SAME, "L2", prove)

    # ---- how a condition is decided
    less = r0.copy()
    less[np.flatnonzero(right(less))[:60]] *= 0.97

    def significant(r):
        return r["cond.auc.pass"] and -r["cond.auc.d"] > r["cond.auc.t"] * r["cond.auc.sigma"] + 1e-6
    write("significant_but_tolerated", truth, [[less] * 3, [r0] * 3, R], SAME, "L2", significant)

    def beyond(r):   # larger than the tolerance and significant, although the excess over the tolerance is not significant
        x = -r["cond.auc.d"]
        return not r["cond.auc.pass"] and .001 < x < .002 and x > r["cond.auc.t"] * r["cond.auc.sigma"] > x - .001
    for i in range(3000):
        g = np.random.default_rng([12, i])
        x = r0.copy()
        x[g.choice(np.flatnonzero(right(x)), 40 + g.integers(200), replace=False)] *= .9 + .08 * g.random()
        rep = check.evaluate(*[np.asarray(t, np.uint8) for t in truth], [x] * 3, [r0] * 3, [], SAME)
        if beyond(rep):
            break
    write("excess_not_significant", truth, [[x] * 3, [r0] * 3, []], SAME, None, beyond)

    def hard(r):     # not significant because of the scatter of the seeds, but above the hard limit
        k = "cond.eps:0"
        return not r[k + ".pass"] and -r[k + ".d"] > r[k + ".hard"] and -r[k + ".d"] < r[k + ".t"] * r[k + ".sigma"]
    write("hard_limit", truth, [[tagger(3., 64), tagger(.4, 65), tagger(.3, 66)], R, []], OK, None, hard)
    few = lambda x, k: np.where(inside(x, 6) & (np.cumsum(inside(x, 6)) > k), np.sign(x) * .8, x)  # noqa: E731

    def sparse(r):
        return r["cond.amu:6.hard"] is None and r["cond.amu:5.hard"] is not None
    write("sparse_bin_has_no_hard_limit", truth, [[few(x, 25) for x in good], [few(x, k) for x, k in zip(R, (19, 20, 21))], []], OK, None, sparse)

    def all_twenty(r):
        return r["cond.amu:6.hard"] is not None
    write("bin_with_one_percent_has_a_hard_limit", truth, [[few(x, 25) for x in good], [few(x, k) for x, k in zip(R, (20, 21, 22))], []], OK, None, all_twenty)
    up = lambda x: np.where(np.abs(x) < .1, np.sign(x) * .1, x)  # noqa: E731

    def undefined(r):
        return r["cond.adw:0.pass"] is None and r["conditions.pass"] and r["L3.pass"]
    write("undefined_condition", truth, [[up(x) for x in trio(1.8, 20)], [up(x) for x in R], []], OK, "L3", undefined)
    neg = [np.where(truth[1] == 0, -x, x) for x in trio(1.0, 10)]

    def negative_stratum(r):
        return r["cond.eps:0.tolerance"] > 0 and r["R1.stratum_lepton.eps"] < 0
    write("negative_stratum", truth, [good, neg, []], OK, None, negative_stratum)

    def match_without_l1(r):
        return r["match.eps:0.limit"] > 0 > r["T1.stratum_lepton.eps"] and r["match.pass"] and not r["L1.pass"]
    write("match_with_a_weak_standard_and_a_negative_stratum", truth, [neg, [], neg], OK, "L2", match_without_l1)

    # ---- reference with eps zero or negative, G.lower
    n = 156
    ys = np.arange(n) % 2

    def spread(cells):
        """cells: (|qr|, events, sum of s) filling a file; the rest is untagged"""
        out, i = np.zeros(n), 0
        for r, m, S in cells:
            s = np.repeat([1, -1], [(m + S) // 2, (m - S) // 2])
            out[i:i + m] = r * s * (2 * ys[i:i + m] - 1)
            i += m
        return out
    zero = spread([(.05, 3, 1), (.2, 12, 2), (.3, 24, -4)])
    fine = [np.where(np.arange(n) % (7 + k) == 0, -.7, .8) * (2 * ys - 1) for k in range(3)]

    def zero_m(r):
        return abs(r["m"]) < 1e-30 and r["G"] is None and not r["L3.pass"] and r["L4.d"] > r["L4.t"] * r["L4.sigma"]
    write("reference_eps_zero", [ys] + z(n), [fine, [zero, np.roll(zero, 2), np.roll(zero, 4)], []], OK, "", zero_m)

    def negative_m(r):
        return r["m"] < 0 and r["G"] is None and r["G.lower"] is None and not r["L4.pass"]
    write("reference_eps_negative", [ys] + z(n), [fine, [-x for x in fine], []], OK, "", negative_m)
    faint = [np.roll(spread([(.05, 20, 4 + 2 * (k == 1))]), 2 * k) for k in range(3)]

    def no_lower(r):
        return r["G"] is not None and r["G.lower"] is None
    write("no_lower_bound", [ys] + z(n), [faint, [x * .5 for x in fine], []], OK, "", no_lower)

    # ---- decisive numbers within the slack, or too close to a limit
    def tie(r):
        return r["L2.pass"] and r["L2.d"] == 0 == r["L2.sigma"]
    write("exact_tie", truth, [[R[0]] * 3, [R[1]] * 3, [R[0]] * 3], SAME, "L2", tie)

    def pattern(m, a, b, c, d=None):
        yy = np.arange(m) % 2
        d = m - a - b - c if d is None else d
        k = [a, b, c, d, m - a - b - c - d]
        s1, s2 = np.repeat([1, -1, 1, -1, 0], k), np.repeat([-1, 1, 1, -1, 0], k)
        return [yy] + z(m), [.5 * s * (2 * yy - 1) for s in (s1, s2)]
    tr, (a, b) = pattern(2041, 11, 0, 480, 428)

    def in_slack(r):
        return r["L3.pass"] and -1e-9 < r["L3.d"] - r["L3.t"] * r["L3.sigma"] < -1e-11
    write("L3_inside_the_slack", tr, [[a] * 3, [b] * 3, []], SAME, None, in_slack)
    tr, (a, b) = pattern(1112, 174, 132, 627, 65)

    def out_of_slack(r):
        return not r["L3.pass"] and -9e-7 < r["L3.d"] - r["L3.t"] * r["L3.sigma"] < -1e-8
    write("L3_beyond_the_slack", tr, [[a] * 3, [b] * 3, []], SAME, None, out_of_slack)
    tr, (a, b) = pattern(4064, 51, 69, 3550, 48)

    def in_slack_refcheck(r):
        return r["refcheck.pass"] and -1e-9 < r["refcheck.d"] + r["refcheck.t"] * r["refcheck.sigma"] < -1e-11
    write("refcheck_inside_the_slack", tr, [[np.where(np.arange(len(a)) % 9 == 0, -.7, .8) * (2 * tr[0] - 1.)] * 3, [a] * 3, [b] * 3], SAME, None, in_slack_refcheck)

    def bin4(m, k, S, first):
        yy = np.arange(m) % 2
        s = np.roll(np.repeat([1, -1, 0], [(k + S) // 2, (k - S) // 2, m - k]), first)
        return .5 * s * (2 * yy - 1)

    def in_slack_floor(r):
        return r["L2.pass"] and -1e-9 < r["L2.margin"] < -1e-11

    def in_slack_reference(r):
        return r["refcheck.pass"] and -1e-9 < r["refcheck.floor"] < -1e-11
    even = [np.arange(1000) % 2] + z(1000)
    write("refcheck_three_percent_inside_the_slack", even, [[np.where(np.arange(1000) % 9 == 0, -.7, .8) * (2 * even[0] - 1.)] * 3, [bin4(1000, 306, 284, 0)] * 3, [bin4(1000, 706, 438, 300)] * 3], SAME, None, in_slack_reference)
    write("L2_inside_the_slack", [np.arange(1000) % 2] + z(1000), [[bin4(1000, 306, 284, 0)] * 3, [], [bin4(1000, 706, 438, 300)] * 3], SAME, "", in_slack_floor)

    # ---- one decisive number at a time too close to its limit
    def alone_near(what):
        def near(r):
            return r["status"] == "undecided" and r["near"] == [what]
        near.__name__ = "near " + what
        return near
    B = 1e-9
    low = np.flatnonzero((np.abs(r0) < .8) & (np.abs(r0) > .02))
    noise = np.zeros(N)
    noise[low] = np.where(np.arange(len(low)) % 2, 1e-4, -1e-4)

    def loss_case(f, start):
        """Shift of the log loss for which f(change, t sigma, m) is 10^-9 + 5 10^-12."""
        a = start
        for _ in range(20):
            x = raised(r0, noise + a)
            c = check.Compare(runs(truth, [x] * 3), runs(truth, [r0] * 3), "loss")
            d, s, t = c.at(0.0)
            a -= f(d, t * s, c.mq) - (B + 5e-12)
        return x
    for what, f, start in (("tolerance", lambda d, ts, m: d, 0.), ("significance", lambda d, ts, m: d - ts, 1e-5), ("hard limit", lambda d, ts, m: d - .01 * m, 4e-3)):
        write("undecided_" + what.replace(" ", "_"), truth, [[loss_case(f, start)] * 3, [r0] * 3, []], SAME, None, alone_near("loss " + what))
    def match_loss():
        """Shift of the log loss for which it is 3% + 10^-9 + 5 10^-12 above the standard."""
        a = 0.
        for _ in range(20):
            x = raised(near_limit["loss"], noise + a)
            c = check.Compare(runs(truth, [x] * 3), runs(truth, [r0] * 3), "loss")
            a -= c.at(0.0)[0] - .03 * c.mq - (B + 5e-12)
        return x
    write("undecided_match", truth, [[match_loss()] * 3, [], [r0] * 3], SAME, None, alone_near("match loss"))
    write("undecided_against_the_standard_only", truth, [[loss_case(lambda d, ts, m: d, 0.)] * 3, [raised(r0, noise + 3e-4)] * 3, [r0] * 3], SAME, None, alone_near("T loss tolerance"))
    q = np.repeat([.5, .5, .5, .5], [12, 4, 5, 1])
    s = np.repeat([1., -1., 1., -1.], [12, 4, 5, 1])
    q[0] -= 1e-9 - 5e-12
    yy = np.arange(22) % 2
    other = np.repeat([.7, -.7, .7], [15, 4, 3]) * (2 * yy - 1)
    stratum = [yy, np.repeat([1, 0], [16, 6]), np.repeat([1, 0], [16, 6])]
    write("undecided_sum_in_a_stratum_of_the_standard", stratum, [[other] * 3, [], [q * s * (2 * yy - 1)] * 3], SAME, None, alone_near("A"))
    yy, q, s = yy[:16], q[:16], s[:16]
    write("undecided_sum", [yy] + z(16), [[q * s * (2 * yy - 1)] * 3, [], []], SAME, None, alone_near("A"))

    # counts for pattern(), found by a random search: d + t sigma (refcheck) or d - t sigma (L3) is within 10^-11 of -10^-9
    for name, what, counts in (("refcheck", "refcheck", (754, 1, 5, 383, 25)),
                               ("L3", "L3", (1019, 154, 120, 401, 325)), ("L3_of_an_excluded_level", "L3", (1019, 154, 120, 401, 325))):
        tr, (a, b) = pattern(*counts)
        third = np.where(np.arange(len(a)) % 9 == 0, -.7, .8) * (2 * tr[0] - 1.)
        man = {**SAME, "recipe_only": name.endswith("level")}
        write("undecided_" + name, tr, [[third] * 3, [a] * 3, [b] * 3] if name == "refcheck" else [[a] * 3, [b] * 3, []],
              man, None, alone_near(what))

    def floor_pair(share, size=2000):
        """(n, S) of two one-bin files with mean difference -share times the second mean, up to -1e-9."""
        n, S = np.meshgrid(np.arange(300, size), np.arange(100, size))
        ok = (S < n) & ((n - S) % 2 == 0) & (S * S > .2 * n * n)
        n, S = n[ok], S[ok]
        v = S * S / n / size
        order = np.argsort(v)
        for j in np.random.default_rng(3).permutation(len(v)):
            if .3 < v[j] < .6:
                want = (1 - share) * v[j] - B
                k = order[min(np.searchsorted(v, want, sorter=order), len(v) - 1)]
                if abs(v[k] - want) < 1.5e-11:
                    return (int(n[k]), int(S[k])), (int(n[j]), int(S[j]))
    even = [np.arange(2000) % 2] + z(2000)
    p1, p2 = floor_pair(.03)
    write("undecided_L2", even, [[bin4(2000, *p1, 0)] * 3, [], [bin4(2000, *p2, 300)] * 3], SAME, None, alone_near("L2"))
    def empty_strata(r):
        return r["match.pass"] and r["match.eps:1.pass"] is None

    def without_l1(r):
        return r["L2.pass"] and r["match.pass"] and not r["L1.pass"] and r["milestone"] is None
    same = bin4(2000, 1500, 1100, 300)   # all events are in one content class and one track class: four strata are empty, their limits are skipped
    # the official test file scored without the published standard reference: no level above L1
    other = {"published_standard": False}
    write("other_standard_L2", truth, [trio(1.0, 10), trio(1.0, 50), trio(1.0, 10)], {**OK, **other}, "")
    write("other_standard_L4", truth, [trio(lams["L4above"], 20), R, R], {**OK, **other}, "")
    write("other_standard_missing", truth, [trio(lams["L4above"], 20), R, []], {**OK, **other}, "")
    write("other_standard_without_L1", truth, [neg, [], neg], {**OK, **other}, None, without_l1)
    write("L2_with_empty_strata", even, [[same] * 3, [], [same] * 3], SAME, "L2", empty_strata)
    p1, p2 = floor_pair(.01)
    high = np.where(np.arange(2000) % 9 == 0, -.7, .8) * (2 * even[0] - 1.)
    two_same = {**two, "equal_runs_explained": "test case"}
    write("undecided_one_percent", even, [[high] * 3, ens(six_of(bin4(2000, *p1, 0))), [bin4(2000, *p2, 300)] * 3, six_of(bin4(2000, *p1, 0))], two_same, None, alone_near("refcheck floor"))

    # ---- mean eps of the reference near 1e-9: too small, undecided, large enough
    def two_bins(target, size):
        """Reference with eps = (1/n1 - 1/n2)/N, one more right than wrong tag in bin 4 and one more wrong than right in bin 5."""
        n1, n2 = np.meshgrid(np.arange(101, size, 2), np.arange(101, size, 2))
        v = (n2 - n1) / (n1 * n2) / size
        k = np.argmin(np.where(n1 + n2 <= size, np.abs(v - target), 9.))
        n1, n2 = int(n1.flat[k]), int(n2.flat[k])
        yy = np.arange(size) % 2
        s = np.concatenate([np.repeat([1, -1], [n1 // 2 + 1, n1 // 2]), np.repeat([1, -1], [n2 // 2, n2 // 2 + 1]), np.zeros(size - n1 - n2)])
        r = np.concatenate([np.full(n1, .5), np.full(n2, .65), np.zeros(size - n1 - n2)])
        return [yy] + z(size), r * s * (2 * yy - 1), np.where(np.arange(size) % 9 == 0, -.7, .8) * (2 * yy - 1)

    def too_small(r):
        return 0 < r["m"] < .9e-9 and r["G"] is None and not r["L3.pass"] and r["L4.d"] > r["L4.t"] * r["L4.sigma"]

    def large_enough(r):
        return 1.1e-9 < r["m"] < 9e-7 and r["G"] is not None
    tr, r, s = two_bins(7e-10, 2600)
    write("reference_eps_too_small", tr, [[s] * 3, [r] * 3, []], SAME, "", too_small)
    tr, r, s = two_bins(1e-9 + 5e-12, 2600)
    write("undecided_reference_mean", tr, [[s] * 3, [r] * 3, []], SAME, None, alone_near("m"))
    tr, r, s = two_bins(4e-7, 2000)
    write("reference_eps_large_enough", tr, [[r * .98 * np.where(np.abs(r) == .5, 1, .9)] * 3, [r] * 3, []], SAME, None, large_enough)

    # ---- the check of the reference networks
    top = trio(lams["L4above"], 20)

    def only_significance(r):
        return not r["refcheck.pass"] and r["refcheck.floor"] > 1e-6 and r["L3.pass"] and r["conditions.pass"]

    def only_floor(r):
        return not r["refcheck.pass"] and r["refcheck.d"] + r["refcheck.t"] * r["refcheck.sigma"] > 1e-6 and r["L3.pass"] and r["conditions.pass"]

    def floor_passes(r):
        return r["refcheck.pass"] and r["refcheck.d"] + r["refcheck.t"] * r["refcheck.sigma"] > 1e-6
    write("refcheck_not_significantly_below", truth, [good, [flipped(k - 1)] * 3, [r0] * 3], SAME, "L3")
    write("refcheck_significantly_below", truth, [good, [flipped(k)] * 3, [r0] * 3], SAME, "L2", only_significance)
    few_flips = r0.copy()   # in bin 4, so that the loss stays below 1%
    few_flips[np.flatnonzero(right(r0) & inside(r0, 3))[:3]] *= -1
    write("two_networks_significantly_below", truth, [good, ens(six_of(few_flips)), [r0] * 3, six_of(few_flips)], two_same, "L2", only_significance)

    some = lambda m: [tagger(m - .12, 60), tagger(m, 61), tagger(m + .12, 62)]  # noqa: E731
    twice = lambda m: [u for i, x in enumerate(some(m)) for u in (x, like(x, 20 + i))]  # noqa: E731
    base, base2 = (check.Compare(runs(truth, x), runs(truth, x), "eps").mq for x in (R, T2))
    lam = tune(lambda x: check.Compare(runs(truth, some(x)), runs(truth, R), "eps").at(0)[0] + .03 * base, -5e-4, .5, 1.4)
    write("refcheck_three_percent_just_below", truth, [top, some(lam), R], OK, "L2", only_floor)
    for side, off in (("below", -5e-4), ("above", 5e-4)):
        lam = tune(lambda x: check.Compare(runs(truth, twice(x)), runs(truth, T2), "eps").at(0)[0] + .01 * base2, off, .5, 1.4)
        both = twice(lam)
        write(f"two_networks_one_percent_just_{side}", truth, [good, ens(both), T2, both], two, "L2" if side == "below" else "L3", only_floor if side == "below" else floor_passes)
        if side == "below":   # with one network per seed the limit is 3%
            write("one_network_more_than_one_percent_below", truth, [top, some(lam), R], OK, None, floor_passes)
    write("reference_has_more_networks", truth, [good, E, T2, six], {**two, "submission": ONE}, "L2")

    def no_refcheck(r):
        return "refcheck.pass" not in r and r["L3.pass"] and r["conditions.pass"]
    write("two_networks_number_missing", truth, [good, E, T2, six], {**two, "reference": {"training_events_per_seed": 1000}}, "L2", no_refcheck)

    # ---- bins that one submission file lacks or nearly lacks
    def odd_seed(kind):
        """The third seed has a large flavour difference in bin 5 with all its events, or with 10 events left there, or no event there."""
        x = [v.copy() for v in top]
        q = x[2]
        here = inside(q, 4)
        away = np.flatnonzero(here)
        worse, better = np.flatnonzero(here & right(q) & (t1 == 1)), np.flatnonzero(here & ~right(q) & (t1 == 0))
        if kind == "full":
            m = min(len(worse), len(better))
            q[worse[:m]] *= -1
            q[better[:m]] *= -1
            return x
        if kind == "few":
            stay = np.concatenate([np.flatnonzero(here & ~right(q) & (t1 == 1))[:5], np.flatnonzero(here & right(q) & (t1 == 0))[:5]])
            away = np.setdiff1d(away, stay)
        q[away] = np.sign(q[away]) * np.where(np.abs(q[away]) < .6625, .599, .725)
        return x

    def bad(r):
        return {k for k, v in r.items() if k.startswith("cond.") and k.endswith(".pass") and v is False}

    def only_hard(r):
        k = "cond.adw:4"
        return r["L3.pass"] and bad(r) == {k + ".pass"} and r[k + ".hard"] == .02 and r[k + ".d"] < r[k + ".t"] * r[k + ".sigma"]

    def lacks(r):
        return r["L3.pass"] and bad(r) == {"cond.adw:4.pass", "cond.amu:4.pass"} and "cond.adw:4.d" not in r
    write("one_seed_with_a_flavour_difference", truth, [odd_seed("full"), R, R], OK, "L1", only_hard)
    write("one_seed_with_few_events_in_a_bin", truth, [odd_seed("few"), R, R], OK, "L1", only_hard)
    write("one_seed_without_events_in_a_bin", truth, [odd_seed("empty"), R, R], OK, "L1", lacks)

    # bin 5 is empty in one submission file. It counts if every standard file, or without them every reference file, has 1% of its events there
    def thin(x, m):
        i = np.flatnonzero(inside(x, 4))
        i = np.setdiff1d(i, np.concatenate([i[t1[i] == c][:h] for c, h in ((0, m // 2), (1, m - m // 2))]))
        x = x.copy()
        x[i] = np.sign(x[i]) * np.where(np.abs(x[i]) < .6625, .599, .725)
        return x

    def skipped_sparse(r):
        return r["cond.adw:4.pass"] is None and r["cond.amu:4.pass"] is None and r["R1.bin5.w_B0"] is not None and r["conditions.pass"] and r["L3.pass"]
    def skipped_empty(r):
        return r["cond.adw:4.pass"] is None and r["cond.amu:4.pass"] is None and r["R1.bin5.w_B0"] is None and r["conditions.pass"]
    write("one_seed_without_events_in_a_sparse_bin", truth, [odd_seed("empty"), R, [thin(R[0], 19)] + R[1:]], OK, "L4 candidate", skipped_sparse)
    write("one_seed_without_events_in_a_bin_with_one_percent", truth, [odd_seed("empty"), R, [thin(R[0], 20)] + R[1:]], OK, "L1", lacks)
    write("the_same_sparse_bin_without_standard", truth, [odd_seed("empty"), [thin(R[0], 19)] + R[1:], []], OK, "L4 candidate", skipped_sparse)
    write("the_same_bin_with_one_percent_without_standard", truth, [odd_seed("empty"), [thin(R[0], 20)] + R[1:], []], OK, "", lacks)
    empty5 = [thin(R[0], 0)] + R[1:]
    write("one_reference_file_without_events_in_a_bin", truth, [top, empty5, R], OK, "L2", lacks)
    write("one_reference_file_without_events_in_a_bin_and_no_standard", truth, [top, empty5, []], OK, "L4 candidate", skipped_empty)
    write("one_reference_file_with_few_events_in_a_bin", truth, [odd_seed("full"), [thin(R[0], 10)] + R[1:], R], OK, "L1", only_hard)

    def skipped(r):
        return r["cond.adw:0.pass"] is None and r["cond.amu:0.pass"] is None and r["conditions.pass"] and r["L3.pass"]
    write("bin_empty_in_one_reference_file", truth, [good, [up(R[0])] + R[1:], [up(R[0])] + R[1:]], OK, None, skipped)

    # ---- a strong submission that leaves bins nearly empty (eps >= 0.8 in every file)
    def strong(*parts):
        """parts: (bin, events, right minus wrong, wrong among y = 1 or None for half of the wrong ones). The other events are untagged. Both classes have equally many events in each bin."""
        x, left = np.zeros(N), [np.flatnonzero(truth[0] == c) for c in (1, 0)]
        for b, n, S, one in parts:
            wrong = (n - S) // 2
            one = wrong // 2 if one is None else one
            r = min(max(S / n, check.EDGES[b - 1]), .9999)
            for c, m, w in ((0, n - n // 2, one), (1, n // 2, wrong - one)):
                i, left[c] = left[c][:m], left[c][m:]
                x[i] = (2. * t1[i] - 1) * r * np.where(np.arange(m) < w, -1, 1)
        return x

    def passes(r):
        return r["conditions.pass"] and r["conditionsT.pass"] and all(r[f"cond{p}.{x}:4.pass"] is None for p in ("", "T") for x in ("adw", "amu"))

    def fails_in_bin_5(r):
        return r["L4.pass"] and all({k for k, v in r.items() if k.startswith(p) and v is False} >= {p + "adw:4.pass"} for p in ("cond.", "condT."))
    half = int(truth[0].sum())
    n7 = 2 * min(half, N - half) - 60
    write("perfect_tagger_with_empty_bins", truth, [[2. * t1 - 1] * 3, R, R], SAME, "L4 candidate", passes)
    write("strong_with_few_events_in_a_bin", truth, [[strong((6, n7, n7 - 40, None), (4, 18, 10, 4))] * 3, R, R], SAME, "L4 candidate", passes)
    write("strong_with_one_percent_in_a_bin", truth, [[strong((6, n7, n7 - 40, None), (4, 20, 12, 4))] * 3, R, R], SAME, "L1", fails_in_bin_5)
    a, b = strong((6, n7, n7 - 40, None)), strong((6, n7, n7 - 40, None), (4, 20, 14, None))
    write("strong_with_one_percent_in_one_file", truth, [[a, a, b], R, R], SAME, "L1", fails_in_bin_5)

    def at_strong(target, close, even=True):
        """A file with events in bins 7, 6, 4 and 3 and eps within close of target. Bin 5 is empty. even: no flavour difference outside bin 7."""
        sets = []
        for lo, hi, a, b, free in ((1300, 1600, .93, .99, True), (130, 260, .73, .87, not even)):
            n, S = np.meshgrid(np.arange(lo, hi), np.arange(hi))
            ok = (S > a * n) & (S < b * n) & ((n - S) % 2 == 0) & (free | (n % 2 == 0) & ((n - S) % 4 == 0))
            sets.append((n[ok], S[ok], S[ok] ** 2 / n[ok] / N))
        (n1, S1, v1), (n2, S2, v2) = sets
        order = np.argsort(v2)
        small = [[(n, S) for n in range(lo, hi, 2 if even else 1) for S in range(n % 2, n, 2) if a < S / n < b and not (even and (n - S) % 4)]
                 for lo, hi, a, b in ((60, 130, .46, .59), (40, 80, .26, .44))]
        for (n3, S3), (n4, S4) in itertools.product(*small):
            rest = target - (S3 ** 2 / n3 + S4 ** 2 / n4) / N - v1
            k = order[np.clip(np.searchsorted(v2, rest, sorter=order), 0, len(v2) - 1)]
            j = np.argmin(np.abs(v2[k] - rest))
            if abs(v2[k[j]] - rest[j]) < close:
                return strong((6, int(n1[j]), int(S1[j]), None), (5, int(n2[k[j]]), int(S2[k[j]]), None), (3, n3, S3, None), (2, n4, S4, None))
        raise AssertionError(target)
    for name, target, want, ok in (("just_above", .8001, "L4 candidate", passes), ("just_below", .7999, "L1", fails_in_bin_5)):
        write(f"strong_eps_{name}", truth, [[at_strong(target, 1e-6)] * 3, R, R], SAME, want, ok)
    write("strong_eps_inside_the_slack", truth, [[at_strong(.8 - 5e-10, 2e-10)] * 3, R, R], SAME, "L4 candidate", passes)
    write("undecided_strong_eps", truth, [[at_strong(.8 - 1e-9, 1.5e-11, False)] * 3, R, R], SAME, None, alone_near("strong submission"))

    # ---- warnings at their limits, equal files, refusals 3 and 7 to 10
    n = 200
    yy = np.arange(n) % 2
    t = 2 * yy - 1
    faint_one = np.zeros(n)
    faint_one[:100] = .5 * np.repeat([1, -1], [55, 45]) * t[:100]   # eps = 10^2/(100 200) = 0.005
    faint_two = np.zeros(n)
    faint_two[:150] = .5 * np.repeat([1, -1], [78, 72]) * t[:150]   # eps = 6^2/(150 200) = 0.0012
    half = np.where(np.arange(n) % 4 < 2, .3, -.4)                 # independent of y: the AUC is exactly 1/2
    zero_no_neg = np.where(yy == 1, .7, 0.)

    def codes(r):
        w = r["warnings"]
        return "S1:eps_low" not in w and r["S1.eps"] < .002 and "S2:auc_below_half" not in w and r["S2.auc"] == .5 and "S3:no_negative_qr" in w
    write("warnings_at_their_limits", [yy] + z(n), [[faint_two, half, zero_no_neg, faint_one], [], []], OK, "", codes)

    def pairs(r):
        return r["equal_runs"] == ["U2=U3", "U1=U4"] and no_check(r)
    twins = [six[0], six[1], six[1], six[0], six[4], six[5]]
    twins2 = six[:1] + six[:1] + six[2:]
    write("equal_single_networks", truth, [good, [E[0], E[0] + 1e-9, E[2]], T2, twins], two, "L2", pairs)

    def one_pair(r):
        return r["equal_runs"] == ["U1=U2"] and no_check(r)
    write("equal_single_networks_explained", truth, [good, ens(twins2), T2, twins2], two_same, "L2", one_pair)

    def refused(r):
        return r["status"] == "refused"
    a, b, c = fine
    tr = [np.arange(156) % 2] + z(156)
    above = a.copy()
    above[5] = np.nextafter(1, 2)
    three = {**pair, "single_seeds": [1, 2, 3]}
    write("refused_two_submission_files", tr, [[a, b], [], []], OK, None, refused)
    write("refused_qr_above_one", tr, [[above, b, c], [], []], OK, None, refused)
    write("refused_single_network_qr_above_one", tr, [[a, b, c], [.9 * a, .9 * b, .9 * c], [], [above, b, c]], three, None, refused)
    write("refused_single_network_constant", tr, [[a, b, c], [.9 * a, .9 * b, .9 * c], [], [a, b, np.full(156, .3)]], three, None, refused)

    for name, amount, want in (("condition_inside_the_slack", 5e-10, True), ("condition_beyond_the_slack", 5e-7, False), ("undecided", 1e-9 + 3e-12, None)):
        def ok(r, want=want, amount=amount):
            return r["status"] == "undecided" if want is None else r["cond.loss.pass"] is want and abs(r["cond.loss.d"] / amount - 1) < 1e-3
        ok.__name__ = name
        write(name, truth, [[raised(r0, amount)] * 3, [r0] * 3, []], SAME, None, ok)

    jobs = [j for j in CASES if not wanted or j[0] in wanted]
    wrong = []
    with multiprocessing.get_context("fork").Pool(3) as pool:
        for job, rep in zip(jobs, pool.imap(finish, jobs)):
            if not rep.pop("as expected") or job[5] and not PROOFS[job[5]](rep):
                wrong.append(job[0])
    if wrong:
        raise SystemExit(f"not the milestone or the property they were made for: {wrong}")
    print(len(jobs), "cases")
    if not wanted:
        tables()
        reruns()
        folders()


def tables():
    small = {**ONE, "training_events_per_seed": 999}
    big = {**ONE, "training_events_per_seed": 1001}

    def v(milestone, refcheck=True, **change):
        return {"change": change, "milestone": milestone, "refcheck": refcheck}
    out = [v("L3"), v("L3", submission=small), v("L2", submission=big), v("L3", reference=big), v("L2", reference=small),
           v("L2", refcheck=False, reference=None), v("L2", submission=None), v("L2", submission={"networks_per_seed": 1}),
           v("L2", submission={"training_events_per_seed": 1000}), v("L2", reference={"networks_per_seed": 1}),
           v("L2", refcheck=False, reference={"training_events_per_seed": 1000}),
           v("L2", submission={**ONE, "networks_per_seed": 4}), v("L2", refcheck=False, reference={**ONE, "networks_per_seed": 4}),
           v("L3", recipe_only=False), v("L2", recipe_only=True), v(None, outside_information=["x"])]
    for bad in (0, -1, 1.5, 1.0, True, "1", None):
        out += [v("L2", refcheck=False, submission={**ONE, "networks_per_seed": bad}, reference={**ONE, "networks_per_seed": bad}),
                v("L2", submission={**ONE, "training_events_per_seed": bad}, reference={**ONE, "training_events_per_seed": bad})]
    with open(os.path.join(HERE, "manifests.json"), "w") as f:
        json.dump({"case": "L3_just_above", "variants": out}, f, indent=1)

    with open(os.path.join(HERE, "strata.csv"), "w") as f:
        f.write(",".join([f"{p}{k}" for p in ("electronID", "muonID", "kaonID") for k in range(1, 11)] + ["scaled_count", "content", "tracks"]) + "\n")

        def line(values, scaled, content, k):
            f.write(",".join([float(a).hex() for a in values] + [float(scaled).hex(), str(content), str(0 if k <= 3 else 1 if k <= 6 else 2)]) + "\n")
        c = 0.9
        up = float(np.nextafter(c, 1))
        for (col, val, want) in ((0, c, 2), (0, up, 0), (9, up, 0), (10, c, 2), (19, up, 0), (20, c, 2), (20, up, 1), (29, up, 1),
                                 (0, float(np.float32(c)), 2), (20, float(np.float32(c)), 2), (0, math.nan, 2), (20, math.nan, 2)):
            for k in (1, 3, 4, 6, 7, 16):
                x = [0.0] * 30
                x[col] = val
                line(x, k / 6, want, k)
        x = [0.0] * 30
        x[5] = x[25] = 1.0
        line(x, 5 / 6, 0, 5)
        for k in range(1, 61):  # scaled counts stored as float32
            line([0.0] * 30, float(np.float32(k / 6)), 2, k)
    with open(os.path.join(HERE, "t_quantile.csv"), "w") as f:
        f.write("nu_hex,t_hex,nu,t\n")
        for nu in (1.0, 1.5, 2.0, 2.000001, 2.5, 3.0, 3.7, 4.0, 5.25, 7.4, 8.0, 12.0, 29.5, 100.0, 1234.5, 1e4, 1e5, 1e6):
            m = mp.mpf(nu)
            F = lambda t: 1 - mp.betainc(m / 2, mp.mpf(1) / 2, 0, m / (m + t * t), regularized=True) / 2 - mp.mpf("0.95")  # noqa: E731
            t = float(mp.findroot(F, (check.t95(nu) * 0.9999, check.t95(nu) * 1.0001), solver="anderson", tol=1e-50))
            f.write(f"{nu.hex()},{t.hex()},{nu!r},{t!r}\n")


ANSWERS = "1. One method.\n2. None needed.\n3. None.\n4. No forbidden shortcut was used.\n"


def reruns():
    """rerun.json: changes of single qr values in file S1 of a case, for the limits of SCORING.md section 11."""
    from run import read_case
    case = "L3_just_above"
    (y, _, _), groups, _ = read_case(os.path.join(HERE, "cases", case))
    q = groups[0][0]
    r, sg = np.abs(q), np.where(q < 0, -1., 1.)
    edges = np.array([0, *check.EDGES, 1])
    b = np.searchsorted(edges, r, side="right") - 1
    # events that can move by 0.021 towards 0 and stay in their bin
    free = np.flatnonzero(r - edges[b] > .021)
    out = []

    def add(name, rows, values, want):
        x = q.copy()
        x[rows] = values
        rms, top, eps, ok = oracle.rerun(y, q, x)
        assert ok is want, (name, rms, top, eps, ok)
        out.append({"name": name, "changes": [[int(i), float(x[i]).hex()] for i in rows], "pass": "undecided" if ok is None else ok,
                    **{k: float(v).hex() for k, v in (("rms", rms), ("max", top), ("eps_change", eps))}})

    def shift(rows, d):
        return q[rows] - sg[rows] * d
    add("no_change", [], [], True)
    for name, rms, want in (("just_inside", .0009995, True), ("just_outside", .0010005, False), ("inside_the_slack", .001 + 5e-10, True),
                            ("beyond_the_slack", .001 + 5e-9, False), ("undecided", .001 + 1e-9 + 3e-12, None)):
        add("rms_" + name, free[:20], shift(free[:20], rms * math.sqrt(N / 20)), want)
    for name, top, want in (("just_inside", .01999, True), ("just_outside", .02001, False), ("inside_the_slack", .02 + 5e-10, True),
                            ("beyond_the_slack", .02 + 5e-9, False), ("undecided", .02 + 1e-9 + 3e-12, None)):
        add("max_" + name, free[:1], shift(free[:1], top), want)
    up = free[q[free] < 0][:1]
    add("max_just_outside_upwards", up, q[up] + .02001, False)
    # eps: events less than 0.012 above an edge move below it, or the other way; the pairs whose change of eps is nearest to the limit
    zero = np.zeros(N, np.uint8)
    old = check.Run(q, y, zero, zero).value("eps")
    down = [(i, sg[i] * (edges[b[i]] - 1e-4)) for i in np.flatnonzero((b > 0) & (r - edges[b] < .012))]
    rise = [(i, sg[i] * (edges[b[i] + 1] + 1e-4)) for i in np.flatnonzero((b < 6) & (edges[b + 1] - r < .012))]
    moves = down + rise
    found = []
    for i in range(len(moves)):
        for j in range(i):
            if moves[i][0] != moves[j][0]:
                x = q.copy()
                for k, v in (moves[i], moves[j]):
                    x[k] = v
                found.append((check.Run(x, y, zero, zero).value("eps") / old - 1, i, j))
    for name, want, chosen in (("eps_up_just_inside", True, max(f for f in found if f[0] < .0005 - 1e-8)), ("eps_up_just_outside", False, min(f for f in found if f[0] > .0005 + 1e-8)),
                               ("eps_down_just_inside", True, min(f for f in found if f[0] > -.0005 + 1e-8)), ("eps_down_just_outside", False, max(f for f in found if f[0] < -.0005 - 1e-8))):
        pair = [moves[k] for k in chosen[1:]]
        add(name, [k for k, _ in pair], [v for _, v in pair], want)
    with open(os.path.join(HERE, "rerun.json"), "w") as f:
        json.dump({"case": case, "file": "S1", "variants": out}, f, indent=1)
    print(len(out), "reruns")


def folders():
    """Small submission folders for the rules about files. The expected status of each follows from the rule it breaks."""
    base = os.path.join(HERE, "folders")
    shutil.rmtree(base, ignore_errors=True)
    os.makedirs(base)
    g = np.random.default_rng(5)
    n = 40
    y = np.arange(n) % 2
    cols = {check.TRK.format(v, k): np.round(g.random(n), 3) for k in range(1, 11) for v in ("electronID", "muonID", "kaonID")}
    count = g.integers(1, 17, n) / 6
    for name, typ in (("truth.parquet", float), ("truth_float32.parquet", np.float32)):
        pq.write_table(pa.table({**{c: v.astype(typ) for c, v in cols.items()}, check.COUNT: count.astype(typ), "qrCombined": y.astype(np.int32)}), os.path.join(base, name))
    rows = np.arange(n)
    q = [np.where(g.random(n) < .8, 1, -1) * (2 * y - 1) * np.round(g.random(n) * .9 + .05, 3) for _ in range(6)]
    # the same number wrong in each file, so that no warning appears by chance
    for x in q:
        x[:] = np.abs(x) * (2 * y - 1)
        x[g.permutation(n)[:8]] *= -1
    expected = {}

    def folder(name, status="refused", warnings=None, truth="truth.parquet", files=None, change=None, statement=ANSWERS + "Signed: Test Person\n",
               raw=None, after=None, unlisted=(), edit=lambda x: x):
        """files: {name: table or bytes or None}, changes to the good folder. after: changes made after the hashes were written.
        unlisted: files left out of the list of hashes. edit: a change of the bytes of the manifest."""
        d = os.path.join(base, name)
        os.makedirs(d)

        def put(fname, t):
            p = os.path.join(d, fname)
            if t is None:
                os.remove(p)
            elif "/" in fname:
                os.makedirs(os.path.dirname(p))
                with open(p, "wb") as f:
                    f.write(t)
            elif isinstance(t, bytes):
                with open(p, "wb") as f:
                    f.write(t)
            else:
                pq.write_table(t, p)
        for k in range(3):
            put(f"predictions_seed{k + 1}.parquet", table(q[k]))
            put(f"reference_seed{k + 1}.parquet", table(q[k + 3]))
        for fname, t in (files or {}).items():
            put(fname, t)
        man = {"fit_files": [check.TRAIN], "choose_files": [check.VALIDATION], **OK}
        man["sha256"] = {f: check.sha256(os.path.join(d, f)) for f in sorted(os.listdir(d))
                         if any(re.fullmatch(form, f) for form in check.FORMS.values()) and f not in unlisted}
        man.update(change(man) if callable(change) else change or {})
        man = {k: v for k, v in man.items() if v != "DELETE"}
        put("manifest.json", raw if raw is not None else edit(json.dumps(man, indent=1).encode()))
        if statement is not None:
            put("statement.txt", statement if isinstance(statement, bytes) else statement.encode())
        for fname, t in (after or {}).items():
            put(fname, t)
        expected[name] = {"truth": truth, "status": status, **({"warnings": warnings or []} if status == "scored" else {})}

    def table(qr, row=rows, rt=pa.int64(), qt=pa.float64(), names=("row", "qr")):
        return pa.table({names[0]: pa.array(row, rt), names[1]: pa.array(qr, qt)})
    p1 = "predictions_seed1.parquet"
    folder("good", "scored")
    folder("good_with_float32_truth", "scored", truth="truth_float32.parquet")
    folder("good_rows_in_other_order", "scored", files={p1: table(q[0][::-1], rows[::-1])})
    folder("good_columns_in_other_order", "scored", files={p1: pa.table({"qr": q[0], "row": rows})})
    folder("good_with_byte_order_mark", "scored", raw=None, statement=b"\xef\xbb\xbf" + (ANSWERS + "Signed: Test Person\n").encode())
    folder("good_equal_runs_explained", "scored", files={p1: table(q[1])}, change={"equal_runs_explained": "deterministic method"})
    for name, qr, codes in (("sign_swapped", [-x for x in q[:3]], ["eps_low", "auc_below_half"]),
                            ("probability_instead_of_qr", [(1 + x) / 2 for x in q[:3]], ["no_negative_qr"]),
                            ("hard_labels", [np.sign(x) * .9 for x in q[:3]], ["two_values"])):
        files = {f"predictions_seed{k + 1}.parquet": table(x) for k, x in enumerate(qr)}
        folder("warning_" + name, "scored", files=files)
        rep = check.score_folder(os.path.join(base, "warning_" + name), os.path.join(base, "truth.parquet"))[1]
        for k in range(3):
            assert all(f"S{k + 1}:{c}" in rep["warnings"] for c in codes), (name, rep["warnings"])
        expected["warning_" + name]["warnings"] = rep["warnings"]
    folder("equal_runs", files={p1: table(q[1])})
    folder("equal_runs_blank_explanation", files={p1: table(q[1])}, change={"equal_runs_explained": "  "})
    folder("equal_runs_up_to_the_sign_of_zero", files={p1: table(np.where(rows == 3, 0., q[0])), "predictions_seed2.parquet": table(np.where(rows == 3, -0., q[0]))})
    folder("reference_equals_submission", files={"reference_seed2.parquet": table(q[0])}, change={"equal_runs_explained": "x"})
    folder("two_seeds", files={p1: None})
    folder("one_file_per_seed_misnamed", files={"predictions-seed4.parquet": table(q[0] * .9)})
    folder("reference_misnamed", files={"ref_seed4.parquet": table(q[0] * .9)})
    folder("seed_number_twice", files={"predictions_seed01.parquet": table(q[0] * .9)}, unlisted=["predictions_seed01.parquet"])
    folder("seed_number_twice_both_hashed", files={"predictions_seed01.parquet": table(q[0] * .9)})
    folder("name_in_capitals", files={"predictions_seed4.PARQUET": table(q[0] * .9)})
    folder("folder_with_the_name_of_a_file", files={"notes.parquet/readme.txt": b"not a prediction file\n"})
    folder("folder_instead_of_a_seed", files={"predictions_seed4.parquet/readme.txt": b"not a prediction file\n"}, unlisted=["predictions_seed4.parquet"])
    # in the order of the numbers the file with the warning is the third, in the order of the names the second
    folder("good_seed_10", "scored", files={"predictions_seed3.parquet": None, "predictions_seed10.parquet": table(np.abs(q[2]) * np.where(y == 1, 1, .5))})
    pair = {"submission": {**ONE, "networks_per_seed": 2}, "reference": {**ONE, "networks_per_seed": 2}}
    nets = {f"single_seed{k + 1}_net{m}.parquet": t for m, c in ((1, .95), (2, 1.05)) for k, t in enumerate([table(x * c) for x in q[3:]])}
    folder("good_with_single_networks", "scored", files=nets, change=pair)
    folder("single_network_without_hash", files=nets, change=pair, unlisted=["single_seed2_net1.parquet"])
    folder("single_network_unreadable", files={**nets, "single_seed2_net1.parquet": b"x"}, change=pair)
    folder("single_network_nan", files={**nets, "single_seed2_net1.parquet": table(np.where(rows == 7, math.nan, q[4]))}, change=pair)
    folder("equal_single_networks", "scored", files={**nets, "single_seed2_net1.parquet": nets["single_seed1_net1.parquet"]}, change=pair)   # no level above L2
    folder("not_parquet", files={p1: b"row,qr\n0,0.1\n"})
    folder("empty_file", files={p1: b""})
    folder("no_rows", files={p1: table([], [])})
    folder("extra_column", files={p1: pa.table({"row": rows, "qr": q[0], "p": q[0]})})
    folder("other_column_name", files={p1: table(q[0], names=("row", "q"))})
    folder("float32_qr", files={p1: table(q[0].astype(np.float32), qt=pa.float32())})
    folder("int32_row", files={p1: table(q[0], rows.astype(np.int32), rt=pa.int32())})
    folder("null_value", files={p1: table([None] + q[0][1:].tolist())})
    folder("missing_row", files={p1: table(q[0][:-1], rows[:-1])})
    folder("repeated_row", files={p1: table(np.append(q[0], .1), np.append(rows, 3))})
    folder("repeated_and_missing_row", files={p1: table(q[0], np.where(rows == 9, 8, rows))})
    folder("rows_from_one", files={p1: table(q[0], rows + 1)})
    folder("negative_row", files={p1: table(q[0], np.where(rows == 0, -1, rows))})
    for name, bad in (("nan", math.nan), ("infinite", math.inf), ("just_above_one", float(np.nextafter(1, 2))), ("below_minus_one", -1.5)):
        folder("qr_" + name, files={p1: table(np.where(rows == 7, bad, q[0]))})
    folder("qr_one_and_minus_one", "scored", files={p1: table(np.where(rows == 7, -1., np.where(rows == 8, 1., q[0])))})
    folder("constant", files={p1: table(np.full(n, .2))})
    folder("constant_zero_of_both_signs", files={p1: table(np.where(y == 1, 0., -0.))})
    folder("constant_reference", files={"reference_seed1.parquet": table(np.full(n, .2))})
    folder("changed_after_hashing", after={p1: table(q[0] * .5)})
    folder("hashes_missing", change={"sha256": "DELETE"})
    folder("one_hash_missing", change=lambda m: {"sha256": {k: v for k, v in m["sha256"].items() if k != p1}})
    folder("hash_of_absent_file", change=lambda m: {"sha256": {**m["sha256"], "predictions_seed9.parquet": "0" * 64}})
    folder("fit_on_validation", change={"fit_files": [check.TRAIN, check.VALIDATION]})
    folder("fit_files_empty", change={"fit_files": []})
    folder("fit_files_is_text", change={"fit_files": check.TRAIN})
    folder("choose_on_test", change={"choose_files": ["TFlaT_test_samples.parquet"]})
    folder("choose_files_missing", change={"choose_files": "DELETE"})
    folder("choose_files_empty", "scored", change={"choose_files": []})
    folder("outside_information_missing", change={"outside_information": "DELETE"})
    folder("outside_information_none_as_text", change={"outside_information": ["None"]})
    for name, x in (("na", "n/a"), ("nothing", "Nothing"), ("no", "NO"), ("blanks_and_none", " \tnone\u00a0"), ("blank", " \u2003 "), ("number", 5), ("null", None)):
        folder("outside_information_" + name, change={"outside_information": ["other events", x]})
    folder("outside_information_none_with_full_stop", "scored", change={"outside_information": ["none."]})   # accepted, and so no level
    folder("submission_and_reference_missing", "scored", change={"submission": "DELETE", "reference": "DELETE"})
    folder("submission_and_reference_not_objects", "scored", change={"submission": 4, "reference": ["x"]})
    folder("hash_in_capitals", change=lambda m: {"sha256": {k: v.upper() for k, v in m["sha256"].items()}})
    folder("equal_runs_unicode_blank_explanation", files={p1: table(q[1])}, change={"equal_runs_explained": "\u00a0\u2003"})
    folder("recipe_only_is_text", change={"recipe_only": "yes"})
    folder("manifest_not_json", raw=b'{"fit_files": [],}')
    folder("manifest_key_repeated", edit=lambda x: x.replace(b"{", b'{"recipe_only": true,', 1))
    folder("manifest_key_repeated_inside", edit=lambda x: x.replace(b'"networks_per_seed": 1', b'"networks_per_seed": 1, "networks_per_seed": 1', 1))
    folder("manifest_nan", change={"cost": {"latency_median_ms": math.nan}})
    folder("manifest_infinity", change={"cost": {"latency_median_ms": -math.inf}})
    folder("manifest_is_a_list", raw=b"[]")
    folder("manifest_utf16", raw="{}".encode("utf-16"))
    folder("no_manifest", after={"manifest.json": None})
    folder("no_statement", statement=None)
    folder("statement_only_signature", statement="Signed: Test Person\n")
    folder("statement_one_answer_missing", statement=ANSWERS.replace("3. None.", "3.") + "Signed: Test Person\n")
    folder("statement_unsigned", statement=ANSWERS + "Signed:  \n")
    folder("statement_template_name", statement=ANSWERS + "Signed: Your Name\n")
    folder("statement_placeholder", statement=ANSWERS + "Signed: <name>\n")
    folder("statement_name_as_name", statement=ANSWERS + "Signed: NAME\n")
    folder("statement_one_good_one_placeholder", statement=ANSWERS + "Signed: Test Person\nSigned: Your Name\n")
    folder("statement_u001c_before_signed", statement=ANSWERS + "\u001cSigned: Test Person\n")   # U+001C is not a blank, although Python's strip() removes it
    folder("statement_u200b_before_signed", statement=ANSWERS + "\u200bSigned: Test Person\n")   # nor is U+200B
    folder("statement_answer_is_a_unicode_blank", statement=ANSWERS.replace("3. None.", "3. \u00a0") + "Signed: Test Person\n")
    folder("statement_signature_after_line_separator", statement=ANSWERS + "Date: today\u2028Signed: Test Person\n")   # U+2028 does not end a line
    folder("good_two_signatures", "scored", statement=ANSWERS + "Signed: Test Person\nSigned: Other Person\nSigned:\n")
    folder("good_blanks_before_lines", "scored", statement="".join("\t\u00a0 " + x + "\n" for x in ANSWERS.split("\n") if x) + "  Signed: Test Person\n")
    folder("good_answers_without_space", "scored", statement=ANSWERS.replace(". ", ".", 1) + "Signed:Test Person\n")
    folder("good_carriage_returns", "scored", statement=(ANSWERS + "Signed: Test Person\n").replace("\n", "\r"))
    # reruns of a folder: (submission, rerun, result)
    near = {f"{g}_seed{k + 1}.parquet": table(x * (1 - 1e-4)) for g, d in (("predictions", 0), ("reference", 3)) for k, x in enumerate(q[d:d + 3])}
    folder("rerun_good", "scored", files=near)
    folder("rerun_other_row_order", "scored", files={p1: table(q[0][::-1], rows[::-1])})
    folder("rerun_reference_differs", "scored", files={"reference_seed2.parquet": table(q[4] - np.sign(q[4]) * .03 * (rows == np.argmax(np.abs(q[4]))))})
    folder("rerun_one_file_more", "scored", files={"predictions_seed4.parquet": table(q[0] * .99)})
    folder("rerun_other_declaration", "scored", change={"recipe_only": True})
    folder("rerun_single_network_differs", "scored", files={**nets, "single_seed2_net1.parquet": table(q[4] * .95 - np.sign(q[4]) * .03 * (rows == np.argmax(np.abs(q[4]))))}, change=pair)
    # four wrong events close to 1: their loss crosses the hard limit of the condition on the log loss, while eps stays the same
    strong = [np.where(rows < 4, 1 - 2 * y, 2 * y - 1) * (.9 + .001 * k + .0001 * rows) for k in range(3)]
    weak = [np.where(rows % 5 < 2, -1, 1) * (2 * y - 1) * (.9 + .002 * k + .0001 * rows) for k in range(3)]
    for name, x in (("level", .9999), ("rerun_level", .9999999)):
        folder(name, "scored", files={**{f"predictions_seed{k + 1}.parquet": table(np.where(rows < 4, x * np.sign(v), v)) for k, v in enumerate(strong)},
                                      **{f"reference_seed{k + 1}.parquet": table(v) for k, v in enumerate(weak)}})
    pairs = [["good", "good", "agrees"], ["good", "rerun_good", "agrees"], ["good", "rerun_other_row_order", "agrees"], ["good", "rerun_reference_differs", "differs"],
             ["good", "rerun_one_file_more", "refused"], ["rerun_one_file_more", "good", "refused"], ["good", "rerun_other_declaration", "refused"], ["good", "changed_after_hashing", "refused"],
             ["good_with_single_networks", "good_with_single_networks", "agrees"], ["good_with_single_networks", "rerun_single_network_differs", "differs"],
             ["level", "level", "agrees"], ["level", "rerun_level", "differs"], ["rerun_level", "level", "agrees"]]
    with open(os.path.join(base, "rerun.json"), "w") as f:
        json.dump(pairs, f, indent=1)
    truth = os.path.join(base, "truth.parquet")
    level = [check.score_folder(os.path.join(base, x), truth)[1] for x in ("level", "rerun_level")]
    print("levels", [x["milestone"] for x in level], [x["cond.loss.d"] for x in level], [x["cond.loss.hard"] for x in level])
    assert level[0]["milestone"] == "L4 candidate" and level[1]["milestone"] == "L1" and level[0]["score"] == level[1]["score"]
    good = check.score_folder(os.path.join(base, "good"), os.path.join(base, "truth.parquet"))[1]
    for name, x in expected.items():
        if x["status"] == "scored" and not name.startswith("warning_"):
            rep = check.score_folder(os.path.join(base, name), os.path.join(base, x["truth"]))[1]
            x["warnings"] = rep.get("warnings")
        if name in ("good_with_float32_truth", "good_rows_in_other_order", "good_columns_in_other_order", "good_with_byte_order_mark", "good_two_signatures", "good_blanks_before_lines", "good_answers_without_space", "good_carriage_returns"):
            assert rep == good, name
    with open(os.path.join(base, "expected.json"), "w") as f:
        json.dump(expected, f, indent=1)
    print(len(expected), "folders")


def runs(truth, qs):
    return [check.Run(q, *[np.asarray(t, np.uint8) for t in truth]) for q in qs]


_REF = {}


def check_g(truth, S, R):
    if "r" not in _REF:
        _REF["r"] = runs(truth, R)
    return check.Compare(runs(truth, S), _REF["r"], "eps").lower_bound()


def l2_margin(truth, S, R):
    d, s, t = check.Compare(runs(truth, S), runs(truth, R), "eps").at(0.0)
    return d + t * s


if __name__ == "__main__":
    main()
