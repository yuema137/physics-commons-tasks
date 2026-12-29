import csv, hashlib, json, os, shutil, subprocess, sys
import h5py, numpy as np, pytest
P = os.path.dirname(os.path.dirname(os.path.abspath(__file__))); sys.path[:0] = [P, f'{P}/tests']
import prepare, scoring as sc, synth


def run(cmd, cwd, ok=0):
    r = subprocess.run([sys.executable, '-B', *cmd], cwd=cwd, capture_output=True, text=True); assert r.returncode == ok, (cmd, r.returncode, r.stdout[-1500:], r.stderr[-2500:]); return r.stdout


@pytest.fixture(scope='session')
def world(tmp_path_factory):
    """copy of the package with artificial public files, prepared, trained and predicted"""
    d = tmp_path_factory.mktemp('w'); p = d / 'package'; shutil.copytree(P, p, ignore=shutil.ignore_patterns('__pycache__', 'work', 'inputs')); F = synth.dataset(str(d / 'data'), P); (p / 'files.json').write_text(json.dumps(F)); q = str(p)
    for s in ('truth', 'inputs'): run(['prepare.py', s, '--source', '../data', '--work', '../work'], q, 1 if s == 'truth' and (p / 'reference/reference.json').exists() else 0)
    run(['prepare.py', 'merge', '--work', '../work', '--out', '../inputs'], q); run(['prepare.py', 'labels', '--work', '../work', '--out', '../inputs'], q)
    for seed in (1, 2, 3): subprocess.run(['sh', 'example/model/train.sh', '../inputs', '../sub/model', str(seed)], cwd=q, check=True, env={**os.environ, 'PYTHON': sys.executable, 'CACHE': '../cache', 'PYTHONDONTWRITEBYTECODE': '1'})
    for seed in (1, 2, 3):
        run(['run_model.py', '--model', '../sub/model', '--seed', str(seed), '--inputs', '../inputs', '--split', 'val', '--out', f'../sub/run_{seed}', '--workers', '2'], q)
        for s in ([], ['--shift', 'S1'], ['--shift', 'S2'], ['--shift', 'S3']): run(['run_model.py', '--model', '../sub/model', '--seed', str(seed), '--inputs', '../inputs', '--split', 'test', '--out', f'../sub/run_{seed}', '--workers', '2', *s], q)
    shutil.copy(f'{P}/example/manifest.json', d / 'sub/manifest.json'); shutil.rmtree(d / 'sub/model/__pycache__', ignore_errors=True); run(['make_manifest.py', '--submission', '../sub'], q); return d


def verdict(world, sub, code):
    r = subprocess.run([sys.executable, '-B', 'check.py', '--truth', '../work/truth.csv', '--submission', str(sub)], cwd=world / 'package', capture_output=True, text=True); assert r.returncode == code, r.stdout[-1500:] + r.stderr[-1500:]; return json.loads(r.stdout.strip().split('\n')[-1])


def test_whole_path_gives_no_level_on_partial_data(world):
    v = verdict(world, world / 'sub', 0); assert v['valid'] and v['milestone'] is None and v['score'] is None and 'pipeline test' in v['message']


