"""Integer network of the example: 46 inputs, 32 and 16 hidden units, one 16-bit score. Integer arithmetic only; same result everywhere."""
import json
import os
import sys

sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), ".."))
import numpy as np
from l1data import INDEX


def features(X):
    """Released codes -> 8-bit integers (at most 255 in size). phi is used only as a folded difference."""
    X = np.asarray(X).astype(np.int32)
    c = lambda n: X[:, INDEX[n]]
    sat = lambda v, s: np.minimum(v >> s, 255)

    def dphi(a, b, turn, on):
        d = np.abs(a - b)
        return np.where(on, np.minimum(d, np.abs(turn - d)), 0)
    f = []
    for i in range(6):
        f += [sat(c("jets[%d].jetIEt" % i), 2), c("jets[%d].jetIEta" % i)]
    for i in range(3):
        f += [sat(c("egammas[%d].egIEt" % i), 1), c("egammas[%d].egIEta" % i)]
    for i in range(4):
        f += [sat(c("taus[%d].tauIEt" % i), 1), c("taus[%d].tauIEta" % i)]
    for i in range(3):
        f += [sat(c("muons[%d].muonIEt" % i), 0), c("muons[%d].muonIEtaAtVtx" % i) >> 1, c("muons[%d].muonQual" % i) << 3]
    f += [sat(c("HT.Et"), 3), sat(c("MHT.Et"), 2), sat(c("MET.Et"), 2)]
    for i in (1, 2, 3):
        f.append(dphi(c("jets[%d].jetIPhi" % i), c("jets[0].jetIPhi"), 144, c("jets[%d].jetIEt" % i) > 0))
    for i in (1, 2):
        f.append(dphi(c("muons[%d].muonIPhiAtVtx" % i), c("muons[0].muonIPhiAtVtx"), 576, c("muons[%d].muonIEt" % i) > 0) >> 1)
    f.append(dphi(c("taus[1].tauIPhi"), c("taus[0].tauIPhi"), 144, c("taus[1].tauIEt") > 0))
    f.append(np.abs(c("jets[0].jetIEta") - c("jets[1].jetIEta")))
    f.append(np.abs(c("taus[0].tauIEta") - c("taus[1].tauIEta")))
    return np.stack(f, 1)


def load(path):
    m = json.load(open(path))
    return {k: np.array(v, np.int64) if isinstance(v, list) else v for k, v in m.items()}


def score(m, X):
    """h1 = clip((W1 x + b1) >> s1, 0, 255), h2 likewise, y = clip((W3 h2 + b3) >> s3, 0, 65535); >> rounds down."""
    out = []
    for i in range(0, len(X), 1 << 18):
        h = features(X[i:i + (1 << 18)]).astype(np.int64)
        for l, hi in (("1", 255), ("2", 255), ("3", 65535)):
            h = np.clip((h @ m["W" + l].T + m["b" + l]) >> m["s" + l], 0, hi)
        out.append(h[:, 0])
    return np.concatenate(out).astype("<u2")
