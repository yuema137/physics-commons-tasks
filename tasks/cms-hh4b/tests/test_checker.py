"""python -m pytest -q tests      The last two tests need prepared data: HH4B_PREP=/path/to/prep"""
import hashlib, json, os, shutil, subprocess, sys
import numpy as np, pytest
H = os.path.dirname(os.path.abspath(__file__)); P = H + '/..'; sys.path[:0] = [P, P + '/conformance']
import check, prepare, scoring as S, generate as G
NV = NT = 40


@pytest.fixture
def sub(tmp_path):
    d = tmp_path / 's'; (d / 'model').mkdir(parents=True); (d / 'training').mkdir(); (d / 'model/model.py').write_text('x=1'); (d / 'training/log.txt').write_text('log'); (d / 'training/train.py').write_text('pass')
    for k in (1, 2, 3):
        (d / f'seed_{k}').mkdir(); g = np.random.default_rng(k)
        for q, n in (('val', NV), ('test', NT)): np.save(d / f'seed_{k}/{q}.npy', g.normal(size=n).astype('<f4'))
    shutil.copy(P + '/example/manifest.json', d); seal(d); return d


def seal(d):
    m = json.load(open(d / 'manifest.json')); m['files'] = {f: check.sha(os.path.join(d, f)) for f in check.walk(str(d)) if f != 'manifest.json'}; json.dump(m, open(d / 'manifest.json', 'w'))


def edit(d, f): m = json.load(open(d / 'manifest.json')); f(m); json.dump(m, open(d / 'manifest.json', 'w'))
def rule(d):
    try: check.read_submission(str(d), NV, NT); return 0
    except S.Refused as e: return e.rule
def put(d, name, v): np.save(d / name, v); seal(d)


def test_accepts(sub): assert rule(sub) == 0


@pytest.mark.parametrize('f', [lambda m: m.pop('statement'), lambda m: m.update(extra=1), lambda m: m.update(networks_per_run=None), lambda m: m.update(networks_per_run=True), lambda m: m.update(test_evaluations=0), lambda m: m.update(test_evaluations=1.5), lambda m: m.update(outside_material='<none>'), lambda m: m.update(outside_material=''),
    lambda m: m['statement'].update(no_test_events_used=False), lambda m: m['statement'].update(no_mixed_events_used='yes'), lambda m: m['statement'].update(no_forbidden_shortcut=None), lambda m: m['statement'].update(signed_by='<name>'), lambda m: m['training'].update(choices_made_on='test'), lambda m: m['training'].update(seeds=[]), lambda m: m['training'].update(seeds=[1, 2, 4]), lambda m: m['training'].update(seeds=[True, 2, 3]), lambda m: m['training'].update(final_runs=4), lambda m: m['training'].update(final_runs=None), lambda m: m['statement'].update(no_validation_events_in_fit=False), lambda m: m['training'].pop('hours'), lambda m: m.update(files=[])])
def test_manifest(sub, f): edit(sub, f); assert rule(sub) == 1


@pytest.mark.parametrize('t', ['', '[]', '{"files": {}, "files": {}}', '{"files": NaN}', '\x00'])
def test_bad_json(sub, t): (sub / 'manifest.json').write_text(t); assert rule(sub) == 1


def test_no_manifest(sub): os.remove(sub / 'manifest.json'); assert rule(sub) == 1
def test_template(sub): shutil.copy(P + '/example/manifest-template.json', sub / 'manifest.json'); seal(sub); assert rule(sub) == 1


@pytest.mark.parametrize('n', ['x.txt', '.DS_Store', 'seed_1/extra.npy', 'seed_01/val.npy', 'seed_0/val.npy', 'Seed_4/val.npy'])
def test_extra(sub, n): (sub / n).parent.mkdir(exist_ok=True); (sub / n).write_text('a'); seal(sub); assert rule(sub) == 2


def test_link(sub): os.symlink('/etc/hosts', sub / 'model/l'); assert rule(sub) == 2
def test_empty_dir(sub): (sub / 'other').mkdir(); assert rule(sub) == 2
@pytest.mark.parametrize('n', ['seed_2/val.npy', 'model/model.py', 'training/log.txt', 'training/train.py'])
def test_missing(sub, n): os.remove(sub / n); seal(sub); assert rule(sub) == 3
def test_fourth_run(sub): shutil.copytree(sub / 'seed_3', sub / 'seed_4'); seal(sub); assert rule(sub) == 3
def test_other_seed(sub): os.rename(sub / 'seed_3', sub / 'seed_4'); seal(sub); assert rule(sub) == 3
def test_two_runs(sub): shutil.rmtree(sub / 'seed_3'); seal(sub); assert rule(sub) == 3
def test_changed(sub): (sub / 'model/model.py').write_text('x=2'); assert rule(sub) == 4
def test_unlisted(sub): (sub / 'model/w.bin').write_text('x'); assert rule(sub) == 4


