"""Write vectors.json. Inputs are chosen here; expected values come from the reference implementation, which tests/ compares with an
independent slow implementation in fractions."""
import copy
import json
import os
import sys

import numpy as np

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path[:0] = [HERE, os.path.join(HERE, "..", "tests")]
import compute  # noqa: E402
import oracle  # noqa: E402
import scoring as S  # noqa: E402

cases = []
hx = lambda x: float(x).hex()
up = lambda x: float(np.nextafter(np.float32(x), np.float32(1e30)))
dn = lambda x: float(np.nextafter(np.float32(x), np.float32(-1e30)))


def add(kind, name, **inp):
    inp = json.loads(json.dumps(inp))
    cases.append({"kind": kind, "name": name, "input": inp, "expected": json.loads(json.dumps(compute.KINDS[kind](inp)))})


# scores
rng = np.random.default_rng(11)
P = [[0.5, 0.25, 0.125, 0.125], [1, 0, 0, 0], [0, 1, 0, 0], [0, 0, 1, 0], [0, 0, 0, 1], [0.0, 0.3, 0.3, 0.4], [1e-45, 1, 0, 0], [1 / 3, 1 / 3, 1 / 3, 0],
     [1.0, 1e-30, 1e-45, 1e-38], [0.99609375, 2.1457672e-06, 1.1920929e-07, 0.00390625]]
q = np.exp(3 * rng.normal(size=(200, 4)))
P += [[0, 0, 0, 0], [0.7, 0.3, 1e-9, 3.1e-10], [0.3, 0.7, 3.1e-10, 1e-9], [0.4, 0.33, 3.7e-9, 0.27], [2.3e-10, 0.6, 1.9e-9, 0.4]]
P += [[a, b, c * 10.0 ** -k, d * 10.0 ** -k] for k in (8, 9, 10) for a, b, c, d in rng.random((8, 4)).tolist()]        # the order of the additions matters
P += (q / q.sum(1, keepdims=True)).astype(np.float32).tolist()
P += (q[:20] / q[:20].sum(1, keepdims=True)).astype(np.float16).astype(float).tolist()
add("scores", "corner cases, random values and 16-bit values", p=[[hx(np.float32(x)) for x in r] for r in P])

one = lambda *v: [hx(np.float32(x)) for x in v]
for name, v in {"plain": (0.25, 0.25, 0.25, 0.25), "sum just below 1.01": (0.5, 0.25, 0.125, 0.1349), "sum above 1.01": (0.5, 0.25, 0.125, 0.1352),
                "sum just above 0.99": (0.5, 0.25, 0.125, 0.1151), "sum below 0.99": (0.5, 0.25, 0.125, 0.1149), "sum 1.01000005": (0.5, 0.25, 0.25, 0.01000005), "negative": (0.5, 0.5, 1e-3, -1e-6),
                "minus zero": (0.5, 0.5, 0.0, -0.0), "all zero": (0, 0, 0, 0), "one certain": (1, 0, 0, 0)}.items():
    add("probabilities", name, p=one(*v))
# one unit of binary64 beside the limit: here the order of the additions decides
found = {}
base = np.float32(1.01) if float(np.float32(1.01)) < 1.01 else np.nextafter(np.float32(1.01), np.float32(0))
rs = np.random.default_rng(3)
while len(found) < 2:
    c = np.float32((1.01 - float(base)) * (1 - 1e-7 * rs.random()))
    l = np.float32((1.01 - float(base) - float(c)) * rs.random())
    t = np.float32(2.0 ** -52 * 3 * rs.random())
    v = [float(x) for x in (base, c, l, t)]
    a, b = abs(((v[0] + v[1]) + v[2]) + v[3] - 1) > 0.01, abs((v[0] + v[1]) + (v[2] + v[3]) - 1) > 0.01
    if a != b:
        found.setdefault(a, v)
for a, v in sorted(found.items()):
    add("probabilities", f"order of the additions, {'above' if a else 'not above'} the limit", p=one(*v))
add("probabilities", "nan", p=["nan"] + one(0.5, 0.5, 0))
add("probabilities", "infinite", p=["inf"] + one(0.5, 0.5, 0))

# codes
for proc in S.PROCESSES:
    ds = {"ttbar": [410470, 410471, 601229, 601230, 601237, 601589], "Zprime": [800030, 426345]}.get(proc, [364703])
    edges = sorted({x for b in S.BINS if b[0] == proc for x in b[2:] if x}) + ([250000 + 750000 * k / 23 for k in range(24)] + [1000000 + 1500000 * k / 23 for k in range(24)]
                                                                              if proc == "Zprime" else [20000 + 10000 * k for k in range(24)] if proc == "ttbar" else [])
    j = [[hx(f(np.float32(e))), hx(0.7), d, 10 * (137 * i + d) + 9, i % 6] for d in ds for i, e in enumerate(edges) for f in (dn, float, up)]
    j += [[hx(300000.0), hx(e), ds[0], 9 + 10 * i, 1] for i, e in enumerate([0.0, dn(0.5), 0.5, up(0.5), dn(1.0), 1.0, dn(1.5), 1.5, dn(2.0), 2.0, dn(2.5), 2.5, up(2.5)])]
    j += [[hx(100000.0), hx(1.2), ds[0], n, 5] for n in (9, 19, 989, 999, 1009, 498660399, 4611686018427387909)]
    j += [[hx(100000.0), hx(1.2), ds[0], 9, f] for f in (-1, 6)]
    add("codes", proc, process=proc, jets=[[x[0], hx(np.float32(float.fromhex(x[1])))] + x[2:] for x in j])

