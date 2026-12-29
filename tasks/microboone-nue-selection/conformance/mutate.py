"""Changes one rule of the reference implementation at a time; the vectors must notice every change. Last line: <n> of <n> mutations noticed"""
import os, shutil, subprocess, sys, tempfile
from concurrent.futures import ThreadPoolExecutor
P = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
S, R = 'scoring.py', 'prepare.py'
M = [(S, "0 if j < 4 else", "0 if j < 6 else"), (S, "39 if j == 80", "38 if j == 80"), (S, "j // 2 - 1", "(j + 1) // 2 - 1"), (S, "LOW = 12", "LOW = 13"), (S, "LOW = 12", "LOW = 11"), (S, "ECUT = 600.0", "ECUT = 600.0000001"), (S, "p[1] < ECUT", "p[1] <= ECUT"),
     (S, "p[0] >= t, (p[0] >= t)", "p[0] > t, (p[0] > t)"), (S, "(self.kind == 0) | (self.kind == 2)", "self.kind == 0"), (S, "(self.kind == 0) | (self.kind == 2)", "self.kind != 1"), (S, "b = truth.kind == 0; c = truth.cosmic == 1; h", "b = truth.kind != 1; c = truth.cosmic == 1; h"),
     (S, "b = truth.kind == 0; c = truth.cosmic == 1; h", "b = (truth.kind == 0) & (truth.cosmic == 0); c = truth.cosmic == 1; h"), (S, "sel[j] if j < LOW else low[j]", "low[j]"), (S, "sel[j] if j < LOW else low[j]", "sel[j]"), (S, "LEE[j] * w[BIN[j]] * int(low[j])", "LEE[j] * w[BIN[j]] * int(sel[j])"),
     (S, "/ TSUM\n    S =", "/ math.fsum(t for t, x in zip(T, d) if x)\n    S ="), (S, "s = max(1., eff / EFF_REF)", "s = eff / EFF_REF"), (S, "s = max(1., eff / EFF_REF)", "s = 1."), (S, "(DIRT + EXT) * s", "DIRT + EXT * s"), (S, "(DIRT + EXT) * s + x * c", "(DIRT + EXT) * s"), (S, "(DIRT + EXT) * s + x * c", "max((DIRT + EXT) * s, x * c)"),
     (S, "sl = max(1., S / S_REF)", "sl = 1."), (S, "sl = max(1., S / S_REF)", "sl = s"), (S, "(DIRT + EXT_LOW) * sl", "(DIRT + EXT) * sl"), (S, "+ x * c_low", "+ x * c"), (S, "+ x * c_low", ""), (S, "(B + (f * B) ** 2)", "(B + (FSYS * B) ** 2)"), (S, "(T_REF + (f * T_REF) ** 2)", "(T_REF + (FSYS * T_REF) ** 2)"),
     (S, "p(m) > .05", "p(m) > .1"), (S, "range(n + 1))", "range(n))"), (S, "(GROUPS - 1) / GROUPS", "1 / (GROUPS - 1)"), (S, "tot[x] - t[x][g] for x in ('n', 'sel', 'low')", "tot[x] - t[x][g] * (x != 'n') for x in ('n', 'sel', 'low')"),
     (S, "upper(t['b']), upper(t['b_low'])", "upper(t['b']), t['b_low']"), (S, "upper(t['b']), upper(t['b_low'])", "t['b'], upper(t['b_low'])"), (S, "Z95 = 1.6448536269514722", "Z95 = 1.96"), (S, "- math.sqrt((Z95", "- abs((Z95"),
     (S, "int(nb[q]) + 1", "int(nb[q])"), (S, "int(nc[q]), 0", "0, 0"), (S, "cand = np.unique(score[s])[::-1]", "cand = np.unique(score[s])"), (S, "* (1 - 1e-12)", "* (1 - 1e-2)"), (S, "* (1 - 1e-12)", "* 1"), (S, "F=1.7, cosmic=1", "F=1.7, cosmic=0"), (S, "F=.7, cosmic=1", "F=.7, cosmic=2"), (S, "(2 if len(runs) == 3 else 1)", "len(runs)"), (S, "(2 if len(runs) == 3 else 1)", "1"), (S, "[g and not m for g, m in zip(good, miss)]", "[not m for m in miss]"), (S, "d = 1 + g - g * F", "d = 1 - g * F"), (S, "if d > 0 else None", "if d > .1 else None"), (S, "[len(runs) // 2]", "[0]"), (S, "np.unique(a, return_inverse=True)[1], np.unique(b, return_inverse=True)[1]", "np.argsort(a), np.argsort(b)"), (S, "* (1 - 1e-12)", "* (1 - 1e-9)"), (S, "return x >= limit - TOL", "return x >= limit"), (S, "return x >= limit - TOL", "return x >= limit - 1e-8"), (S, "p[0] >= t, (p[0] >= t)", "p[0] >= t - 1e-9, (p[0] >= t - 1e-9)"), (S, "c = truth.cosmic == 1; h", "c = (truth.cosmic == 1) & (truth.kind == 0); h"), (S, "c = truth.kind == 1, truth.kind == 0, truth.cosmic == 1; cand", "c = truth.kind == 1, truth.kind == 0, (truth.cosmic == 1) & (truth.kind == 0); cand"), (S, "t = threshold(val, pv[0])", "t = threshold(test, pt[0])"), (S, "k1 / n1 - k2 / n2", "k2 / n2 - k1 / n1"), (S, "p * (1 - p) * (1 / n1 + 1 / n2)", "p * (1 - p) * (1 / n2)"),
     (S, "<= 3 + TOL", "<= 3"), (S, "abs(r['sample']['z']) <= 3", "abs(r['sample']['z']) <= 30"), (S, "'L1': dict(M=.15, cosmic=3)", "'L1': dict(M=.15, cosmic=4)"), (S, "'L1': dict(M=.15", "'L1': dict(M=.14"), (S, "'L1': dict(M=.15, cosmic=3)", "'L1': dict(M=.12, cosmic=3)"), (S, "dict(M=.18, cosmic=3)", "dict(M=.20, cosmic=3)"), (S, "F=.7, cosmic=1", "F=.6, cosmic=1"),
     (S, "F=1.7, cosmic=1", "F=1.8, cosmic=1"), (S, "F=1.7, cosmic=1, runs=3, bound=True, stable=True", "F=1.7, cosmic=1, runs=3, bound=True"), (S, "F=.7, cosmic=1, runs=3", "F=.7, cosmic=1, runs=1"), (S, "ge(s[k]['M'], .95 * r['M'])", "True"), (S, "ge(s[k]['F'], .9 * r['F'])", "True"), (S, "ge(s[k]['F'], .9 * r['F'])", "ge(s[k]['F'], r['F'])"), (S, "'bound_M' if bound else 'M'", "'M'"), (S, "'bound_F' if bound else 'F'", "'F'"), (S, "'bound_F' if bound else 'F'", "'bound_F'"), (S, "dict(M=.35, F=.7", "dict(M=.36, F=.7"), (S, "runs=3, bound=True, stable", "runs=3, stable"),
     (S, "'bound_M' if bound else 'M'", "'bound_M'"), (S, "np.bincount(self.group[s] * NB", "np.bincount(self.group[s] % 50 * NB"), (S, "k in s and", "k in s or"),
     (R, "mbnue-split-v1", "mbnue-split-v2"), (R, "% 20\n", "% 19\n"), (R, "m < 9 else 1 if m < 12", "m < 10 else 1 if m < 12"), (R, "m < 9 else 1 if m < 12", "m < 9 else 1 if m < 13"), (R, "mbnue-key-v1", "mbnue-key-v2"), (R, "mbnue-group-v1", "mbnue-group"), (R, "'>Q'", "'<Q'"), (R, "% 100", "% 99"),
     (R, "(v[:, 0] > 3)", "(v[:, 0] >= f3)".replace('f3', '3')), (R, "v[:, 0] < 253.35", "v[:, 0] < 253.3501"), (R, "abs(v[:, 1]) < 113.5", "v[:, 1] < 113.5"), (R, "abs(v[:, 1]) < 113.5", "abs(v[:, 1]) <= 113.5"), (R, "(v[:, 2] > 3)", "(v[:, 2] >= 3)"), (R, "v[:, 2] < 1033.8", "v[:, 2] < 1033.7999"),
     (R, "v = v.astype('f8'); return", "v = v.astype('f8').astype('f4'); return") if False else (R, "np.floor(20 * E)", "np.round(20 * E)"), (R, "20 * E), 80", "20 * E), 79"), (R, "abs(g('nu_pdg').ravel())", "g('nu_pdg').ravel()"), (R, "(pe > 50)", "(pe >= 50)"), (R, "(dep == 0) & (pe > 50)", "(pe > 50)"), (R, "np.maximum.at", "np.add.at"),
     (R, "(sample == 'inclusive') & (dep == 0)", "(dep == 0)"), (R, "np.where(sig, 1, 3)", "np.where(sig, 1, 0)"), (R, "np.where(sig, 2, 0)", "np.where(sig, 0, 0)"), (R, "[kind != 0, dep == 0, ~fv, ~cc, pdg == 14], [0, 1, 2, 3, 4]", "[kind != 0, ~fv, dep == 0, ~cc, pdg == 14], [0, 2, 1, 3, 4]"),
     ('check.py', "[0-9]+(\\.[0-9]+)?", "[0-9]*(\\.[0-9]+)?"), ('check.py', "rb'-?[0-9]+", "rb'[+-]?[0-9]+"), ('check.py', "[0-9a-f]{16}", "[0-9a-fA-F]{16}")]


def one(m):
    f, a, b = m
    with tempfile.TemporaryDirectory() as d:
        for x in ('scoring.py', 'prepare.py', 'check.py', 'files.json', 'remote.py'): shutil.copy(f'{P}/{x}', d)
        shutil.copytree(f'{P}/conformance', f'{d}/conformance'); shutil.copytree(f'{P}/reference', f'{d}/reference'); t = open(f'{d}/{f}').read()
        if a not in t: return m, 'text not found'
        open(f'{d}/{f}', 'w').write(t.replace(a, b, 1)); r = subprocess.run([sys.executable, '-B', f'{d}/conformance/run.py'], capture_output=True, text=True, timeout=900); return m, 'noticed' if r.returncode and ('FAILED' in r.stdout or 'Error' in r.stderr) else 'NOT NOTICED'


if __name__ == '__main__':
    with ThreadPoolExecutor(int(os.environ.get('JOBS', 4))) as ex: res = list(ex.map(one, M))
    for m, r in res:
        if r != 'noticed': print(r, m)
    n = sum(r == 'noticed' for _, r in res); print(f'{n} of {len(M)} mutations noticed'); sys.exit(n != len(M))
