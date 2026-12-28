"""Change one rule of scoring.py at a time; every change must be noticed by vectors.json.  python conformance/mutate.py"""
import concurrent.futures, json, os, sys, types
H = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, H + '/..'); sys.path.insert(0, H)
import run as R, scoring, generate as G
SRC = open(H + '/../scoring.py').read()
M = [('NCELL * c >= k * tot', 'NCELL * c > k * tot'), ('NCELL, NEFF, NGROUP, UNIT, TIE = 20', 'NCELL, NEFF, NGROUP, UNIT, TIE = 19'), ('= 20, 60', '= 20, 61'), ('= 20, 60', '= 20, 59'), ('= 20, 60', '= 20, 0'),
     ("side='right'", "side='left'"), ('B * B >= (need or NEFF) * V', 'B * B > (need or NEFF) * V'), ('S > 0 and B > 0 and B * B', 'B > 0 and B * B'), ('S > 0 and B > 0 and B * B', 'S > 0 and B * B'), ('if group and S > 0: group[-1] += cur', 'if False: pass'),
     ('if group and S > 0', 'if group'), ('if group and S > 0', 'if group and S != 0'), ('= 240, 3, 80', '= 241, 3, 80'), ('= 240, 3, 80', '= 239, 3, 80'), ('= 240, 3, 80', '= 240, 2, 80'), ('= 240, 3, 80', '= 240, 4, 80'), ('= 240, 3, 80', '= 240, 3, 79'), ('= 240, 3, 80', '= 240, 3, 81'), ('= 240, 3, 80', '= 240, 3, 60'),
     ('> WIDE * (V + v)', '>= WIDE * (V + v)'), ('if cur and enough(S + s', 'if enough(S + s'), ('if len(left): s', 'if True: s'), ('np.argsort(-score', 'np.argsort(score'), ('while i < len(o) and x[i] == t', 'for _ in range(1)'), ('f[l] * f[l] * y * y', 'f[l] * y * y'), ('left = cut(score[m], label[m], w[m], f, (S, B, V))', 'left = cut(score[m], label[m], w[m], f, (0, 0, 0))'), ('g * g * sum(q', 'g * sum(q'),
     ('b + v / b', 'b'), ('b + v / b', 'b + v / b / 2'), ('x * T[k] * T[k] / (Y[k] * Y[k])', 'x * T[k] * T[k] / Y[k]'), ('math.log1p(m * s / b)', '(m * s / b)'), ('- Z * Z', '- 2.706'), ('Z = 1.959963984540054', 'Z = 1.96'),
     ('if g != leave', 'if True'),
     ('SHAPE, NSHAPE = 0.011, 5', 'SHAPE, NSHAPE = 0.0111, 5'), ('SHAPE, NSHAPE = 0.011, 5', 'SHAPE, NSHAPE = 0.011, 4'), ('DIFF = 0.19 ', 'DIFF = 0.2 '), ('RATE = 1.24 ', 'RATE = 1.25 '), ("final = in_order(a[SIG][0], [(*a[mj], T[mj]), (*a[TOP], T[TOP])], final); ", ''), ("final = in_order(a[SIG][0], [(*a[mj], T[mj]), (*a[TOP], T[TOP])], final); ", "final = in_order(a[SIG][0], [(*a[THREE], T[THREE]), (*a[TOP], T[TOP])], final); "), ("final = in_order(a[SIG][0], [(*a[mj], T[mj]), (*a[TOP], T[TOP])], final); ", "final = in_order(*(lambda t: (t[SIG][0], [(*t[THREE], T[THREE]), (*t[TOP], T[TOP])]))(table(cells(val, e), truth['val_label'], truth['val_weight'], n, (THREE, TOP, SIG))), final); "), ('(0, -Fraction(', '(0, Fraction('), ('tau = rate * d / 2', 'tau = rate * d'), ('q + tau * tau', 'q'), ('return r * math.exp(rate * y[1])', 'return r'), ('SHARE = 0.25 ', 'SHARE = 0.26 '), ('MAXIMUM = 1e6', 'MAXIMUM = 30'), ('pen[0] = 0', 'pen[0] = 1'),
     ('- math.fsum(q * q * (o[1] + m[1])', '- 0 * math.fsum(q * q * (o[1] + m[1])'), ('(o[1] + m[1])', '(o[1])'), ('max(0.0, math.fsum(C) / NSHAPE)', 'math.fsum(max(0.0, x) for x in C) / NSHAPE'), ('math.fsum(C) / NSHAPE', 'math.fsum(C)'), ('(2 * k + 1) * (h - l) * p[k - 1] / x', '(h - l) * p[k - 1] / x'), ('hi.append(1 - up); up = up + x / tot', 'hi.append(1 - up); up = up + 1 / len(s)'),
     ('max(b[\'s\'][i], 0.0)', 'abs(b[\'s\'][i])'), ('math.sqrt(SHARE * v) * q / p', 'math.sqrt(SHARE * v)'), ('if \'sample\' not in off', 'if False'), ("'s': one(t[SIG], SIG) if S > 0 else b['s']", "'s': b['s']"), ("'b': [p[0] + x for p, x in zip(b['multijet'], one(t[TOP], TOP))]", "'b': b['b']"),
     ("Y = {k: sum(isum(np.zeros(int((lab == k).sum()), int), w[lab == k], 1)[0]) for k in range(4)}\n    for name", "Y = {k: 2 * sum(isum(np.zeros(int((lab == k).sum()), int), w[lab == k], 1)[0]) for k in range(4)}\n    for name"), ("truth['test_region'] == i", "truth['test_region'] >= i"), ('group = merge_scaled(t[SIG][0], [(*t[mj], T[mj], Y[mj]), (*t[TOP], T[TOP], Y[TOP])])', 'group = [[i] for i in range(len(pre))]'),
     ("(('primary', THREE, MIXED), ('mixed', MIXED, THREE))", "(('primary', THREE, MIXED), ('mixed', MIXED, MIXED))"), ("jackknife_stat': [limit(tab(x)) for x in r[1:]]", "jackknife_stat': [limit(tab(x)) for x in r[:1] * 50]"),
     ("net['changed'][q] >= h3 / 2", "net['changed'][q] >= h3 / 2.01"), ("net['changed'][q] >= h3 / 2", "net['changed'][q] >= h3 / 1.99"), ("res['frozen'] = h3 <= 0 or", "res['frozen'] ="), ('for q in SHIFTS)\n    res[\'all', 'for q in SHIFTS[:2])\n    res[\'all'), ('for q in SHIFTS)\n    res[\'all', 'for q in SHIFTS[1:])\n    res[\'all'), ('REGION = 1.05 ', 'REGION = 1.0501 '), ('REGION = 1.05 ', 'REGION = 1.0499 '), ('for q in REGIONS)', 'for q in REGIONS[1:])'), ('for q in REGIONS)', 'for q in REGIONS[:2])'), ("if not res['frozen']", 'if False'), ("if not res['all_regions']", 'if False'), ('(NGROUP - 1) / NGROUP *', '1 *'), ('Z95 * stat', '2 * stat'), ('Z95 = 1.644854', 'Z95 = 1.65'), ('(n - 1)) if n > 1', 'n) if n > 1'), ('** 2 / n)', '** 2)'), ('T95[min(n, 10)]', 'T95[max(2, min(n, 10) - 1)]'), ('T95[min(n, 10)]', 'T95[min(n, 9)]'),
     ('3: 2.919986', '3: 2.92'), ('2: 6.313752', '2: 6.3'), ('4: 2.353363', '4: 2.3534'), ('5: 2.131847', '5: 2.1319'), ('9: 1.859548', '9: 1.8596'), ('10: 1.833113', '10: 1.8332'), ('gm >= g3 / 2', 'gm >= g3 / 2.01'), ('gm >= g3 / 2', 'gm >= g3 / 1.99'), ('g3 <= 0 or', ''), ('n != 3', 'n < 3'), ('n != 3', 'n > 3'), ('n != 3', 'n < 2'), ('hm >= h3 / 2', 'hm >= h3 / 2.01'), ('hm >= h3 / 2', 'hm >= h3 / 1.99'), ('h3 <= 0 or', ''), ("if not res['transfer_network']", 'if False'), ("le(pr['upper95'], levels['L4'])", "le(A, levels['L4'])"), ("le(pr['upper95'], levels['L4'])", 'False'), ("le(pr['upper95'], levels['L4'])", "le(pr['upper95'], levels['L3'])"), ("le(pr['upper95'], levels['L4'])", "le(res['mixed']['upper95'], levels['L4'])"), ("1 - A / net['primary']", "1 - A / ref['primary']"), ("1 - M / net['mixed']", "1 - M / ref['mixed']"),
     ("le(pr['upper95'], levels['L3'])", "le(A, levels['L3'])"), ("le(pr['upper95'], levels['L3'])", "le(res['mixed']['upper95'], levels['L3'])"), ("le(A, levels['L1'])", "le(M, levels['L1'])"), ("if not res['transfer']", 'if False'), ("('mixed', MIXED)", "('mixed', THREE)"),
     ('(pool(a[TOP][0], pre), pool(a[TOP][1], pre), T[TOP])', '(pool(a[TOP][0], pre), pool(a[TOP][1], pre), 0)'), ('final = [[c for i in g for c in pre[i]] for g in group]', 'final = pre'),
     ("n = len(e) + 1\n    def grouped", "n = len(e) + 1; pre = [[i] for i in range(n)]\n    def grouped"), ("make_bins(val, truth['val_label'], truth['val_weight'], T)", "make_bins(test, truth['test_label'], truth['test_weight'], T)"), ('q = w * w', 'q = abs(w) * w'), ('(int(h) << 32)', '(int(h) << 31)'),
     ('[x * T[k] / Y[k] / UNIT if', '[x * T[k] / Y[k] / UNIT * 1.0001 if'), ('* f[SIG] / UNIT, sum(', '* f[SIG] / UNIT * 1.0001, sum('), ('TIE = 20, 60, 50, 2 ** 24, 1e-9', 'TIE = 20, 60, 50, 2 ** 24, 1e-5'), ('u = u[::-1]; tot', 'u = u[::-1]; s = [abs(z) for z in s]; tot'), ("le(A, levels['entry'])", "le(A, levels['L1'])"), ("le(A, levels['L2'])", "le(A, levels['L3'])")]