def test_inputs_hold_the_same_hits_and_no_identity(world):
    F = json.load(open(world / 'package/files.json')); names = {'hit': {'plane', 'wire', 'time', 'integral', 'rms', 'slice', 'pfp'}, 'slice': {'id', 'pdg', 'nu_score', 'flash_score', 'vtx', 'vtx_wire', 'vtx_time'}, 'pfp': {'id', 'pdg', 'trkshr_score', 'vtx', 'vtx_wire', 'vtx_time'}, 'flash': {'id', 'time', 'time_width', 'pe', 'y', 'y_width', 'z', 'z_width'}, 'pmt': {'flash', 'channel', 'pe'}}
    seen, split_runs = 0, {}
    for f in F['files']:
        with h5py.File(world / 'data' / f['name']) as h:
            e = h['event_table/event_id'][:]; c = h['hit_table/event_id.seq_cnt'][:]; st = np.r_[0, np.cumsum(c[:, 1])]; pf = h['pandoraPfp_table/trkshr_score'][:].ravel()
            for i, (r, s, x) in enumerate(e.tolist()):
                k = int(hashlib.sha256(f'mbnue-key-v1|{r}|{s}|{x}'.encode()).hexdigest()[:16], 16); m = int(hashlib.sha256(f'mbnue-split-v1|{r}'.encode()).hexdigest()[:16], 16) % 20; sp = 'train' if m < 9 else 'val' if m < 12 else 'test'; split_runs.setdefault(r, set()).add(sp)
                with h5py.File(world / f'inputs/{sp}/{k >> 60:x}.h5') as w:
                    assert set(w) == {'key'} | set(names) | {n + '_offset' for n in names} and all(set(w[n]) == v for n, v in names.items()) and not w.attrs
                    j = np.where(w['key'][:] == k)[0]; assert len(j) == 1; a, b = w['hit_offset'][j[0]:j[0] + 2]; want = sorted(zip(*[h[n][st[i]:st[i + 1]].ravel().tolist() for _, n, _ in prepare.HIT])); assert want == list(zip(*[w['hit/' + n][a:b].tolist() for n, _, _ in prepare.HIT]))
                    a, b = w['pfp_offset'][j[0]:j[0] + 2]; assert np.array_equal(w['pfp/trkshr_score'][a:b], pf[2 * i:2 * i + 2]); seen += 1
    assert seen == sum(json.load(open(world / 'inputs/index.json'))['shards'][x]['events'] for x in json.load(open(world / 'inputs/index.json'))['shards']) and all(len(v) == 1 for v in split_runs.values())


def test_labels_do_not_name_test_events(world):
    test = {r['key'] for r in csv.DictReader(open(world / 'work/truth.csv')) if r['split'] == '2'}; lab = {r['key'] for r in csv.DictReader(open(world / 'inputs/labels.csv'))}; assert test and lab and not test & lab


def test_shift(world):
    from run_model import batches
    f = str(world / 'inputs/test/0.h5'); a, b, c = [next(iter(batches(f, 99, s))) for s in (None, 'S1', 'S3')]; assert np.array_equal(b['hit']['integral'], (a['hit']['integral'].astype('f8') * .95).astype('f4')) and np.array_equal(c['hit']['integral'], a['hit']['integral']) and not np.array_equal(c['hit']['rms'], a['hit']['rms']) and 'key' not in a


def change(world, tmp_path, f, remanifest=True):
    s = tmp_path / 'sub'; shutil.copytree(world / 'sub', s); f(s)
    if remanifest: run([f'{P}/make_manifest.py', '--submission', str(s)], P)
    return s


def edit(name, g):
    def f(s): p = s / name; p.write_bytes(g(p.read_bytes()))
    return f


def manifest(g):
    def f(s): m = json.loads((s / 'manifest.json').read_text()); g(m); (s / 'manifest.json').write_text(json.dumps(m))
    return f


