"""A slow, separate implementation of SCORING.md sections 4 to 8 with 40-digit arithmetic (needs mpmath). It gives the expected
answers of the conformance cases. It shares no code with check.py.
"""
import math
from functools import lru_cache

from mpmath import mp, mpf

mp.dps = 40
EDGE = [mpf(x) for x in (0.1, 0.25, 0.45, 0.6, 0.725, 0.875)]  # the binary64 values, exactly
QM = mpf(0.9999998)
SLACK = mpf("1e-9")
L1_VALUE = mpf(0.33)
STRATA = ("lepton", "kaon", "other", "tracks1-3", "tracks4-6", "tracks7+")


NEAR = set()  # the decisive numbers of the present report that are too close to their limit


def ge(x, limit, what):
    if abs(x - limit) <= mpf("2e-11"):
        NEAR.add(what)
    return x >= limit


def sgn(a):
    return 1 if ge(a, -SLACK, "A") else -1


@lru_cache(None)
def quantile(nu):
    nu = mpf(nu)

    def F(t):
        return mpf("0.5") - mp.betainc(nu / 2, mpf(1) / 2, 0, nu / (nu + t * t), regularized=True) / 2 + mpf("0.5") - mpf("0.95")
    return mp.findroot(F, (mpf("1.6"), mpf("1.8") if nu > 10 else mpf(3)), solver="anderson", tol=mpf("1e-60"), maxsteps=200)