def noticed(i):
    """Go through the cases until one differs."""
    a, b = M[i]; v = json.load(open(H + '/vectors.json'))
    m = types.ModuleType('scoring'); exec(compile(SRC.replace(a, b), 'scoring.py', 'exec'), m.__dict__); sys.modules['scoring'] = m; G.S = m; done = {}
    def run(k):
        if k not in done: done[k] = G.solve(v['runs'][k])
        return done[k]
    try:
        for k in sorted(range(len(v['runs'])), key=lambda k: (k not in (38, 1, 21, 23, 28, 13), k)):
            if not R.same(G.write_run(run(k)), v['runs'][k]['expect']): return True
        for c in v['sets']:
            q = m.combine([run(k) for k in c['runs']], c.get('levels', v['levels']))
            if c.get('outside'): q['milestone'] = None
            if not R.same(G.write_set(q), c['expect']): return True
    except Exception: return True
    return False


def main():
    for i, (a, _) in enumerate(M):
        if a not in SRC: sys.exit(f'mutation {i} does not apply: {a}')
    with concurrent.futures.ProcessPoolExecutor() as e: miss = [f'{a}  ->  {b}' for (a, b), ok in zip(M, e.map(noticed, range(len(M)))) if not ok]
    print(f'{len(M) - len(miss)} of {len(M)} mutations noticed'); [print('  missed:', x) for x in miss]; sys.exit(bool(miss))


if __name__ == '__main__': main()
