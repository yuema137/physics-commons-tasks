"""Integer certificate for the two weighted Walsh row bounds."""
from fractions import Fraction as F
from math import comb


def row(s, paired):
    r = F(61, 50)
    f = F(141422, 100000) / r
    w = [0] * 7
    for i in range(s + 1):
        for j in range(7 - s):
            k = i + j
            if not k:
                continue
            if paired:
                factor = r / F(141421, 100000) if k % 2 else (1 if not j else F(1, 1) / F(141421, 100000))
            else:
                factor = (f if not j else 1 / r) if k % 2 else 1
            w[k] += comb(s, i) * comb(6 - s, j) * f**i * r**j * factor
    return w


def product(skip):
    # Coefficients indexed by powers of t,v after clearing (1+t),(1+v).
    p = {(0, 0): 1}
    for h in range(7):
        out = {}
        for (a, b), c in p.items():
            if h == skip:
                key = (a + h, b + 1)
                out[key] = out.get(key, 0) + 5 * c
                continue
            for i in range(h + 1):
                for j in range(2):
                    key = (a + i, b + j)
                    out[key] = out.get(key, 0) + c * (12 * comb(h, i) + 5 * (i == h and j == 1))
        p = out
    return p


def kraw(k, h):
    return sum((-1)**i * comb(k, i) * comb(6 - k, h - i)
               for i in range(min(h, k) + 1))


den = product(None)
parts = [product(h) for h in range(7)]
for paired in (False, True):
    weights = [row(s, paired) for s in range(7)]
    worst = F(0)
    for key, d in den.items():
        coeff = [abs(sum(kraw(k, h) * parts[h].get(key, 0) for h in range(7)))
                 for k in range(7)]
        worst = max(worst, max(sum(w[k] * coeff[k] for k in range(1, 7))
                               for w in weights) / (32 * d))
    print("pair" if paired else "single", worst, float(worst))
    assert worst < F(999, 1000)
