"""Checker.  python check.py --prep prep --submission DIR [--report report.json] [--verification 0|1|2] [--record LIMIT] [--repeat DIR]
--repeat: directory with val.npy and test.npy of one training that the evaluator repeated with a new seed.
Last output line: one JSON verdict. Exit code 0 scored, 1 refused, 2 no verdict. Definition: SCORING.md."""
import argparse, hashlib, json, math, os, re, stat, sys
import numpy as np
import scoring
from scoring import Refused
HERE = os.path.dirname(os.path.abspath(__file__))
KEYS = {'files', 'networks_per_run', 'test_evaluations', 'outside_material', 'training', 'statement'}
TRAIN = {'command', 'hardware', 'hours', 'seeds', 'training_events', 'choices_made_on', 'final_runs'}
STATE = {'tried', 'artefact_checks', 'no_test_events_used', 'no_mixed_events_used', 'no_validation_events_in_fit', 'no_forbidden_shortcut', 'signed_by', 'date'}


def sha(path):
    h = hashlib.sha256()
    with open(path, 'rb') as f:
        while c := f.read(1 << 20): h.update(c)
    return h.hexdigest()


def walk(root):
    """All regular files, relative paths with '/'. Links and special files break rule 2."""
    out = []
    for d, ds, fs in os.walk(root, followlinks=False):
        for x in ds + fs:
            p = os.path.join(d, x); m = os.lstat(p).st_mode
            if not (stat.S_ISDIR(m) or stat.S_ISREG(m)): raise Refused(2, f'link or special file: {os.path.relpath(p, root)}')
        out += [os.path.relpath(os.path.join(d, x), root).replace(os.sep, '/') for x in fs]
    return sorted(out)


def blank(v): return v is None or (isinstance(v, str) and (not v.strip() or '<' in v)) or v == []


def unique(pairs):
    d = dict(pairs)
    if len(d) != len(pairs): raise ValueError('repeated key')
    return d


def load_manifest(root):
    p = os.path.join(root, 'manifest.json')
    if not os.path.isfile(p) or os.path.islink(p): raise Refused(1, 'manifest.json is missing')
    try: m = json.loads(open(p, encoding='utf-8').read(), object_pairs_hook=unique, parse_constant=lambda c: (_ for _ in ()).throw(ValueError(c)))
    except (ValueError, UnicodeDecodeError, RecursionError) as e: raise Refused(1, f'manifest.json is not valid JSON: {e}')
    if not isinstance(m, dict) or not KEYS <= set(m) <= KEYS | {'equal_runs_explained', 'notes'}: raise Refused(1, f'manifest keys must be {sorted(KEYS)}')
    t, s = m['training'], m['statement']
    if not isinstance(m['files'], dict) or not isinstance(t, dict) or set(t) != TRAIN or not isinstance(s, dict) or set(s) != STATE: raise Refused(1, 'a part of the manifest has the wrong form')
    if any(blank(v) for v in t.values()) or any(blank(v) for v in s.values()): raise Refused(1, 'an answer is missing or still a template')
    if blank(m['outside_material']) or not isinstance(m['outside_material'], str): raise Refused(1, 'outside_material: write "none" or a description')
    for k, lo in (('networks_per_run', 1), ('test_evaluations', 1)):
        if type(m[k]) is not int or m[k] < lo: raise Refused(1, f'{k} must be an integer of at least {lo}')
    for k in ('no_test_events_used', 'no_mixed_events_used', 'no_validation_events_in_fit', 'no_forbidden_shortcut'):
        if s[k] is not True: raise Refused(1, f'statement.{k} must be true')
    if t['choices_made_on'] != 'validation': raise Refused(1, 'choices must be made on the validation events')
    if t['seeds'] != [1, 2, 3] or any(type(x) is not int for x in t['seeds']): raise Refused(1, 'training.seeds must be [1, 2, 3]')
    if type(t['final_runs']) is not int or t['final_runs'] != 3: raise Refused(1, 'training.final_runs: all complete runs with the final settings are submitted, and there are exactly 3')
    return m