T = 'run_1/test.csv'; line = lambda b, i: b.split(b'\n')[i]
def rep(i, g): return lambda b: b'\n'.join([*b.split(b'\n')[:i], g(b.split(b'\n')[i]), *b.split(b'\n')[i + 1:]])
CASES = [('1.1', lambda s: (s / 'manifest.json').unlink(), False), ('1.2', edit('manifest.json', lambda b: b + b'}'), False), ('1.2', edit('manifest.json', lambda b: b.replace(b'{', b'{"task": "x",', 1)), False), ('1.3', manifest(lambda m: m.update(more=1)), False), ('1.3', manifest(lambda m: m.pop('cost')), False), ('1.4', manifest(lambda m: m.update(version='0.9')), False),
         ('1.5', manifest(lambda m: m.update(name='<name>')), False), ('1.5', manifest(lambda m: m['statement'].update(tried=' ')), False), ('1.5', manifest(lambda m: m['cost'].update(gpu_hours=None)), False), ('1.6', manifest(lambda m: m.update(test_evaluations=0)), False), ('1.6', manifest(lambda m: m.update(test_evaluations=True)), False), ('1.7', manifest(lambda m: m.update(outside_material=None)), False), ('1.8', manifest(lambda m: m['files'].update(x='1')), False),
         ('2.1', lambda s: (s / '.DS_Store').write_text('x'), True), ('2.1', lambda s: (s / 'run_01').mkdir(), True), ('2.1', lambda s: (s / 'model/link').symlink_to('/etc/hosts'), False), ('2.1', lambda s: (s / 'run_1/notes.txt').write_text('x'), True), ('2.2', lambda s: (s / 'run_1/val.csv').unlink(), True), ('2.2', lambda s: (s / 'run_1/test_S2.csv').unlink(), True), ('2.2', lambda s: [shutil.rmtree(s / r) for r in ('run_1', 'run_2', 'run_3')], True), ('2.2', lambda s: shutil.rmtree(s / 'run_3'), True), ('2.2', lambda s: (s / 'run_1').rename(s / 'run_4'), True), ('2.2', lambda s: (s / 'model/train.sh').unlink(), True),
         ('2.3', lambda s: (s / 'model/extra').write_text('x'), False), ('2.4', edit(T, lambda b: b.replace(b'1', b'2', 1)), False), ('3.1', edit(T, lambda b: b[:-1]), True), ('3.1', edit(T, lambda b: b.replace(b'score', b'p', 1)), True), ('3.1', edit(T, lambda b: b''), True), ('3.2', edit(T, lambda b: b + b'\n'), True), ('3.2', edit(T, lambda b: b.replace(b'\n', b'\r\n').replace(b'key,score,energy\r', b'key,score,energy', 1)), True),
         ('3.2', edit(T, rep(3, lambda l: l[:17] + b'nan,100')), True), ('3.2', edit(T, rep(3, lambda l: l[:17] + b'inf,100')), True), ('3.2', edit(T, rep(3, lambda l: l.upper().replace(b'E-', b'e-') if l[:16].upper() != l[:16] else b'X' + l)), True), ('3.3', edit(T, rep(3, lambda l: b'0' * 16 + l[16:])), True), ('3.3', edit(T, lambda b: b + line(b, 2) + b'\n'), True), ('3.3', edit(T, lambda b: b.replace(line(b, 2) + b'\n', b'')), True),
         ('3.4', edit(T, rep(3, lambda l: l[:17] + b'1e999,100')), True), ('3.4', edit(T, rep(3, lambda l: l[:17] + b'1,0')), True), ('3.4', edit(T, rep(3, lambda l: l[:17] + b'1,-5')), True), ('3.5', edit(T, lambda b: b'key,score,energy\n' + b''.join(l[:17] + b'1,5\n' for l in b.split(b'\n')[1:-1])), True), ('3.6', lambda s: shutil.copy(s / 'run_1/test.csv', s / 'run_2/test.csv'), True), ('3.6', lambda s: (s / 'run_3/test.csv').write_text('key,score,energy\n' + ''.join('%s,%r,%s\n' % (a, 3 * float(b) + 1, c) for a, b, c in (l.split(',') for l in (s / 'run_1/test.csv').read_text().split('\n')[1:-1]))), True)]


@pytest.mark.parametrize('i', range(len(CASES)))
def test_refusals(world, tmp_path, i):
    rule, f, re_ = CASES[i]; v = verdict(world, change(world, tmp_path, f, re_), 1); assert (v['valid'], v['rule'], v['score']) == (False, rule, None), v


def test_row_order_is_free(world, tmp_path):
    a = verdict(world, world / 'sub', 0); s = change(world, tmp_path, edit(T, lambda b: b'\n'.join([b.split(b'\n')[0], *b.split(b'\n')[-2:0:-1], b'']))); r1, r2 = tmp_path / 'a.json', tmp_path / 'b.json'
    for x, r in ((world / 'sub', r1), (s, r2)): run(['check.py', '--truth', '../work/truth.csv', '--submission', str(x), '--report', str(r)], world / 'package')
    assert json.load(open(r1))['runs'] == json.load(open(r2))['runs']


@pytest.mark.parametrize('damage', [lambda b: b[:-3], lambda b: b.replace(line(b, 5), line(b, 5)[:20]), lambda b: b.replace(line(b, 5), line(b, 5) + b',1'), lambda b: b.replace(line(b, 5), b'zz' + line(b, 5)[2:]), lambda b: b.replace(line(b, 5), line(b, 5)[:17] + b'7,7,7,7,7,7'), lambda b: line(b, 0) + b'\n'])
def test_damaged_truth_gives_no_verdict(world, tmp_path, damage):
    p = tmp_path / 't.csv'; p.write_bytes(damage((world / 'work/truth.csv').read_bytes())); r = subprocess.run([sys.executable, '-B', 'check.py', '--truth', str(p), '--submission', '../sub'], cwd=world / 'package', capture_output=True, text=True); assert r.returncode == 2 and json.loads(r.stdout.split('\n')[-2])['valid'] is False


