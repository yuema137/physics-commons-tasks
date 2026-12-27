"""Total acceptance on the choice part (no test event is read).  python -I example/validate.py DATA_DIR MODEL.json [...]"""
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
sys.path.insert(0, os.path.join(HERE, ".."))
import numpy as np
from check import ALPHAS, MAIN, allowed, tails, threshold
from l1data import COUNTED, RUNS, SIM, load
from make_reference import simple
import net


def choice(data, s):
    X, V = load(data, "valid", s)
    return (X[4::5], V[4::5]) if s not in RUNS else (X, V)


def main():
    data = sys.argv[1]
    f = {n: (lambda X, n=n: simple(n, X)) for n in ("HT", "leading_eg", "second_muon")}
    for p in sys.argv[2:]:
        f[os.path.basename(p)] = lambda X, m=net.load(p): net.score(m, X).astype(np.int64)
    D = {s: choice(data, s) for s in RUNS + [SIM] + COUNTED}
    for name, g in f.items():
        s = {k: g(X) for k, (X, _) in D.items()}
        t = []
        for keys in (RUNS, [SIM]):
            N, _, T = tails(np.concatenate([s[k] for k in keys]), np.concatenate([D[k][1] for k in keys]))
            t.append(threshold(T[-1], allowed(N[-1], ALPHAS[MAIN])))
        print("%-20s" % name, "  ".join("%s %.2f/%.2f" % (k[:12], *[100 * float(((D[k][1] == 1) | (s[k] > x)).mean()) for x in t]) for k in COUNTED))


main()