# weights
add("weights", "cap, rounding down, empty bins", counts=[[2, 0, 10], [3, 0, 20], [4, 1, 70], [0, 0, 3], [0, 1, 1], [1, 0, 999], [1, 1, 1], [5, 2, 4], [2, 2, 0], [0, 114, 7]])
add("weights", "full-size counts", counts=[[f, k, int(n)] for f in range(6) for k, n in zip((0, 5, 50, 114), rng.integers(1, 10 ** 8, 4))])

# counting
B1 = lambda s, f, g, w=1.0: [hx(s), f, g, int(w * S.WONE)]
toy = [B1(s, 0, i) for i, s in enumerate((5, 4, 4, 3, 2))] + [B1(s, 1, 39) for s in (4, 3, 1, 1)] + [B1(s, 3, 99) for s in (3, 2, 1, 1, 0, 0, 0, 0)]
one = S.WONE
for name, t in {"both targets, light looser": (1, 1), "no background allowed": (0, 0), "every background jet allowed": (4, 8), "c binds": (0, 2), "light binds": (3, 0)}.items():
    add("counting", name, jets=toy, targets={"nat": list(t), "com": [x * one for x in t]}, percents=[1, 20, 21, 40, 60, 61, 77, 80, 81, 100])
add("counting", "infinite and zero scores", jets=[B1(np.inf, 0, 0), B1(np.inf, 1, 1), B1(0, 0, 2), B1(0, 1, 3), B1(1, 0, 4), B1(5e-324, 2, 5)],
    targets={"nat": [0, 0], "com": [one, one]}, percents=[33, 34, 77, 100])
s = np.round(rng.normal(size=600) ** 2, 2)
f = rng.integers(0, 6, 600)
jets = [B1(float(a + 0.5 * (b == 0)), int(b), int(g), float(w)) for a, b, g, w in zip(s, f, rng.integers(0, 100, 600), np.where((f == 2) | (f == 3) | (f == 4), 1.0, rng.random(600) * 3))]
add("counting", "600 jets with ties and weights", jets=jets, targets={"nat": [30, 60], "com": [40 * one, 55 * one + 7]}, percents=[50, 65, 70, 77, 85, 90])

add("quantiles", "table", nu=[hx(x) for x in (1, 1.5, 2, 2.3, 3, 4.75, 10, 33.3, 1000, 1e6, np.inf)], m=[1, 2, 21, 90, 100, 109, 110, 111])
lo = [hx(0.79 + 1e-4 * np.sin(k)) for k in range(100)]
for name, v, n in (("three seeds", [0.789, 0.79, 0.792], 3), ("five seeds", [0.789, 0.79, 0.792, 0.7905, 0.7912], 5), ("single training", [0.70, 0.701, 0.7015], 1), ("equal seeds", [0.79] * 3, 3), ("single training, equal small runs", [0.7, 0.7, 0.7], 1)):
    add("bounds", name, mean=hx(sum(v) / len(v) if n > 1 else 0.79), values=[hx(x) for x in v], leave_out=lo, n=n)

big = 10 ** 6
for name, sg, tn, gn in (("all good", [big] * 4, [20000] * 4, [30000] * 4), ("highest too small", [big] * 4, [20000, 20000, 20000, 9999], [30000] * 4),
                         ("lowest too small", [99999, big, big, big], [20000] * 4, [30000] * 4), ("GN3 decides", [big] * 3, [20000] * 3, [10000, 9999, 1]),
                         ("nothing works", [1, 2, 3], [20000] * 3, [20000] * 3), ("exact minimum", [100000, 100000], [10000, 10000], [10000, 10000]),
                         ("the last set is joined once", [10, 10, big, big, big], [4000, 4000, 9000, 20000, 20000], [20000, 20000, 1000, 10000, 20000]),
                         ("no join is needed twice", [1, 1, 100000, 100000], [1000, 1000, 10000, 10000], [20000] * 4), ("two sets are not enough", [99999, 1, 1], [5000] * 3, [5000] * 3),
                         ("chain", [big] * 5, [4000, 4000, 4000, 4000, 4000], [9000] * 5)):
    add("merging", name, signal=sg, tagged=[tn, gn])

add("merging", "given list of good sets, joined twice", bins=4, good_sets=[[3], [2], [0, 1, 2, 3]])
add("merging", "given list of good sets, joined once", bins=4, good_sets=[[3], [2], [0, 1, 2]])
add("merging", "given list of good sets, nothing left", bins=4, good_sets=[[3], [2]])

# calibration: expected values from the oracle with 40 digits
def cal(name, kind, n=80, seed=0, change=None):
    q = np.random.default_rng(seed)
    y, g = q.integers(0, 6, n), q.integers(0, 100, n)
    c = np.array([0, 1, 2, 2, 2, 3])[y]
    x = q.normal(size=(n, 4)) * {"steep": 0.01}.get(kind, 1)
    x[np.arange(n), c] += {"normal": 2, "against": -2, "steep": 0.03, "random": 0, "halves": np.where(g % 2, 2, -2)}.get(kind, 0)
    if change:
        change(x, y, g)
    p = np.exp(x)
    top = np.where(q.random(n) < 0.9, c, q.integers(0, 4, n))         # the class that a sharp tagger names
    hot = np.eye(4)[top]
    p = {"one-hot": hot, "two values": np.where(hot > 0, 0.71, 0.09), "nearly constant": np.array([0.31, 0.23, 0.27, 0.19]) + 1e-6 * p, "constant": 0 * p + [0.31, 0.23, 0.27, 0.19],
         "subnormal": hot + 1e-42, "sharp": x - x.max(1, keepdims=True), "separated half": np.where((g % 2 == 0)[:, None], np.eye(4)[c], hot)}.get(kind, p)
    p = np.exp(100 * p) if kind == "sharp" else p
    p = (p / p.sum(1, keepdims=True)).astype(np.float32)
    inp = {"jets": [[[hx(v) for v in a], int(b), int(k)] for a, b, k in zip(p, y, g)]}
    o = oracle.calibration([(a, int(b), int(k)) for a, b, k in zip(p, y, g)])
    if o:
        if min(o.pop("edge_before"), o.pop("edge_after")) <= 1e-6:                    # rounding could decide the bin of the ECE: leave it out
            assert kind in ("nearly constant", "constant")
            inp["ece"] = False
            del o["ece_before"], o["ece_after"]
        o = {k: hx(v) if k.startswith("ece") else [[hx(a) for a in t] for t in v] if k == "constants" else [hx(a) for a in v] for k, v in o.items()}
    cases.append({"kind": "calibration", "name": name, "input": inp, "expected": {"result": o}})


