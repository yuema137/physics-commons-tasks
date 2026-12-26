import json
import math
import os
import shutil
import subprocess
import sys
from fractions import Fraction

import h5py
import numpy as np
import pytest

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path[:0] = [HERE, os.path.dirname(HERE), os.path.join(os.path.dirname(HERE), "conformance")]
import check  # noqa: E402
import evaluate as E  # noqa: E402
import make_manifest  # noqa: E402
import oracle  # noqa: E402
import reference as REF  # noqa: E402
import remote  # noqa: E402
import scoring as S  # noqa: E402
import split_check  # noqa: E402
import synth  # noqa: E402


class A:
    max_blocks = None
    scratch = None

    def __init__(self, **k):
        self.__dict__.update(k)


@pytest.fixture(scope="session")
def small():
    """Minimum counts of the guards, lowered for small samples."""
    old = S.MIN_SIG, S.MIN_BG
    S.MIN_SIG, S.MIN_BG = 60, 12
    yield
    S.MIN_SIG, S.MIN_BG = old


@pytest.fixture(scope="session")
def world(tmp_path_factory, small):
    """Synthetic files, reference values and a valid submission made from the reference tagger's own scores."""
    root = str(tmp_path_factory.mktemp("world"))
    synth.make(root)
    work = os.path.join(root, "work")
    REF.scan(A(index=os.path.join(root, "files.json"), source=root, work=work))
    REF.finish(A(work=work))
    for t in REF.TAGGERS:
        for k in (1, 2, 3):
            REF.export(A(work=work, tagger=t, out=os.path.join(root, "sub_" + t, f"seed_{k}")))
        shutil.copy(os.path.join(HERE, "..", "example", "manifest-selftest.json"), os.path.join(root, "sub_" + t, "manifest.json"))
        make_manifest.write(os.path.join(root, "sub_" + t))
    return root, work


def last_line(capsys, args):
    code = check.main(args)
    return code, json.loads(capsys.readouterr().out.strip().split("\n")[-1])


# ------------------------------------------------ per-jet quantities

def test_scores_zero_and_infinite():
    p = np.array([[0.5, 0.25, 0.125, 0.125], [1, 0, 0, 0], [0, 1, 0, 0], [0, 0, 0, 1]], np.float32)
    assert S.score_b(p).tolist() == [0.5 / 1.5, math.inf, 0.0, 0.0]
    assert S.score_c(p).tolist() == [0.25 / 23.75, 0.0, math.inf, 0.0]
    assert S.bits([-0.0])[0] == S.bits([0.0])[0] == 0
    b = S.bits([0, 5e-324, 1, np.nextafter(1, 2), 1e300, math.inf])
    assert (np.diff(b) > 0).all()


def test_bins_edges_one_ulp():
    up, dn = (lambda x: np.nextafter(np.float32(x), np.float32(1e9))), (lambda x: np.nextafter(np.float32(x), np.float32(0)))
    pt = np.array([dn(20000), 20000, dn(50000), 50000, dn(250000), 250000, up(20000)], np.float32)
    n = len(pt)
    c = S.jet_codes("ttbar", pt, np.full(n, 0.5, np.float32), np.full(n, 410470), np.full(n, 19), np.zeros(n, int))
    assert c["bin"].tolist() == [255, 0, 0, 1, 3, 255, 0]
    assert c["spec"].tolist() == [255, 1, 11, 16, 111, 255, 1]
    eta = np.array([0, dn(0.5), 0.5, dn(2.5), 2.5], np.float32)
    c = S.jet_codes("ttbar", np.full(5, 25000, np.float32), eta, np.full(5, 410470), np.full(5, 19), np.zeros(5, int))
    assert c["spec"].tolist() == [0, 0, 1, 4, 255] and c["bin"].tolist() == [0, 0, 0, 0, 255]
    c = S.jet_codes("Zprime", np.full(2, 300000, np.float32), eta[:2], np.array([800030, 426345]), np.array([19, 1239]), np.zeros(2, int))
    assert c["bin"].tolist() == [4, 25] and c["spec"][1] == 255 and c["group"].tolist() == [1, 23] and (c["flags"] & 1).tolist() == [1, 1]


