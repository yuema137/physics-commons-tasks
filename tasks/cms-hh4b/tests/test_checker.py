"""python -m pytest -q tests      The last two tests need prepared data: HH4B_PREP=/path/to/prep"""
import hashlib, json, math, os, shutil, subprocess, sys
import numpy as np, pytest
H = os.path.dirname(os.path.abspath(__file__)); P = H + '/..'; sys.path[:0] = [P, P + '/conformance']
import check, prepare, scoring as S, generate as G
NV = NT = NS = 40


@pytest.fixture
def sub(tmp_path):
    d = tmp_path / 's'; (d / 'model').mkdir(parents=True); (d / 'training').mkdir(); (d / 'model/model.py').write_text('x=1'); (d / 'training/log.txt').write_text('log'); (d / 'training/train.py').write_text('pass')
    for k in (1, 2, 3):
        (d / f'seed_{k}').mkdir(); g = np.random.default_rng(k)
        for q, n in (('val', NV), ('test', NT), ('shift', NS)): np.save(d / f'seed_{k}/{q}.npy', g.normal(size=n).astype('<f4'))
    shutil.copy(P + '/example/manifest.json', d); seal(d); return d


def seal(d):
    m = json.load(open(d / 'manifest.json')); m['files'] = {f: check.sha(os.path.join(d, f)) for f in check.walk(str(d)) if f != 'manifest.json'}; json.dump(m, open(d / 'manifest.json', 'w'))


def edit(d, f): m = json.load(open(d / 'manifest.json')); f(m); json.dump(m, open(d / 'manifest.json', 'w'))
def rule(d):
    try: check.read_submission(str(d), NV, NT, NS); return 0
    except S.Refused as e: return e.rule
def put(d, name, v): np.save(d / name, v); seal(d)


def test_accepts(sub): assert rule(sub) == 0


@pytest.mark.parametrize('f', [lambda m: m.pop('statement'), lambda m: m.update(extra=1), lambda m: m.update(networks_per_run=None), lambda m: m.update(networks_per_run=True), lambda m: m.update(test_evaluations=0), lambda m: m.update(test_evaluations=1.5), lambda m: m.update(outside_material='<none>'), lambda m: m.update(outside_material=''),
    lambda m: m['statement'].update(no_test_events_used=False), lambda m: m['statement'].update(no_mixed_events_used='yes'), lambda m: m['statement'].update(no_forbidden_shortcut=None), lambda m: m['statement'].update(signed_by='<name>'), lambda m: m['training'].update(choices_made_on='test'), lambda m: m['training'].update(seeds=[]), lambda m: m['training'].update(seeds=[1, 2, 4]), lambda m: m['training'].update(seeds=[True, 2, 3]), lambda m: m['training'].update(final_runs=4), lambda m: m['training'].update(final_runs=None), lambda m: m['statement'].update(no_validation_events_in_fit=False), lambda m: m['training'].pop('hours'), lambda m: m.update(files=[]), lambda m: m.update(l3_evidence='yes'), lambda m: m.update(l3_evidence={'ablation': 'x', 'cost': 'y'}), lambda m: m.update(l3_evidence={'ablation': '<x>', 'cost': 'y', 'compared_methods': 'z'})])
def test_manifest(sub, f): edit(sub, f); assert rule(sub) == 1


@pytest.mark.parametrize('t', ['', '[]', '{"files": {}, "files": {}}', '{"files": NaN}', '\x00'])
def test_bad_json(sub, t): (sub / 'manifest.json').write_text(t); assert rule(sub) == 1


def test_no_manifest(sub): os.remove(sub / 'manifest.json'); assert rule(sub) == 1
def test_template(sub): shutil.copy(P + '/example/manifest-template.json', sub / 'manifest.json'); seal(sub); assert rule(sub) == 1


@pytest.mark.parametrize('n', ['x.txt', '.DS_Store', 'seed_1/extra.npy', 'seed_01/val.npy', 'seed_0/val.npy', 'Seed_4/val.npy'])
def test_extra(sub, n): (sub / n).parent.mkdir(exist_ok=True); (sub / n).write_text('a'); seal(sub); assert rule(sub) == 2