@pytest.mark.parametrize('v', [np.zeros(NT - 1, '<f4'), np.zeros(NT, '<f8'), np.zeros(NT, '>f4'), np.zeros((NT, 1), '<f4'), np.zeros(NT, '<i4')])
def test_format(sub, v): put(sub, 'seed_1/test.npy', v); assert rule(sub) == 5
def test_cut(sub): b = (sub / 'seed_1/test.npy').read_bytes(); (sub / 'seed_1/test.npy').write_bytes(b[:-4]); seal(sub); assert rule(sub) == 5
def test_pickle(sub): np.save(sub / 'seed_1/test.npy', np.array([{}] * NT, object), allow_pickle=True); seal(sub); assert rule(sub) == 5
@pytest.mark.parametrize('x', [np.nan, np.inf, -np.inf])
def test_nonfinite(sub, x): v = np.arange(NT, dtype='<f4'); v[3] = x; put(sub, 'seed_3/test.npy', v); assert rule(sub) == 6
def test_constant(sub): v = np.zeros(NT, '<f4'); v[1] = -0.0; put(sub, 'seed_3/val.npy', v); assert rule(sub) == 7
def test_equal(sub):
    shutil.copy(sub / 'seed_1/test.npy', sub / 'seed_2/test.npy'); seal(sub); assert rule(sub) == 8
    edit(sub, lambda m: m.update(equal_runs_explained='no random numbers')); assert rule(sub) == 0


def arrays(k=2):
    c = G.case(**G.RUNS[k]); f = lambda q: np.array([float.fromhex(x) for x in q], np.float32); t = {'totals': c['totals'], 'test_group': np.array(c['test']['group'])}
    for s in ('val', 'test'): t[s + '_label'] = np.array(c[s]['label']); t[s + '_weight'] = np.array(c[s]['weight'], np.int64)
    return f(c['val']['score']), f(c['test']['score']), t


def test_rising_map():                                      # any rising map of the score gives the same result
    v, t, T = arrays(); a = S.score_run(v, t, T); g = lambda x: (x * 4 + 1).astype(np.float32); u = np.unique(np.r_[v, t]); assert len(np.unique(g(u))) == len(u)
    b = S.score_run(g(v), g(t), T); assert a['primary'] == b['primary'] and a['mixed'] == b['mixed']


def test_row_order():
    v, t, T = arrays(); a = S.score_run(v, t, T); o = np.random.default_rng(0).permutation(len(t)); U = {**T, **{k: T[k][o] for k in ('test_label', 'test_weight', 'test_group')}}; assert S.score_run(v, t[o], U)['primary'] == a['primary']


