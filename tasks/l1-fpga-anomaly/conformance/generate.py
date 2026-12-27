"""Writes cases.json. The inputs are built here; every expected value is computed by the oracle tests/brute.py and none by check.py."""
import json
import math
import os
import sys
from fractions import Fraction as F

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, ".."))
sys.path.insert(0, HERE)
sys.path.insert(0, os.path.join(HERE, "..", "tests"))
from brute import SIMPLE, solve

RUNS, SIM, BKG = ["ZB_run396102", "ZB_run398183"], "SingleNeutrino_E-10-gun", ["recorded", "simulated"]
FAMILIES = [["T", ["GluGluHto2Tau_Par-MH-125", "VBFHto2Tau_Par-MH-125"]], ["Q", ["VBFHto2B_Par-MH-125", "VBFHTo2C_Par-MH-125"]],
            ["B", ["SUSYGluGluToBBHToBB_Par-M-120"]], ["M", ["WtoTauto3Mu"]], ["S", ["ggH-suep-decay"]], ["J", ["smj-case-A"]]]
COUNTED = [s for _, m in FAMILIES for s in m]
cases = []


def add(**case):
    case["expected"] = solve(case)
    cases.append(case)


def frac(x):
    x = F(x)
    return [x.numerator, x.denominator]


def thr(name, score, V, alpha):
    add(kind="threshold", name=name, score=score, V=V, alpha=alpha)


n = 40
base = [100 + i for i in range(n)]
zero = [0] * n
thr("all different", base, zero, [1, 10])
thr("exact tie at the threshold: four events with the score of the last allowed one", base[:34] + [200, 200, 200, 200, 300, 301], zero, [1, 10])
thr("tie broken by one unit", base[:34] + [200, 200, 199, 199, 300, 301], zero, [1, 10])
thr("one unit above the tie", base[:34] + [200, 200, 200, 201, 300, 301], zero, [1, 10])
thr("menu events with a high score do not use the allowance", base, [0] * 36 + [1] * 4, [1, 10])
thr("allowance 0: floor(40 / 41)", base, zero, [1, 41])
thr("allowance just reached: floor(40 / 40) = 1", base, zero, [1, 40])
thr("largest score 65535 can never pass t = 65535", [65535] * 5 + [0] * 35, zero, [1, 10])
thr("score 65534 and 65535", [65535] * 4 + [65534] * 1 + [0] * 35, zero, [1, 10])
thr("all scores 0", zero, zero, [1, 10])
thr("allowance not smaller than the number of events with V = 0: t = 0", [0, 1, 2, 3] * 10, [1] * 36 + [0] * 4, [1, 10])


def bound(name, full, parts, limit):
    add(kind="bound", name=name, full=frac(full), parts=[frac(p) for p in parts], limit=frac(limit))
    e = cases[-1]["expected"]
    e["bound_hex"] = e["bound"].hex()


L = F(11, 10)
a = F(1, 10000)
sp = [F(2) + d * a * u for d in (13, 4, 2, 1) for u in (1, -1)] + [F(2)] * 12   # 2 * (169 + 16 + 4 + 1) = 380
err = 19 * a                                                                    # sqrt(19 / 20 * 380) = 19
edge = L + F(17291, 10000) * err
bound("exact tie: bound equal to the limit", edge, sp, L)
bound("2^-60 below the tie, less than one binary64 step", edge - F(1, 2 ** 60), sp, L)
bound("2^-60 above the tie", edge + F(1, 2 ** 60), sp, L)
bound("one binary64 step below the tie", edge - F(1, 2 ** 52), sp, L)
bound("one binary64 step above the tie", edge + F(1, 2 ** 52), sp, L)
bound("no spread, value equal to the limit", L, [L] * 20, L)
bound("no spread, binary64 1.1 is above 11/10", F(1.1), [F(1.1)] * 20, L)
bound("no spread, one binary64 step below 1.1 is below 11/10", F(math.nextafter(1.1, 0)), [F(math.nextafter(1.1, 0))] * 20, L)
bound("value below the limit, large spread: must fail although the square is large", L - 1, sp, L)
bound("absolute gain of exactly 1 point", F(1, 100), [F(1, 100)] * 20, F(1, 100))

sigs = COUNTED