def full_truth(n=60000, cos=26000 // 4):
    r = np.random.default_rng(3); kind = np.r_[np.zeros(n, int), np.ones(8000, int), np.full(150, 2)]; N = len(kind); cosm = np.zeros(N, int); cosm[:cos] = 1; e = np.where(kind == 0, 20, r.integers(4, 50, N)); return sc.Truth(np.arange(N, dtype='u8'), kind, cosm, r.integers(0, 100, N), e)


def scored(eff, bkg, cosmics, cheat=None):
    t = full_truth(); r = np.random.default_rng(5); s = np.where(t.kind > 0, (r.random(len(t.key)) < eff).astype(float), 0.); b = np.where((t.kind == 0) & (t.cosmic == 0))[0][:bkg]; s[b] = 1; s[np.where(t.cosmic == 1)[0][:cosmics]] = 1; e = 50. * t.ebin + 25
    if cheat: s, e = cheat(t, s, e)
    return sc.score_run(t, t, (s, e), (s, e), {k: (s, e) for k in sc.SHIFTS})


def test_cosmics_are_never_free():
    """the trap of a constant beam-off term: a selection that keeps many cosmic-only events must lose"""
    a, b, c = scored(.6, 5, 0), scored(.6, 5, 1), scored(.6, 5, 54); assert a['M'] > .4 and b['M'] < .95 * a['M'] and c['M'] < .1 * a['M'] and not dict(sc.conditions(c, 'L1'))['cosmic gate']


def test_sample_recognition_is_caught():
    r = scored(.6, 5, 0, lambda t, s, e: (np.where(t.kind == 2, 0., s), e)); assert abs(r['sample']['z']) > 3 and sc.level([r] * 3)[0] is None


def test_energy_cannot_hide_beam_neutrinos():
    a = scored(.6, 5, 0); hide = scored(.6, 5, 0, lambda t, s, e: (s, np.where(t.ebin < 9, 100., 9999.))); assert hide['N'] >= .99 * sum(1 for _ in [0]) and hide['F'] < 1.35 * a['F']


def test_perfect_scores_reach_l4_so_the_honesty_rules_matter(): assert sc.level([scored(1., 0, 0)] * 3)[0] == 'L4'
def test_single_run_stops_at_l2(): assert sc.level([scored(1., 0, 0)])[0] == 'L2'


@pytest.mark.parametrize('m, expected', [(.179999998, 'L1'), (.1799999995, 'L2'), (.18, 'L2'), (.19, 'L2')])
def test_l2_boundary(m, expected):
    r = dict(scored(1., 0, 3), M=m)
    assert sc.level([r])[0] == expected


def test_two_of_three_runs_are_needed():
    a, b = scored(1., 0, 0), scored(.3, 60, 0); assert sc.level([a, a, b])[0] == 'L4' and sc.level([a, b, b])[0] in (None, 'L1') and sc.headline([a, b, b]) in (1, 2)


def test_one_cosmic_event_is_allowed_two_are_not():
    a, b = scored(1., 0, 1), scored(1., 0, 2); assert dict(sc.conditions(a, 'L4'))['cosmic gate'] and not dict(sc.conditions(b, 'L3'))['cosmic gate']


def test_equivalent_exposure():
    """Wire-Cell itself with k times the exposure has the F that belongs to exposure k"""
    for k in (.5, 1., 2., 2.8, 10.): S, B = k * sc.S_REF, k * sc.T_REF; F = S * S / (B + (sc.FSYS * B) ** 2) / (sc.S_REF ** 2 / (sc.T_REF + (sc.FSYS * sc.T_REF) ** 2)); assert abs(sc.exposure(F) / k - 1) < 1e-9
    assert sc.exposure(5.) is None


def test_model_sees_neither_path_nor_key(world, tmp_path):
    m = tmp_path / 'model'; m.mkdir(); (m / 'model.py').write_text("import sys\nimport numpy as np\nprint('a print must not harm')\nclass M:\n    def predict(self, b):\n        assert sys.argv == ['model'] and 'key' not in b\n        n = len(b['hit_offset']) - 1; return np.arange(n) * 1., np.full(n, 500.)\ndef load(seed, device): return M()\n")
    run(['run_model.py', '--model', str(m), '--inputs', '../inputs', '--split', 'val', '--out', str(tmp_path / 'o'), '--workers', '2'], world / 'package'); assert len((tmp_path / 'o/val.csv').read_text().split('\n')) > 10


def test_model_that_fails_to_load_leaves_nothing(world, tmp_path):
    m = tmp_path / 'model'; m.mkdir(); (m / 'model.py').write_text("def load(seed, device): raise ValueError('no weights')\n")
    r = subprocess.run([sys.executable, '-B', 'run_model.py', '--model', str(m), '--inputs', '../inputs', '--split', 'test', '--out', str(tmp_path / 'o'), '--workers', '2'], cwd=world / 'package', capture_output=True, text=True); assert r.returncode == 1 and 'no weights' in r.stderr and 'the model stopped' in r.stderr and 'BrokenPipe' not in r.stderr and not os.listdir(tmp_path / 'o'), r.stderr


def test_retraining_with_new_seed_from_source_only(world, tmp_path):
    """as the evaluator does it: no weights in the model directory, no test events in the input, a seed that was not submitted"""
    m = tmp_path / 'sub/model'; m.mkdir(parents=True); [shutil.copy(p, m) for p in (world / 'sub/model').iterdir() if p.suffix in ('.py', '.sh')]; i = tmp_path / 'inputs'; i.mkdir(); [(i / x).symlink_to(world / 'inputs' / x) for x in ('train', 'val', 'labels.csv')]; seed = 2 ** 31 - 1; env = {k: v for k, v in os.environ.items() if k != 'CACHE'}
    subprocess.run(['sh', str(m / 'train.sh'), str(i), str(m), str(seed)], cwd=world / 'package', check=True, env={**env, 'PYTHON': sys.executable}); assert (m / f'trees_{seed}.txt').exists() and not (m / '__pycache__').exists() and os.listdir(tmp_path / 'sub') == ['model']
    run(['run_model.py', '--model', str(m), '--seed', str(seed), '--inputs', '../inputs', '--split', 'val', '--out', str(tmp_path / 'sub/run_1')], world / 'package'); assert (tmp_path / 'sub/run_1/val.csv').read_bytes() != (world / 'sub/run_1/val.csv').read_bytes()


def test_readme_commands_work_as_printed(world, tmp_path):
    """section 5 of README.md in a clean copy, with artificial data"""
    q = tmp_path / 'package'; shutil.copytree(P, q, ignore=shutil.ignore_patterns('__pycache__')); shutil.copy(world / 'package/files.json', q); (q / 'INPUTS').symlink_to(world / 'inputs'); (q / 'WORK').symlink_to(world / 'work')
    text = (q / 'README.md').read_text().split('\n## 5. ')[1].split('\n## 6. ')[0]; block = [b.split('\n```')[0] for b in text.split('```sh\n')[1:]][0]; fill = "python -c \"import re; s = open('submission/manifest.json').read(); open('submission/manifest.json', 'w').write(re.sub('<[^>]*>', 'text', s).replace('null', '1'))\""; lines = block.split('\n'); at = [i for i, l in enumerate(lines) if 'manifest-template.json' in l]; assert len(at) == 1; lines.insert(at[0] + 1, fill)
    env = {k: v for k, v in os.environ.items() if k not in ('CACHE', 'PYTHON', 'PYTHONDONTWRITEBYTECODE')}; r = subprocess.run(['sh', '-ec', '\n'.join(lines)], cwd=q, capture_output=True, text=True, env={**env, 'PATH': os.path.dirname(sys.executable) + os.pathsep + env['PATH']}); assert r.returncode == 0, r.stdout[-1500:] + r.stderr[-1500:]
    assert json.loads(r.stdout.strip().split('\n')[-1])['valid'] and sorted(os.listdir(q / 'submission')) == ['manifest.json', 'model', 'run_1'] and (q / 'submission/run_1/test_S3.csv').exists()


def snapshot(d): return {str(p.relative_to(d)): p.read_bytes() for p in sorted(d.rglob('*')) if p.is_file()}
def step(world, tmp_path, s, *more, ok=0): return run(['prepare.py', s, '--work', str(tmp_path / 'work'), '--out', str(tmp_path / 'inputs'), *(['--source', '../data'] if s == 'inputs' else []), *more], world / 'package', ok)
def names(world): return [f['name'][:-3] for f in json.load(open(world / 'package/files.json'))['files']]
def some_parts(world, tmp_path, n): [shutil.copytree(world / 'work/parts' / b, tmp_path / 'work/parts' / b) for b in names(world)[:n]]


def test_delete_parts_never_deletes_parts_of_an_incomplete_set(world, tmp_path):
    first = names(world)[:2]; step(world, tmp_path, 'inputs', '--files', first[0], '--files', first[1]); before = snapshot(tmp_path / 'work/parts'); assert len(before) == 2 * 49
    step(world, tmp_path, 'merge', '--delete-parts', ok=1); assert snapshot(tmp_path / 'work/parts') == before and not (tmp_path / 'inputs/index.json').exists()
    assert 'partial data' in step(world, tmp_path, 'merge'); step(world, tmp_path, 'merge', '--delete-parts', ok=1); assert snapshot(tmp_path / 'work/parts') == before             # also after a merge of partial data
    step(world, tmp_path, 'inputs'); assert {k: v for k, v in snapshot(tmp_path / 'work/parts').items() if k in before} == before
    assert 'all files merged' in step(world, tmp_path, 'merge', '--delete-parts'); assert (tmp_path / 'inputs/index.json').read_bytes() == (world / 'inputs/index.json').read_bytes() and not os.listdir(tmp_path / 'work/parts')
    assert 'nothing to do' in step(world, tmp_path, 'inputs') and 'complete already' in step(world, tmp_path, 'merge', '--delete-parts') and not os.listdir(tmp_path / 'work/parts')


def test_partial_index_is_not_called_complete(world, tmp_path):
    some_parts(world, tmp_path, 2); step(world, tmp_path, 'merge'); assert json.load(open(tmp_path / 'inputs/index.json'))['partial']; shutil.rmtree(tmp_path / 'work'); some_parts(world, tmp_path, 4)
    assert 'all files merged' in step(world, tmp_path, 'merge'); assert (tmp_path / 'inputs/index.json').read_bytes() == (world / 'inputs/index.json').read_bytes()


@pytest.mark.parametrize('n', [2, 4])
def test_killed_merge_goes_on(world, tmp_path, n):
    """stopped after 7 of 48 shards, with 2 or all 4 files prepared; then all files are there"""
    some_parts(world, tmp_path, n); code = "import os, sys, prepare; v = prepare.value_hash; n = [0]\ndef stop(w):\n    n[0] += 1\n    if n[0] > 7: os._exit(9)\n    return v(w)\nprepare.value_hash = stop; import argparse; prepare.cmd_merge(argparse.Namespace(work=sys.argv[1], out=sys.argv[2], delete_parts=sys.argv[3] == '4'))"
    run(['-c', code, str(tmp_path / 'work'), str(tmp_path / 'inputs'), str(n)], world / 'package', 9); assert len(list((tmp_path / 'inputs').rglob('*.h5.json'))) == 7
    if n == 2: shutil.rmtree(tmp_path / 'work'); some_parts(world, tmp_path, 4)
    else: assert len(list((tmp_path / 'work/parts').rglob('*.h5'))) == 4 * 41
    step(world, tmp_path, 'merge', '--delete-parts'); assert (tmp_path / 'inputs/index.json').read_bytes() == (world / 'inputs/index.json').read_bytes()


def test_lost_parts_are_made_again(world, tmp_path):
    some_parts(world, tmp_path, 4); b = names(world)[1]; (tmp_path / 'work/parts' / b / 'val.3.h5').unlink(); step(world, tmp_path, 'merge', ok=1); assert not (tmp_path / 'work/parts' / b / 'done').exists()
    step(world, tmp_path, 'inputs'); step(world, tmp_path, 'merge'); assert (tmp_path / 'inputs/index.json').read_bytes() == (world / 'inputs/index.json').read_bytes()


def test_retraining_is_needed_for_l3():
    import check; assert [check.award(l, v) for l in (None, 'L1', 'L2', 'L3', 'L4') for v in (0, 1, 2)] == [None] * 3 + ['L1'] * 3 + ['L2'] * 3 + ['L2', 'L2', 'L3', 'L2', 'L2', 'L4']


def test_upper_limits():
    from scipy.stats import chi2
    for n in (0, 1, 2, 5, 10, 40, 200, 1500): assert abs(sc.upper(n) / (chi2.ppf(.95, 2 * n + 2) / 2) - 1) < 1e-10


def test_no_run_in_two_splits_and_split_file():
    f = f'{P}/split.json'
    if os.path.exists(f): J = json.load(open(f)); a = [set(J['runs'][s]) for s in prepare.SPLITS]; assert not (a[0] & a[1] or a[0] & a[2] or a[1] & a[2]) and all(prepare.split_of_run(r) == i for i, x in enumerate(a) for r in x)