class File:
    def __init__(self, y, content, tracks, q):
        self.n = len(y)
        self.y, self.q = [int(v) for v in y], [mpf(float(v)) for v in q]
        self.r = [abs(v) for v in self.q]
        self.bin = [None if v == 0 else sum(v >= e for e in EDGE) for v in self.r]
        self.s = [0 if v == 0 else 1 if (v > 0) == (t == 1) else -1 for v, t in zip(self.q, self.y)]
        self.sets = [range(self.n)] + [[i for i in range(self.n) if content[i] == k] for k in range(3)]
        self.sets += [[i for i in range(self.n) if tracks[i] == k] for k in range(3)]
        self.N1 = sum(self.y)
        self.N0 = self.n - self.N1
        self.ell = [-mp.log((1 + (1 if t else -1) * min(max(v, -QM), QM)) / 2) for v, t in zip(self.q, self.y)]
        order = sorted(range(self.n), key=lambda i: self.q[i])
        self.place = [0] * self.n
        i, below = 0, [0, 0]
        while i < self.n:
            j = i
            while j < self.n and self.q[order[j]] == self.q[order[i]]:
                j += 1
            here = [0, 0]
            for k in order[i:j]:
                here[self.y[k]] += 1
            for k in order[i:j]:
                self.place[k] = 2 * below[0] + here[0] if self.y[k] else 2 * (self.N1 - below[1] - here[1]) + here[1]
            below = [below[0] + here[0], below[1] + here[1]]
            i = j
        self.U2 = sum(p for p, t in zip(self.place, self.y) if t)
        self.memo = {}

    def binned(self, a):
        if ("b", a) not in self.memo:
            n, S, A = [0] * 7, [0] * 7, [mpf(0)] * 7
            for i in self.sets[a]:
                b = self.bin[i]
                if b is not None:
                    n[b] += 1
                    S[b] += self.s[i]
                    A[b] += self.r[i] - self.s[i]
            self.memo["b", a] = n, S, A
        return self.memo["b", a]

    def cells(self, b):
        """n1, n0, wrong among y = 1, wrong among y = 0"""
        idx = [i for i in range(self.n) if self.bin[i] == b]
        return (sum(self.y[i] for i in idx), sum(1 - self.y[i] for i in idx), sum(self.y[i] and self.s[i] < 0 for i in idx),
                sum((not self.y[i]) and self.s[i] < 0 for i in idx))

    def both(self, name):
        """(value, influence values), or (None, None)"""
        if name not in self.memo:
            self.memo[name] = self._both(name)
        return self.memo[name]

    def _both(self, name):
        kind, _, k = name.partition(":")
        N, y = self.n, self.y
        if kind in ("eps", "C"):
            a = int(k) + 1 if k else 0
            n, S, A = self.binned(a)
            size = len(self.sets[a]) if kind == "eps" else sum(n)
            if size == 0:
                return None, None
            z = [mpf(0)] * N
            if kind == "eps":
                D = [mpf(S[b]) / n[b] if n[b] else mpf(0) for b in range(7)]
                val = mp.fsum(D[b] * abs(D[b]) * n[b] for b in range(7)) / size
                for i in self.sets[a]:
                    b = self.bin[i]
                    psi = mpf(0) if b is None else D[b] * abs(D[b]) + 2 * abs(D[b]) * (self.s[i] - D[b])
                    z[i] = (psi - val) * N / size
            else:
                val = mp.fsum(abs(x) for x in A) / size
                sg = [sgn(x) for x in A]
                for i in self.sets[a]:
                    if self.bin[i] is not None:
                        z[i] = (sg[self.bin[i]] * (self.r[i] - self.s[i]) - val) * N / size
            return val, z
        if kind == "loss":
            val = mp.fsum(self.ell) / N
            return val, [x - val for x in self.ell]
        if kind == "auc":
            if not self.N1 or not self.N0:
                return None, None
            val = mpf(self.U2) / (2 * self.N1 * self.N0)
            return val, [mpf(N) / self.N1 * (mpf(p) / (2 * self.N0) - val) if t else mpf(N) / self.N0 * (mpf(p) / (2 * self.N1) - val)
                         for p, t in zip(self.place, y)]
        b = int(k)
        n1, n0, k1, k0 = self.cells(b)
        if kind == "adw":
            if not n1 or not n0:
                return None, None
            w1, w0 = mpf(k1) / n1, mpf(k0) / n0
            sg = 1 if k1 * n0 >= k0 * n1 else -1
            z = [mpf(0) if self.bin[i] != b else sg * N * ((self.s[i] < 0) - w1) / n1 if y[i] else -sg * N * ((self.s[i] < 0) - w0) / n0
                 for i in range(N)]
            return abs(w1 - w0), z
        if kind == "amu":
            if n1 * self.N0 + n0 * self.N1 == 0:
                return None, None
            e1, e0 = mpf(n1) / self.N1 if self.N1 else mpf(0), mpf(n0) / self.N0 if self.N0 else mpf(0)
            sg = 1 if n1 * self.N0 >= n0 * self.N1 else -1
            f = 2 * mpf(N) * sg / (e1 + e0) ** 2
            z = [f * e0 * ((self.bin[i] == b) - e1) / self.N1 if y[i] else -f * e1 * ((self.bin[i] == b) - e0) / self.N0 for i in range(N)]
            return abs(e1 - e0) / (e1 + e0), z

    def error(self, name):
        z = self.both(name)[1]
        return None if z is None else mp.sqrt(mp.fsum(x * x for x in z)) / self.n

    def calib(self, idx):
        if not idx:
            return None, None
        A = mp.fsum(self.r[i] - self.s[i] for i in idx)
        c, sg = abs(A) / len(idx), sgn(A)
        return c, mp.sqrt(mp.fsum((sg * (self.r[i] - self.s[i]) - c) ** 2 for i in idx)) / len(idx)

    def line(self):
        q = [min(max(v, -QM), QM) for v in self.q]
        a, b = [v for v, t in zip(q, self.y) if not t], [v for v, t in zip(q, self.y) if t]
        if not a or not b or max(a) <= min(b) or max(b) <= min(a):
            return [None] * 4
        x = [mp.log(1 + v) - mp.log(1 - v) for v in q]

        def like(u, v):
            return mp.fsum(t * (u + v * c) - mp.log(1 + mp.exp(u + v * c)) for c, t in zip(x, self.y))
        u, v = mpf(0), mpf(0)
        now = like(u, v)
        for _ in range(100):
            p = [1 / (1 + mp.exp(-u - v * c)) for c in x]
            g0, g1 = mp.fsum(t - s for t, s in zip(self.y, p)), mp.fsum((t - s) * c for t, s, c in zip(self.y, p, x))
            h0, h1 = mp.fsum(s * (1 - s) for s in p), mp.fsum(s * (1 - s) * c for s, c in zip(p, x))
            h2 = mp.fsum(s * (1 - s) * c * c for s, c in zip(p, x))
            det = h0 * h2 - h1 * h1
            du, dv = (h2 * g0 - h1 * g1) / det, (h0 * g1 - h1 * g0) / det
            if max(abs(du), abs(dv)) < mpf("1e-20"):
                return [u, v, mp.sqrt(h2 / det), mp.sqrt(h0 / det)]
            k = mpf(1)
            while like(u + k * du, v + k * dv) < now and k > mpf("1e-20"):
                k /= 2
            u, v = u + k * du, v + k * dv
            now = like(u, v)
        raise RuntimeError

    def public(self):
        e = [mpf(0)] + EDGE + [mpf(1)]
        val = var = mpf(0)
        for lo, hi in zip(e, e[1:]):
            idx = [i for i in range(self.n) if lo < self.r[i] < hi]
            if not idx:
                return None, None
            w = mpf(sum(self.s[i] < 0 for i in idx)) / len(idx)
            f = mpf(len(idx)) / self.n
            val += f * (1 - 2 * w) ** 2
            var += (4 * f * (1 - 2 * w)) ** 2 * w * (1 - w) / len(idx)
        return val, mp.sqrt(var)