def drop(cls, half=None, one=False):
    def f(x, y, g):
        m = np.isin(y, cls) & ((g % 2 == half) if half is not None else True)
        if one:
            g[m] = g[m] % 2 + 40                                     # the class is left in one group of each half
        else:
            y[m] = 0
    return f


def rare(x, y, g):
    """tau only in group 40."""
    g[y == 5] = 40


cal("minimum inside", "normal")
cal("beta at 0.01 in both halves", "against")
cal("beta at 0.01, scores without information", "random", seed=1)
cal("beta at 100 in both halves", "steep")
cal("one-hot, 90% right", "one-hot")
cal("one-hot, 90% right, more jets", "one-hot", n=300, seed=3)
cal("two values only", "two values")
cal("nearly constant", "nearly constant")
cal("all jets equal", "constant")
cal("subnormal probabilities", "subnormal", n=200)
cal("very sharp", "sharp", n=200)
cal("half 0 separated perfectly", "separated half", n=200)
cal("beta at 0.01 in one half only", "halves")
cal("zero probabilities", "normal", seed=4, change=lambda x, y, g: x[::7].__setitem__((slice(None), 3), -1000))
cal("no tau in half 1", "normal", change=drop([5], 1))
cal("tau in one group only", "normal", change=rare)
cal("tau in one group of each half", "normal", seed=2, change=drop([5], None, True))

# verdicts
W = 10 ** 15
F3, F4 = 0.77 * 1.1 ** 0.25, 0.77 * 1.3 ** 0.25


def res(e, com=None, hi=None, k=20000, nll=1.0, wob=0, K=None, Z=None, nwob=0.0, W=W):
    """Z: E in Z1 natural, Z1 common, Z2 natural, Z2 common."""
    I = lambda x: x if isinstance(x, int) else int(round(x * W))
    r = lambda x: {"A": [I(x), I(x) + wob, I(x) - wob], "W": [W] * 3}
    com, hi = e if com is None else com, e if hi is None else hi
    k = k if isinstance(k, list) else [k] * 3
    Z = Z or [hi] * 4
    return {"E": {"M": {"nat": r(e), "com": r(com)}, "Z1": {"nat": r(Z[0]), "com": r(Z[1])}, "Z2": {"nat": r(Z[2]), "com": r(Z[3])}},
            "K": {"M:b70:c": k, "guard:qcd:9:b70:c": K or k}, "nll": [hx(nll), hx(nll + nwob), hx(nll - nwob)]}


REFS = {"TN25": res(0.77), "GN3": res(0.74, hi=0.785), "GN2": res(0.643)}
GUARDS = [{"id": "M:b70:c", "process": "ttbar", "better": "TN25"}, {"id": "guard:qcd:9:b70:c", "process": "qcd", "bins": [9], "percent": 70, "bg": "c", "better": "TN25"}]


def ver(name, seeds, small=(), networks=1, outside=False, record=None, reference=None, guards=None):
    add("verdict", name, reference=reference or REFS, guards=guards or GUARDS, seeds=list(seeds), small=list(small), networks=networks, outside=outside,
        record=None if record is None else hx(record))


from fractions import Fraction  # noqa: E402

import mpmath  # noqa: E402