def test_link(sub): os.symlink('/etc/hosts', sub / 'model/l'); assert rule(sub) == 2
def test_empty_dir(sub): (sub / 'other').mkdir(); assert rule(sub) == 2
@pytest.mark.parametrize('n', ['seed_2/val.npy', 'seed_1/shift.npy', 'model/model.py', 'training/log.txt', 'training/train.py'])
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
def test_shift_checked(sub): put(sub, 'seed_2/shift.npy', np.zeros(NS + 1, '<f4')); assert rule(sub) == 5
def test_equal(sub):
    shutil.copy(sub / 'seed_1/test.npy', sub / 'seed_2/test.npy'); seal(sub); assert rule(sub) == 8
    edit(sub, lambda m: m.update(equal_runs_explained='no random numbers')); assert rule(sub) == 0


def arrays(k=2):
    c = G.case(**G.RUNS[k]); f = lambda q: np.array([float.fromhex(x) for x in q], np.float32); t = {'totals': c['totals']}
    for s, keys in (('val', ()), ('test', ('group', 'region')), ('shift', ('kind',))):
        for q in ('label', 'weight', *keys): t[f'{s}_{q}'] = np.array(c[s][q], np.int64)
    return f(c['val']['score']), f(c['test']['score']), t, f(c['shift']['score'])


def test_rising_map():                                      # any rising map of the score gives the same result
    v, t, T, z = arrays(); a = S.score_run(v, t, T, z); g = lambda x: (x * 4).astype(np.float32); u = np.unique(np.r_[v, t, z]); assert len(np.unique(g(u))) == len(u)
    b = S.score_run(g(v), g(t), T, g(z)); assert a['primary'] == b['primary'] and a['mixed'] == b['mixed']


def test_row_order():
    v, t, T, z = arrays(); a = S.score_run(v, t, T, z); g = np.random.default_rng(0); o, q = g.permutation(len(t)), g.permutation(len(z)); U = {k: x[o] if k.startswith('test_') else x[q] if k.startswith('shift_') else x for k, x in T.items()}; assert S.score_run(v, t[o], U, z[q])['primary'] == a['primary']


