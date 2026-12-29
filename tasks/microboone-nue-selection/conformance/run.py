"""Compares the reference implementation with conformance/vectors.json. Last line: <n> of <n> cases passed"""
import json, os, sys
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path[:0] = [HERE, os.path.dirname(HERE)]


def close(a, b):
    if isinstance(b, dict): return isinstance(a, dict) and set(a) == set(b) and all(close(a[k], b[k]) for k in b)
    if isinstance(b, float) or isinstance(a, float): return abs(a - b) <= 1e-9 * max(1, abs(b))
    return a == b


def failures():
    import generate as G, prepare
    from compute import run_case, run_counts, run_levels
    V = json.load(open(f'{HERE}/vectors.json')); bad = []
    for i, c in enumerate(V['hash']):
        if ('%016x' % prepare.key_of(c['run'], c['subrun'], c['event']), prepare.split_of_run(c['run']), prepare.group_of(c['run'], c['subrun'])) != (c['key'], c['split'], c['group']): bad.append(('hash', i))
    for n, new in (('truth', G.truths()), ('line', G.lines()), ('order', G.orders())): bad += [(n, i) for i, (a, b) in enumerate(zip(new, V[n])) if a != b]
    for n, i, c in [(n, i, c) for n in ('score', 'counts') for i, c in enumerate(V[n])]:
        try:
            e = (run_case if n == 'score' else run_counts)(c); one, three = e.pop('one'), e.pop('three'); ok = close(e, c['expect']) and one == c['level_as_one_run'] and three == c['level_as_three_runs']
        except Exception: ok = False
        if not ok: bad.append((n, i))
    bad += [('levels', i) for i, c in enumerate(V['levels']) if not close(run_levels(c), c['expect'])]
    return bad, sum(len(x) for x in V.values())


if __name__ == '__main__':
    bad, n = failures()
    for b in bad: print('FAILED', *b)
    print(f'{n - len(bad)} of {n} cases passed'); sys.exit(bool(bad))