def load_run(path, n):
    try:
        with open(path, 'rb') as f:
            if np.lib.format.read_magic(f) != (1, 0): raise ValueError('npy version is not 1.0')
            shape, _, dt = np.lib.format.read_array_header_1_0(f); start = f.tell()
        if dt.str != '<f4' or shape != (n,): raise ValueError(f'{dt.str} {shape}, expected <f4 ({n},)')
        if os.path.getsize(path) != start + 4 * n: raise ValueError('wrong file length')
        v = np.fromfile(path, '<f4', n, offset=start)
    except (ValueError, OSError, SyntaxError, EOFError) as e: raise Refused(5, f'{os.path.basename(os.path.dirname(path))}/{os.path.basename(path)}: {e}')
    return v


def read_submission(root, nval, ntest):
    m = load_manifest(root); files = walk(root); runs = {}
    for f in files:
        a = re.fullmatch(r'seed_([1-9][0-9]*)/(val|test)\.npy', f)
        if a: runs.setdefault(int(a[1]), set()).add(a[2])
        elif f != 'manifest.json' and not f.startswith(('model/', 'training/')): raise Refused(2, f'unexpected file {f}')
    for d in os.listdir(root):
        if os.path.isdir(os.path.join(root, d)) and d not in ('model', 'training') and not any(d == f'seed_{k}' for k in runs): raise Refused(2, f'unexpected directory {d}')
    if set(runs) != {1, 2, 3} or any(v != {'val', 'test'} for v in runs.values()): raise Refused(3, 'exactly seed_1, seed_2 and seed_3 are needed, each with val.npy and test.npy')
    for need in ('model/model.py', 'training/log.txt'):
        if need not in files: raise Refused(3, f'{need} is missing')
    if not any(f.startswith('training/') and f != 'training/log.txt' for f in files): raise Refused(3, 'training/ holds no code')
    if set(m['files']) != set(files) - {'manifest.json'}: raise Refused(4, 'the file list of the manifest differs from the directory')
    for f in files:
        if f != 'manifest.json' and m['files'][f] != sha(os.path.join(root, f)): raise Refused(4, f'{f} does not match its SHA-256')
    out = {k: [load_run(f'{root}/seed_{k}/{q}.npy', n) for q, n in (('val', nval), ('test', ntest))] for k in sorted(runs)}
    for k, v in out.items():
        for x in v:
            if not np.isfinite(x).all(): raise Refused(6, f'seed_{k}: a value is NaN or infinite')
            if (x == x[0]).all(): raise Refused(7, f'seed_{k}: all scores are equal')
    ks = list(out)
    for i, a in enumerate(ks):
        for b in ks[:i]:
            if np.array_equal(out[a][1], out[b][1]) and blank(m.get('equal_runs_explained')): raise Refused(8, f'seed_{b} and seed_{a} are equal and not explained')
    return m, out


def load_truth(prep):
    ref = json.load(open(os.path.join(HERE, 'arrays.json'))); info = json.load(open(os.path.join(prep, 'truth/info.json'))); t = {'totals': [ref['totals'][s] for s in ('threetag', 'top', 'signal', 'mixed')]}
    if info != ref: raise SystemExit('prep/truth/info.json differs from arrays.json')
    for k in ('val_label', 'val_weight', 'test_label', 'test_weight', 'test_group'):
        v = np.load(f'{prep}/truth/{k}.npy', allow_pickle=False)
        if hashlib.sha256(v.astype(v.dtype.newbyteorder('<')).tobytes()).hexdigest() != ref['sha256'][f'truth/{k}']: raise SystemExit(f'{k} is not the published array')
        t[k] = v
    return t