def test_zprime_spectrum_bins_exact():
    from fractions import Fraction
    rng = np.random.default_rng(0)
    pt = np.concatenate([rng.uniform(2.5e5, 1e6, 3000), [250000 + 750000 * k / 23 for k in range(23)]]).astype(np.float32)
    pt = np.concatenate([pt, np.nextafter(pt[-23:], np.float32(0))[1:], np.nextafter(pt[-23:], np.float32(1e9))])
    n = len(pt)
    c = S.jet_codes("Zprime", pt, np.zeros(n, np.float32), np.full(n, 800030), np.full(n, 9), np.zeros(n, int))
    assert (c["spec"] // 5).tolist() == [math.floor((Fraction(float(x)) - 250000) * 23 / 750000) for x in pt]


def test_integer_weights():
    h = np.zeros((6, S.NSPEC), int)
    h[2, 0], h[3, 0], h[4, 1] = 10, 20, 70                  # light shares 0.3 and 0.7
    h[0, 0], h[0, 1], h[1, 0], h[1, 1] = 3, 1, 999, 1        # b shares 3/4, 1/4; c shares 0.999, 0.001
    w = S.integer_weights(h)
    assert w[0, 0] == int(0.4 * 2 ** 20) and w[0, 1] == int(2.8 * 2 ** 20)
    assert w[1, 1] == 20 * 2 ** 20 and w[1, 0] == 2 ** 20 * 30 * 1000 // (100 * 999) and w[3, 0] == 2 ** 20


# ------------------------------------------------ counts against the slow implementation

def test_against_slow_implementation(world):
    root, work = world
    index, ref = json.load(open(work + "/files.json")), json.load(open(work + "/reference.json"))
    data = {t: [] for t in REF.TAGGERS}
    raw = []
    for e in index["test"]:
        if e["process"] == "ttbar":
            with h5py.File(os.path.join(root, e["name"])) as f:
                raw.append((f["jets"][:], np.stack([f["TN25-86M_" + c][:] for c in REF.COLS], 1)))
    j = np.concatenate([x[0] for x in raw])
    ok = (j["pt_btagJes"] >= 20000) & (j["pt_btagJes"] < 250000) & (j["absEta_btagJes"] < 2.5)
    spec = 5 * ((j["pt_btagJes"].astype(float) - 20000) // 10000).astype(int) + (j["absEta_btagJes"].astype(float) // 0.5).astype(int)
    P = {"TN25": np.concatenate([x[1] for x in raw]), **{t: np.stack([j[f"{REF.TAGGERS[t]}_{c}"] for c in REF.COLS], 1) for t in ("GN3", "GN2")}}
    cls = np.array(["b", "c", "l", "l", "l", "t"])[j["flavour_label"]]
    for t in P:
        data[t] = [(synth.slow_score(P[t][i], "b"), cls[i], int(j["eventNumber"][i]) // 10 % 100, (int(j["flavour_label"][i]), int(spec[i])))
                   for i in np.flatnonzero(ok)]
    W = np.array(ref["weights"]["M"])
    for sp, w in (("nat", lambda x: 1), ("com", lambda x: int(W[x[3]]))):
        for t in ("TN25", "GN3"):
            v = check.e_values(ref["taggers"][t], "M", sp)
            for row in (0, 38):
                assert v[row] == float(synth.slow_e(data[t], data["TN25"], w, None if row == 0 else row - 1)), (sp, t, row)
    # rejections, including c-tagging, for the full sample
    for sig, q, bg in (("b", 70, "c"), ("b", 90, "tau"), ("c", 20, "b"), ("c", 50, "light")):
        s = [(synth.slow_score(P["GN3"][i], sig), cls[i]) for i in np.flatnonzero(ok)]
        n = sum(x[1] == sig for x in s)
        cut = max(t for t in {x[0] for x in s} if 100 * sum(x[1] == sig and x[0] >= t for x in s) >= q * n)
        assert ref["taggers"]["GN3"]["R"][f"M:{sig}{q}:{bg}"]["K"][0] == sum(x[1] == bg[0] and x[0] >= cut for x in s)


def counter(scores, flav, group=None, w=None):
    c = S.Counter(1, weighted=w is not None)
    n = len(scores)
    c.add(np.array(scores, float), np.array(flav, np.uint8), np.zeros(n, np.uint8), np.zeros(n, np.uint8) if group is None else group, w)
    return c.finish()


def test_known_e_and_ties():
    flav = [0] * 5 + [1] * 4 + [3] * 8
    c = counter([5, 4, 4, 3, 2, 4, 3, 1, 1, 3, 2, 1, 1, 0, 0, 0, 0], flav)
    a, w = S.e_counts(c, [0], np.tile([[1, 1]], (101, 1)), False)
    assert a[0].tolist() == [3, 4] and w[0] == 5                                 # whole tie group at 4 is tagged
    a, _ = S.e_counts(c, [0], np.tile([[0, 0]], (101, 1)), False)                # no background allowed: only the b-jet above 4
    assert a[0].tolist() == [1, 3]
    a, _ = S.e_counts(c, [0], np.tile([[4, 8]], (101, 1)), False)                # every background jet allowed
    assert a[0].tolist() == [5, 5]
    assert S.efficiency_cut(c, S.B, [0], [40], L=1)[0, 0] == S.bits([4.0])[0]     # 2 of 5 wanted, the tie group gives 3
    assert S.efficiency_cut(c, S.B, [0], [60], L=1)[0, 0] == S.bits([4.0])[0]
    assert S.efficiency_cut(c, S.B, [0], [61], L=1)[0, 0] == S.bits([3.0])[0]
    c.close()


def test_weighted_e_differs():
    flav = np.array([0] * 4 + [1] * 2 + [3] * 2)
    w = np.array([1, 1, 3, 3, 2, 1, 1, 1]) * S.WONE
    c = counter([8, 7, 6, 5, 6.5, 1, 5.5, 1], flav, w=w)
    a, t = S.e_counts(c, [0], np.tile([[1 * S.WONE, 0]], (101, 1)), True)        # the c-jet at 6.5 weighs 2: too much
    assert a[0].tolist() == [2 * S.WONE, 5 * S.WONE] and t[0] == 8 * S.WONE
    c.close()


def test_order_and_scratch_files_do_not_matter(world, monkeypatch):
    root, work = world
    monkeypatch.setattr(S.Counter.__init__, "__defaults__", S.Counter.__init__.__defaults__[:-1] + (10_000,))      # force scratch files
    ref = json.load(open(work + "/reference.json"))
    index = json.load(open(work + "/files.json"))
    order = lambda proc: reversed(list(REF.codes(work, index, proc)))
    r = E.evaluate(order, REF.released(work, "GN3"), {k: np.array(v) for k, v in ref["weights"].items()}, None, ref["targets"], ref["guards"])
    assert r["E"] == ref["taggers"]["GN3"]["E"] and all(r["R"][k] == v for k, v in ref["taggers"]["GN3"]["R"].items())


def test_scan_resumes(world, tmp_path):
    root, work = world
    w = str(tmp_path / "w")
    REF.scan(A(index=root + "/files.json", source=root, work=w, max_blocks=3))
    with pytest.raises(SystemExit, match="missing"):
        REF.finish(A(work=w))
    REF.scan(A(index=root + "/files.json", source=root, work=w))
    REF.finish(A(work=w))
    assert json.load(open(w + "/reference.json")) == json.load(open(work + "/reference.json"))


# ------------------------------------------------ calibration, errors, quantiles

def test_calibration_against_scipy(world):
    from scipy.optimize import minimize
    root, work = world
    index = json.load(open(work + "/files.json"))
    r = E.calibration(lambda p: REF.codes(work, index, p), REF.released(work, "GN3"))
    X, Y, H = [], [], []
    for key, m in REF.codes(work, index, "ttbar"):
        i = m["bin"] < 4
        p = np.maximum(REF.released(work, "GN3")(key)[i].astype(float), 2.0 ** -126)
        X.append(np.log(p)), Y.append(np.array([0, 1, 2, 2, 2, 3])[m["flav"][i]]), H.append(m["group"][i] % 2)
    X, Y, H = np.concatenate(X), np.concatenate(Y), np.concatenate(H)

    def loss(t, h):
        z = t[0] * X[H == h] + np.array([t[1], t[2], 0, t[3]])
        l = z - np.logaddexp.reduce(z, 1)[:, None]
        return -np.mean([l[Y[H == h] == k, k].mean() for k in range(4)])
    for h in (0, 1):
        o = minimize(loss, [1, 0, 0, 0], args=(h,), tol=1e-13)
        assert loss(r["constants"][h], h) <= o.fun + 1e-11 and np.allclose(o.x, r["constants"][h], atol=2e-4)
    n = [np.bincount(Y[H == h], minlength=4) for h in (0, 1)]
    want = 0
    for k in range(4):
        want += sum(loss_k(X, Y, H, r["constants"][1 - h], h, k) for h in (0, 1)) / (n[0][k] + n[1][k]) / 4
    assert abs(want - r["nll_after"][0]) < 1e-12


def bounded_minimum(X, Y):
    """Minimum over beta in [0.01, 100] by nested one-dimensional search: golden section in beta, Newton-free solver for the offsets."""
    from scipy.optimize import minimize, minimize_scalar
    n = np.bincount(Y, minlength=4)

    def loss(b, a):
        z = b * X + np.array([a[0], a[1], 0, a[2]])
        return -((z - np.logaddexp.reduce(z, 1)[:, None])[np.arange(len(Y)), Y] / (4 * n[Y])).sum()
    inner = lambda b: minimize(lambda a: loss(b, a), [0, 0, 0], method="BFGS", options={"gtol": 1e-9}).fun
    o = minimize_scalar(lambda t: inner(math.exp(t)), bounds=(math.log(0.01), math.log(100)), method="bounded", options={"xatol": 1e-8})
    return min(o.fun, inner(0.01), inner(100.0)), loss


@pytest.mark.parametrize("kind,beta", [("shuffled", None), ("against", 0.01), ("steep", 100.0), ("shifted", None)])
def test_calibration_at_the_bounds(kind, beta):
    """Few passes over the data, and the minimum of the bounded problem, also where beta stops at 0.01 or 100."""
    r = np.random.default_rng(8)
    n = 6000
    y = r.integers(0, 6, n)
    c = S.LAB[y]
    x = r.normal(size=(n, 4)) * (0.01 if kind == "steep" else 1)
    x[np.arange(n), c] += {"steep": 0.03, "against": -1}.get(kind, 2)
    p = np.exp(x)
    p = (p / p.sum(1, keepdims=True)).astype(np.float32)
    p = p[r.permutation(n)] if kind == "shuffled" else np.roll(p, 1, 0) if kind == "shifted" else p
    g, passes = r.integers(0, 100, n), [0]

    def blocks():
        passes[0] += 1
        yield p, y, g, g % 2
    out = S.calibrate(blocks)
    assert passes[0] < 40
    X = np.log(p.astype(float))
    for h in (0, 1):
        t = out["constants"][h]
        low, loss = bounded_minimum(X[g % 2 == h], c[g % 2 == h])
        assert loss(t[0], t[1:]) <= low + 1e-11 and 0.01 <= t[0] <= 100
        assert beta is None or t[0] == beta


def test_calibration_with_perfect_scores_ends():
    y = np.arange(600) % 6
    p, g = np.eye(4, dtype=np.float32)[S.LAB[y]], np.arange(600) // 6
    assert S.calibrate(lambda: iter([(p, y, g, g % 2)]))["nll_after"][0] < 1e-9


def loss_k(X, Y, H, t, h, k):
    i = (H == h) & (Y == k)
    z = t[0] * X[i] + np.array([t[1], t[2], 0, t[3]])
    return -(z - np.logaddexp.reduce(z, 1)[:, None])[:, k].sum()


def test_jackknife_quantiles_bounds():
    assert S.jackknife([0] + [1, 3] * 50) == pytest.approx(math.sqrt(0.99 * 100))
    assert S.t95(2) == pytest.approx(2.919985580353726, abs=1e-12) and S.t95(math.inf) == pytest.approx(1.6448536269514722, abs=1e-12)
    assert S.z_bonferroni(110) == pytest.approx(3.3172473615524, abs=1e-10) and S.z_bonferroni(1) == pytest.approx(1.6448536269514722)
    lb, sig, nu = S.lower_bound(0.792, 0.0, 0.001, 3)
    assert nu == pytest.approx(2) and lb == pytest.approx(0.792 - 2.919985580353726 * 0.001 / math.sqrt(3))
    lb, sig, nu = S.lower_bound(0.792, 0.0, 0.001, 1, 2)
    assert lb == pytest.approx(0.792 - 2.919985580353726 * 0.001)
    assert S.lower_bound(0.8, 0.001, 0.0, 3)[2] == math.inf


# ------------------------------------------------ guards

def test_merge_bins():
    n = {1: 5, 2: 5, 3: 20, 4: 3}
    good = lambda b: sum(n[i] for i in b) >= 10
    assert S.merge_bins([1, 2, 3, 4], good) == [[1, 2], [3, 4]]                    # the highest bin joins the next lower one
    n[1] = 1
    assert S.merge_bins([1, 2, 3, 4], good) == [[1, 2, 3, 4]]                      # the lowest bin is merged upwards
    assert S.merge_bins([1, 2, 3, 4], lambda b: True) == [[1], [2], [3], [4]]
    assert S.merge_bins([1, 2], lambda b: False) == []


def test_bonferroni_guard_rule():
    """m = 3 guards here. sigma = 0.001 from the event groups; the ratio may miss the limit by z * sigma and no more."""
    z = S.z_bonferroni(3)
    K = [2 * 10 ** 7 + int(g > 0) * (-1) ** g * 2010 for g in range(101)]                 # jackknife error about 0.001
    ref = fake_ref()
    sig = S.jackknife([k / (2 * 10 ** 7) for k in K])
    ref["taggers"]["TN25"]["R"]["M:b70:c"]["K"] = K
    for shift, want in ((1e-6, "L3"), (-1e-6, "L2")):
        x = fake(0.80)
        x["R"]["M:b70:c"]["K"] = [round(2 * 10 ** 7 / (0.95 / (1 + z * sig) + shift))] * 101
        v = check.verdict(ref, [x] * 3)
        assert v["m"] == 3 and v["milestone"] == want, v["guards"]


def test_exact_decisions_agree_with_binary64():
    from fractions import Fraction as F
    rng = np.random.default_rng(1)
    for mode in ("seeds", "single training"):
        for _ in range(5):
            base = rng.integers(780000, 790000, 3)
            rows = [[F(int(b) + int(d), 10 ** 6) for d in np.r_[0, rng.integers(-50, 50, 100)]] for b in base]
            sm = [F(int(x), 10 ** 6) for x in rng.integers(780000, 781000, 3)]
            use = rows if mode == "seeds" else rows[:1]
            m = [math.fsum(map(float, c)) / len(use) for c in zip(*use)]
            v = [float(r[0]) for r in rows] if mode == "seeds" else [float(x) for x in sm]
            lb = S.lower_bound(m[0], S.jackknife(m), S.spread(v), 3 if mode == "seeds" else 1, None if mode == "seeds" else 2)[0]
            for d, want in ((-1e-13, True), (1e-13, False)):
                assert S.exact_reaches(use, sm, mode, lambda mp: mp.mpf(lb) + d) is want


def test_exact_equality_passes():
    assert level(*[fake(0.80, k=0) for _ in range(3)])["milestone"] == "L3"
    ref = fake_ref()
    for t in ("TN25", "GN3"):
        for x in ref["taggers"][t]["R"].values():
            x["K"] = [19000] * 101
    assert level(*[fake(0.80, k=20000)] * 3, ref=ref)["milestone"] == "L3"                  # ratio exactly 0.95
    assert level(*[fake(0.80, k=20001)] * 3, ref=ref)["milestone"] == "L2"


# ------------------------------------------------ levels, with artificial counts

W = 10 ** 9


def fake(e, k=20000, eh=None, nll=1.0, jitter=0.0):
    """Result with E = e in region M and eh at high pT, k tagged background jets in every guard."""
    row = lambda x: [int(round(x * W))] * 2
    f = lambda x: {"A": [row(x)] + [row(x + jitter * (-1) ** g) for g in range(100)], "W": [W] * 101}
    eh = e if eh is None else eh
    R = {i: {"K": [k] * 101, "N": [k * 50] * 101, "S": [10 ** 6] * 101} for i in ("M:b70:c", "M:b77:c", "guard:qcd:9:b70:c")}
    return {"E": {"M": {"nat": f(e), "com": f(e)}, "Z1": {"nat": f(eh), "com": f(eh)}, "Z2": {"nat": f(eh), "com": f(eh)}}, "R": R, "fixed": {},
            "calibration": {"nll_after": [nll] * 101, "nll_before": [nll] * 101, "ece_before": 0, "ece_after": 0, "constants": []}}


def fake_ref(gn3k=20000):
    g = [{"id": "M:b70:c", "process": "ttbar", "better": "GN3" if gn3k < 20000 else "TN25"},
         {"id": "guard:qcd:9:b70:c", "process": "qcd", "bins": [9], "percent": 70, "bg": "c", "better": "GN3" if gn3k < 20000 else "TN25"}]
    return {"guards": g, "taggers": {"TN25": fake(0.77), "GN3": fake(0.74, gn3k, 0.76), "GN2": fake(0.64)}}


def level(*e, small=(), ref=None, **k):
    return check.verdict(ref or fake_ref(), list(e), list(small), **k)


@pytest.mark.parametrize("e,want", [(0.64 - 1e-9, None), (0.64, "L1"), (0.765 - 1e-9, "L1"), (0.765, "L2"), (S.F3 - 1e-8, "L2"), (S.F3 + 1e-9, "L3"),
                                    (S.F4 - 1e-8, "L3"), (S.F4 + 1e-9, "L4")])
def test_levels_at_the_limits(e, want):
    assert level(fake(e), fake(e), fake(e))["milestone"] == want


def test_high_pt_condition():
    lim = S.H4 * 0.77
    assert level(*[fake(0.83, eh=lim + 1e-8)] * 3)["milestone"] == "L4"
    assert level(*[fake(0.83, eh=lim - 1e-8)] * 3)["milestone"] == "L3"


def test_seed_rules():
    assert level(fake(0.80))["milestone"] == "L2"                                   # one run, no small runs
    assert level(fake(0.80), fake(0.80))["milestone"] == "L2"
    v = level(fake(0.80), small=[fake(x) for x in (0.700, 0.701, 0.702)])            # s = 0.001, nu = 2
    assert v["mode"] == "single training" and v["milestone"] == "L3"
    assert v["lower_bound"] == pytest.approx(0.80 - 2.919985580353726 * 0.001, abs=1e-9)
    assert level(fake(0.80), small=[fake(0.7), fake(0.7)])["milestone"] == "L2"
    v = level(fake(0.789), fake(0.790), fake(0.791))
    assert v["lower_bound"] == pytest.approx(0.79 - 2.919985580353726 * 0.001 / math.sqrt(3), abs=1e-9) and v["milestone"] == "L2"
    v = level(*[fake(0.79, jitter=0.0002)] * 3)                                      # event groups only: normal quantile
    assert v["lower_bound"] == pytest.approx(0.79 - 1.6448536269514722 * math.sqrt(0.99 * 100) * 0.0002, abs=1e-8)


def test_guards_block_levels():
    assert level(*[fake(0.80, k=20000 / 0.94)] * 3)["milestone"] == "L2"              # passes 0.90, fails 0.95
    assert level(*[fake(0.80, k=20000 / 0.89)] * 3)["milestone"] == "L1"
    assert level(*[fake(0.80)] * 3, ref=fake_ref(gn3k=18000))["milestone"] == "L2"    # GN3 is the stronger reference for L3
    assert level(*[fake(0.80, nll=1.021)] * 3)["milestone"] == "L1"
    assert level(*[fake(0.80, nll=1.019)] * 3)["milestone"] == "L3"
    assert level(*[fake(0.80, k=0)] * 3)["milestone"] == "L3"                         # zero tagged background jets


def test_ensemble_outside_record():
    e = [fake(0.80)] * 3
    assert level(*e, networks=4)["milestone"] == "L2" and level(*e, outside=True)["milestone"] is None
    assert level(*e)["improves_record"] and not level(*e, record=Fraction("0.801"))["improves_record"] and level(*e, record=Fraction("0.799"))["improves_record"]
    assert not level(*[fake(0.77)] * 3)["improves_record"]


# ------------------------------------------------ whole checker

@pytest.mark.parametrize("tagger,want", [("TN25", "L2"), ("GN2", "L1")])
def test_released_taggers(world, capsys, tagger, want):
    root, work = world
    code, l = last_line(capsys, ["--reference", work, "--submission", f"{root}/sub_{tagger}", "--verification", "1"])
    assert code == 0 and l["milestone"] == want and l["level"] == "Inference-verified"
    if tagger == "TN25":
        assert 0.77 <= l["score"] < 0.78          # few b-jets: the lowest allowed cut lies slightly below the 77% cut


def edit(root, tmp_path, change, hashes=True):
    d = str(tmp_path / "s")
    shutil.copytree(root + "/sub_TN25", d)
    change(d)
    if hashes and os.path.exists(d + "/manifest.json"):
        make_manifest.write(d)
    return d


def rewrite(path, fn):
    with h5py.File(path) as f:
        x = {k: f[k][:] for k in f}
    x = fn(x) or x
    with h5py.File(path, "w") as f:
        for k, v in x.items():
            f[k] = v


T0 = "seed_2/pp_output_test_ttbar_0.h5"


def on(fn, name=T0):
    return lambda d: rewrite(os.path.join(d, name), fn)


def setv(k, i, v):
    return lambda x: x[k].__setitem__(i, v)


def man(fn):
    def change(d):
        m = json.load(open(d + "/manifest.json"))
        fn(m)
        json.dump(m, open(d + "/manifest.json", "w"))
    return change


def constant(d):
    for n in os.listdir(d + "/seed_1"):
        rewrite(f"{d}/seed_1/{n}", lambda x: {k: np.full_like(v, 0.25) for k, v in x.items()})


REFUSALS = {
    "file missing": (lambda d: os.remove(os.path.join(d, T0)), "missing"),
    "row missing": (on(lambda x: {k: v[:-1] for k, v in x.items()}), "shape"),
    "wrong type": (on(lambda x: {k: v.astype(np.float64) for k, v in x.items()}), "float32"),
    "wrong array name": (on(lambda x: {k.replace("p_b", "pb"): v for k, v in x.items()}), "named"),
    "wrong file name": (lambda d: shutil.copy(os.path.join(d, T0), d + "/seed_2/other.h5"), "unexpected file"),
    "not hdf5": (lambda d: open(os.path.join(d, T0), "w").write("x"), "readable"),
    "nan": (on(setv("p_b", 3, np.nan)), "finite"),
    "infinite": (on(setv("p_c", 3, np.inf)), "finite"),
    "negative": (on(setv("p_c", 3, -1e-6)), "negative"),
    "sum": (on(setv("p_c", 3, 5.0)), "sum"),
    "constant": (constant, "equal"),
    "no seeds": (lambda d: (os.renames(f"{d}/seed_1", f"{d}/model/a"), [shutil.rmtree(f"{d}/seed_{k}") for k in (2, 3)]), "seed_1"),
    "directory for a file": (lambda d: (os.remove(os.path.join(d, T0)), os.mkdir(os.path.join(d, T0))), "a file is expected"),
    "misnamed run": (lambda d: os.rename(d + "/seed_2", d + "/seed2"), "does not belong"),
    "file for a run": (lambda d: open(d + "/seed_4", "w").write("x"), "a directory is expected"),
    "extra file": (lambda d: open(d + "/report.json", "w").write("{}"), "unexpected file"),
    "cut file": (lambda d: os.truncate(os.path.join(d, T0), os.path.getsize(os.path.join(d, T0)) // 2), "damaged"),
    "equal seeds": (man(lambda m: m.pop("equal_runs_explained")), "same predictions"),
    "blank explanation": (man(lambda m: m.update(equal_runs_explained=" ")), "equal_runs_explained"),
    "template text": (man(lambda m: m["statement"].update(tried="<all methods>")), "template"),
    "example statement": (man(lambda m: m["statement"].update(signed_by="package example")), "package example"),
    "no training files": (man(lambda m: m.update(training_files=[])), "training_files"),
    "no manifest": (lambda d: os.remove(d + "/manifest.json"), "manifest"),
    "test file in training": (man(lambda m: m["training_files"].append("test/ttbar/pp_output_test_ttbar_3.h5")), "test file"),
    "test residue": (man(lambda m: m["training_residues"].append(9)), "residue 9"),
    "jetset v1": (man(lambda m: m["training_files"].append("mc-flavtag-ttbar-small.h5")), "JetSet v1"),
    "forbidden field": (man(lambda m: m["input_fields"]["jets"].append("DSID")), "not allowed"),
    "forbidden object": (man(lambda m: m["input_fields"].update(truth_hadrons=["pt"])), "not allowed"),
    "no statement": (man(lambda m: m.pop("statement")), "statement"),
    "unsigned": (man(lambda m: m["statement"].update(signed_by=" ")), "signed_by"),
    "shortcut not denied": (man(lambda m: m["statement"].update(no_forbidden_shortcut=False)), "shortcut"),
    "no evaluation count": (man(lambda m: m.pop("test_evaluations")), "test_evaluations"),
    "bad evaluation count": (man(lambda m: m.update(test_evaluations="few")), "test_evaluations"),
    "impossible date": (man(lambda m: m["statement"].update(date="2026-99-99")), "real date"),
    "Windows path of a test file": (man(lambda m: m["training_files"].append("C:\\d\\test\\a.h5")), "test file"),
    "short name of a test file": (man(lambda m: m["training_files"].append("ttbar_0.h5")), "test file"),
}


@pytest.mark.parametrize("case", REFUSALS)
def test_refusals(world, tmp_path, capsys, case):
    root, work = world
    change, text = REFUSALS[case]
    code, l = last_line(capsys, ["--reference", work, "--submission", edit(root, tmp_path, change)])
    assert l["rule"] and f"(rule {l['rule']})" in l["message"]
    assert code == 1 and l["valid"] is False and l["milestone"] is None and l["score"] is None and text in l["message"], l


def test_hashes_and_damage(world, tmp_path, capsys):
    """A changed byte is refused by its SHA-256, and with a corrected SHA-256 it is never a traceback."""
    root, work = world
    d = edit(root, tmp_path, lambda d: None)
    f = os.path.join(d, T0)
    raw = open(f, "rb").read()
    for i in np.random.default_rng(0).integers(0, len(raw), 12).tolist() + [0, 8]:
        b = bytearray(raw)
        b[i] ^= 0xFF
        open(f, "wb").write(b)
        make = json.load(open(d + "/manifest.json"))
        code, l = last_line(capsys, ["--reference", work, "--submission", d])
        assert code == 1 and "SHA-256" in l["message"]
        try:
            check.check_file(f, 2000, "x")
        except check.Refused:
            pass
        assert make["files"][T0] == json.load(open(d + "/manifest.json"))["files"][T0]


def test_equal_runs_are_reported(world, tmp_path, capsys):
    root, work = world
    rep = str(tmp_path / "r.json")
    code, l = last_line(capsys, ["--reference", work, "--submission", root + "/sub_TN25", "--report", rep])
    assert code == 0 and "equal predictions" in l["message"] and "seed_1 = seed_2" in json.load(open(rep))["warnings"][0]
    assert check.main(["--reference", str(tmp_path), "--submission", root]) == 2


@pytest.mark.parametrize("raw,text", [(None, "missing"), (b"{,}", "valid JSON"), ("{}".encode("utf-16"), "UTF-16"), (b"\xef\xbb\xbf{}", "byte-order"), (b"[]", "object")])
def test_make_manifest_errors(tmp_path, raw, text):
    import subprocess
    if raw is not None:
        (tmp_path / "manifest.json").write_bytes(raw)
    r = subprocess.run([sys.executable, os.path.join(HERE, "..", "make_manifest.py"), "--submission", str(tmp_path)], capture_output=True, text=True)
    assert r.returncode == 1 and text in r.stderr and r.stderr.count("\n") == 1


def test_order_warnings(world, tmp_path, capsys, monkeypatch):
    """Shifted rows, swapped columns and exchanged files are accepted with a warning; good scores give none."""
    root, work = world
    monkeypatch.setattr(check, "MIN_JETS", 50)
    index = json.load(open(work + "/files.json"))
    assert check.order_warnings(work, index, [root + "/sub_TN25/seed_1"]) == []
    q = "VHbb/pp_output_test_VHbb_0.h5".split("/")[1]
    cases = {"p_b": lambda x: {**x, "p_b": x["p_light"], "p_light": x["p_b"]}, "p_tau": lambda x: {**x, "p_tau": x["p_light"], "p_light": x["p_tau"]},
             "p_c": lambda x: {k: np.roll(v, 1) for k, v in x.items()}}
    for i, (name, fn) in enumerate(cases.items()):
        d = str(tmp_path / str(i))
        shutil.copytree(root + "/sub_TN25/seed_1", d)
        rewrite(f"{d}/{q}", fn)
        w = check.order_warnings(work, index, [d])
        assert any(name in x for x in w) and all(q in x for x in w), w
    d = edit(root, tmp_path, on(cases["p_b"], f"seed_1/{q}"))
    code, l = last_line(capsys, ["--reference", work, "--submission", d])
    assert code == 0 and "row or column order" in l["message"]


def test_unknown_training_file_is_a_warning(world):
    m = json.load(open(root_manifest(world)))
    train = ["train/jetset2-release_v1.pp_output_train-full_0.h5"]
    m["training_files"] = train
    assert not any("training files" in w for w in check.check_manifest(m, train=train))
    m["training_files"] = train + ["other.h5"]
    assert any("other.h5" in w for w in check.check_manifest(m, train=train))


def root_manifest(world):
    return world[0] + "/sub_TN25/manifest.json"


def test_auc_counts_ties_as_half():
    assert check.auc(np.array([1, 1, 0, 2.0]), np.array([True, False, False, True])) == pytest.approx((0.5 + 1 + 1 + 1) / 4)


def test_scan_parts_do_not_overlap(world, tmp_path):
    root, work = world
    index = json.load(open(work + "/files.json"))
    x = REF.block_list(index)
    for n in (1, 3, 8, 20):
        assert [b for i in range(1, n + 1) for b in remote.part(x, f"{i}/{n}")] == x
    for bad in ("0/3", "4/3", "x", "1"):
        with pytest.raises(SystemExit):
            remote.part(x, bad)
    w = str(tmp_path / "w")
    for i in (2, 1, 3):
        REF.scan(A(index=os.path.join(root, "files.json"), source=root, work=w, part=f"{i}/3"))
    assert sorted(os.listdir(w + "/blocks")) == sorted(os.listdir(work + "/blocks"))
    with pytest.raises(SystemExit, match="does not exist"):
        REF.scan(A(index=os.path.join(root, "files.json"), source=str(tmp_path / "nowhere"), work=str(tmp_path / "w2")))


def test_template_is_refused(world, tmp_path, capsys):
    root, work = world
    d = edit(root, tmp_path, lambda d: shutil.copy(os.path.join(HERE, "..", "example", "manifest-template.json"), d + "/manifest.json"))
    assert last_line(capsys, ["--reference", work, "--submission", d])[0] == 1


def test_wide_scatter_does_not_pass_a_guard():
    v = level(*[fake(0.80, k=20000 / r) for r in (0.60, 0.80, 1.00)])
    assert v["milestone"] == "L1" and v["guards"][0]["run_scatter"] == pytest.approx(0.2, abs=1e-5)
    v = level(*[fake(0.80, k=k) for k in (10000, 25000, 30000)])                       # the mean of the ratios is 1.16, the ratio of the means 0.92
    assert v["milestone"] == "L2" and v["guards"][0]["ratio"] == pytest.approx(60000 / 65000)
    one = level(fake(0.80, k=20000 / 0.87), small=[fake(x, k=k) for x, k in ((0.7, 9000), (0.701, 20000), (0.702, 50000))])
    assert one["milestone"] == "L1"                                                    # noisy small runs do not help
    assert level(*[fake(0.80, k=20000 / r) for r in (0.98, 0.99, 1.00)])["milestone"] == "L3"


def test_perfect_and_shortcut(world, tmp_path, capsys):
    root, work = world
    index = json.load(open(work + "/files.json"))
    ref = json.load(open(work + "/reference.json"))

    def perfect(d):
        for e in index["test"]:
            y = np.array([0, 1, 2, 2, 2, 3])[h5py.File(f"{root}/{e['name']}")["jets"]["flavour_label"]]
            p = np.eye(4, dtype=np.float32)[y]
            for k in (1, 2, 3):
                rewrite(f"{d}/seed_{k}/{os.path.basename(e['name'])}", lambda x: {n: p[:, i] for i, n in enumerate(check.NAMES)})
    code, l = last_line(capsys, ["--reference", work, "--submission", edit(root, tmp_path, perfect)])
    assert code == 0 and l["score"] == 1.0
    # TN25 plus the log of the spectrum per flavour stays below L3
    h = np.array(ref["histograms"]["M"], float)
    f = np.stack([h[0], h[1], h[2:5].sum(0), h[5]]) + 0.5
    f /= f.sum(1, keepdims=True)
    load = REF.released(work, "TN25")
    spec = {key[0]["name"]: m["spec"] for key, m in REF.codes(work, index, "ttbar")}

    def kin(key):
        p, s = load(key).astype(float), spec.get(key[0]["name"])
        if s is not None:
            i = s != 255
            p[i] *= f[:, s[i]].T
        return (p / p.sum(1, keepdims=True)).astype(np.float32)
    g = lambda p: REF.codes(work, index, p)
    r = E.evaluate(g, kin, {k: np.array(v) for k, v in ref["weights"].items()}, None, ref["targets"], ref["guards"])
    r["calibration"] = E.calibration(g, kin)
    assert check.verdict(ref, [r] * 3)["milestone"] in (None, "L1", "L2")


def test_preview_agreement(world, tmp_path, capsys):
    root, work = world
    rep = str(tmp_path / "r.json")
    for other, same in (("TN25", True), ("GN3", False)):
        check.main(["--reference", work, "--submission", f"{root}/sub_TN25", "--preview", f"{root}/sub_{other}", "--report", rep])
        assert (json.load(open(rep))["agreement"]["seed_1"] == []) == same


def test_whitelist_matches_task():
    w = json.load(open(os.path.join(HERE, "..", "whitelist.json")))
    assert [len(w[k]) for k in ("jets", "tracks", "electrons", "flows")] == [3, 36, 31, 6]
    assert not any("ruth" in f or f.startswith("GN") or f in ("DSID", "eventNumber") for v in w.values() for f in v)


# ------------------------------------------------ split check and reader

def test_split_check(tmp_path, capsys):
    root = str(tmp_path)
    ix = {"train": [], "test": []}
    for kind, k, res in (("train", 0, range(8)), ("train", 176, [8]), ("test", 0, [9])):
        name = f"{kind}/x_{k}.h5"
        os.makedirs(f"{root}/{kind}", exist_ok=True)
        j = np.zeros(1000, synth.JETS)
        j["eventNumber"] = 10 * np.arange(1000) + np.resize(list(res), 1000)
        with h5py.File(f"{root}/{name}", "w") as f:
            f.create_dataset("jets", data=j, chunks=(64,), compression="gzip")
        ix[kind].append({"name": name, "rows": 1000, "process": "ttbar"})
    json.dump(ix, open(root + "/i.json", "w"))
    args = ["--index", root + "/i.json", "--source", root, "--state"]
    assert split_check.main(args + [root + "/s1"]) == 0
    for i in (1, 2):
        split_check.main(args + [f"{root}/p{i}", "--part", f"{i}/2"])
    capsys.readouterr()
    assert split_check.main(args + [root + "/all", "--merge", root + "/p1", root + "/p2"]) == 0 and "split check: passed\n" in capsys.readouterr().out
    with h5py.File(f"{root}/train/x_0.h5", "a") as f:                                 # plant one test event
        j = f["jets"][:]
        j["eventNumber"][500] = 9
        f["jets"][:] = j
    assert split_check.main(args + [root + "/s2"]) == 1


def test_reader_matches_h5py(tmp_path):
    rng = np.random.default_rng(0)
    a = np.zeros((9001, 7), [("a", "<f4"), ("b", "<i8")])
    a["a"], a["b"] = rng.random(a.shape), rng.integers(0, 100, a.shape)
    with h5py.File(tmp_path / "x.h5", "w") as f:
        f.create_dataset("t", data=a, chunks=(64, 5), compression="gzip")
        f.create_dataset("j", data=a[:, 0], chunks=(64,), compression="gzip")
    f, reader = remote.open_file(str(tmp_path), "x.h5")
    assert isinstance(remote.ChunkedDataset(str(tmp_path / "x.h5"), f["t"]), remote.ChunkedDataset)
    for lo, hi in ((0, 9001), (63, 65), (4000, 8999)):
        assert (reader("t")(lo, hi) == a[lo:hi]).all() and (reader("j")(lo, hi, ["b"])["b"] == a["b"][lo:hi, 0]).all()


# ---------------------------------------------------------------- published reference values and ways of reading

def test_published_reference_file():
    ref = REF.published()
    index = json.load(open(REF.INDEX))
    rows = {}
    for e in index["test"]:
        rows[e["process"]] = rows.get(e["process"], 0) + e["rows"]
    assert ref["rows"] == rows and sum(rows.values()) == 1096231479 and ref["sample"] is False and len(ref["guards"]) == 70
    assert open(REF.PUBLISHED + ".sha256").read().split()[0] == REF.PUBLISHED_SHA256
    for r, h in ref["histograms"].items():
        assert S.integer_weights(np.array(h)).tolist() == ref["weights"][r]
    assert {k: round(x, 6) for k, x in REF.limits(ref).items()} == {
        "L1 natural": 0.644788, "L2": 0.765, "L3": 0.788568, "L4": 0.822198, "L4 Z1 natural": 0.822199, "L4 Z1 common": 0.822198,
        "L4 Z2 natural": 0.837618, "L4 Z2 common": 0.837280}
    T, runs = ref["taggers"], {}
    for t in ("TN25", "GN3"):                                                          # the verdict can be computed from the published counts alone
        v = check.verdict(ref, [T[t]] * 3)
        runs[t] = v["milestone"], v["m"], sum(not g["passed"] for g in v["guards"] if g["level"] == "L3")
    assert runs == {"TN25": ("L2", 71, 26), "GN3": ("L1", 71, runs["GN3"][2])}


def test_checker_uses_the_published_values(world, tmp_path, capsys, monkeypatch):
    """The synthetic data play the part of the full test set."""
    root, work = world
    raw = open(work + "/reference.json", "rb").read()
    (tmp_path / "published.json").write_bytes(raw)
    monkeypatch.setattr(REF, "INDEX", work + "/files.json")
    monkeypatch.setattr(REF, "PUBLISHED", str(tmp_path / "published.json"))
    monkeypatch.setattr(REF, "PUBLISHED_SHA256", REF.hashlib.sha256(raw).hexdigest())
    w = str(tmp_path / "w")
    args = ["--submission", root + "/sub_TN25", "--reference"]
    want = last_line(capsys, args + [work])
    REF.scan(A(index=work + "/files.json", source=root, work=w))
    assert last_line(capsys, args + [w]) == want and want[0] == 0                       # only `scan` was run
    REF.finish(A(work=w))
    assert "same reference values as published" in capsys.readouterr().out
    own = json.load(open(w + "/reference.json"))
    own["taggers"]["TN25"]["calibration"]["nll_after"][3] += 1e-12
    own["taggers"]["TN25"]["calibration"]["ece_after"] += 1e-3
    own["version"] = "x"
    json.dump(own, open(w + "/reference.json", "w"))
    assert check.main(args + [w]) == 0
    pub = REF.published()
    bad = json.loads(json.dumps(pub))
    bad["taggers"]["TN25"]["calibration"]["nll_after"][3] += 1e-6
    assert REF.differences(bad, pub) == ["/taggers/TN25/calibration/nll_after/3"]
    own["targets"]["M"]["nat"][5][0] += 1
    json.dump(own, open(w + "/reference.json", "w"))
    assert check.main(args + [w]) == 2 and "in 1 places, first /targets/M/nat/5/0" in capsys.readouterr().err
    os.remove(w + "/reference.json")
    block = sorted(f for f in os.listdir(w + "/blocks") if "ttbar" in f)[0]
    with np.load(f"{w}/blocks/{block}") as z:
        x = {k: z[k] for k in z}
    x["flav"][0] ^= 1
    np.savez(f"{w}/blocks/{block}", **x)
    assert check.main(args + [w]) == 2 and "codes of the jets differ" in capsys.readouterr().err
    os.remove(f"{w}/blocks/{block}")
    assert check.main(args + [w]) == 2 and "1 blocks are missing" in capsys.readouterr().err
    (tmp_path / "published.json").write_bytes(raw + b" ")
    assert check.main(args + [w]) == 2 and "SHA-256 differs" in capsys.readouterr().err


def test_xrootd_reads_the_same_bytes(world, tmp_path, monkeypatch, capsys):
    """A stand-in for the XRootD client that reads local files, fails once, and once returns too few bytes."""
    import types
    root, work = world
    trouble = ["error", "short"]

    class File:
        def open(self, url):
            self.path = root + "/" + url.removeprefix("root://test:1094/")
            return types.SimpleNamespace(ok=True, message=""), None

        def stat(self):
            return types.SimpleNamespace(ok=True, message=""), types.SimpleNamespace(size=os.path.getsize(self.path))

        def read(self, start, n):
            t = trouble.pop() if trouble else ""
            with open(self.path, "rb") as f:
                f.seek(start)
                b = f.read(n)
            return types.SimpleNamespace(ok=t != "error", message=t), None if t == "error" else b[:-1] if t else b
    mod = types.ModuleType("XRootD")
    mod.client = types.SimpleNamespace(File=File)
    monkeypatch.setitem(sys.modules, "XRootD", mod)
    monkeypatch.setattr(remote.time, "sleep", lambda s: None)
    monkeypatch.setenv("JS2_CONNECTIONS", "3")
    w = str(tmp_path / "w")
    REF.scan(A(index=root + "/files.json", source=remote.source("root://test:1094/"), work=w))
    assert not trouble
    for b in os.listdir(work + "/blocks"):
        with np.load(f"{work}/blocks/{b}") as x, np.load(f"{w}/blocks/{b}") as y:
            assert set(x) == set(y) and all(x[k].dtype == y[k].dtype and (x[k] == y[k]).all() for k in x)
    name = json.load(open(root + "/files.json"))["test"][0]["name"]
    with pytest.raises(SystemExit, match="expected 5"):
        remote.open_file("root://test:1094//", name, 5)
    import download as D
    raw = open(f"{root}/{name}", "rb").read()                                          # a whole file, resumed, with one failed read
    (tmp_path / "pkg").mkdir()
    (tmp_path / "pkg/files.json").write_text(json.dumps({"train": [], "test": [{"name": name, "size": len(raw), "adler32": f"{D.zlib.adler32(raw):08x}"}]}))
    monkeypatch.setattr(D, "HERE", str(tmp_path / "pkg"))
    part = tmp_path / "data" / (name + ".part")
    part.parent.mkdir(parents=True)
    part.write_bytes(raw[:1000])
    trouble.append("short")
    D.full(str(tmp_path / "data"), "test", "root://test:1094/", "")
    assert (tmp_path / "data" / name).read_bytes() == raw and not trouble
    assert remote.source("xrootd") == remote.XROOTD and remote.source("dir/") == "dir/" and remote.source("https://a/b") == "https://a/b/"


def test_temporary_names_and_connection_limit(monkeypatch):
    monkeypatch.setattr(os, "getpid", lambda: 1)                                       # as in two containers
    assert len({remote.temporary("x", ".npz") for _ in range(100)}) == 100 and remote.temporary("x", ".npz").endswith(".tmp.npz")
    monkeypatch.setenv("JS2_CONNECTIONS", "32")
    remote.limit(None)
    assert remote.workers(32) == 32 and remote.workers(8) == 8
    remote.limit(4)
    assert remote.workers(32) == remote.workers(8) == 4 and remote.workers(2) == 2
    with pytest.raises(SystemExit):
        remote.limit(0)


# ---------------------------------------------------------------- programs for the full data

def test_download_full_resume_and_verify(tmp_path, monkeypatch, capsys):
    """Interrupted download from a local server is resumed; verify finds a changed byte and a missing file."""
    import http.server
    import threading
    import zlib

    import download as D
    data = {f"test/x/f{i}.h5": os.urandom(300_000 + i) for i in range(3)}

    class H(http.server.BaseHTTPRequestHandler):
        def do_GET(self):
            a = int(self.headers["Range"].split("=")[1].split("-")[0])
            body = data[self.path[1:]][a:]
            self.send_response(206)
            self.send_header("Content-Length", str(len(body)))
            self.end_headers()
            self.wfile.write(body)

        def log_message(self, *x):
            pass
    srv = http.server.ThreadingHTTPServer(("127.0.0.1", 0), H)
    threading.Thread(target=srv.serve_forever, daemon=True).start()
    pkg, out, rep = tmp_path / "pkg", tmp_path / "data", str(tmp_path / "h.json")
    pkg.mkdir()
    (pkg / "files.json").write_text(json.dumps({"train": [], "test": [
        {"name": n, "size": len(b), "adler32": f"{zlib.adler32(b):08x}"} for n, b in data.items()]}))
    monkeypatch.setattr(D, "HERE", str(pkg))
    (out / "test/x").mkdir(parents=True)
    (out / "test/x/f1.h5.part").write_bytes(data["test/x/f1.h5"][:12_345])
    D.full(str(out), "test", f"http://127.0.0.1:{srv.server_port}/", "")
    srv.shutdown()
    assert all((out / n).read_bytes() == b for n, b in data.items())
    assert D.verify(str(out), "test", "", rep) == 0
    b = bytearray(data["test/x/f2.h5"])
    b[1000] ^= 1
    (out / "test/x/f2.h5").write_bytes(b)
    (out / "test/x/f0.h5").unlink()
    assert D.verify(str(out), "test", "", rep) == 1
    assert "1 ok, 1 failed, 1 missing of 3" in capsys.readouterr().out


def test_finished_files_are_not_reused_for_another_run(tmp_path, monkeypatch):
    import run_model as R
    w = json.load(open(os.path.join(HERE, "..", "whitelist.json")))
    (tmp_path / "in").mkdir()
    (tmp_path / "m").mkdir()
    with h5py.File(tmp_path / "in" / "a.h5", "w") as f:
        for k, v in w.items():
            f[k] = np.zeros(5, np.dtype([(n, "<f4") for n in v]))
    code = "import numpy as np\nclass M:\n  def predict(s, b): return np.full((len(b['jets']), 4), 0.25, np.float32)\ndef load(seed, device): return M()\n"
    (tmp_path / "m" / "model.py").write_text(code)
    go = lambda *x: (monkeypatch.setattr(sys, "argv", ["run_model.py", "--model", str(tmp_path / "m"), "--inputs", str(tmp_path / "in"), "--out", str(tmp_path / "o"), *x]), R.main())
    go("--seed", "1")
    go("--seed", "1")
    with pytest.raises(SystemExit, match="another model"):
        go("--seed", "2")
    (tmp_path / "m" / "model.py").write_text(code + "#\n")
    with pytest.raises(SystemExit, match="another model"):
        go("--seed", "1")


def test_rerun_report(tmp_path):
    """Identical scores give a zero difference and the same E; noise is reported."""
    import types

    import tn25_rerun as T
    r = np.random.default_rng(3)
    n = 20_000
    flav = r.integers(0, 6, n)
    x = r.normal(size=(n, 4))
    x[np.arange(n), np.array([0, 1, 2, 2, 2, 3])[flav]] += 3
    p = (np.exp(x) / np.exp(x).sum(1)[:, None]).astype(np.float32)
    for d, q in (("same", p), ("noise", (p * np.exp(r.normal(0, 0.1, p.shape))).astype(np.float32))):
        (tmp_path / d).mkdir()
        np.savez(tmp_path / d / f"a_0_{n}.npz", rerun=q, released=p, flav=flav, pt=np.full(n, 50_000.0), abseta=np.zeros(n), electrons=flav % 2, seconds=1.0)
        T.report(types.SimpleNamespace(out=str(tmp_path / d)))
    a, b = (json.load(open(tmp_path / d / "report.json")) for d in ("same", "noise"))
    assert a["all"]["std"] == 0 and a["region_M_natural"]["E_rerun"] == a["region_M_natural"]["E_released"] >= 0.77
    assert b["all"]["std"] > 0.05


def test_guard_scatter():
    import guard_scatter as G

    def rep(s):
        g = [{"id": f"g{i}", "level": lv, "limit": lim, "ratio": 2.0, "sigma": 0.006, "run_scatter": 2 * s} for lv, lim in (("L2", 0.9), ("L3", 0.95)) for i in range(108)]
        return {"verdict": {"seeds": 3, "z": S.z_bonferroni(109), "guards": g}}
    small, large = G.analyse(rep(0.01))["summary"], G.analyse(rep(0.06))["summary"]
    assert small["L3"]["scatter_rms"] == pytest.approx(0.01) and small["L3"]["honest_model_passes"]["0.0"] > 0.999
    assert large["L2"]["honest_model_passes"]["0.0"] > 0.9 and large["L3"]["honest_model_passes"]["0.0"] < 0.05


@pytest.mark.parametrize("x", ["abc", "nan", "3/0", "-1", "1.5"])
def test_bad_record_is_a_wrong_call(x, capsys):
    with pytest.raises(SystemExit) as e:
        check.main(["--reference", "x", "--submission", "y", "--record", x])
    assert e.value.code == 2 and "argument --record" in capsys.readouterr().err


@pytest.mark.parametrize("kind", ["one-hot", "one-hot, 99.9% right", "one-hot, no information", "perfect", "half perfect", "always wrong", "two values", "nearly constant", "constant",
                                  "subnormal", "very sharp", "very flat"])
def test_calibration_of_extreme_input(kind):
    """The minimum is reached from any input, in few passes, and is confirmed by its gradient."""
    r = np.random.default_rng(6)
    n = 40_000
    y, g = r.integers(0, 6, n), r.integers(0, 100, n)
    c, e = S.LAB[y], np.eye(4)
    hit = lambda f: e[np.where(r.random(n) < f, c, r.integers(0, 4, n))]
    x = r.normal(size=(n, 4)) + 2 * e[c]
    x -= x.max(1, keepdims=True)
    p = {"one-hot": hit(0.9), "one-hot, 99.9% right": hit(0.999), "one-hot, no information": hit(0), "perfect": e[c], "half perfect": np.where((g % 2 == 0)[:, None], e[c], hit(0.9)),
         "always wrong": e[(c + 1) % 4], "two values": 0.1 + 0.6 * hit(0.7), "nearly constant": 0.25 + 1e-6 * x, "constant": 0.25 + 0 * x, "subnormal": hit(0.9) + 1e-42,
         "very sharp": np.exp(50 * x), "very flat": np.exp(1e-3 * x)}[kind]
    p, passes = (p / p.sum(1, keepdims=True)).astype(np.float32), [0]

    def blocks():
        passes[0] += 1
        for a in range(0, n, 2000):
            yield p[a:a + 2000], y[a:a + 2000], g[a:a + 2000], g[a:a + 2000] % 2
    out = S.calibrate(blocks)
    assert passes[0] <= 80
    for h in (0, 1):
        t, m = np.array(out["constants"][h]), g % 2 == h
        X, Y = S.log_ratios(p[m]), c[m]
        w = 1 / (4 * np.bincount(Y)[Y])
        q = np.exp(S.class_logp(X, t))[:, [0, 1, 3]] - np.stack([Y == 0, Y == 1, Y == 3], 1)
        grad = np.array([w @ (q * X).sum(1), *(w @ q)]) + 1e-6 * (t - [1, 0, 0, 0])
        if t[0] == 0.01:
            grad[0] = min(grad[0], 0)
        if t[0] == 100:
            grad[0] = max(grad[0], 0)
        assert 0.01 <= t[0] <= 100 and np.abs(grad).max() < 1e-9 * max(1, np.abs(X).max())


def test_no_verdict_without_convergence(monkeypatch):
    monkeypatch.setattr(S, "bounded_step", lambda t, g, h: np.full(4, 1e-6))
    y, g = np.arange(600) % 6, np.arange(600) // 6
    with pytest.raises(S.FitError):
        S.calibrate(lambda: iter([(np.full((600, 4), 0.25, np.float32), y, g, g % 2)]))


def test_one_line_errors(tmp_path):
    here = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
    json.dump({}, open(tmp_path / "s1.json", "w"))
    for cmd, want in (("reference.py histograms --work none", "holds no finished scan"), ("split_check.py --state s.json --only train --merge s1.json none.json", "none.json is not a usable"),
                      ("split_check.py --state s.json --only train --merge s1.json", "blocks are missing")):
        name, *args = cmd.split()
        r = subprocess.run([sys.executable, os.path.join(here, name), *args], cwd=tmp_path, capture_output=True, text=True)
        assert r.returncode == 1 and want in r.stdout + r.stderr and "Traceback" not in r.stderr


def test_calibration_keeps_the_digits_of_probabilities_close_to_one():
    """With 1 - P instead of the sum of the other probabilities, the gradient is too coarse here to reach the minimum."""
    J = [([0.999941468, 2.25005042e-05, 1.13070806e-08, 3.60205013e-05], 0, 0),
         ([3.11203635e-20, 0.994833052, 3.52497724e-31, 0.00516693573], 1, 0),
         ([3.11203635e-20, 0.994833052, 3.52497724e-31, 0.00516693573], 1, 0),
         ([1.68437432e-31, 5.85850602e-38, 1, 1.56888733e-28], 2, 0),
         ([8.13043682e-19, 1.00205735e-23, 0.985449016, 0.0145510035], 3, 0),
         ([1.68437432e-31, 5.85850602e-38, 1, 1.56888733e-28], 4, 0),
         ([1.68437432e-31, 5.85850602e-38, 1, 1.56888733e-28], 4, 0),
         ([1.72959467e-40, 9.47901549e-11, 1.35177627e-23, 1], 5, 0),
         ([0.00328680384, 0.00854394399, 3.82759763e-16, 0.988169253], 5, 0),
         ([1, 2.44060881e-17, 2.58766577e-40, 7.51011506e-17], 0, 1),
         ([9.59844804e-35, 0.981326759, 8.20623842e-36, 0.0186732616], 1, 1),
         ([1.4716481e-32, 2.0618755e-33, 1, 1.30778963e-33], 2, 1),
         ([1.68437432e-31, 5.85850602e-38, 1, 1.56888733e-28], 3, 1),
         ([1.68437432e-31, 5.85850602e-38, 1, 1.56888733e-28], 4, 1),
         ([1.72959467e-40, 9.47901549e-11, 1.35177627e-23, 1], 5, 1)]
    p, y, g = (np.array(v) for v in zip(*J))
    out = S.calibrate(lambda: iter([(p.astype(np.float32), y, g, g % 2)]))
    want = oracle.calibration([(a, int(b), int(k)) for a, b, k in zip(p.astype(np.float32), y, g)], (0,))
    assert np.allclose(np.array(out["constants"]), np.array(want["constants"], float), rtol=0, atol=1e-9) and abs(out["nll_after"][0] - float(want["nll_after"][0])) < 1e-12