mpmath.mp.dps = 50
c3 = int(mpmath.floor(mpmath.mpf(77) / 100 * mpmath.root(mpmath.mpf(11) / 10, 4) * W))         # largest integer below the limit
c4 = int(mpmath.floor(mpmath.mpf(77) / 100 * mpmath.root(mpmath.mpf(13) / 10, 4) * W))
h4 = int(mpmath.floor(mpmath.mpf(785) / 1000 * mpmath.root(mpmath.mpf(13) / 10, 4) * W))
for name, a in (("below L1", 643 * W // 1000 - 1), ("L1", 643 * W // 1000), ("below L2", 765 * W // 1000 - 1), ("L2", 765 * W // 1000), ("one unit below L3", c3), ("one unit above L3", c3 + 1)):
    ver(name, [res(a)] * 3)
V = 10 ** 18
FINE = {t: res(e, hi=h, W=V) for t, e, h in (("TN25", 0.77, 0.77), ("GN3", 0.74, 0.785), ("GN2", 0.643, 0.643))}          # W_b is the same for all taggers
fine = lambda a: res(a, com=a, hi=0.80, W=V)
v3 = int(mpmath.floor(mpmath.mpf(77) / 100 * mpmath.root(mpmath.mpf(11) / 10, 4) * V))
ver("below L3 by less than binary64 resolves", [fine(v3)] * 3, reference=FINE)
ver("above L3 by less than binary64 resolves", [fine(v3 + 1)] * 3, reference=FINE)
# a fraction whose distance to the limit lies between 1e-45 and 1e-20
x, h0, h1, k0, k1 = mpmath.mpf(77) / 100 * mpmath.root(mpmath.mpf(11) / 10, 4), 0, 1, 1, 0
y = x
while k1 < 10 ** 14:
    a = int(mpmath.floor(y))
    h0, h1, k0, k1 = h1, a * h1 + h0, k1, a * k1 + k0
    if mpmath.mpf(h1) / k1 < x:
        below = (h1, k1)
    y = 1 / (y - a)
assert mpmath.mpf(10) ** -45 < x - mpmath.mpf(below[0]) / below[1] < mpmath.mpf(10) ** -20
CF = {t: res(e, hi=h, W=below[1]) for t, e, h in (("TN25", 0.77, 0.77), ("GN3", 0.74, 0.785), ("GN2", 0.643, 0.643))}
ver("below L3 by less than 1e-20", [res(below[0], com=below[0], hi=0.80, W=below[1])] * 3, reference=CF)
ver("L4 needs the common spectrum in region M", [res(0.84, com=0.81)] * 3)
ver("L4 needs the natural spectrum in region M", [res(0.81, com=0.84)] * 3)
T4 = {"TN25": res(0.77, Z=[0.77, 0.77, 0.79, 0.77]), "GN3": res(0.74, Z=[0.75, 0.78, 0.70, 0.70]), "GN2": REFS["GN2"]}
L4 = [0.77 * 1.3 ** 0.25, 0.78 * 1.3 ** 0.25, 0.79 * 1.3 ** 0.25, 0.77 * 1.3 ** 0.25]                                      # the larger reference value differs by region
ver("L4 with all high-pT limits just reached", [res(0.84, Z=[x + 1e-6 for x in L4])] * 3, reference=T4)
for i, name in enumerate(("Z1 natural", "Z1 common", "Z2 natural", "Z2 common")):
    ver(f"L4 fails in {name} only", [res(0.84, Z=[x + (-1e-6 if i == k else 1e-6) for k, x in enumerate(L4)])] * 3, reference=T4)
ver("one unit below L4", [res(c4, hi=h4 + 1)] * 3)
ver("one unit above L4", [res(c4 + 1, hi=h4 + 1)] * 3)
ver("one unit below the high-pT limit", [res(0.84, hi=h4)] * 3)
ver("common spectrum decides", [res(0.80, com=0.788)] * 3)
ver("natural spectrum decides", [res(0.788, com=0.80)] * 3)
ver("L2 is a mean over seeds", [res(764 * W // 1000), res(765 * W // 1000), res(766 * W // 1000)])
ver("mean just below L2", [res(764 * W // 1000 - 1), res(765 * W // 1000), res(766 * W // 1000)])
ver("common spectrum below L2", [res(0.78, com=0.764)] * 3)
ver("seed spread, Student t", [res(x) for x in (0.7885, 0.7900, 0.7915)])
ver("seed spread small enough", [res(x) for x in (0.7898, 0.7900, 0.7902)])
ver("errors of the event groups", [res(0.7890, wob=W // 100000)] * 3)
ver("errors of the event groups and seeds", [res(x, wob=W // 100000) for x in (0.7899, 0.7900, 0.7901)])
ver("four seeds", [res(x, wob=W // 100000) for x in (0.7898, 0.7900, 0.7902, 0.7901)])
S3 = [res(x) for x in (0.700, 0.7003, 0.7005)]
ver("one run", [res(0.85)])
ver("two runs", [res(0.85)] * 2)
ver("one run and two small runs", [res(0.85)], S3[:2])
ver("single training", [res(0.7900)], S3)
ver("single training, too wide", [res(0.7893)], S3)
ver("single training, equal small runs", [res(0.7886, wob=W // 100000)], [res(0.70)] * 3)
ver("small runs count with region M only", [res(0.85, hi=0.95)], [res(x, hi=h) for x, h in ((0.700, 0.5), (0.7003, 0.6), (0.7005, 0.7))])
ver("two runs and three small runs", [res(0.7898), res(0.7902)], S3)
ver("single training, L4", [res(0.85)], S3)
for name, k in (("guard exactly 0.95", 20000), ("guard below 0.95", 20001), ("guard exactly 0.90", 21111), ("guard below 0.90", 21112), ("no tagged background", 0)):
    ref = copy.deepcopy(REFS)
    for t in ref.values():
        t["K"] = {i: [19000] * 3 for i in t["K"]}
    ver(name, [res(0.80, k=k)] * 3, reference=ref)
ref = copy.deepcopy(REFS)
ref["GN3"]["K"]["guard:qcd:9:b70:c"] = [18000] * 3
G2 = copy.deepcopy(GUARDS)
G2[1]["better"] = "GN3"
ver("GN3 is the reference", [res(0.80, k=20000)] * 3, reference=ref, guards=G2)
ref = copy.deepcopy(REFS)
ref["TN25"]["K"]["M:b70:c"] = [2 * 10 ** 7, 2 * 10 ** 7 + 2000, 2 * 10 ** 7 - 2000]
z = S.z_bonferroni(3)
sig = S.jackknife(compute.rows([1.0, 1.0001, 0.9999]))
lim = 2 * 10 ** 7 * (1 + z * sig) / 0.95
for name, k in (("noise margin of a guard, inside", int(lim) - 1), ("noise margin of a guard, outside", int(lim) + 2)):
    r = res(0.80)
    r["K"]["M:b70:c"] = [k] * 3
    ver(name, [r] * 3, reference=ref)
ver("guard: scatter of the runs does not widen the margin", [res(0.80, k=round(20000 / x)) for x in (0.92, 0.935, 0.95)])
ver("guard: scatter of small runs is not used", [res(0.80, k=21515)], [res(x, k=k) for x, k in ((0.7, 10000), (0.7003, 20000), (0.7005, 40000))])
ver("guard: scatter of two runs is not used", [res(0.80, k=k) for k in (20000, 22300)])
ver("guard: the ratio of the means decides, not the mean of the ratios", [res(0.80, k=k) for k in (10000, 25000, 30000)])                  # 0.923; mean of ratios 1.156
ver("guard: ratio of the means, one run far better", [res(0.80, k=k) for k in (2000, 200000, 200000)])
ref = copy.deepcopy(REFS)
for t in ref.values():
    t["K"] = {i: [1] * 3 for i in t["K"]}
ver("guard: no tagged jet counts as one", [res(0.80, k=0)] * 3, reference=ref)
ref = copy.deepcopy(REFS)
ref["GN3"]["K"] = {i: [17000] * 3 for i in ref["GN3"]["K"]}
G3 = copy.deepcopy(GUARDS)
for g in G3:
    g["better"] = "GN3"
ver("guard: L2 compares with TN25 even if GN3 is better", [res(0.80, k=21000)] * 3, reference=ref, guards=G3)
ver("calibration at the limit", [res(0.80, nll=1.0199999)] * 3)
ver("calibration above the limit", [res(0.80, nll=1.0200001)] * 3)
for name, x in (("1.02 + 5e-11", 1.02 + 5e-11), ("1.02 + 5e-10", 1.02 + 5e-10)):
    ver(f"calibration at {name}", [res(0.80, nll=x)] * 3)
ver("calibration: error of the event groups", [res(0.80, nll=1.025, nwob=0.001)] * 3)
for d in (5e-11, 5e-10):
    ver(f"calibration mean at 1.04 + {d}", [res(0.80, nll=1.04 + d, nwob=0.01)] * 3)
ver("calibration: scatter of the runs does not widen the margin", [res(0.80, nll=x) for x in (0.90, 1.03, 1.16)])
ver("calibration: small runs are not used", [res(0.80, nll=1.03)], [res(x, nll=y) for x, y in ((0.7, 0.8), (0.7003, 1.0), (0.7005, 1.2))])
ver("ensemble", [res(0.85)] * 3, networks=2)
ver("outside material", [res(0.85)] * 3, outside=True)
ver("record", [res(0.80)] * 3, record=0.7999)
ver("record not improved", [res(0.80)] * 3, record=0.8001)
ver("no record below L3", [res(0.78)] * 3)
r = res(0.85)
r["E"]["Z2"] = {"nat": None, "com": None}
ver("a high-pT region is empty", [r] * 3)

# guards: the mean itself has a limit
wide = lambda *x: [res(0.80, k=round(20000 / r)) for r in x]
ver("wide scatter does not help a guard, L3", wide(0.75, 0.88, 1.01))                                  # mean 0.88: fails 0.90, passes 0.85
ver("wide scatter does not help a guard, L2", wide(0.60, 0.80, 1.00))
for name, k in (("mean ratio exactly 0.85", 20000), ("mean ratio just below 0.85", 20001)):
    ref = copy.deepcopy(REFS)
    for t in ref.values():
        t["K"] = {i: [17000, 17000 * 9 // 10, 17000 * 11 // 10] for i in t["K"]}                         # large jackknife error
    ver(name, [res(0.80, k=k)] * 3, reference=ref)
ver("record between the lower bound and the mean", [res(x) for x in (0.7898, 0.7900, 0.7902)], record=0.7899)
ver("record equal to the lower bound", [res(0.75 + 0.0625)] * 3, record=0.8125)
ver("record just below the lower bound", [res(0.75 + 0.0625)] * 3, record=float(np.nextafter(0.8125, 0)))
ver("record just above the lower bound", [res(0.75 + 0.0625)] * 3, record=float(np.nextafter(0.8125, 1)))
for name, a, b in (("natural", 0.79, 0.80), ("common", 0.80, 0.79)):
    ver(f"record between the two bounds, {name} below", [res(a, com=b)] * 3, record=0.795)
ver("small runs: the common spectrum has its own spread", [res(0.80)], [res(0.70, com=x) for x in (0.66, 0.67, 0.68)])
ver("small runs: the natural spectrum has its own spread", [res(0.80)], [res(x, com=0.70) for x in (0.66, 0.67, 0.68)])
ref = copy.deepcopy(REFS)
for t in ref.values():
    t["K"] = {i: [1] * 3 for i in t["K"]}
ver("guard: each run without a tagged jet counts as one", [res(0.80, k=k) for k in (0, 0, 3)], reference=ref)                          # 3/5; 3/3 if only the sum had the floor
ver("record with outside material", [res(0.80)] * 3, record=0.77, outside=True)

# manifests
good = json.load(open(os.path.join(HERE, "..", "example", "manifest.json")))
good["files"] = {"seed_1/a.h5": "0123456789abcdef" * 4}
good["statement"]["signed_by"] = "A. Person"


def man(name, fn, sample=False):
    m = copy.deepcopy(good)
    fn(m)
    add("manifest", name, manifest=m, sample=sample)


man("good", lambda m: None)
add("manifest", "a list", manifest=[good], sample=False)
for k in ("files", "training_files", "training_residues", "input_fields", "test_evaluations", "outside_material", "networks", "statement"):
    man(f"without {k}", lambda m: m.pop(k))
    man(f"{k} is null", lambda m: m.update({k: None}))
for k in ("files", "input_fields", "statement"):
    man(f"{k} is empty", lambda m: m.update({k: {}}))
for k in ("training_files", "training_residues"):
    man(f"{k} is an empty list", lambda m: m.update({k: []}))
man("input fields all empty", lambda m: m.update(input_fields={"jets": []}))
man("input fields are text", lambda m: m.update(input_fields={"jets": "pt_btagJes"}))
man("training files are text", lambda m: m.update(training_files="train_0.h5"))
man("training file is a number", lambda m: m.update(training_files=[1]))
man("training file is blank", lambda m: m["training_files"].append(" "))
for k in good["statement"]:
    man(f"statement without {k}", lambda m: m["statement"].pop(k))
for t in ("", " \t\r\n\v\f", " TODO ", "todo: later", "Fill in", "<name>", "by <Your Name>", "N/A", "tbd", "tba", "fixme", "xxx", "?", "-", "--", "...", "n/a", "na",
          "placeholder", "text", "name", "date", "your name", "yyyy-mm-dd"):
    man(f"template text {t!r}", lambda m: m["statement"].update(signed_by=t))
for k in ("tried", "outside_material", "artefact_checks"):
    man(f"template text in {k}", lambda m: m["statement"].update({k: "<text to fill in>"}))
man("less-than signs are not template text", lambda m: m["statement"].update(tried="cuts with pt < 250 and eta > 1; no todo left"))
man("none is an answer", lambda m: m["statement"].update(outside_material="none"))
man("only a no-break space is not blank", lambda m: m["statement"].update(tried="\u00a0"))
man("letters outside a to z keep their case", lambda m: m["statement"].update(tried="<\u00c9tude>"))
man("the Kelvin sign is not the letter K", lambda m: m["statement"].update(tried="<\u212aey>"))
for t in ("2026-99-99", "2026-02-29", "2026-1-01", "2026-12-2x", " 2026-12-23", "\u0662026-12-23", "0000-01-01"):
    man(f"date {t!r}", lambda m: m["statement"].update(date=t))
man("date in a leap year", lambda m: m["statement"].update(date="2028-02-29"))
man("1900 was no leap year", lambda m: m["statement"].update(date="1900-02-29"))
man("2000 was a leap year", lambda m: m["statement"].update(date="2000-02-29"))
man("date in another form", lambda m: m["statement"].update(date="23.12.2026"))
man("date", lambda m: m["statement"].update(date="2026-12-23"))
man("statement of the example", lambda m: m["statement"].update(signed_by="Package Example"))
man("statement of the example with white space", lambda m: m["statement"].update(signed_by=" package example\n"))
man("statement of the example on the sample", lambda m: m["statement"].update(signed_by="package example"), sample=True)
man("test file", lambda m: m["training_files"].append("test/qcd/pp_output_test_qcd_1.h5"))
man("test directory", lambda m: m["training_files"].append("data/TEST/a.h5"))
for t in ("pp_output_test_x.h5", "test/a.h5", "C:\\data\\test\\a.h5", "ttbar_0.h5", "test_Zprime_5", "D:\\x\\VHbb_1.hdf5"):
    man(f"test file {t}", lambda m: m["training_files"].append(t))
man("a number after another word", lambda m: m["training_files"].append("my_ttbar_0.h5"))
for t in ("ttbar_", "ttbar_0a.h5", "myttbar_0.h5"):
    man(f"not a test file: {t}", lambda m: m["training_files"].append(t))
man("order: rule 3 before rule 4", lambda m: m.update(training_files=["test/ttbar/pp_output_test_ttbar_0.h5", " "]))
man("order: rule 9 before rule 10", lambda m: m["statement"].update(signed_by="package example", date="2026-02-30"))
man("all allowed input fields", lambda m: m.update(input_fields=json.load(open(os.path.join(HERE, "..", "whitelist.json")))))
man("training file is template text", lambda m: m["training_files"].append("<file>"))
man("a name that ends in test", lambda m: m["training_files"].append("latest/a.h5"))
man("older data by file name", lambda m: m["training_files"].append("mc-flavtag-ttbar-small.h5"))
man("older data by tune", lambda m: m["training_files"].append("x.QG8W.to8p.h5"))
for t in ("JetSet v1", "jetset1", "jetset-v1.h5"):
    man(f"older data by name {t}", lambda m: m["training_files"].append(t))
man("jetset1a is another name", lambda m: m["training_files"].append("jetset1a.h5"))
man("jetset v10 is another name", lambda m: m["training_files"].append("jetset-v10.h5"))
man("residue 9", lambda m: m["training_residues"].append(9))
man("residue 8 is a warning only", lambda m: m["training_residues"].append(8))
man("residue out of range", lambda m: m["training_residues"].append(10))
man("residue is true", lambda m: m["training_residues"].append(True))
man("forbidden field", lambda m: m["input_fields"]["jets"].append("eventNumber"))
man("forbidden object", lambda m: m["input_fields"].update(truth_hadrons=["pt"]))
man("forbidden object without fields", lambda m: m["input_fields"].update(truth_hadrons=[]))
man("input field is a number", lambda m: m["input_fields"]["jets"].append(1))
man("tagger output", lambda m: m["input_fields"]["tracks"].append("GN2v01_trackOrigin"))
man("negative count", lambda m: m.update(test_evaluations=-1))
man("zero count", lambda m: m.update(test_evaluations=0))
man("count is text", lambda m: m.update(test_evaluations="1"))
man("count is true", lambda m: m.update(test_evaluations=True))
man("no networks", lambda m: m.update(networks=0))
man("networks is not an integer", lambda m: m.update(networks=1.5))
man("outside material declared", lambda m: m.update(outside_material=["GN3 scores as training target"]))
man("outside material is template text", lambda m: m.update(outside_material=["TBD"]))
man("outside material is a number", lambda m: m.update(outside_material=[3]))
man("outside material blank", lambda m: m.update(outside_material=[""]))
man("shortcut used", lambda m: m["statement"].update(no_forbidden_shortcut=False))
man("shortcut answer is text", lambda m: m["statement"].update(no_forbidden_shortcut="true"))
man("explanation of equal runs", lambda m: m.update(equal_runs_explained="deterministic training"))
man("explanation is template text", lambda m: m.update(equal_runs_explained="todo"))
man("explanation is a number", lambda m: m.update(equal_runs_explained=1))
man("blank explanation of equal runs", lambda m: m.update(equal_runs_explained=" "))
for name, h in (("short", "ab"), ("upper-case", "ABCDEF0123456789" * 4), ("null", None)):
    man(f"{name} SHA-256", lambda m: m["files"].update({"seed_1/a.h5": h}))

# submission directories
TF = [["test/ttbar/pp_output_test_ttbar_0.h5", "ttbar", 3], ["test/qcd/pp_output_test_qcd_0.h5", "qcd", 2]]
TT, QC = "pp_output_test_ttbar_0.h5", "pp_output_test_qcd_0.h5"
NAMES = ("p_b", "p_c", "p_light", "p_tau")


def pred(n, x):
    b = [0.5 + 0.0625 * i + 0.001953125 * x for i in range(n)]
    return {"p_b": ["<f4", [hx(v) for v in b]], "p_c": ["<f4", [hx(0.75 - v) for v in b]], "p_light": ["<f4", [hx(0.125)] * n], "p_tau": ["<f4", [hx(0.125)] * n]}


def subm(name, fn=lambda t, c: None, sample=False):
    tree = {f"seed_{k}/{f}": pred(n, k + 10 * (n == 2)) for k in (1, 2, 3) for f, n in ((TT, 3), (QC, 2))}
    tree["model/model.py"] = "weights"
    m = {k: v for k, v in good.items() if k != "files"}
    c = {"test_files": TF, "tree": tree, "halve": [], "manifest": copy.deepcopy(m), "change_files": {}}
    fn(tree, c)
    add("submission", name, **c)


def put(path, v):
    return lambda t, c: t.__setitem__(path, v)


def edit(fn, path=f"seed_2/{TT}"):
    return lambda t, c: fn(t[path])


def setp(k, i, v):
    return edit(lambda x: x[k][1].__setitem__(i, v))


def equal(t, c):
    t[f"seed_3/{TT}"] = copy.deepcopy(t[f"seed_1/{TT}"])


def explained(t, c):
    equal(t, c)
    c["manifest"]["equal_runs_explained"] = "deterministic training"


def smalls(only_ttbar=True, same=False):
    def fn(t, c):
        for k in (1, 2, 3):
            t[f"small_{k}/{TT}"] = pred(3, 0 if same else 3 + k)
    return fn


subm("good")
subm("good with small runs", smalls())
subm("equal small runs", smalls(same=True))
subm("small run without its ttbar file", put(f"small_1/{QC}", pred(2, 30)))
subm("no manifest", lambda t, c: c.update(manifest=None))
subm("manifest is not JSON", lambda t, c: c.update(manifest="{"))
subm("manifest is a directory", put("manifest.json", "directory"))
subm("manifest with NaN", lambda t, c: c.update(manifest=json.dumps({**c["manifest"], "files": {"x": "0" * 64}, "cost": float("nan")})))
subm("manifest with a byte-order mark", lambda t, c: c.update(manifest="\ufeff{}"))
subm("byte-order mark before a complete manifest", lambda t, c: c.update(manifest="\ufeff" + json.dumps(good)))
subm("manifest is a link", lambda t, c: (t.update({"model/m.json": json.dumps(good), "manifest.json": "link:model/m.json"}), c.update(manifest=None)))
subm("order: section 11 before the directory", lambda t, c: (t.update({"report.txt": "x"}), c["manifest"].update(networks=0)))
subm("order: rule 3 before rule 4", lambda t, c: (t.pop(f"seed_2/{QC}"), c["change_files"].update({"model/model.py": None})))
subm("order: rule 4 before rule 5", lambda t, c: c["change_files"].update({f"seed_1/{QC}": "0" * 64, "model/model.py": None}))
subm("empty seed directory", put("seed_4", "directory"))
subm("empty small directory", put("small_1", "directory"))
subm("wrong Fletcher-32 checksum", edit(lambda x: x["p_c"].append("badsum")))
subm("no seed directory", lambda t, c: [t.pop(k) for k in list(t) if k.startswith("seed")])
subm("one seed", lambda t, c: [t.pop(k) for k in list(t) if k.startswith(("seed_2", "seed_3"))])
subm("file missing", lambda t, c: t.pop(f"seed_2/{QC}"))
subm("unknown prediction file", put("seed_2/other.h5", pred(3, 9)))
subm("unknown file of another type", put("seed_2/notes.txt", "x"))
subm("unknown file at the top", put("report.json", "{}"))
subm("misnamed seed directory", lambda t, c: t.update({f"seed4/{TT}": pred(3, 4), f"seed4/{QC}": pred(2, 14)}))
subm("seed directory with a leading zero", lambda t, c: t.update({f"seed_04/{TT}": pred(3, 4), f"seed_04/{QC}": pred(2, 14)}))
subm("seed_0", lambda t, c: t.update({f"seed_0/{TT}": pred(3, 4), f"seed_0/{QC}": pred(2, 14)}))
subm("hidden file at the top", put(".DS_Store", "x"))
subm("hidden file in a run", put("seed_1/.DS_Store", "x"))
subm("hidden file in the model", put("model/.hidden", "x"))
subm("empty directory in the model", put("model/empty", "directory"))
subm("link in the model", put("model/link.py", "link:model/model.py"))
subm("a run is a link", put("seed_4", "link:seed_1"))
subm("a prediction file is a link", put(f"seed_2/{QC}", f"link:seed_1/{QC}"))
subm("empty unknown directory", put("extra", "directory"))
subm("seed is a file", put("seed_4", "x"))
subm("directory instead of a file", lambda t, c: t.update({f"seed_2/{TT}": "directory"}))
subm("directory inside a seed", put("seed_2/more", "directory"))
subm("model with directories", put("model/a/b.txt", "x"))
subm("no model directory", lambda t, c: t.pop("model/model.py"))
subm("file not listed in the manifest", lambda t, c: c["change_files"].update({f"seed_1/{QC}": None}))
subm("model file not listed in the manifest", lambda t, c: c["change_files"].update({"model/model.py": None}))
subm("listed file does not exist", lambda t, c: c["change_files"].update({"model/weights.bin": "0" * 64}))
subm("wrong SHA-256", lambda t, c: c["change_files"].update({f"seed_1/{QC}": "0" * 64}))
subm("half a file, with its own SHA-256", lambda t, c: c["halve"].append(f"seed_1/{QC}"))
subm("not HDF5", put(f"seed_1/{QC}", "text"))
subm("array missing", edit(lambda x: x.pop("p_tau")))
subm("array too many", edit(lambda x: x.update(extra=x["p_b"])))
subm("array with another name", edit(lambda x: x.update(pb=x.pop("p_b"))))
subm("binary64", edit(lambda x: x["p_c"].__setitem__(0, "<f8")))
subm("compressed with gzip, shuffle and Fletcher-32", edit(lambda x: [v.append("gzip") for v in x.values()]))
subm("compressed with another filter", edit(lambda x: [v.append("lzf") for v in x.values()]))
subm("big-endian", edit(lambda x: x["p_c"].__setitem__(0, ">f4")))
subm("row missing", edit(lambda x: [v[1].pop() for v in x.values()]))
subm("row too many", edit(lambda x: [v[1].append(v[1][0]) for v in x.values()]))
subm("NaN", setp("p_b", 2, "nan"))
subm("infinite", setp("p_b", 2, "inf"))
subm("negative", setp("p_tau", 2, hx(-0.001953125)))
subm("sum", setp("p_tau", 2, hx(0.25)))
subm("all scores equal in one run", lambda t, c: [t.update({f"seed_1/{f}": {k: ["<f4", [hx(0.25)] * n] for k in NAMES}}) for f, n in ((TT, 3), (QC, 2))])
subm("equal file in two seeds", equal)
subm("equal file in two seeds, explained", explained)
subm("only p_b equal", lambda t, c: (equal(t, c), t[f"seed_3/{TT}"]["p_c"][1].__setitem__(0, hx(up(float.fromhex(t[f"seed_3/{TT}"]["p_c"][1][0]))))))
subm("equal values up to one bit", lambda t, c: (equal(t, c), t[f"seed_3/{TT}"]["p_b"][1].__setitem__(0, hx(up(float.fromhex(t[f"seed_3/{TT}"]["p_b"][1][0]))))))
subm("seed equal to a small run", lambda t, c: t.update({f"small_1/{TT}": copy.deepcopy(t[f"seed_1/{TT}"])}))

# end to end
import synth  # noqa: E402

rng = np.random.default_rng(5)
J = {}
for p, n in (("ttbar", 900), ("Zprime", 500), ("VHbb", 120)):
    y = rng.integers(0, 6, n)
    lo, hi = {"ttbar": (18, 255), "Zprime": (230, 2600), "VHbb": (20, 500)}[p]
    pt = np.round(lo + (hi - lo) * rng.random(n) ** (1 + 0.2 * y), 1) * 1000
    ds = rng.choice(synth.DSID[p], n)
    q = [synth.probs(rng, y, s) for s in (2.5, 2.3)]
    for a in q:                                                     # some probabilities are exactly zero, as in the released scores
        z = np.arange(n) % 7 == 3
        a[z, 1] += a[z, 3]
        a[z, 3] = 0
    J[p] = [[hx(np.float32(pt[i])), hx(np.float32(round(2.6 * rng.random(), 2))), int(ds[i]), int(10 * rng.integers(0, 10 ** 8) + 9), int(y[i]),
             [[hx(v) for v in a[i]] for a in q]] for i in range(n)]
add("dataset", "1520 jets of three processes", jets=J)

# all b-jets of run code 1 are in one event group, and Z2 has no b-jet
K = {"ttbar": copy.deepcopy(J["ttbar"][:400]), "Zprime": [j for j in copy.deepcopy(J["Zprime"][:120]) if j[4] or float.fromhex(j[0]) < 1e6]}
for j in K["ttbar"]:
    if j[2] in (410470, 410471) and j[4] == 0:
        j[3] = 7079
add("dataset", "run 2 b-jets in one event group, no b-jet in Z2", jets=K)

json.dump({"task": "jetset2-heavy-flavour", "version": S.VERSION, "cases": cases}, open(os.path.join(HERE, "vectors.json"), "w"), indent=None, separators=(",", ":"))
print(len(cases), "cases")