def test_empty_tail_gives_no_low_limit():                    # 5% of the signal alone in a background-free top cell must be joined
    v, t, T, z = arrays(0); g = np.random.default_rng(1)
    for x, l in ((v, T['val_label']), (t, T['test_label'])): i = np.where(l == 2)[0]; x[g.choice(i, len(i) // 20, False)] = 99
    r = S.score_run(v, t, T, z)['primary']; assert min(b * b / q for b, q in zip(r['background'], r['variance'])) >= 60


def test_edges_ignore_test_events():
    v, t, T, z = arrays(); a = S.score_run(v, t, T, z)['edges']; assert S.score_run(v, t[::-1].copy(), T, z)['edges'] == a


def table(k=1): v, t, T, z = arrays(k); return S.score_run(v, t, T, z)['primary']


@pytest.mark.parametrize('k', range(7))
def test_uncertainties_only_raise_the_limit(k):              # every source left out lowers the limit; the statistics-only limit is the lowest
    p = table(k); b = p['table']; full = S.full_limit(b)[0]; assert full == p['limit'] >= p['limit_stat']
    for q in ('shape', 'rate', 'sample'): assert S.full_limit(b, (q,))[0] <= full * (1 + 1e-9)


@pytest.mark.parametrize('k', range(7))
def test_limit_solves_the_equation(k):                       # the root moves with z in the right direction and is found again
    p = table(k); b = p['table']; seen = []
    old = S.Z
    try:
        for z in (1.5, 1.8, old, 2.2): S.Z = z; seen.append(S.full_limit(b)[0])
    finally: S.Z = old
    assert seen == sorted(seen) and abs(seen[2] - p['limit']) < 1e-12 * p['limit']


def test_known_case():                                       # two bins, free yield and rate only: minimum by a fine grid
    b = {'s': [3., 0.], 'b': [100., 400.], 'v': [0., 0.], 'multijet': [(100., 0.), (400., 0.)], 'other': [(100., 0.), (400., 0.)]}; n = np.array([100., 400.]); f = np.linspace(.8, 1.2, 40001)
    q = lambda x: 2 * ((n[0] * f + x - n[0] - n[0] * np.log((n[0] * f + x) / n[0])) + (n[1] * f - n[1] - n[1] * np.log(f))).min()
    mu = S.full_limit(b, ('shape', 'rate', 'sample'))[0]; assert abs(q(3 * mu) - S.Z ** 2) < 1e-5
    mu = S.full_limit(b, ('shape', 'sample'))[0]; assert abs(min(q(3 * mu * S.RATE ** t) + t * t for t in np.linspace(-1.5, 0, 1501)) - S.Z ** 2) < 1e-4


@pytest.mark.parametrize('k', (38, 39))
def test_order_of_score_ranges_does_not_matter(k):           # groups of events in a wrong order: they are sorted before the fit
    v, t, T, z = arrays(k); r = S.score_run(v, t, T, z)['primary']; b = r['table']; p = np.argsort([c[0] for c in r['cells']]); assert list(p) != sorted(p)
    bare = S.full_limit({i: [x[j] for j in p] for i, x in b.items()})[0]; assert S.full_limit(b)[0] == r['limit'] and abs(bare / r['limit'] - 1) > .001      # the bare fit does see the order


def test_reordering_does_not_help():
    T, x = truth(20000, 3000, 0); a = S.score_run(*[x[q].astype('f4') for q in ('val', 'test')], T); lo = [a['edges'][c[-1]] for c in sorted(a['primary']['cells'])[:-1]]; n = len(lo) + 1; h = list(range(n))
    for p in (h[:n // 2] + h[:n // 2 - 1:-1], h[::2] + h[1::2], h[::-1]):
        pos = np.empty(n); pos[p] = np.arange(n)
        y = [(2 * (n - pos[np.sum([x[q] < l for l in lo], 0)]) + 1 / (1 + np.exp(-x[q]))).astype('f4') for q in ('val', 'test')]; assert S.score_run(*y, T)['primary']['limit'] > .97 * a['primary']['limit']


def test_shape_size():                                       # equal models: only the fixed part; a pure slope of 10%: c_1 = 0.1
    s, b = [1.] * 20, [1000.] * 20; x = 1 - (np.arange(20) + .5) / 20; m = [(1000., 0.)] * 20; assert S.shape_terms(s, b, m, m)[1] == S.SHAPE
    a = S.shape_terms(s, b, m, [(1000. * (1 + .1 * (2 * q - 1)), 0.) for q in x])[1]; assert abs(a - math.sqrt(S.SHAPE ** 2 + (S.DIFF * .1) ** 2 / 5)) < 2e-5


def test_noise_of_the_two_models_is_removed():               # the same model with finite samples: the size stays near the fixed part on average
    g = np.random.default_rng(0); s, b = [1.] * 20, [1000.] * 20; q = [S.shape_terms(s, b, [(x, 1000.) for x in g.normal(1000, 1000 ** .5, 20)], [(x, 1000.) for x in g.normal(1000, 1000 ** .5, 20)])[1] for _ in range(200)]; assert np.mean(q) < 1.15 * S.SHAPE


def test_one_bin_is_infinite():
    r = S.score_run(*(lambda a: (a[0], a[1], a[2], a[3]))(arrays(37))); assert r['primary']['limit'] == math.inf
    c = S.combine([r] * 3, G.LEVELS); assert c['milestone'] is None and c['primary']['upper95'] is None


def test_data_equivalent(): p = [[1, 4.], [2, 3.], [4, 2.]]; assert S.data_equivalent(3., p) == 2 and 2 < S.data_equivalent(2.5, p) < 4 and S.data_equivalent(1., p) is None


def truth(nb, ns, seed):
    g = np.random.default_rng(seed); T = {'totals': [40000 << 24, 2800 << 24, 26 << 24, 40000 << 24]}; x = {}
    for q, mix in (('val', 0), ('test', nb)):
        l = np.concatenate([np.full(nb, 0), np.full(nb // 8, 1), np.full(ns, 2), np.full(mix, 3)]).astype(np.int8); T[q + '_label'] = l; T[q + '_weight'] = np.full(len(l), 1 << 20); x[q] = g.normal(size=len(l)) + 1.5 * (l == 2)
    T['test_group'] = g.integers(0, 50, len(l)); T['test_region'] = g.integers(0, 3, len(l)); k = np.flatnonzero(l % 3 > 0); T.update(shift_label=np.tile(l[k], 3), shift_weight=np.tile(T['test_weight'][k], 3), shift_kind=np.repeat(np.arange(3), len(k)))
    x['shift'] = np.tile(x['test'][k], 3); return T, x


@pytest.mark.parametrize('seed', range(3))
def test_better_score_is_not_punished(seed):                 # signal moved up, to a perfect score: no rise beyond a few per cent, and the end is far below the start
    T, x = truth(20000, 3000, seed); best = np.inf
    for d in (0, .25, .5, .75, 1, 1.5, 2, 2.5, 3, 4, 6, 10, 100):
        r = S.score_run(*[(x[q] + d * (T[q + '_label'] == 2)).astype('f4') for q in ('val', 'test')], T, (x['shift'] + d * (T['shift_label'] == 2)).astype('f4'))
        for k in ('primary', 'mixed'): assert min(b * b / v for b, v in zip(r[k]['background'], r[k]['variance'])) >= 60
        a = r['primary']['limit']; assert a < 1.08 * best; best = min(a, best)
    assert best < 2


def test_cut_keeps_ties_together():                          # equal scores are never separated
    s = np.array([5.] * 20 + [1.] * 300 + [0.] * 300, 'f4'); l = np.array([2] * 20 + [0] * 599 + [1]); e, g = S.make_bins(s, l, np.full(620, 1000), [1, 0, 1, 1]); assert e.tolist() == [5., 1.] and g == [[0, 1], [2]]


def test_exact_large_sums():
    w = np.array([2 ** 31 - 1] * 1000 + [-(2 ** 31 - 1)] * 3, np.int64); a, q = S.isum(np.zeros(1003, int), w, 1); assert a[0] == 997 * (2 ** 31 - 1) and q[0] == 1003 * (2 ** 31 - 1) ** 2


@pytest.mark.parametrize('new,ok', [(1.05, True), (1.0501, False), (.94, True)])
def test_repeat(new, ok): assert S.repeat([.99, 1., 1.01], new)['accepted'] is ok
def test_repeat_must_reach_the_level(): assert S.repeat([.99, 1., 1.01], 1.02, 1.03)['accepted'] and not S.repeat([.99, 1., 1.01], 1.02, 1.01)['accepted']
def test_preview_does_not_count():
    assert all('PREVIEW ONLY' in check.counts(m, v) for m in ('Entry', 'L1', 'L2', 'L3', 'L4') for v in (0, 1)) and check.counts(None, 0) == ''
    assert all('three new trainings' in check.counts(m, 2) for m in ('L3', 'L4'))
def test_copies_must_agree():                                 # rule 9
    g = np.random.default_rng(0); v, t = g.normal(size=5000), g.normal(size=5000); T = {'shift_kind': np.repeat([0, 3, 4], 5000), 'shift_origin': np.r_[np.full(5000, -1), g.permutation(5000), g.permutation(5000)]}
    z = np.r_[g.normal(size=5000), v[T['shift_origin'][5000:10000]], t[T['shift_origin'][10000:]]]; check.check_copies({1: (v, t, z)}, T); z[5000:5005] += 1; check.check_copies({1: (v, t, z)}, T)
    for i in (5005, 10000, 14000):
        y = z.copy(); y[i:i + 6] += .02
        with pytest.raises(S.Refused) as e: check.check_copies({1: (v, t, y)}, T)
        assert e.value.rule == 9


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
    n = [len(np.load(f'{PREP}/truth/{q}_label.npy')) for q in check.SETS]
    o, d = [np.load(f'{PREP}/truth/shift_{q}.npy') for q in ('origin', 'kind')]
    for k in (1, 2, 3):
        g = np.random.default_rng(k); x = {q: g.normal(size=m).astype('<f4') for q, m in zip(check.SETS, n)}
        for q, i in (('val', 3), ('test', 4)): x['shift'][d == i] = x[q][o[d == i]]
        for q in x: np.save(sub / f'seed_{k}/{q}.npy', x[q])
    seal(sub); c, v = call(PREP, sub); assert c == 0 and v['milestone'] is None and v['score'] > 30
    r = subprocess.run([sys.executable, P + '/check.py', '--prep', PREP, '--submission', str(sub), '--repeat', str(sub / 'seed_2')], capture_output=True, text=True); assert r.returncode == 0 and 'repeated training: limit' in r.stdout and 'equal to seed_2' in r.stdout and json.loads(r.stdout.strip().splitlines()[-1]) == v
    b = sub.parent / 'new'; b.mkdir()                        # a repeated run with other scores for the copies: no verdict
    for q in check.SETS: x = np.load(sub / f'seed_2/{q}.npy'); np.save(b / f'{q}.npy', x + 1 if q == 'shift' else x)
    r = subprocess.run([sys.executable, P + '/check.py', '--prep', PREP, '--submission', str(sub), '--repeat', str(b)], capture_output=True, text=True); assert r.returncode == 2 and 'rule' in r.stdout and 'copies' in r.stdout


def test_warning_for_other_validation_scores():
    import check
    g = np.random.default_rng(3); a, b = g.normal(size=9000), g.normal(size=15000); assert check.spread(a, b) < 2.5 < check.spread(a + .1, b); assert check.spread(np.array([1., 2.]), np.array([3., 4.])) == 1