def part(k, n):
    if not n:
        return None, None
    x = mpf(k) / n
    return x, mp.sqrt(x * (1 - x) / n)


def describe(f, rep, tag):
    def put(name, pair):
        rep[f"{tag}.{name}"], rep[f"{tag}.{name}.err"] = pair
    n, S, _ = f.binned(0)
    cells = [f.cells(b) for b in range(7)]
    rep[f"{tag}.N"], rep[f"{tag}.auc_2U"] = f.n, f.U2
    count = []
    for n1, n0, k1, k0 in cells:
        count += [n0 - k0, k1, k0, n1 - k1]
    un = [i for i in range(f.n) if f.bin[i] is None]
    rep[f"{tag}.count"] = count + [sum(1 - f.y[i] for i in un), sum(f.y[i] for i in un), 0, 0]
    for name in ("eps", "C", "auc", "loss"):
        put(name, (f.both(name)[0], f.error(name)))
    put("eps_public", f.public())
    put("tag", part(sum(n), f.n))
    put("w", part(sum(c[2] + c[3] for c in cells), sum(n)))
    put("w_B0", part(sum(c[2] for c in cells), sum(c[0] for c in cells)))
    put("w_B0bar", part(sum(c[3] for c in cells), sum(c[1] for c in cells)))
    a, b, ea, eb = f.line()
    put("cal_a", (a, ea))
    put("cal_b", (b, eb))
    for i, (n1, n0, k1, k0) in enumerate(cells):
        p = f"bin{i + 1}."
        put(p + "f", part(n[i], f.n))
        w = part(k1 + k0, n[i])
        put(p + "w", w)
        put(p + "D", (None, None) if w[0] is None else (mpf(S[i]) / n[i], 2 * w[1]))
        w1, w0 = part(k1, n1), part(k0, n0)
        put(p + "w_B0", w1)
        put(p + "w_B0bar", w0)
        put(p + "eff_B0", part(n1, f.N1))
        put(p + "eff_B0bar", part(n0, f.N0))
        put(p + "dw", (w1[0] - w0[0], mp.sqrt(w1[1] ** 2 + w0[1] ** 2)) if n1 and n0 else (None, None))
        den = n1 * f.N0 + n0 * f.N1
        put(p + "mu", (mpf(n1 * f.N0 - n0 * f.N1) / den, f.error(f"amu:{i}")) if den else (None, None))
        idx = [k for k in range(f.n) if f.bin[k] == i]
        put(p + "calib", f.calib(idx))
        put(p + "calib_plus", f.calib([k for k in idx if f.q[k] > 0]))
        put(p + "calib_minus", f.calib([k for k in idx if f.q[k] < 0]))
    for j, name in enumerate(STRATA):
        p = f"stratum_{name}."
        m, T, _ = f.binned(j + 1)
        rep[f"{tag}.{p}N"] = len(f.sets[j + 1])
        put(p + "eps", (f.both(f"eps:{j}")[0], f.error(f"eps:{j}")))
        put(p + "C", (f.both(f"C:{j}")[0], f.error(f"C:{j}")))
        put(p + "w", part((sum(m) - sum(T)) // 2, sum(m)))


class Pair:
    def __init__(self, P, Q, name):
        self.x, self.z = [[f.both(name)[0] for f in g] for g in (P, Q)], [[f.both(name)[1] for f in g] for g in (P, Q)]
        self.defined = None not in self.x[0] + self.x[1]
        if self.defined:
            self.mean = [mp.fsum(v) / len(v) for v in self.x]
            self.v = [mp.fsum((a - m) ** 2 for a in v) / (len(v) - 1) / len(v) for v, m in zip(self.x, self.mean)]
            self.v = [mpf(0) if all(a == v[0] for a in v) else s for v, s in zip(self.x, self.v)]
            zp, zq = ([mp.fsum(c) / len(g) for c in zip(*g)] for g in self.z)
            N2 = mpf(len(zp)) ** 2
            self.c = [mp.fsum((a - b) ** 2 for a, b in zip(zp, zq)) / N2, mp.fsum((a - b) * b for a, b in zip(zp, zq)) / N2,
                      mp.fsum(b * b for b in zq) / N2]

    def at(self, g):
        g = mpf(g)
        d = self.mean[0] - (1 + g) * self.mean[1]
        vq = (1 + g) ** 2 * self.v[1]
        var = self.c[0] - 2 * g * self.c[1] + g * g * self.c[2] + self.v[0] + vq
        den = self.v[0] ** 2 / (len(self.x[0]) - 1) + vq ** 2 / (len(self.x[1]) - 1)
        nu = min(var ** 2 / den, mpf(10) ** 6) if den else mpf(10) ** 6
        return d, mp.sqrt(max(var, mpf(0))), quantile(nu)


def rerun(y, a, b):
    """SCORING.md section 11 for one file: RMS change, largest change, relative change of eps, and whether all are within the limits (None if undecided)."""
    NEAR.clear()
    none = [0] * len(y)
    d = [abs(mpf(float(v)) - mpf(float(u))) for u, v in zip(a, b)]
    rms = mp.sqrt(mp.fsum(x * x for x in d) / len(d))
    old, new = (File(y, none, none, q).both("eps")[0] for q in (a, b))
    ok = [ge(x, -SLACK, "rerun") for x in (mpf(0.001) - rms, mpf(0.02) - max(d), mpf(0.0005) * old - abs(new - old))]
    return rms, max(d), new / old - 1, None if NEAR else all(ok)


def whole(x):
    return type(x) is int and x > 0


def report(truth, groups, man):
    """The expected flat report. groups: S, R, T, U as lists of qr lists."""
    S, R, T, U = groups
    same = lambda a, b: all(float(u) == float(v) for u, v in zip(a, b))  # noqa: E731
    twice = any(same(g[i], g[j]) for g in (S, R) for j in range(len(g)) for i in range(j))
    if len(S) < 3 or any(abs(float(v)) > 1 for g in groups for q in g for v in q) or any(same(q, [q[0]] * len(q)) for g in groups for q in g) \
            or any(same(a, b) for a in S for b in R) or twice and not str(man.get("equal_runs_explained", "")).strip():
        return {"status": "refused"}
    NEAR.clear()
    rep = _report(truth, groups, man)
    return {"status": "undecided"} if NEAR else rep


def _report(truth, groups, man):
    S, R, T, U = ([File(*truth, q) for q in g] for g in groups)
    rep = {"status": "scored"}
    for g, tag in ((S, "S"), (R, "R"), (T, "T")):
        for k, f in enumerate(g):
            describe(f, rep, f"{tag}{k + 1}")
    equal = lambda a, b: all(u == v for u, v in zip(a.q, b.q))  # noqa: E731
    rep["equal_runs"] = [f"{t}{i + 1}={t}{j + 1}" for t, g in (("S", S), ("R", R), ("U", U)) for j in range(len(g)) for i in range(j) if equal(g[i], g[j])]
    rep["warnings"] = []
    for t, g in (("S", S), ("R", R)):
        for k, f in enumerate(g):
            e = f.both("eps")[0]
            rest = [h.both("eps")[0] for h in g if h is not f]
            far = len(g) >= 3 and abs(e - mp.fsum(rest) / len(rest)) > mpf("0.05") * abs(mp.fsum(rest) / len(rest))
            for code, hit in (("eps_low", e < mpf("0.001")), ("auc_below_half", f.U2 < f.N1 * f.N0), ("no_negative_qr", min(f.q) >= 0),
                              ("two_values", len(set(f.q)) <= 2), ("seed_far", far)):
                if hit:
                    rep["warnings"].append(f"{t}{k + 1}:{code}")
    rep["score"] = mp.fsum(f.both("eps")[0] for f in S) / len(S)

    def put(key, triple):
        rep[key + ".d"], rep[key + ".sigma"], rep[key + ".t"] = triple
        return triple

    def not_below(key, g, percent):
        c = Pair(g, T, "eps")
        d, s, t = put(key, c.at(0))
        rep[key + ".floor"] = d + mpf(percent) / 100 * c.mean[1]
        both = [ge(d + t * s, -SLACK, key), ge(rep[key + ".floor"], -SLACK, key + " floor")]
        rep[key + ".pass"] = all(both)
        return all(both)

    rep["L1.d"] = rep["score"] - L1_VALUE
    rep["L1.pass"] = ge(rep["L1.d"], -SLACK, "L1")
    level = "L1" if rep["L1.pass"] else None
    if T:
        c = Pair(S, T, "eps")
        d, s, t = put("L2", c.at(0))
        rep["L2.lower"], rep["L2.upper"] = d - t * s, d + t * s
        rep["L2.threshold"] = 97 * c.mean[1] / 100
        rep["L2.margin"] = c.mean[0] - rep["L2.threshold"]
        rep["L2.pass"] = ge(rep["L2.margin"], -SLACK, "L2")
        fine = [rep["L2.pass"]]
        few = lambda g, i: [100 * f.binned(0)[0][i] < f.n for f in g]  # noqa: E731
        alike = []
        for name in ["loss", "auc", "C"] + [f"{x}:{i}" for x in ("adw", "amu") for i in range(7)] + [f"eps:{j}" for j in range(6)]:
            kind, _, i = name.partition(":")
            flavour = kind in ("adw", "amu")
            if flavour and (any(few(T, int(i))) or all(few(S, int(i))) and ge(min(f.both("eps")[0] for f in S) - mpf(8) / 10, -SLACK, "strong submission")):
                rep[f"match.{name}.pass"] = None
                continue
            c = Pair(S, T, name)
            if not c.defined:
                rep[f"match.{name}.pass"] = False if flavour else None
                alike.append(not flavour)
                continue
            now, old = c.mean
            limit = {"loss": 3 * old / 100, "auc": mpf(1) / 100, "C": mpf(3) / 100, "eps": abs(old) / 10}.get(kind, mpf(1) / 10)
            rep[f"match.{name}.d"], rep[f"match.{name}.limit"] = now - old, limit
            alike.append(ge(SLACK, (old - now if kind in ("auc", "eps") else now - old) - limit, "match " + name))
            rep[f"match.{name}.pass"] = alike[-1]
        rep["match.pass"] = all(alike)
        level = "L2" if all(fine + alike) else level
    sub, ref = man.get("submission"), man.get("reference")
    num = [x.get(k) if isinstance(x, dict) else None for x in (sub, ref) for k in ("networks_per_seed", "training_events_per_seed")]
    allowed = len(R) >= 3 and all(map(whole, num)) and num[0] == num[2] and num[3] >= num[1] and man.get("recipe_only", False) is False
    if len(R) >= 3:
        complete = whole(num[2])
        if complete and num[2] > 1:
            # exactly K different files for each reference seed, and none for another seed
            owners, seeds = man.get("single_seeds", []), man.get("reference_seeds", list(range(1, len(R) + 1)))
            complete = sorted(owners) == sorted(k for k in seeds for _ in range(num[2])) and not any(e[0] == "U" for e in rep["equal_runs"])
            if complete:
                for i, (f, k) in enumerate(zip(R, seeds)):
                    nets = [u.q for u, j in zip(U, owners) if j == k]
                    worst = max(abs(q - mp.fsum(v) / len(nets)) for q, v in zip(f.q, zip(*nets)))
                    rep[f"R{i + 1}.average_difference"] = worst
                    complete = ge(mpf("1e-6"), worst, "average") and complete
                if T:
                    rms = lambda a, b: mp.sqrt(mp.fsum((u - v) ** 2 for u, v in zip(a.q, b.q)) / a.n)  # noqa: E731
                    pairs = [rms(T[i], T[j]) for j in range(len(T)) for i in range(j)]
                    rep["singles.rms_min"] = min(rms(U[i], U[j]) for j in range(len(U)) for i in range(j))
                    rep["singles.rms_limit"] = mp.fsum(pairs) / len(pairs) / 2
                    complete = ge(rep["singles.rms_min"] - rep["singles.rms_limit"], -SLACK, "rms") and complete
            allowed = allowed and complete
        if T and complete:
            allowed = not_below("refcheck", R if num[2] == 1 else U, 3 if num[2] == 1 else 1) and allowed
        names = [("loss", 1), ("auc", -1), ("C", 1)] + [(f"adw:{i}", 1) for i in range(7)] + [(f"amu:{i}", 1) for i in range(7)] + [(f"eps:{j}", -1) for j in range(6)]
        results, hundredth = {}, mpf(1) / 100
        for prefix, Q in [("cond.", R)] + ([("condT.", T)] if T else []):
            good, label = True, "T " if prefix == "condT." else ""
            for name, worse in names:
                c, key = Pair(S, Q, name), prefix + name
                if name[:3] in ("adw", "amu") and max(mpf(f.binned(0)[0][int(name[4:])]) / f.n for f in S) < hundredth:
                    if ge(min(f.both("eps")[0] for f in S) - mpf(8) / 10, -SLACK, "strong submission"):
                        rep[key + ".pass"] = None
                        continue
                if not c.defined:
                    skipped = not (name[:3] in ("adw", "amu") and all(100 * f.binned(0)[0][int(name[4:])] >= f.n for f in T or R))
                    rep[key + ".pass"] = None if skipped else False
                    good = good and skipped
                    continue
                d, s, t = put(key, c.at(0))
                m = c.mean[1]
                tol, hard = {"loss": (mpf(0), hundredth * m), "auc": (mpf(1) / 1000, mpf(1) / 500), "C": (max(mpf(0), hundredth - m), max(hundredth, 2 * (hundredth - m))),
                             "eps": (abs(m) / 100, abs(m) / 50)}.get(name.split(":")[0], (hundredth, 2 * hundredth))
                if name[:3] in ("adw", "amu") and any(100 * f.binned(0)[0][int(name[4:])] < f.n for f in T or R):
                    hard = None
                rep[key + ".tolerance"], rep[key + ".hard"] = tol, hard
                exceeds = [not ge(SLACK, worse * d - tol, label + name + " tolerance"), not ge(SLACK, worse * d - t * s, label + name + " significance"),
                           hard is not None and not ge(SLACK, worse * d - hard, label + name + " hard limit")]
                rep[key + ".pass"] = not (exceeds[0] and exceeds[1] or exceeds[2])
                good = good and rep[key + ".pass"]
            results[prefix] = good
        rep["conditions.pass"] = results["cond."]
        if T:
            rep["conditionsT.pass"] = results["condT."]
        good = all(results.values())
        c = Pair(S, R, "eps")
        rep["m"] = c.mean[1]
        positive = not ge(SLACK, c.mean[1], "m")
        rep["G"] = c.mean[0] / c.mean[1] - 1 if positive else None
        rep["G.lower"] = None

        def margin(g):
            d, s, t = c.at(g)
            return d - t * s
        if positive and margin(-1) >= 0:
            lo, hi = mpf(-1), rep["G"]
            for _ in range(40):
                mid = (lo + hi) / 2
                lo, hi = (mid, hi) if margin(mid) >= 0 else (lo, mid)
            rep["G.lower"] = lo
        for key, name, g in (("L3", "L3", 10), ("L4", "L4 candidate", 30)):
            d, s, t = put(key, c.at(mpf(g) / 100))
            rep[key + ".pass"] = ge(d - t * s, -SLACK, key) and positive
            if rep[key + ".pass"] and good and allowed:
                level = name
    if man.get("published_standard", True) is False:
        level = "L1" if rep["L1.pass"] else None
    rep["milestone"] = None if man.get("outside_information") else level
    return rep


def as_json(rep):
    def f(v):
        if isinstance(v, mpf):
            v = float(v) + 0.0
            assert math.isfinite(v)
            return {"dec": repr(v), "hex": v.hex()}
        return v
    return {k: f(v) for k, v in rep.items()}