def main():
    p = argparse.ArgumentParser(); p.add_argument('--prep', required=True); p.add_argument('--submission', required=True); p.add_argument('--report'); p.add_argument('--verification', type=int, choices=(0, 1, 2), default=0); p.add_argument('--record', type=float); p.add_argument('--repeat'); a = p.parse_args()
    v = dict(valid=False, level='Self-reported' if a.verification == 0 else 'Predictions rerun' if a.verification == 1 else 'Training rerun', verification=a.verification, milestone=None, score=None, improves_record=False, rule=None, message='')
    def end(code): print(json.dumps(v)); sys.exit(code)
    try: truth = load_truth(a.prep); levels = json.load(open(os.path.join(HERE, 'levels.json')))
    except (OSError, ValueError, KeyError, SystemExit) as e: v['message'] = f'no verdict: {e}'; end(2)
    try: man, runs = read_submission(a.submission, len(truth['val_label']), len(truth['test_label']))
    except Refused as e: v.update(rule=e.rule, message=f'refused, rule {e.rule}: {e}'); end(1)
    rep = None
    if a.repeat:
        try: rep = [load_run(f'{a.repeat}/{q}.npy', len(truth[f'{q}_label'])) for q in ('val', 'test')]
        except Refused as e: v['message'] = f'no verdict: repeated run: {e}'; end(2)
        if not all(np.isfinite(x).all() for x in rep): v['message'] = 'no verdict: repeated run holds NaN or infinite values'; end(2)
    res = [scoring.score_run(x, y, truth) for x, y in runs.values()]; c = scoring.combine(res, levels); pr, mx = c['primary'], c['mixed']
    outside = man['outside_material'].strip().lower() != 'none'
    if outside and c['milestone']: c['reasons'].append('outside material declared: listed separately, no level'); c['milestone'] = None
    for k, r in zip(runs, res):
        print(f"seed_{k}: limit {r['primary']['limit']:.4f}, mixed {r['mixed']['limit']:.4f}, with 5% background error {r['primary']['limit_flat5']:.4f}; bins", len(r['primary']['cells']))
        print('   s', ' '.join(f'{x:.2f}' for x in r['primary']['signal'])); print('   b', ' '.join(f'{x:.1f}' for x in r['primary']['background']))
    for n, q in (('primary', pr), ('mixed', mx)): print(f"{n}: mean {q['mean']:.4f}, statistical error {q['stat']:.4f}, scatter of runs {q['seed_sd'] if q['seed_sd'] is None else round(q['seed_sd'], 4)}, upper 95% bound {q['upper95'] if q['upper95'] is None else round(q['upper95'], 4)}")
    print(f"gain over the trees: primary {c['gain_primary']:.4f}, mixed {c['gain_mixed']:.4f}, transfer condition {'met' if c['transfer'] else 'NOT met'}; against the network reference (for L3, L4 and records) {'met' if c['transfer_network'] else 'NOT met'}")
    print(f"data equivalent (statistics only): A = {pr['mean']:.4f} is worth {scoring.data_equivalent(pr['mean'], levels):.2f} times the data of the network reference (A = {levels['network']['primary']})" + ('' if pr['upper95'] is None else f"; at the upper 95% bound {scoring.data_equivalent(pr['upper95'], levels):.2f} times"))
    if rep:
        rep = scoring.repeat([r['primary']['limit'] for r in res], scoring.score_run(*rep, truth)['primary']['limit'])
        print(f"repeated training: limit {rep['limit']:.4f}, {100 * rep['change']:+.2f}% against the mean, within tolerance: {rep['within_tolerance']}, fits the scatter of the runs: {rep['fits_scatter']};", 'accepted for L1 and L2' if rep['accepted'] else 'repeat all three trainings with new seeds')
    better = a.record is not None and pr['upper95'] is not None and c['milestone'] is not None and c['transfer'] and c['transfer_network'] and pr['upper95'] < a.record
    v.update(valid=True, milestone=c['milestone'], score=pr['mean'], improves_record=bool(better), message='; '.join(c['reasons']) or f"upper 95% bound {pr['upper95']:.4f}")
    if v['milestone'] == 'L4': v['message'] += '; L4 candidate until the gain is confirmed on real four-tag data with systematic uncertainties'
    if a.report:
        with open(a.report, 'w') as f: json.dump({'verdict': v, 'summary': c, 'data_equivalent_statistics_only': scoring.data_equivalent(pr['mean'], levels), 'repeat': rep, 'runs': {f'seed_{k}': r for k, r in zip(runs, res)}, 'manifest': man}, f, indent=1)
    end(0)


if __name__ == '__main__': main()
