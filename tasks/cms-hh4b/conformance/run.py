"""Compare an implementation with vectors.json.  python conformance/run.py [answers.json]
Without a file the reference implementation is tested. answers.json: {"runs": [expect, ...], "sets": [expect, ...]} from another program."""
import json, math, os, sys
H = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, H + '/..'); sys.path.insert(0, H)
EXACT = {'edges', 'cells', 'transfer', 'transfer_network', 'frozen', 'all_regions', 'milestone'}


def same(a, b, key=''):
    if isinstance(b, dict): return isinstance(a, dict) and set(a) == set(b) and all(same(a[k], b[k], k) for k in b)
    if key == 'edges': return len(a) == len(b) and all(float.fromhex(x) == float.fromhex(y) for x, y in zip(a, b))
    if key in EXACT or b is None or isinstance(b, (str, bool)): return a == b
    if isinstance(b, list): return isinstance(a, list) and len(a) == len(b) and all(same(x, y, '') for x, y in zip(a, b))
    return isinstance(a, (int, float)) and not isinstance(a, bool) and abs(a - b) <= 1e-9 * max(1, abs(b))


def answers(v):
    import generate as G, scoring as S
    r = [G.solve(c) for c in v['runs']]; s = []
    for c in v['sets']:
        q = S.combine([r[i] for i in c['runs']], c.get('levels', v['levels']))
        if c.get('outside'): q['milestone'] = None
        s.append(G.write_set(q))
    return {'runs': [G.write_run(x) for x in r], 'sets': s}


def compare(v, a):
    bad = [f'{k} {i}' for k in ('runs', 'sets') for i, c in enumerate(v[k]) if i >= len(a[k]) or not same(a[k][i], c['expect'])]
    return len(v['runs']) + len(v['sets']), bad


if __name__ == '__main__':
    v = json.load(open(H + '/vectors.json')); n, bad = compare(v, json.load(open(sys.argv[1])) if len(sys.argv) > 1 else answers(v))
    print(f'{n - len(bad)} of {n} cases passed', '' if not bad else f'; failed: {bad}'); sys.exit(bool(bad))