def test_empty_tail_gives_no_low_limit():                    # 5% of the signal alone in a background-free top cell must be joined
    v, t, T = arrays(0); a = S.score_run(v, t, T)['primary']['limit']; g = np.random.default_rng(1)
    for x, l in ((v, T['val_label']), (t, T['test_label'])): i = np.where(l == 2)[0]; x[g.choice(i, len(i) // 20, False)] = 99
    r = S.score_run(v, t, T)['primary']; assert min(b * b / q for b, q in zip(r['background'], r['variance'])) >= 60


def test_edges_ignore_test_events():
    v, t, T = arrays(); a = S.score_run(v, t, T)['edges']; assert S.score_run(v, t[::-1].copy(), T)['edges'] == a


def truth(nb, ns, seed):
    g = np.random.default_rng(seed); T = {'totals': [40000 << 24, 2800 << 24, 26 << 24, 40000 << 24]}; x = {}
    for q, mix in (('val', 0), ('test', nb)):
        l = np.concatenate([np.full(nb, 0), np.full(nb // 8, 1), np.full(ns, 2), np.full(mix, 3)]).astype(np.int8); T[q + '_label'] = l; T[q + '_weight'] = np.full(len(l), 1 << 20); x[q] = g.normal(size=len(l)) + 1.5 * (l == 2)
    T['test_group'] = g.integers(0, 50, len(l)); return T, x


@pytest.mark.parametrize('seed', range(3))
def test_better_score_is_not_punished(seed):                 # signal moved up, to a perfect score: no rise beyond a few per cent, and the end is far below the start
    T, x = truth(20000, 3000, seed); best = np.inf
    for d in (0, .25, .5, .75, 1, 1.5, 2, 2.5, 3, 4, 6, 10, 100):
        r = S.score_run(*[(x[q] + d * (T[q + '_label'] == 2)).astype('f4') for q in ('val', 'test')], T)
        for k in ('primary', 'mixed'): assert min(b * b / v for b, v in zip(r[k]['background'], r[k]['variance'])) >= 60
        a = r['primary']['limit']; assert a < 1.08 * best; best = min(a, best)
    assert best < 2


def test_cut_keeps_ties_together():                          # equal scores are never separated
    s = np.array([5.] * 20 + [1.] * 300 + [0.] * 300, 'f4'); l = np.array([2] * 20 + [0] * 599 + [1]); e, g = S.make_bins(s, l, np.full(620, 1000), [1, 0, 1, 1]); assert e.tolist() == [5., 1.] and g == [[0, 1], [2]]


def test_exact_large_sums():
    w = np.array([2 ** 31 - 1] * 1000 + [-(2 ** 31 - 1)] * 3, np.int64); a, q = S.isum(np.zeros(1003, int), w, 1); assert a[0] == 997 * (2 ** 31 - 1) and q[0] == 1003 * (2 ** 31 - 1) ** 2


@pytest.mark.parametrize('new,ok', [(1.03, True), (1.0301, False), (.96, True), (.94, False), (1.0, True)])
def test_repeat(new, ok): assert S.repeat([.99, 1., 1.01], new)['accepted'] is ok
def test_data_equivalent(): assert S.data_equivalent(2., {'network': {'primary': 4.}}) == 4
def test_repeat_finds_copies(): r = S.repeat([1., 1.0001, .9999], 1.02); assert r['within_tolerance'] and not r['fits_scatter'] and not r['accepted']


def raw(phi, h, k=1): x = np.zeros((len(phi), 10, 4), np.float32); x[:, :k] = [50.1, 1.2345, 0, 9.87]; x[:, :k, 2] = np.asarray(phi)[:, None]; return prepare.grid(x, np.asarray(h, np.uint64))


def test_grid_values():                                      # range, grid, missing jets, repeated call
    g = np.random.default_rng(0); h = g.integers(0, 2 ** 63, 5000); a = raw(g.uniform(-3.14, 6.28, 5000), h); j = a[:, 0].astype(float); assert abs(j[:, 2]).max() <= np.pi + 1 / 512 and (a[:, 1:] == 0).all()
    q = j * [32, 512, 512, 32] - .5; assert (q == np.round(q)).all() and abs(j - [50.1, 1.2345, 0, 9.87])[:, [0, 3]].max() <= 1 / 64 + 1e-6 and abs(j[:, 1] - 1.2345).max() <= 1 / 1024 + 1e-4


def test_phi_precision_and_range_leave_no_trace():           # coarse phi in [0, 2 pi) against fine phi in (-pi, pi]: the old fingerprint
    g = np.random.default_rng(1); n = 200000; p = g.uniform(-np.pi, np.pi, n); c = np.round(p * 2048) / 2048; c = np.where(c < 0, c + 2 * np.pi, c); r = [raw(v, g.integers(0, 2 ** 63, n))[:, 0, 2] for v in (c.astype(np.float32), p.astype(np.float32))]
    for m in (2, 4, 8):
        q = [np.bincount(np.mod(np.floor(v.astype(float) * 512), m).astype(int), minlength=m) / n for v in r]; assert abs(q[0] - q[1]).max() < 5 * np.sqrt(2 / m / n)


def test_same_angles_between_jets():                         # the turn keeps differences of phi up to the grid
    g = np.random.default_rng(2); x = np.zeros((1000, 10, 4), np.float32); x[:, :, 0] = 50; x[:, :, 2] = g.uniform(-3, 3, (1000, 10)); y = prepare.grid(x, g.integers(0, 2 ** 63, 1000).astype(np.uint64)); d = lambda z: np.exp(1j * (z[:, 1:, 2].astype(float) - z[:, :1, 2]))
    assert abs(np.angle(d(x) / d(y))).max() < 1 / 512 + 1e-5


PREP = os.environ.get('HH4B_PREP'); need = pytest.mark.skipif(not PREP, reason='set HH4B_PREP')
def call(prep, d): r = subprocess.run([sys.executable, P + '/check.py', '--prep', str(prep), '--submission', str(d)], capture_output=True, text=True); return r.returncode, json.loads(r.stdout.strip().splitlines()[-1])
def test_no_prep(sub, tmp_path): c, v = call(tmp_path, sub); assert c == 2 and v['valid'] is False
@need
def test_refused_verdict(sub): c, v = call(PREP, sub); assert c == 1 and v['rule'] == 5
@need
def test_random_scores(sub):
    n = [len(np.load(f'{PREP}/truth/{q}_label.npy')) for q in ('val', 'test')]
    for k in (1, 2, 3):
        for q, m in zip(('val', 'test'), n): np.save(sub / f'seed_{k}/{q}.npy', np.random.default_rng(k).normal(size=m).astype('<f4'))
    seal(sub); c, v = call(PREP, sub); assert c == 0 and v['milestone'] is None and v['score'] > 11
    r = subprocess.run([sys.executable, P + '/check.py', '--prep', PREP, '--submission', str(sub), '--repeat', str(sub / 'seed_2')], capture_output=True, text=True); assert r.returncode == 0 and 'repeated training: limit' in r.stdout and json.loads(r.stdout.strip().splitlines()[-1]) == v