def judge(name, change, nseeds=3, refs=(430, 420, 410, 440), menu0=400, total=1000, spread=0, declared=0):
    """Reference: N = 1000 per signal, menu 400, 440 accepted; submission given by change(k, signal, background) -> count. refs may be one tuple
    for each background. spread is added to the submission in even groups and subtracted in odd ones."""
    N = {s: [total * 19 // 20] * 20 + [total] for s in sigs}
    menu = {s: [menu0 * 19 // 20] * 20 + [menu0] for s in sigs}
    ref = {"names": list(SIMPLE) + ["example_network"], "N": N, "menu": menu, "K": {}}
    for i, r in enumerate(ref["names"]):
        ref["K"][r] = {}
        for b in BKG:
            v = (refs[b] if isinstance(refs, dict) else refs)[i]
            ref["K"][r][b] = {s: [v * 19 // 20] * 20 + [v] for s in sigs}
    seeds = []
    for k in range(nseeds):
        seeds.append({b: {"K": {s: (lambda v: [v * 19 // 20 + (spread if g % 2 == 0 else -spread) for g in range(20)] + [v])(change(k, s, b)) for s in sigs}} for b in BKG})
    add(kind="judge", name=name, seeds=seeds, reference=ref, families=FAMILIES, declared=declared)


for d in (0, 1, 2):
    judge("L2: the mean holds, seed number %d of the list is the hardware seed, the second gains nothing" % (d + 1), lambda k, s, b: 400 if k == 1 else 500, declared=d)
    judge("L1: the mean holds, seed number %d of the list is the hardware seed, the last one misses by one event" % (d + 1), lambda k, s, b: 426 if k == 2 else 430, declared=d)
judge("L2: the hardware seed holds, the mean does not", lambda k, s, b: 440 if k == 0 else 400)
judge("L1 and L2: the hardware seed fails with simulated background only", lambda k, s, b: 420 if k == 0 and b == "simulated" else 445)
judge("L2: hardware seed at the tie, 36 = 0.9 * 40", lambda k, s, b: 436 if k == 0 else 440)
judge("L2: hardware seed one event below the tie", lambda k, s, b: 435 if k == 0 else 440)
judge("L1 and L2: product over two members for the hardware seed", lambda k, s, b: 440 if k or s not in sigs[:4] else 475 if s in (sigs[0], sigs[2]) else 422)
judge("never fires", lambda k, s, b: 400)
judge("equal to the best simple reference", lambda k, s, b: 430)
judge("L1 tie: added 27 = 0.9 * 30", lambda k, s, b: 427)
judge("L1 missed by one event", lambda k, s, b: 426)
judge("L2 tie: added 36 = 0.9 * 40", lambda k, s, b: 436)
judge("L2 on the mean of seeds: 35, 36, 37", lambda k, s, b: 435 + k)
judge("L2 missed by one event in one seed", lambda k, s, b: 436 - (k == 0))
judge("L3 tie: 484 = 1.1 * 440 in every group", lambda k, s, b: 484)
judge("L3 missed by one event in the full sample and the groups", lambda k, s, b: 483)
judge("L3: one seed below", lambda k, s, b: 480 if k == 1 else 500)
judge("L4 with recorded background, L3 with simulated", lambda k, s, b: 580 if b == "recorded" else 490)
judge("L4", lambda k, s, b: 580)
judge("L4 conditions in T, Q, B and M: M does not count, L3", lambda k, s, b: 580 if s in sigs[:6] else 400)
judge("L4 in T, Q, B and S, M fails everything", lambda k, s, b: 400 if s in ("WtoTauto3Mu", "smj-case-A") else 580)
judge("L4 in four of five, L3 only in M", lambda k, s, b: 490 if s == "WtoTauto3Mu" else 400 if s == "ggH-suep-decay" else 580)
judge("L4 conditions in M and three others, L3 everywhere", lambda k, s, b: 490 if s in ("ggH-suep-decay", "smj-case-A") else 580)
judge("M counts for L3: T, Q, B and M", lambda k, s, b: 490 if s in sigs[:6] else 400)
judge("L4 in three families only", lambda k, s, b: 580 if s in sigs[:5] else 400)
judge("families T and Q carried by one member: ratio holds, gain rule fails", lambda k, s, b: 900 if s in (sigs[0], sigs[2]) else 440 if s in (sigs[1], sigs[3], "ggH-suep-decay") else 580)
judge("L4 tie: 572 = 1.3 * 440", lambda k, s, b: 572)
judge("L4 missed by one event with simulated background", lambda k, s, b: 572 - (b == "simulated"))
judge("L4 with simulated background, L3 with recorded", lambda k, s, b: 580 if b == "simulated" else 490)
for lev, hi, lo in ((1, 430, 420), (2, 440, 430), (3, 490, 450), (4, 590, 500)):
    for b0 in BKG:
        judge("L%d met with %s background only" % (lev, b0), lambda k, s, b: hi if b == b0 else lo)
judge("L4: the first seed misses it", lambda k, s, b: 500 if k == 0 else 590)
judge("L4: the second seed misses it", lambda k, s, b: 500 if k == 1 else 590)
judge("L4: the last seed misses it", lambda k, s, b: 500 if k == 2 else 590)
judge("L3: only the last seed meets it", lambda k, s, b: 500 if k == 2 else 450)
judge("L3: ratios 1.05 and 1.2 of two members; the product counts", lambda k, s, b: 462 if s in (sigs[0], sigs[2]) else 528 if s in (sigs[1], sigs[3]) else 440 if s == "ggH-suep-decay" else 500)
judge("L1 and L2: mean over seeds first, then the product", lambda k, s, b: 400 if s in ("ggH-suep-decay", "smj-case-A") else 440 if s not in sigs[:4]
      else (475, 405, 440)[k] if s in (sigs[0], sigs[2]) else (405, 475, 440)[k])
judge("L1 and L2: the product of the means holds, the mean of the products does not", lambda k, s, b: 400 if s in ("ggH-suep-decay", "smj-case-A") else 440 if s not in sigs[:4]
      else (460, 420, 440)[k] if s in (sigs[0], sigs[2]) else (416, 456, 436)[k])
for lev_, xs, ys in ((2, (440, 480, 400), (440, 400, 480)), (2, (460, 420, 420), (460, 420, 420)), (1, (450, 414, 414), (450, 414, 414))):
    judge("L%d: %s; the declared seed alone holds" % (lev_, "the product of the means holds, the mean of the products does not" if xs != ys else "the mean of the products holds, the product of the means does not"),
          lambda k, s, b: 400 if s in ("ggH-suep-decay", "smj-case-A") else 440 if s not in sigs[:4] else xs[k] if s in (sigs[0], sigs[2]) else ys[k])
judge("best reference differs between the backgrounds", lambda k, s, b: 425, refs={"recorded": (430, 410, 405, 425), "simulated": (410, 430, 405, 425)})
judge("L3 with recorded background; with simulated background another reference is best and L3 fails", lambda k, s, b: 500, refs={"recorded": (430, 410, 405, 425), "simulated": (410, 480, 405, 425)})
judge("L1 with recorded background; with simulated background another simple reference is best and L1 fails", lambda k, s, b: 430, refs={"recorded": (430, 410, 405, 425), "simulated": (410, 480, 405, 425)})
judge("reference accepts nothing: its count is taken as 1", lambda k, s, b: 20, refs=(0, 0, 0, 0), menu0=0)
low = dict(refs=(200, 200, 200, 200), menu0=20, total=10000)
judge("gain 1.77 points; the bound uses the rows of each replicate", lambda k, s, b: 377, spread=10, **low)
judge("gain 1.81 points, same spread", lambda k, s, b: 381, spread=10, **low)
judge("gain 0.99 points of all rows, above 1 point of the rows not in the menu", lambda k, s, b: 299, refs=(200, 200, 200, 200), menu0=100, total=10000)
# such counts cannot come from data (a reference below the menu); they test that a level needs the lower ones and that `passed` does not
judge("impossible counts: L3 conditions hold, L1 conditions do not", lambda k, s, b: 490, menu0=500)
big = dict(refs=(4300, 4200, 4100, 4400), menu0=4000, total=10000)
judge("larger sample, L3 missed by one event: 4839 of 4840", lambda k, s, b: 4839, **big)
judge("larger sample, L4 missed by one event: 5719 of 5720", lambda k, s, b: 5719, **big)
judge("L3 in exactly four families, L1 nowhere else", lambda k, s, b: 484 if s in sigs[:6] else 400)
judge("geometric mean: one member of T and Q at 0.75, the other at 1.2 of the reference gain", lambda k, s, b: 430 if s in (sigs[0], sigs[2]) else 448 if s in (sigs[1], sigs[3]) else 440)
judge("L1 only: one member of T and Q gains nothing", lambda k, s, b: 400 if s in (sigs[0], sigs[2]) else 430)
judge("deterministic method, one score set", lambda k, s, b: 490, 1)

# SUEP-like acceptances: the ratio is large and the gain is below 1 point
judge("small acceptance: ratio 2, gain 9 of 1000", lambda k, s, b: 29, refs=(20, 20, 20, 20), menu0=20)
judge("small acceptance: ratio 1.5, gain exactly 10 of 1000 in the full sample and in every group", lambda k, s, b: 30, refs=(20, 20, 20, 20), menu0=20)
judge("reference gains nothing: its added count is taken as 1", lambda k, s, b: 401, refs=(400, 400, 400, 400))
judge("reference gains nothing and neither does the submission", lambda k, s, b: 400, refs=(400, 400, 400, 400))
# the best reference is chosen by the full counts and kept in the groups; the first of equal ones is taken
for swap in (0, 1):
    judge("two references with equal full counts and different groups, order %d" % swap, lambda k, s, b: 500, refs=(430, 440, 440, 430))
    r = cases[-1]["reference"]["K"]
    for b in BKG:
        for s in sigs:
            r["leading_eg" if swap else "second_muon"][b][s][:20] = [418 + (20 if i % 2 else -20) for i in range(20)]
    cases[-1]["expected"] = solve(cases[-1])

for name, rows, nt, nr in (("limits met exactly at 1.25 and 1.5", [[500, [80, 120]]], 4000000, [2000000, 2000000]),
                           ("transfer one event too high", [[501, [80, 120]]], 4000000, [2000000, 2000000]),
                           ("transfer exactly 0.8", [[320, [100, 100]]], 4000000, [2000000, 2000000]),
                           ("transfer one event too low", [[319, [100, 100]]], 4000000, [2000000, 2000000]),
                           ("run ratio exactly 0.67", [[400, [100, 67]]], 4000000, [2000000, 2000000]),
                           ("run ratio 0.66", [[400, [100, 66]]], 4000000, [2000000, 2000000]),
                           ("run ratio 1.51", [[400, [100, 151]]], 4000000, [2000000, 2000000]),
                           ("run ratio 0.668, above 0.67 it is not", [[1000, [1000, 668]]], 10000000, [5000000, 5000000]),
                           ("unequal runs: ratio 1.2 from 100 and 60 events", [[160, [100, 60]]], 1600000, [1066667, 533333]),
                           ("unequal runs: ratio 0.6 from 60 and 72 events", [[132, [60, 72]]], 1320000, [440000, 880000]),
                           ("no new event in the first run", [[400, [0, 100]]], 4000000, [2000000, 2000000]),
                           ("mean over seeds inside, one seed outside", [[600, [50, 100]], [400, [100, 100]], [400, [100, 100]]], 4000000, [2000000, 2000000]),
                           ("every seed far outside, both means perfect", [[100, [20, 180]], [700, [180, 20]], [400, [100, 100]]], 4000000, [2000000, 2000000]),
                           ("only the last seed breaks the transfer", [[400, [100, 100]], [400, [100, 100]], [501, [100, 100]]], 4000000, [2000000, 2000000]),
                           ("only the first seed breaks the run ratio", [[400, [100, 151]], [400, [100, 100]], [400, [100, 100]]], 4000000, [2000000, 2000000]),
                           ("no new event in the first run for the last seed only", [[400, [100, 100]], [400, [100, 100]], [400, [0, 100]]], 4000000, [2000000, 2000000]),
                           ("three seeds inside", [[320, [100, 67]], [500, [100, 150]], [400, [100, 100]]], 4000000, [2000000, 2000000])):
    add(kind="guard", name=name, rows=rows, n_test=nt, n_run=nr)

# whole counting step on columns given by a formula (SCORING.md section 9)
files = {}
for q, (part, s) in enumerate([("test", s) for s in RUNS + [SIM] + COUNTED] + [("valid", r) for r in RUNS]):
    n = {RUNS[0]: 50021, RUNS[1]: 70001, SIM: 90007}.get(s, 1009)
    files[part + "/" + s] = {"n": n, "a": 48271 + 2 * q, "b": 69621 + 6 * q, "menu_percent": 50 if s in COUNTED else 40,
                             "low": 60000 if s in COUNTED else 0, "span": 5536 if s in COUNTED else 60000 if (part, s) == ("valid", RUNS[1]) else 65536}
add(kind="evaluate", name="all counts from formula columns", files=files, pileup={"n": 90007, "a": 16807, "low": 50, "span": 30})

def choice_files(k, better=0, runs=20011):
    """Score files of seed k on valid. better: the signals get higher scores."""
    out = {}
    for q, s in enumerate(RUNS + COUNTED):
        sig = s in COUNTED
        out["valid/" + s] = {"n": 1003 + 7 * q if sig else runs + q, "a": 48271 + 2 * q + 1000 * k, "b": 69621 + 6 * q, "menu_percent": 30 if sig else 40, "low": 40000 + better if sig else 0, "span": 25536 - better if sig else 65536}      # at most 65535
    return out


c3 = [choice_files(k, x) for k, x in ((1, 0), (2, 3), (3, 0))]
for name_, sd, fl in (("three seeds", [1, 2, 3], c3), ("the same, listed in another order", [3, 1, 2], [c3[2], c3[0], c3[1]]), ("two equal seeds are best: the smaller number, not the first listed", [9, 4, 6], [choice_files(1, 9000), choice_files(1, 9000), choice_files(1, 0)]),
                      ("one seed", [5], c3[:1]), ("10 is larger than 9", [10, 9], c3[:1] * 2), ("allowance 0 with 9,000 events", [1, 2], [choice_files(k, 100 * k, 4001) for k in (1, 2)])):
    add(kind="declared_seed", name=name_, seeds=sd, files=fl, families=FAMILIES)

one = {"families": {f: {b: {"seeds": [{"ratio_product": x ** len(m), "gain": {s: 0 for s in m}} for x in xs]} for b, xs in zip(BKG, (v, u))}
                    for (f, m), v, u in zip(FAMILIES, ([1.4, 1.5], [1.2, 1.2], [1.3, 1.36], [1.4, 1.4], [2.0, 2.0], [0.9, 0.9]),
                                            ([1.5, 1.4], [1.1, 1.3], [1.3, 1.5], [1.4, 1.4], [0.8, 0.8], [1.6, 1.6]))}}
good = {"rate_transfer_ok": True, "run_ratio_ok": True}
P = "passed"
for name, lev, g, det, n, hw in (("three seeds, declared seed passed", 3, good, False, 3, P), ("two seeds", 3, good, False, 2, P), ("one seed", 3, good, False, 1, P),
                                 ("one score set of a deterministic method", 3, good, True, 1, P), ("no evidence for the declared seed", 3, good, False, 3, "not supplied"),
                                 ("declared seed failed", 3, good, False, 3, "failed: slack"), ("failed evidence, deterministic method", 4, good, True, 1, "failed: LUT"),
                                 ("rate transfer broken", 4, dict(good, rate_transfer_ok=False), False, 3, P),
                                 ("run ratio broken", 4, dict(good, run_ratio_ok=False), False, 3, P), ("no physics level", 0, good, False, 5, P), ("three seeds, two of them nearly identical: two count", 4, good, False, 2, P)):
    add(kind="verdict", name=name, judgement=dict(one, physics_level=lev), guards=g, deterministic=det, n_seeds=n, hardware=hw)

weak = {"families": {f: {b: {"seeds": [{"ratio_product": x ** len(m), "gain": {s: 0 for s in m}} for x in (1.31, 3.0, 3.0)]} for b in BKG} for f, m in FAMILIES}}
for name_, xs in (("score: 3.0 for the first seed, 1.31 for the second", (3.0, 1.31, 3.0)), ("score: 3.0 for the first seeds, 1.31 for the last", (3.0, 3.0, 1.31))):
    add(kind="verdict", name=name_, judgement=dict({"families": {f: {b: {"seeds": [{"ratio_product": x ** len(m), "gain": {s: 0 for s in m}} for x in xs]} for b in BKG} for f, m in FAMILIES}}, physics_level=4), guards=good, deterministic=False, n_seeds=3, hardware=P)
add(kind="verdict", name="score: 1.31 for the first seed and 3.0 for the others", judgement=dict(weak, physics_level=4), guards=good, deterministic=False, n_seeds=3, hardware=P)

ok = {"method": "m", "deterministic": False, "seeds": [1, 2, 3], "test_evaluations": 1, "models_trained": 3, "compute": "x", "public_material": "none", "architecture": "a"}
for name, m in (("complete", ok), ("one seed is accepted (and has no level)", dict(ok, seeds=[4])), ("no models trained, not deterministic", dict(ok, models_trained=0)), ("fewer models trained than seeds", dict(ok, models_trained=2)), ("negative count, deterministic", dict(ok, models_trained=-1, deterministic=True, seeds=[0])), ("no models trained, deterministic", dict(ok, models_trained=0, deterministic=True, seeds=[0])),
                ("equal_runs_explained with blanks only is accepted", dict(ok, equal_runs_explained=" \t")),
                ("text fields of one letter", dict(ok, compute="c")), ("compute empty", dict(ok, compute="")), ("method empty", dict(ok, method="")), ("public_material empty", dict(ok, public_material="")), ("architecture empty", dict(ok, architecture="")),
                ("method with blanks only", dict(ok, method=" \t\n")), ("equal_runs_explained given", dict(ok, equal_runs_explained="x")), ("equal_runs_explained null", dict(ok, equal_runs_explained=None)), ("equal_runs_explained true", dict(ok, equal_runs_explained=True)), ("public_material missing", {k: v for k, v in ok.items() if k != "public_material"}), ("models_trained missing", {k: v for k, v in ok.items() if k != "models_trained"}), ("deterministic missing", {k: v for k, v in ok.items() if k != "deterministic"}), ("additional field", dict(ok, note=1)),
                ("not an object", [ok]), ("null field", dict(ok, method=None)), ("missing field", {k: v for k, v in ok.items() if k != "compute"}),
                ("true is not an integer", dict(ok, test_evaluations=True)), ("1 is not true", dict(ok, deterministic=1)), ("float count", dict(ok, models_trained=3.0)),
                ("no seeds", dict(ok, seeds=[])), ("repeated seed", dict(ok, seeds=[1, 1, 2])), ("negative seed", dict(ok, seeds=[-1, 1, 2])),
                ("true as seed", dict(ok, seeds=[True, 2, 3])), ("float as second seed", dict(ok, seeds=[1, 2.0, 3])), ("largest integer 2147483647", dict(ok, seeds=[2147483647], models_trained=2147483647, test_evaluations=2147483647)), ("seed 2147483648", dict(ok, seeds=[2147483648])),
                ("models_trained 2147483648", dict(ok, models_trained=2147483648)), ("test_evaluations 2147483648", dict(ok, test_evaluations=2147483648)), ("test never evaluated", dict(ok, test_evaluations=0)), ("negative count", dict(ok, models_trained=-1)),
                ("deterministic with two sets", dict(ok, deterministic=True, seeds=[0, 1])), ("deterministic with one set", dict(ok, deterministic=True, seeds=[0])),
                ("hardware seed not named", dict(ok, seeds=[7, 2, 5])), ("hardware seed named", dict(ok, hardware_seed=3)),
                ("hardware seed not in the list", dict(ok, hardware_seed=4)), ("hardware seed null", dict(ok, hardware_seed=None)),
                ("hardware seed true", dict(ok, hardware_seed=True)), ("hardware seed 1.0", dict(ok, hardware_seed=1.0)), ("architecture missing", {k: v for k, v in ok.items() if k != "architecture"})):
    add(kind="manifest", name=name, manifest=m)

T = json.dumps(ok)
for name, t in (("complete", T), ("repeated key with equal values", T[:-1] + ', "method": "m"}'), ("repeated key with different values", T[:-1] + ', "seeds": [1, 2, 4]}'),
                ("repeated key inside an additional field", T[:-1] + ', "note": {"a": 1, "a": 1}}'), ("exponent form is not an integer", T.replace('"models_trained": 3', '"models_trained": 3e0')),
                ("minus zero is zero", T.replace("[1, 2, 3]", "[-0, 2, 3]")), ("zero and minus zero are the same seed", T.replace("[1, 2, 3]", "[0, -0, 3]")),
                ("integer with 40 digits", T.replace('"models_trained": 3', '"models_trained": ' + "9" * 40)), ("NaN in an additional field", T[:-1] + ', "note": NaN}'),
                ("Infinity in an additional field", T[:-1] + ', "note": -Infinity}'), ("not finished", T[:-1]), ("text after the object", T + " x"), ("empty", ""), ("a list", "[" + T + "]")):
    add(kind="manifest_text", name=name, text=t)
for name, t in (("Infinity without a sign", T[:-1] + ', "note": Infinity}'), ("leading zero", T.replace("[1, 2, 3]", "[01, 2, 3]")), ("tab character inside a string", T.replace('"m"', '"m\tm"')),
                ("tab written as an escape", T.replace('"m"', '"m\\tm"')), ("byte order mark", "\ufeff" + T), ("repeated key, once written with an escape", T[:-1] + ', "\\u006dethod": "m"}'),
                ("blanks around the object", " \r\n" + T + "\n"), ("comma after the last field", T[:-1] + ",}"), ("plus sign", T.replace("[1, 2, 3]", "[+1, 2, 3]"))):
    add(kind="manifest_text", name=name, text=t)
raw = T.replace('"m"', '"\u00e4"').encode("utf-8")
raw = raw if b"\xc3\xa4" in raw else T.encode().replace(b'"m"', b'"\xc3\xa4"')
for name, t in (("valid UTF-8", raw), ("invalid UTF-8", raw.replace(b"\xc3\xa4", b"\xe4")), ("UTF-16", T.encode("utf-16-le")), ("byte order mark, as bytes", b"\xef\xbb\xbf" + raw)):
    add(kind="manifest_text", name=name, hex=t.hex())
HEAD = ("Method", "Hardware seed", "What was tried", "Artefact checks and results", "Public material", "Evaluations of the test part", "Signature")
S = "# Signed statement\n" + "".join("## %s\n%s\n" % (h, "my method, with words" if h == "Method" else "text") for h in HEAD)
template = open(os.path.join(HERE, "..", "statement_template.md"), encoding="utf-8").read()
for name, t in (("complete", S), ("missing", None), ("empty", ""), ("only blanks and line ends", " \n\n"), ("TODO", "TODO"), ("template without changes", template), ("template, only the marks removed", template.replace("[FILL IN", "[")),
                ("template with the method, only the marks removed", template.replace("[FILL IN", "[my method")), ("one mark left", S + "[FILL IN: x]\n"), ("text of another method", S.replace("my method", "the example")), ("method named in another section only", S.replace("my method", "x").replace("text", "my method")),
                ("lines end with carriage return and line feed", S.replace("\n", "\r\n")), ("blanks behind the headings", S.replace("Method\n", "Method \t\n")), ("nothing in one section", S.replace("## Signature\ntext\n", "## Signature\n \t\r\n")),
                ("nothing in the first section", S.replace("my method, with words", "")), ("other order", "# x\n" + "".join("## %s\nmy method\n" % h for h in HEAD[::-1])), ("additional section", S + "## More\nx\n"), ("heading twice", S + "## Signature\nx\n"),
                ("additional section with nothing in it", S + "## More\n"), ("two blanks after the marks of a heading", S.replace("## Method", "##  Method")), ("lines with one or three marks do not end a section", S.replace("## Signature\ntext", "## Signature\n### x")), ("a line with one mark does not end a section", S.replace("## Signature\ntext", "## Signature\n# x")),
                ("carriage return alone does not end a line", S.replace("## Signature\n", "## Signature\r")), ("line separator U+2028 does not end a line", S.replace("## Signature\n", "## Signature\u2028")), ("additional heading twice", S + "## More\nx\n## More\ny\n"), ("heading without a blank", S.replace("## Signature", "##Signature")), ("a line ##x is no heading", S.replace("## Signature\ntext", "## Signature\n##x")), ("heading of level 3", S.replace("## Signature", "### Signature")), ("heading with a small letter", S.replace("## Signature", "## signature")), ("form feed is not white space here", S.replace("## Signature\ntext", "## Signature\n\x0c")), ("one letter", S.replace("## Signature\ntext", "## Signature\nx"))) \
        + tuple(("section missing: " + h, S.replace("## " + h, "")) for h in HEAD):
    add(kind="statement", name=name, method=" my method\n", hex=None if t is None else t.encode("utf-8").hex())
add(kind="statement", name="not UTF-8", method="my method", hex=S.encode().hex() + "ff")
for name, q in (("complete", ["manifest.json", "statement.md", "seed1", "seed2", "seed3", "model", "training"]), ("a fourth seed that is not listed", ["seed1", "seed2", "seed3", "seed4"]), ("leading zero", ["seed01", "seed1", "seed2", "seed3"]),
                ("copy of a seed", ["seed1", "seed1 copy", "seed2", "seed3"]), ("file with such a name", ["seed1", "seed2", "seed3", "seeds.txt"]), ("another name", ["seed1", "seed2", "seed3", "old_seed4"]), ("capital letter", ["seed1", "seed2", "seed3", "Seed4"]), ("a listed seed without a folder is not found here", ["seed1", "seed3"])):
    add(kind="layout", name=name, names=q, seeds=[1, 2, 3])
for q in (1, 1999, 2000, 2001, 39690):
    add(kind="fixed_rows", name="%d rows" % q, rows=q)

def npy(data, n=None, descr="'<u2'", fortran="False", shape=None, magic=b"\x93NUMPY\x01\x00", text=None):
    """A score file in hexadecimal; data: hexadecimal values."""
    h = text or "{'descr': %s, 'fortran_order': %s, 'shape': %s, }" % (descr, fortran, shape or "(%d,)" % (len(data) // 4 if n is None else n))
    h += " " * (-(len(h) + 11) % 64) + "\n"
    return (magic + len(h).to_bytes(2, "little") + h.encode("latin-1")).hex() + data


names = ["%s_%s.npy" % (p, s) for p, s in [("test", s) for s in RUNS + [SIM] + COUNTED] + [("valid", r) for r in RUNS + COUNTED]]
rows = {f: 2 for f in names}
raws = [{f: "%02x00%02xff" % (i + 1, 16 * k) for i, f in enumerate(names)} for k in range(3)]
sets = [{f: npy(v) for f, v in x.items()} for x in raws]
for name, q in (("complete", sets), ("an additional file is ignored", [dict(x, extra="00") for x in sets]), ("one file missing in the second seed", [sets[0], {f: v for f, v in sets[1].items() if f != names[12]}, sets[2]]),
                ("one row too few", [dict(sets[0], **{names[3]: npy("0100")})] + sets[1:]), ("one byte too many", [dict(sets[0], **{names[3]: npy("0100010000", 2)})] + sets[1:]),
                ("one row too many", [dict(sets[0], **{names[3]: npy("010001000200")})] + sets[1:]), ("empty file", [dict(sets[0], **{names[0]: ""})] + sets[1:]),
                ("all scores of one seed equal", [sets[0], {f: npy("05000500") for f in names}, sets[2]]), ("constant in each file, different between files", [{f: npy("%02x00%02x00" % (i, i)) for i, f in enumerate(names)}]),
                ("the first score of every file is equal, the others are not", [{f: npy("05000600") for f in names}]), ("first and third seed identical", [sets[0], sets[1], sets[0]]), ("identical scores, different additional file", [sets[0], dict(sets[0], extra="01")]),
                ("test scores equal, valid scores not", [dict({f: npy("05000500") for f in names}, **{names[11]: npy("05000600")})]), ("identical test scores, different valid scores", [sets[0], dict(sets[0], **{names[12]: npy("01000200")})])):
    for ex in (False, True)[:1 + ("identical" in name)]:
        add(kind="score_files", name=name + (", explained" if ex else ""), rows=rows, equal_runs_explained=ex, seeds=q)
f, v = names[3], raws[0][names[3]]
one_file = lambda x: [dict(sets[0], **{f: x})]
for name, x in (("raw values without a header", v), ("signed integers", npy(v, descr="'<i2'")), ("big-endian integers", npy(v, descr="'>u2'")), ("float16", npy(v, descr="'<f2'")), ("uint32", npy(v + v, 2, descr="'<u4'")), ("uint8", npy(v[:4], 2, descr="'|u1'")),
                ("two dimensions", npy(v, shape="(2, 1)")), ("shape without comma", npy(v, shape="(2)")), ("shape as a list", npy(v, shape="[2]")), ("Fortran order", npy(v, fortran="True")), ("format 2.0", npy(v, magic=b"\x93NUMPY\x02\x00")), ("other magic", npy(v, magic=b"\x93NUMPX\x01\x00")),
                ("record type", npy(v, descr="[('a', '<u2')]")), ("additional header key", npy(v, text="{'descr': '<u2', 'fortran_order': False, 'shape': (2,), 'x': 1}")), ("header key missing", npy(v, text="{'descr': '<u2', 'shape': (2,)}")),
                ("header keys in another order", npy(v, text="{'shape': (2,), 'fortran_order': False, 'descr': '<u2'}")), ("header cut", npy(v)[:60]), ("header not readable", npy(v, text="{'descr': ")), ("header is a list", npy(v, text="['descr', 'fortran_order', 'shape']")),
                ("one byte less", npy(v)[:-2]), ("one byte more", npy(v) + "00"), ("two bytes more", npy(v) + "0000"), ("uint8, data of the right length", npy(v, descr="'|u1'")), ("no data", npy("", 2)), ("wrong number in the header", npy(v, 1)), ("dtype =u2", npy(v, descr="'=u2'")), ("dtype u2", npy(v, descr="'u2'")), ("dtype uint16", npy(v, descr="'uint16'")), ("repeated header key", npy(v, text="{'descr': '<u2', 'fortran_order': False, 'shape': (2,), 'descr': '<u2'}")),
                ("repeated header key, the first value is wrong", npy(v, text="{'shape': (3,), 'descr': '<u2', 'fortran_order': False, 'shape': (2,)}")), ("text after the dictionary", npy(v, text="{'descr': '<u2', 'fortran_order': False, 'shape': (2,)} x")), ("comment after the dictionary", npy(v, text="{'descr': '<u2', 'fortran_order': False, 'shape': (2,)} # x")),
                ("double quotes", npy(v, text='{"descr": "<u2", "fortran_order": False, "shape": (2,)}')), ("blanks inside the shape", npy(v, shape="( 2 , )")), ("no blanks", npy(v, text="{'descr':'<u2','fortran_order':False,'shape':(2,)}")), ("two commas at the end", npy(v, text="{'descr': '<u2', 'fortran_order': False, 'shape': (2,),,}")),
                ("number in another notation", npy(v, shape="(0x2,)")), ("fortran_order 0", npy(v, fortran="0"))):
    add(kind="score_files", name="file format: " + name, rows=rows, equal_runs_explained=False, seeds=one_file(x))
big = {f: 100 if f == names[0] else 10 for f in names}       # 200 test events, 20 other ones
col = lambda f, k, n: "".join("%02x%02x" % ((i * 7 + k) % 251, 1) for i in range(n))
A = {f: col(f, 0, n) for f, n in big.items()}
for name, d in (("198 of 200 test scores equal: allowed", 2), ("199 of 200 test scores equal: nearly identical", 1)):
    B = dict(A, **{names[0]: "0000" * d + A[names[0]][4 * d:]})
    for ex in (False, True):
        for other in ("", ", all other scores different"):
            B2 = dict(B, **{f: "0200" * 10 for f in names[11:]}) if other else B
            add(kind="score_files", name=name + other + (", explained" if ex else ""), rows=big, equal_runs_explained=ex, seeds=[{f: npy(v) for f, v in x.items()} for x in (dict({f: "0300" * n for f, n in big.items()}, **{names[1]: "0400" * 10}), A, B2)])

B = {f: "".join(x[4 * i:4 * i + 2] + "02" if f == names[0] and i < 3 else x[4 * i:4 * i + 4] for i in range(len(x) // 4)) for f, x in A.items()}
add(kind="score_files", name="3 of 200 test scores differ, each in one byte only: scores are compared, not bytes", rows=big, equal_runs_explained=False, seeds=[{f: npy(x) for f, x in q.items()} for q in (A, B)])
C2 = {f: "0700" * (n - 1) + "0800" for f, n in big.items()}
for name, q in (("four identical seeds", (A, A, A, A)), ("second and fourth seed identical", (C2, A, B, A)), ("first equal to the third, second to the fourth", (A, C2, A, C2))):
    add(kind="score_files", name=name + ", explained: order of the pairs", rows=big, equal_runs_explained=True, seeds=[{f: npy(x) for f, x in y.items()} for y in q])

# seed 2 is nearly identical to seed 1, and seed 3 to seed 2 only: every earlier seed counts, also one that is itself not counted
D2 = dict(A, **{names[0]: "0000" * 1 + A[names[0]][4:]})
D3 = dict(D2, **{names[0]: "0000" * 2 + A[names[0]][8:]})
add(kind="score_files", name="a chain: the second is nearly identical to the first, the third only to the second, explained", rows=big, equal_runs_explained=True, seeds=[{f: npy(x) for f, x in y.items()} for y in (A, D2, D3)])
halves = {f: "".join(x[4 * i:4 * i + 2] + "03" for i in range(len(x) // 4)) for f, x in A.items()}
add(kind="score_files", name="the low bytes of all scores are equal, the high bytes are not", rows=big, equal_runs_explained=False, seeds=[{f: npy(x) for f, x in y.items()} for y in (A, halves)])
mixed = {f: "".join(x[4 * i:4 * i + 2] + ("03" if i < 2 and f == names[0] else x[4 * i + 2:4 * i + 4]) for i in range(len(x) // 4)) for f, x in A.items()}
add(kind="score_files", name="2 of 200 scores differ, each in one byte: 99 % of the scores and 99.5 % of the bytes are equal", rows=big, equal_runs_explained=False, seeds=[{f: npy(x) for f, x in y.items()} for y in (A, mixed)])
for name, t_ in (("tab before the dictionary", "\t{'descr': '<u2', 'fortran_order': False, 'shape': (2,)}"), ("tab after the dictionary", "{'descr': '<u2', 'fortran_order': False, 'shape': (2,)}\t"), ("carriage return after the dictionary", "{'descr': '<u2', 'fortran_order': False, 'shape': (2,)}\r"),
                 ("tab between the parts", "{'descr':\t'<u2', 'fortran_order': False, 'shape': (2,)}"), ("line feed between the parts", "{'descr': '<u2',\n'fortran_order': False, 'shape': (2,)}"), ("carriage return between the parts", "{'descr': '<u2',\r'fortran_order': False, 'shape': (2,)}"),
                 ("blanks and a line feed before the dictionary", " \n {'descr': '<u2', 'fortran_order': False, 'shape': (2,)}")):
    add(kind="score_files", name="file format: " + name, rows=rows, equal_runs_explained=False, seeds=one_file(npy(v, text=t_)))

for i_ in (13, 20):
    add(kind="score_files", name="missing file: " + names[i_], rows=rows, equal_runs_explained=False, seeds=[{f: v for f, v in sets[0].items() if f != names[i_]}] + sets[1:])
add(kind="score_files", name="only the last signal file of valid is not constant: accepted", rows=rows, equal_runs_explained=False, seeds=[dict({f: npy("05000500") for f in names}, **{names[20]: npy("05000600")})])

add(kind="menu", name="OR of all columns", columns={"L1_A": [0, 1, 0, 1], "L1_B": [0, 0, 1, 1], "L1bit": [0, 1, 1, 1]})
add(kind="menu", name="a column of one list only counts", columns={"L1_A": [0, 0, 0], "L1_only_in_data": [0, 1, 0], "L1bit": [0, 1, 0]})
add(kind="menu", name="L1bit true without an algorithm: installation error", columns={"L1_A": [0, 1, 0], "L1bit": [0, 1, 1]})
add(kind="menu", name="L1bit false with an algorithm: installation error", columns={"L1_A": [0, 1, 1], "L1bit": [0, 1, 0]})
for n in (1, 20, 21, 41):
    add(kind="sample", name="%d rows" % n, rows=n)
for name, q in (("level", dict(refused=False, level=3, score=1.123456, sample=False)), ("no level", dict(refused=False, level=0, score=0.9, sample=False)),
                ("sample mode", dict(refused=False, level=4, score=1.5, sample=True)), ("refused, level and score given must not appear", dict(refused=True, level=3, score=1.2, sample=False)),
                ("rounding up", dict(refused=False, level=1, score=0.999996, sample=False))):
    for a_, b_ in ((False, False), (True, False), (False, True), (True, True)):
        add(kind="output", name="%s; rerun of scores %s, of hardware %s" % (name, "yes" if a_ else "no", "yes" if b_ else "no"), scores_verified=a_, hardware_verified=b_, test_evaluations=7, **q)

D = os.path.join(HERE, "..", "tests", "fixtures", "pass")
hw = {f: open(os.path.join(D, f), encoding="utf-8").read() for f in ("utilization.rpt", "timing.rpt", "route_status.rpt", "clocks.rpt", "build.json", "simulation.json")}
marked = dict(hw)
hw = {f: "\n".join(x for x in t.split("\n") if "HAND-WRITTEN" not in x) for f, t in hw.items()}       # with this mark the evidence is refused
PKG, CORE = {"l1_top.v": "TOP", "build.tcl": "TCL", "clock.xdc": "XDC"}, {"l1_core.v": "CORE"}


def hardware(name, f=None, old=None, new=None, files=None):
    t = dict(hw) if files is None else files
    if f:
        assert old in t[f], (name, old)
        t[f] = t[f].replace(old, new, 1)
    add(kind="hardware", name=name, files=t, events=252000, scores_sha256="SHA", package=PKG, core=CORE)


U, C = "utilization.rpt", "simulation.json"
for total_, icarus_ in ((700, 700), (700, 5000), (700, 699), (4999, 4999), (4999, 5000), (5000, 5000), (5001, 5001), (252000, 5001), (252000, 252000)):
    add(kind="hardware", name="%d events, %d of them with Icarus" % (total_, icarus_), files=dict(hw, **{C: hw[C].replace("252000", str(total_)).replace('"icarus_events": 5000', '"icarus_events": %d' % icarus_)}), events=total_, scores_sha256="SHA", package=PKG, core=CORE)
row = lambda n, v: "| %s | %5s" % (n.ljust(26), v)
hardware("all conditions hold; the table of the dies is not read")
add(kind="hardware", name="no folder", files=None, events=252000, scores_sha256="SHA", package=PKG, core=CORE)
for f in ("utilization.rpt", "timing.rpt", "route_status.rpt", "clocks.rpt"):
    hardware("fixture of the package: " + f, files=dict(hw, **{f: marked[f]}))
hardware("mark of a fixture in build.json", files=dict(hw, **{"build.json": hw["build.json"].replace("{", '{"x": "HAND-WRITTEN", ', 1)}))
for name, c_ in (("the core folder has another file", {"l1_core.v": "OTHER"}), ("the core folder has one file more", {"l1_core.v": "CORE", "rom.mem": "ROM"}), ("no core folder", None), ("empty core folder", {})):
    add(kind="hardware", name=name, files=dict(hw), events=252000, scores_sha256="SHA", package=PKG, core=c_)
add(kind="hardware", name="empty core folder and empty lists", files=dict(hw, **{f: hw[f].replace('{"l1_core.v": "CORE"}', "{}") for f in ("build.json", "simulation.json")}), events=252000, scores_sha256="SHA", package=PKG, core={})
add(kind="hardware", name="two core files", files=dict(hw, **{f: hw[f].replace('{"l1_core.v": "CORE"}', '{"rom.mem": "ROM", "l1_core.v": "CORE"}') for f in ("build.json", "simulation.json")}), events=252000, scores_sha256="SHA", package=PKG, core={"l1_core.v": "CORE", "rom.mem": "ROM"})
for f, old, new in (("build.json", "TOP", "T0P"), ("build.json", "TCL", "TKL"), ("build.json", "XDC", "XDX"), ("build.json", ', "clock.xdc": "XDC"', ""), ("build.json", '"CORE"', '"C0RE"'), ("simulation.json", '"CORE"', '"C0RE"'), ("build.json", '"core"', '"kern"'), ("build.json", '"package"', '"pack"')):
    hardware("source file hash: %s, %s instead of %s" % (f, new or "nothing", old), f, old, new)
hardware("empty folder", files={})
hardware("a file is missing", files={f: v for f, v in hw.items() if f != "clocks.rpt"})
for name, label, old, new in (("LUT at the limit", "CLB LUTs", 15000, 20000), ("LUT above the limit", "CLB LUTs", 15000, 20001), ("FF at the limit", "  Register as Flip Flop", 8000, 20000), ("FF above the limit", "  Register as Flip Flop", 8000, 20001),
                              ("one latch", "  Register as Latch", 0, 1), ("DSP at the limit", "DSPs", 10, 64), ("DSP above the limit", "DSPs", 10, 65), ("16 block RAM tiles", "Block RAM Tile", 12.5, 16),
                              ("16.5 block RAM tiles", "Block RAM Tile", 12.5, 16.5), ("one UltraRAM", "URAM", 0, 1), ("repeated row with another value", "  LUT as Memory", 100, 101)):
    hardware(name, U, row(label, old), row(label, new))
hardware("row with a star", U, row("CLB LUTs", 15000), row("CLB LUTs*", 15000))
hardware("row missing", U, "| DSPs ", "| XDSPs")
hardware("one value of a repeated row is negative", U, row("DSPs", 10), row("DSPs", -10))
hardware("a negative number in a row that is not contradicted", U, row("DSPs", 10), row("DSPs", -10)) if hw[U].count(row("DSPs", 10)) == 1 else None
edit_negative = {f: t.replace(row("DSPs", 10), row("DSPs", -10)) for f, t in hw.items()}
hardware("a negative number in every row of one label", files=edit_negative)
hardware("other part", U, "figd2104-2-e", "figd2104-2LV-e")
hardware("part without dashes", U, "xcu250-figd2104-2-e", "xcu250figd2104-2-e")
hardware("utilization: device without speed grade", U, "xcu250-figd2104-2-e", "xcu250-figd2104")
hardware("the mark in small letters is not the mark", files=dict(hw, **{"build.json": hw["build.json"].replace("{", '{"x": "hand-written", ', 1)}))
hardware("not routed", U, "Routed", "Synthesized")
hardware("placed only, timing", "timing.rpt", "Routed", "Physopt postPlace")
hardware("optimised after routing", U, "Routed", "Physopt postRoute")
hardware("optimised after routing, timing", "timing.rpt", "Routed", "Physopt postRoute")
hardware("other tool version", U, "v.2025.1", "v.2025.2")
hardware("update of the tool version in one report only", U, "v.2025.1", "v.2025.1.1")
hardware("timing from another tool version", "timing.rpt", "v.2025.1", "v.2024.2")
for name, old, new in (("setup slack 0", " 0.312", " 0.000"), ("setup slack below 0", " 0.312", "-0.001"), ("hold slack below 0", " 0.041", "-0.001"), ("pulse-width slack below 0", " 2.225", "-0.001"), ("slack NA", " 0.312", "    NA"), ("slack NaN", " 0.312", "   nan"),
                       ("no summary", "WNS(ns)", "XXX(ns)")):
    hardware(name, "timing.rpt", old, new)
hardware("nets with routing errors", "route_status.rpt", "errors.......... :           0", "errors.......... :           1")
hardware("a net not routed", "route_status.rpt", "routed nets............. :       20000", "routed nets............. :       19999")
hardware("second clock with a path as name", "clocks.rpt", "clk    5.000       {0.000 2.500}  P           {clk}\n", "clk    5.000       {0.000 2.500}  P           {clk}\na/b[0]  2.500       {0.000 1.250}  P,G         {x}\n")
hardware("clock of 5.001 ns", "clocks.rpt", "5.000", "5.001")
hardware("text after the clock table is not read", "clocks.rpt", "{clk}\n", "{clk}\n\nGenerated Clock     : none\nfast   2.500\n")
hardware("build with another part", "build.json", "2-e", "3-e")
for name, old, new in (("latency 11", "edges\": 10", "edges\": 11"), ("latency 0", "edges\": 10", "edges\": 0"), ("interval 6", "ii\": 5", "ii\": 6"), ("latency not constant", "latency_errors\": 0", "latency_errors\": 1"), ("one event missing", "252000", "251999"),
                       ("released form differs", "released\": 0", "released\": 1"), ("canonical form differs", "canonical\": 0", "canonical\": 1"), ("order matters", "shuffled\": 0", "shuffled\": 1"), ("other score files", "SHA", "SHB"), ("one mismatch with Icarus", "icarus\": 0", "icarus\": 1"), ("4,999 events with Icarus", "icarus_events\": 5000", "icarus_events\": 4999"), ("Icarus mismatches missing", "mismatches_icarus", "mismatches_x"), ("Icarus events missing", "icarus_events", "x"),
                       ("latency true", "edges\": 10", "edges\": true"), ("not JSON", "}", "")):
    hardware(name, C, old, new)



def edit(name, *changes):
    """changes: (file, function of its text)."""
    t = dict(hw)
    for f, g in changes:
        new = g(t[f])
        assert new != t[f], name
        t[f] = new
    add(kind="hardware", name=name, files=t, events=252000, scores_sha256="SHA", package=PKG, core=CORE)


TIM, CLK, ROU, BLD = "timing.rpt", "clocks.rpt", "route_status.rpt", "build.json"
swap = lambda a, b: lambda t: t.replace(a, b, 1 if a == "{" else -1)
line = lambda t, start: next(x for x in t.split("\n") if x.strip().startswith(start))
after = lambda start, new: lambda t: t.replace(line(t, start), line(t, start) + "\n" + new, 1)
every = lambda a, b: [(U, swap(a, b)), (TIM, swap(a, b)), (BLD, swap(a[2:] if a[:2] == "v." else a, b[2:] if b[:2] == "v." else b))]
edit("update 2025.1.1 in both reports and build.json", *every("v.2025.1", "v.2025.1.1"))
edit("2025.10 everywhere", *every("v.2025.1", "v.2025.10"))
edit("2025.1. with nothing behind it", *every("v.2025.1", "v.2025.1."))
edit("build.json from another version", (BLD, swap("2025.1", "2024.2")))
edit("build.json 2025.1.1, reports 2025.1", (BLD, swap("2025.1", "2025.1.1")))
edit("timing 2025.1.1, utilization and build.json 2025.1", (TIM, swap("v.2025.1", "v.2025.1.1")))
edit("two tool versions in one head", (U, after("| Tool Version", "| Tool Version : Vivado v.2025.1.1 (lin64) Build 0000001")))
edit("two design states in one head", (TIM, after("| Design State", "| Design State : Synthesized")))
edit("the same design state twice", (TIM, after("| Design State", "| Design State : Routed")))
for key, value in (("Tool Version", "Vivado v.2025.1 (lin64) Build 0000001"), ("Tool Version", "Vivado v.2024.2"), ("Design State", "Synthesized"), ("Device", "xcvu13p-flga2577-2-e")):
    for f in (U, TIM):
        for place in ("first", "last"):
            old = line(hw[f], "| " + key)
            new = "| %s : %s" % (key, value)
            edit("%s, two lines %s, the added one %s: %s" % (f, key, place, value), (f, swap(old, new + "\n" + old if place == "first" else old + "\n" + new)))
for w in ("no_clock", "unconstrained_internal_endpoints", "loops"):
    edit("check_timing: 1 " + w, (TIM, swap("checking %s (0)" % w, "checking %s (1)" % w)))
    edit("check_timing: %s missing" % w, (TIM, swap("checking %s (0)" % w, "checking %s" % w)))
    edit("check_timing: two lines %s that differ" % w, (TIM, lambda t: t.replace("checking %s (0)" % w, "checking %s (3)" % w, 1)))
    edit("check_timing: %s, the last line differs" % w, (TIM, lambda t: ("checking %s (3)" % w).join(t.rsplit("checking %s (0)" % w, 1))))
    edit("check_timing: no line %s at all" % w, (TIM, lambda t: "\n".join(x for x in t.split("\n") if "checking %s (" % w not in x)))
    edit("check_timing: a damaged line %s next to a good one" % w, (TIM, lambda t: t.replace("checking %s (0)" % w, "checking %s" % w, 1)))
edit("check_timing: a damaged line that holds a finding, next to a good one", (TIM, lambda t: t.replace("checking loops (0)", "checking loops(3)", 1)))
edit("check_timing: two blanks in a line next to a good one", (TIM, lambda t: t.replace("checking loops (0)", "checking  loops (0)", 1)))
for l_ in ("x. checking loops (0)", "- checking loops (0)", "9 checking loops (0)", "9. checking loops (-1)", "9. checking loops (0) x"):
    edit("check_timing: damaged line '%s' next to good ones" % l_, (TIM, lambda t: t + "\n" + l_ + "\n"))
edit("check_timing: line without a number in front", (TIM, lambda t: t + "\nchecking loops (0)\n"))
edit("check_timing: a name that only begins like one of the three", (TIM, lambda t: t + "\n13. checking loops_more (4)\n"))
edit("check_timing: 5 latch_loops are not read", (TIM, swap("checking latch_loops (0)", "checking latch_loops (5)")))
edit("check_timing: each of the three once", (TIM, lambda t: t.replace("checking no_clock (0)", "x", 1).replace("checking loops (0)", "x", 1)))
edit("sub-labels that repeat with other values", (U, after("| CLB LUTs", "|     using O6 output only   |   900 |     0 |          0 |           |       |\n|     using O6 output only   |    70 |     0 |          0 |           |       |")))
edit("a table without the column Used", (U, lambda t: t + "\n\n+-----+-----+\n| Site Type | Count |\n+-----+-----+\n| DSPs | 999 |\n+-----+-----+\n"))
edit("lines indented", (U, lambda t: "\n".join("  " + x for x in t.split("\n"))), (TIM, lambda t: "\n".join("   " + x for x in t.split("\n"))), (CLK, lambda t: "\n".join(" " + x for x in t.split("\n"))), (ROU, lambda t: "\n".join(" " + x for x in t.split("\n"))))
edit("lines end with carriage return and line feed", *[(f, swap("\n", "\r\n")) for f in (U, TIM, CLK, ROU)])
edit("value with an exponent", (U, swap(row("DSPs", 10), row("DSPs", "1e1"))))
values = line(hw[TIM], "0.312")
edit("11 timing entries", (TIM, swap(values, values.rsplit(None, 1)[0])))
edit("13 timing entries", (TIM, swap(values, values + "  0")))
dashes = hw[TIM].split("\n")[[x.strip().startswith("WNS(ns)") for x in hw[TIM].split("\n")].index(True) + 1]
edit("no line of dashes under the timing header", (TIM, swap(dashes, "x" + dashes[1:])))
edit("a second timing table with negative slack is not read", (TIM, lambda t: t + "\n" + line(t, "WNS(ns)") + "\n" + dashes + "\n" + values.replace("0.312", "-9.00") + "\n"))
edit("the first timing table has negative slack, the second has not", (TIM, lambda t: t.replace(values, values.replace(" 0.312", "-0.312")) + "\n" + line(t, "WNS(ns)") + "\n" + dashes + "\n" + values + "\n"))
edit("slack NA in an entry that is not used", (TIM, swap(values, values.replace("0.000", "NA", 1))))
edit("line of the routing errors missing", (ROU, lambda t: t.replace(line(t, "# of nets with routing errors") + "\n", "").replace(line(t, "# of nets with routing errors"), "")))
for q in ("unrouted nets", "nets with unplaced pins", "partially routed nets", "nets with node overlap errors"):
    edit("5 " + q, (ROU, after("# of routable nets", "       # of %s..... :           5 :" % q)))
    edit("0 " + q, (ROU, after("# of routable nets", "       # of %s..... :           0 :" % q)))
for name_, l_ in (("no dots", "       # of other nets : 3 :"), ("no dots and no blank", "       # of other nets:3:"), ("a dot inside the name", "       # of nets, vers. two..... : 3 :"), ("no dots in a name that must be 0", "       # of unrouted nets : 4 :"),
                  ("a word as the number of a name without the word nets", "       # of other things..... : many :")):
    edit("route status: line with " + name_, (ROU, after("# of routable nets", l_)))
edit("route status: the three lines without dots", (ROU, lambda t: "\n".join(x.replace(".", "") for x in t.split("\n"))))
RL = "       # of routable nets..................... :       20000 :"
for name_, l_ in (("without the last colon", RL[:-2]), ("without a number", RL.replace("20000", "     ")), ("with a word instead of the number", RL.replace("20000", "   NA")), ("with text behind it", RL + " x"), ("with a negative number", RL.replace(" 20000", "-20000"))):
    edit("route status: a damaged line %s next to a good one" % name_, (ROU, after("# of routable nets", l_)))
edit("route status: a damaged line of a name that is not used", (ROU, after("# of routable nets", "       # of logical nets : ")))
for x_ in ("", "many", "-5", "5.0"):
    edit("route status: %s as the number of a name that is not used" % (x_ or "nothing"), (ROU, after("# of routable nets", "       # of other nets..... : %s :" % x_)))
edit("5 unrouted nets next to a line with 0", (ROU, after("# of routable nets", "       # of unrouted nets..... :           0 :\n       # of unrouted nets..... :           5 :")))
edit("timing: device without speed grade", (TIM, swap("xcu250-figd2104-2-e", "xcu250-figd2104")))
edit("timing: device without speed grade, speed file -2", (TIM, swap("xcu250-figd2104-2-e", "xcu250-figd2104\n| Speed File   : -2  PRODUCTION 1.30")))
edit("timing: device without speed grade, speed file -1", (TIM, swap("xcu250-figd2104-2-e", "xcu250-figd2104\n| Speed File   : -1  PRODUCTION 1.30")))
edit("timing: speed file empty", (TIM, swap("xcu250-figd2104-2-e", "xcu250-figd2104\n| Speed File   :")))
edit("timing: other device", (TIM, swap("xcu250-figd2104-2-e", "xcvu13p-flga2577-2-e")))
edit("timing: other speed grade", (TIM, swap("2104-2-e", "2104-3-e")))
edit("timing: device missing", (TIM, swap("| Device ", "| Devices ")))
edit("timing: device empty", (TIM, swap("xcu250-figd2104-2-e", "")))
CROW = "clk    {0.000 2.500}      5.000           200.000"
edit("Clock Summary: period 10 ns", (TIM, swap(CROW, CROW.replace("5.000", "10.000"))))
edit("Clock Summary: other clock name", (TIM, swap(CROW, CROW.replace("clk", "ck2"))))
edit("Clock Summary: second clock", (TIM, swap(CROW, CROW + "\n  fast {0.000 1.250}      2.500           400.000")))
edit("Clock Summary missing", (TIM, swap("Clock  Waveform(ns)", "Clocks Waveform(ns)")))
edit("Clock Summary: no waveform", (TIM, swap(CROW, "clk    5.000           200.000")))
edit("Clock Summary: second table with another clock", (TIM, lambda t: t + "\n\nClock  Waveform(ns)       Period(ns)      Frequency(MHz)\nfast    {0.000 1.250}      2.500           400.000\n"))
edit("Clock Summary: other gaps", (TIM, swap("Clock  Waveform(ns)       Period(ns)", "Clock Waveform(ns) Period(ns)")))
edit("another clock name in both reports", (TIM, swap(CROW, CROW.replace("clk", "ck2"))), (CLK, swap("clk    5.000", "ck2    5.000")))
for v_ in ("4.999", "5.001"):
    edit("clock of %s ns in both reports" % v_, (TIM, swap(CROW, CROW.replace("5.000", v_))), (CLK, swap("5.000", v_)))
edit("second clock in both reports", (TIM, swap(CROW, CROW + "\nfast {0.000 1.250}      2.500           400.000")), (CLK, lambda t: t.replace("{clk}\n", "{clk}\nfast   2.500       {0.000 1.250}  P           {f}\n")))
edit("setup slack exactly 5.000", (TIM, swap(" 0.312", " 5.000")))
edit("0 routable nets", (ROU, swap("20000", "    0")))
edit("contradictory lines of routable nets", (ROU, after("# of routable nets", "       # of routable nets..................... :       19999 :")))
edit("the first of two lines of routable nets does not agree", (ROU, lambda t: "       # of routable nets..................... :       19999 :\n" + t))
edit("clock of 4.999 ns", (CLK, swap("5.000", "4.999")))
edit("clock header with other gaps", (CLK, swap("Clock  Period(ns)", "Clock             Period(ns)")))
edit("clock header with one blank", (CLK, swap("Clock  Period(ns)", "Clock Period(ns)")))
edit("a second table of clocks", (CLK, lambda t: t + "\nClock  Period(ns)  Waveform(ns)\nfast   2.500       {0.000 1.250}\n"))
edit("line of dashes under the clock header", (CLK, after("Clock ", "-----  ----------  ------------")))
for name, a, b in (("latency 1", "edges\": 10", "edges\": 1"), ("interval 1", "ii\": 5", "ii\": 1"), ("interval 0", "ii\": 5", "ii\": 0"), ("one event too many", "252000", "252001"), ("latency 10.0", "edges\": 10", "edges\": 10.0"),
                   ("latency 1e1", "edges\": 10", "edges\": 1e1"), ("mismatches missing", "\"mismatches_released\": 0, ", ""), ("repeated key", "{", "{\"ii\": 5, "), ("NaN in another field", "{", "{\"x\": NaN, ")):
    edit("simulation.json: " + name, (C, swap(a, b)))
edit("simulation.json: byte order mark", (C, lambda t: "\ufeff" + t))
edit("build.json: repeated key", (BLD, swap("{", "{\"vivado\": \"2025.1\", ")))
edit("build.json: NaN in another field", (BLD, swap("{", "{\"x\": NaN, ")))
edit("build.json: byte order mark", (BLD, lambda t: "\ufeff" + t))
for f in (BLD, C):
    for key, one, more in (("core", '{"l1_core.v": "CORE"}', '{"l1_core.v": "CORE", "more.v": "X"}'),) + ((("package", '{"l1_top.v": "TOP"', '{"more.v": "X", "l1_top.v": "TOP"'),) if f == BLD else ()):
        edit("%s: additional name in %s" % (f, key), (f, swap(one, more)))
    edit(f + ": hash of the core in small letters", (f, swap('"CORE"', '"core"')))
edit("build.json: hash of the package in small letters", (BLD, swap('"TOP"', '"top"')))
edit("build.json: other fields are ignored", (BLD, swap("{", "{\"x\": 1, ")))

one_core = "module l1_core(input clk);\nendmodule\n"
def core(name, text=None, **more):
    add(kind="core_text", name=name, files=dict({"l1_core.v": one_core if text is None else text}, **{k.replace("__", "."): v for k, v in more.items()}))


core("plain module")
core("no file with a module", "", w__mem="")
core("no module l1_core", "module core(input clk);\nendmodule\n")
core("module l1_core in a comment only", "// module l1_core\n")
core("l1_core in a .sv file", "", b__sv=one_core)
core("the same module twice in two files", b__v=one_core)
core("the same module name as an escaped name", b__v="module \\l1_core (input clk);\nendmodule\n")
for w in ("tb", "l1_top", "glbl"):
    core("module name " + w, b__v="module %s;\nendmodule\n" % w)
    core("reference to %s." % w, one_core.replace("endmodule", "wire a = %s . x;\nendmodule" % w))
core("macromodule tb", b__v="macromodule tb;\nendmodule\n")
core("module automatic glbl", b__sv="module automatic glbl;\nendmodule\n")
core("reference to dut., alone", one_core.replace("endmodule", "wire a = dut.x;\nendmodule"))
core("reference to dut.", one_core.replace("endmodule", "wire a = tb.dut.x;\nendmodule"))
core("instance name dut2.", one_core.replace("endmodule", "wire a = dut2.x + my_tb.x;\nendmodule"))
core("dut without a point", one_core.replace("endmodule", "wire dut;\nendmodule"))
for w in ("ifdef SYNTHESIS", "ifndef SYNTHESIS", "ifdef XSIM", "elsif X", "else", "endif", "include \"x.v\"", "pragma protect begin", "protect"):
    core("directive " + w, "`%s\n" % w + one_core)
    core("directive %s in a comment" % w, "/* `%s */\n// `%s\n" % (w, w) + one_core)
for w in ("define W 8", "timescale 1ns/1ps", "default_nettype none", "undef W", "elsewhere"):
    core("directive " + w, "`%s\n" % w + one_core)
for w in ("synthesis translate_off", "synopsys translate_on", "pragma translate_off", "synthesis_off", "SYNTHESIS_ON", "Translate_Off", "xtranslate_off", "translate_off1", "synthesis keep"):
    core("comment " + w, "// %s\n" % w + one_core)
    core("comment %s in a .sv file" % w, one_core, b__sv="/* %s */" % w)
for w in ("$signed(a)", "$unsigned(a)", "$clog2(8)", "$bits(a)", "$display(a)", "$fopen(\"x\")", "$test$plusargs(\"x\")", "$value$plusargs(\"x=%d\", a)", "$random", "$time", "$finish", "$root.tb.x", "$size(a)", "$readmem(a)", "$high(a)", "$low(a)", "$left(a)", "$right(a)"):
    core("function " + w, one_core.replace("endmodule", "wire [7:0] b = %s;\nendmodule" % w))
for w in ("synthesis off", "synthesis on", "Synopsys OFF", "pragma off", "xilinx  on", "synopsy off", "off", "on", " OFF ", "synthesis off: test only", "xilinx on for tests", "Pragma OFF for tests", "see synthesis_off here", "see translate_on here", "see TRANSLATE_OFF here", "synthesis off_1", "synthesis is off", "off by default", "on.", "keep on", "vivado off", "synthesis"):
    core("comment //%s that may switch synthesis" % w, "//%s\n" % w + one_core)
    core("comment /*%s*/ that may switch synthesis" % w, one_core, b__sv="/*%s*/" % w)
core("comment on two lines: synthesis, then off", "/* synthesis\n   off */\n" + one_core)
core("words of a switch inside a string", one_core.replace("endmodule", 'localparam s = "// synthesis off";\nendmodule'))
for w in ("$rtoi(1.5)", "$itor(3)", "$ceil(1.5)", "$floor(1.5)", "$ln(2.0)"):
    core("function " + w, one_core.replace("endmodule", "localparam real b = %s;\nendmodule" % w))
core("function in a comment", one_core + "// $display\n/* $fopen\n $random */\n")
core("function in a string", one_core.replace("endmodule", 'localparam s = "$display // `ifdef";\nendmodule'))
core("comment marks inside a string do not hide the text behind it", one_core.replace("endmodule", 'localparam s = "/*"; initial $display(1); localparam t = "*/";\nendmodule'))
core("line comment mark inside a string", one_core.replace("endmodule", 'localparam s = "//"; initial $display(1);\nendmodule'))
for name, w in (("a file of the folder", '$readmemh("w.mem", m)'), ("./ before the name", '$readmemb("./w.mem", m)'), ("blanks", '$readmemh ( "w.mem" , m)'), ("a file that is not in the folder", '$readmemh("v.mem", m)'), ("readmemb with a file that is not in the folder", '$readmemb("v.mem", m)'), ("absolute path", '$readmemh("/tmp/w.mem", m)'), ("other folder", '$readmemh("../w.mem", m)'),
                ("a name in a parameter", "$readmemh(FILE, m)"), ("a source file", '$readmemh("l1_core.v", m)'), ("a .dat file", '$readmemh("w.dat", m)')):
    core("readmem: " + name, one_core.replace("endmodule", "reg [7:0] m [0:3]; initial %s;\nendmodule" % w), w__mem="", w__dat="")
core("string that is not closed: it ends with its line, the next line is code", one_core.replace("endmodule", 'localparam s = "abc\ninitial $display(1); //";\nendmodule'))
core("string that is not closed: the rest of its own line is inside", one_core.replace("endmodule", 'localparam s = "abc $display(1);\nendmodule'))
core("string that goes on after a backslash at the end of the line", one_core.replace("endmodule", 'localparam s = "abc\\\n$display";\nendmodule'))
core("double backtick", "`define J(a) a``b\n" + one_core)
core("double backtick in a comment and in a string", "// a``b\n" + one_core.replace("endmodule", 'localparam s = "a``b";\nendmodule'))
core("a module twice in two files, neither is l1_core", one_core + "module part;\nendmodule\n", b__v="module part;\nendmodule\n")
core("bind", one_core + "bind l1_core x y();\n")
core("a name that contains bind", one_core.replace("endmodule", "wire bind_x, my_bind;\nendmodule"))
core("a .mem file is not scanned", w__mem="`ifdef $display translate_off")

nl = {"events": 5000, "mismatches": 0, "latency_edges": 10, "ii": 5, "latency_errors": 0, "draw_seed": 77, "scores_sha256": "SHA", "netlist_sha256": "NET"}
def net_case(name, total=252000, build="NET", file="NET", rtl_seed=77, **change):
    add(kind="netlist", name=name, events=total, scores_sha256="SHA", netlist_sha256=file, build={} if build is None else {"netlist": build}, simulation=dict({"latency_edges": 10, "ii": 5}, **{} if rtl_seed is None else {"draw_seed": rtl_seed}),
        netlist_json={k: v for k, v in dict(nl, **change).items() if v is not None})


net_case("all conditions hold")
net_case("4,999 test events: all of them", total=4999, events=4999)
net_case("4,999 test events, one more simulated", total=4999)
net_case("700 test events, all simulated", total=700, events=700)
net_case("hash missing in build.json", build=None)
net_case("no netlist file", file=None)
net_case("no netlist anywhere", file=None, build=None, netlist_sha256=None)
net_case("another netlist in build.json", build="NEX")
net_case("another netlist file", file="NEX")
for k_, v_ in (("mismatches", 1), ("latency_edges", 9), ("latency_edges", 10.0), ("ii", 4), ("ii", 6), ("latency_errors", 1), ("scores_sha256", "SHX"), ("netlist_sha256", "NEX"), ("events", 4999), ("events", 5001), ("events", True), ("events", None), ("mismatches", None), ("mismatches", False), ("latency_errors", None), ("scores_sha256", None)):
    net_case("%s is %s" % (k_, v_), **{k_: v_})
net_case("public events, no draw_seed in either file", rtl_seed=None, draw_seed=None)
net_case("draw_seed in the file of the netlist only", rtl_seed=None)
net_case("draw_seed in the file of the RTL only", draw_seed=None)
net_case("two different draws", rtl_seed=78)
for v_ in (0, 2147483647, 2147483648, -1, True, 77.0, "77"):
    net_case("draw_seed %r in both files" % (v_,), rtl_seed=v_, draw_seed=v_)
for name_, n_, span, th, sd in (("30,011 events: all three pools", 30011, 65536, [64500, 64900], 1), ("the same with another draw_seed", 30011, 65536, [64500, 64900], 2147483647), ("simulated threshold is the smaller one", 23003, 50000, [47001, 46200], 5),
                                ("few events above, few different scores: a wide pool near", 21001, 40, [38, 38], 3), ("no event above", 6007, 65536, [65535, 65535], 4), ("700 events: all of them", 700, 65536, [60000, 61000], 9)):
    add(kind="drawn_rows", name=name_, scores={"n": n_, "a": 48271, "b": 69621, "low": 0, "span": span, "menu_percent": 1}, thresholds=th, draw_seed=sd)
for n in (5, 4999, 5000, 5001, 11003):
    add(kind="netlist_rows", name="%d test events" % n, rows=n)

sys.path.insert(0, os.path.join(HERE, ".."))
from l1data import COLS      # names and widths of the columns only
X = [[0, nm, -1 if signed else (1 << bits) - 1] for nm, bits, signed in COLS]
X += [[1, "MHT.phi", 111], [1, "jets[0].jetIEt", 2047], [1, "jets[0].jetIEta", -128], [2, "HT.Et", 1], [2, "muons[3].muonQual", 5],
      [3, "FHT.phi", 111], [3, "FHT.Et", 1], [3, "MET.phi", 7], [3, "FET.phi", 9], [3, "ET.Et", 4095], [3, "taus[11].tauIEta", -3], [3, "taus[11].tauIPhi", 4],
      [3, "taus[10].tauIEt", 1], [3, "taus[10].tauIEta", -3], [3, "egammas[2].egIPhi", 143], [3, "jets[5].jetIPhi", 9], [3, "muons[7].muonIPhiAtVtx", 575]]
add(kind="canonical", name="phi of empty sums and fields of empty slots", rows=4, nonzero=X)
add(kind="pack", name="input word, released", rows=3, nonzero=[x for x in X if x[0] < 3])
add(kind="pack", name="input word, canonical", rows=3, nonzero=[x for x in cases[-2]["expected"]["nonzero"] if x[0] < 3])
# network of section 8: every input alone, limits, and formula rows
model = json.load(open(os.path.join(HERE, "..", "example", "model_seed2.json")))
rows, q = [], 0
used = [c for c in COLS if c[0].split(".")[0] not in ("ET", "FET", "FHT") and c[0] not in ("MET.phi", "MHT.phi")
        and not any(c[0].startswith("%s[%d]" % (o, i)) for o, n, m in (("jets", 12, 6), ("egammas", 12, 3), ("taus", 12, 4), ("muons", 8, 3)) for i in range(n - 1, m - 1, -1))]
lim = {c[0]: (-(1 << c[1] - 1) if c[2] else 0, (1 << c[1] - 1) - 1 if c[2] else (1 << c[1]) - 1) for c in COLS}
for v in (0, 1):                       # all inputs at the smallest and at the largest code
    rows += [[q, n, lim[n][v]] for n, _, _ in used if lim[n][v]]
    q += 1
g = 1
for _ in range(60):                    # formula rows with about a fifth of the fields empty
    for n, _, _ in used:
        g = g * 48271 % 2147483647
        if g % 5:
            lo, hi = lim[n]
            v = lo + (g // 5) % (hi - lo + 1)
            if v:
                rows.append([q, n, v])
    q += 1
add(kind="network", name="example_network", model={k: v for k, v in model.items() if k != "seed"}, rows=q, nonzero=rows)
hand = {"W1": [[0] * 46 for _ in range(32)], "b1": [0] * 32, "s1": 0, "W2": [[0] * 32 for _ in range(16)], "b2": [0] * 16, "s2": 0, "W3": [[1] + [0] * 15], "b3": [0], "s3": 0}
m = json.loads(json.dumps(hand))
m["W1"][0][35] = m["W2"][0][0] = 1            # HT.Et // 8, at most 255; the last layer gives 300 v - 1, below 0, above 32767 and above 65535
m["W3"][0][0], m["b3"][0] = 300, -1
add(kind="network", name="limits 0 and 65535 of the score", model=m, rows=4, nonzero=[[1, "HT.Et", 8 * 109], [2, "HT.Et", 8 * 218], [3, "HT.Et", 8 * 219]])
phi = [("jets[%d].jetIEt", "jets[%d].jetIPhi", 143, 5, 38), ("taus[%d].tauIEt", "taus[%d].tauIPhi", 140, 9, 43), ("muons[%d].muonIEt", "muons[%d].muonIPhiAtVtx", 570, 7, 41)]
for et, ph, a_, b_, i in phi:          # which object may be empty
    m = json.loads(json.dumps(hand))
    m["W1"][0][i] = 1
    m["W2"][0][0] = 1
    add(kind="network", name="folded phi difference alone, input %d" % i, model=m, rows=3,
        nonzero=[[0, et % 0, 9], [0, et % 1, 8], [0, ph % 0, a_], [0, ph % 1, b_], [1, et % 1, 8], [1, ph % 0, a_], [1, ph % 1, b_], [2, et % 0, 9], [2, ph % 0, a_], [2, ph % 1, b_]])
json.dump({"version": "1.0.1", "cases": cases}, open(os.path.join(HERE, "cases.json"), "w"), indent=1)
print(len(cases), "cases")
for x in cases:
    if x["kind"] in ("judge", "statement", "layout", "verdict", "manifest", "manifest_text", "score_files", "menu", "hardware", "guard", "output", "core_text", "netlist"):
        e = x["expected"]
        print(x["kind"], "|", x["name"], "|", {k: v for k, v in e.items() if k != "passed"})
