"""Change one rule of scoring.py at a time; every change must be noticed by vectors.json.  python conformance/mutate.py"""
import json, os, sys, types
H = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, H + '/..'); sys.path.insert(0, H)
import run as R, scoring, generate as G
SRC = open(H + '/../scoring.py').read()
M = [('NCELL * c >= k * tot', 'NCELL * c > k * tot'), ('NCELL, NEFF, NGROUP, UNIT, TIE = 20', 'NCELL, NEFF, NGROUP, UNIT, TIE = 19'), ('= 20, 60', '= 20, 61'), ('= 20, 60', '= 20, 59'), ('= 20, 60', '= 20, 0'),
     ("side='right'", "side='left'"), ('B * B >= (need or NEFF) * V', 'B * B > (need or NEFF) * V'), ('S > 0 and B > 0 and B * B', 'B > 0 and B * B'), ('S > 0 and B > 0 and B * B', 'S > 0 and B * B'), ('if group and S > 0: group[-1] += cur', 'if False: pass'),
     ('if group and S > 0', 'if group'), ('if group and S > 0', 'if group and S != 0'), ('= 240, 3, 80', '= 241, 3, 80'), ('= 240, 3, 80', '= 239, 3, 80'), ('= 240, 3, 80', '= 240, 2, 80'), ('= 240, 3, 80', '= 240, 4, 80'), ('= 240, 3, 80', '= 240, 3, 79'), ('= 240, 3, 80', '= 240, 3, 81'), ('= 240, 3, 80', '= 240, 3, 60'),
     ('> WIDE * (V + v)', '>= WIDE * (V + v)'), ('if cur and enough(S + s', 'if enough(S + s'), ('if len(left): s', 'if True: s'), ('np.argsort(-score', 'np.argsort(score'), ('while i < len(o) and x[i] == t', 'for _ in range(1)'), ('f[l] * f[l] * y * y', 'f[l] * y * y'), ('left = cut(score[m], label[m], w[m], f, (S, B, V))', 'left = cut(score[m], label[m], w[m], f, (0, 0, 0))'), ('g * g * sum(q', 'g * sum(q'),
     ('b + v / b', 'b'), ('b + v / b', 'b + v / b / 2'), ('T * T / (y * y)', 'T * T / y'), ('math.log1p(m * s / b)', '(m * s / b)'), ('- Z * Z', '- 2.706'), ('Z = 1.959963984540054', 'Z = 1.96'), ('(flat * b) ** 2', '(flat * b)'), ('flat5\': limit(r, 0.05)', 'flat5\': limit(r, 0.06)'),
     ('if g != leave', 'if True'), ('(NGROUP - 1) / NGROUP *', '1 *'), ('Z95 * stat', '2 * stat'), ('Z95 = 1.644854', 'Z95 = 1.65'), ('(n - 1)) if n > 1', 'n) if n > 1'), ('** 2 / n)', '** 2)'), ('T95[min(n, 10)]', 'T95[max(2, min(n, 10) - 1)]'), ('T95[min(n, 10)]', 'T95[min(n, 9)]'),
     ('3: 2.919986', '3: 2.92'), ('2: 6.313752', '2: 6.3'), ('4: 2.353363', '4: 2.3534'), ('5: 2.131847', '5: 2.1319'), ('9: 1.859548', '9: 1.8596'), ('10: 1.833113', '10: 1.8332'), ('gm >= g3 / 2', 'gm >= g3 / 2.01'), ('gm >= g3 / 2', 'gm >= g3 / 1.99'), ('g3 <= 0 or', ''), ('n != 3', 'n < 3'), ('n != 3', 'n > 3'), ('n != 3', 'n < 2'), ('hm >= h3 / 2', 'hm >= h3 / 2.01'), ('hm >= h3 / 2', 'hm >= h3 / 1.99'), ('h3 <= 0 or', ''), ("if res['transfer_network']: mile", 'if True: mile'), ("le(res['primary']['upper95'], levels['L4'])", "le(A, levels['L4'])"), ("le(res['primary']['upper95'], levels['L4'])", 'False'), ("le(res['primary']['upper95'], levels['L4'])", "le(res['primary']['upper95'], levels['L3'])"), ("le(res['primary']['upper95'], levels['L4'])", "le(res['mixed']['upper95'], levels['L4'])"), ("1 - A / net['primary']", "1 - A / ref['primary']"), ("1 - M / net['mixed']", "1 - M / ref['mixed']"),
     ("le(res['primary']['upper95'], levels['L3'])", "le(A, levels['L3'])"), ("le(res['primary']['upper95'], levels['L3'])", "le(res['mixed']['upper95'], levels['L3'])"), ("le(A, levels['L1'])", "le(M, levels['L1'])"), ("if not res['transfer']", 'if False'), ("('mixed', MIXED)", "('mixed', THREE)"),
     ('(pool(a[TOP][0], pre), pool(a[TOP][1], pre), T[TOP])', '(pool(a[TOP][0], pre), pool(a[TOP][1], pre), 0)'), ('sig, bkg = parts(allv); group = merge(sig, bkg)', 'sig, bkg = parts(allv); group = [[i] for i in range(len(sig))]'),
     ("n = len(e) + 1\n    cell = ", "n = len(e) + 1; pre = [[i] for i in range(n)]\n    cell = "), ("make_bins(val, truth['val_label'], truth['val_weight'], T)", "make_bins(test, truth['test_label'], truth['test_weight'], T)"), ('q = w * w', 'q = abs(w) * w'), ('(int(h) << 32)', '(int(h) << 31)'),
     ('* tot_sig / S / UNIT', '* tot_sig / S / UNIT * 1.0001'), ('TIE = 20, 60, 50, 2 ** 24, 1e-9', 'TIE = 20, 60, 50, 2 ** 24, 1e-5'), ('u = u[::-1]; tot', 'u = u[::-1]; s = [abs(z) for z in s]; tot'), ("le(A, levels['entry'])", "le(A, levels['L1'])"), ("le(A, levels['L2'])", "le(A, levels['L3'])")]


def main():
    v = json.load(open(H + '/vectors.json')); miss = []
    for i, (a, b) in enumerate(M):
        if a not in SRC: sys.exit(f'mutation {i} does not apply: {a}')
        m = types.ModuleType('scoring'); exec(compile(SRC.replace(a, b), 'scoring.py', 'exec'), m.__dict__); sys.modules['scoring'] = m; G.S = m
        try: _, bad = R.compare(v, R.answers(v))
        except Exception as e: bad = [repr(e)]
        if not bad: miss.append(f'{a}  ->  {b}')
    print(f'{len(M) - len(miss)} of {len(M)} mutations noticed'); [print('  missed:', x) for x in miss]; sys.exit(bool(miss))


if __name__ == '__main__': main()
