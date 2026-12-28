"""Checker.  python check.py --prep prep --submission DIR [--report report.json] [--verification 0|1|2] [--record LIMIT] [--repeat DIR | --submitted LIMIT]
--repeat: directory with val.npy, test.npy and shift.npy of one training that the evaluator repeated with a new seed.
--submitted: if DIR holds the three new trainings of the evaluator, the mean limit of the submitted runs, for comparison.
Last output line: one JSON verdict. Exit code 0 scored, 1 refused, 2 no verdict. Definition: SCORING.md."""
import argparse, hashlib, json, math, os, re, stat, sys
import numpy as np
import scoring
from scoring import Refused
HERE = os.path.dirname(os.path.abspath(__file__))
KEYS = {'files', 'networks_per_run', 'test_evaluations', 'outside_material', 'training', 'statement'}
TRAIN = {'command', 'hardware', 'hours', 'seeds', 'training_events', 'choices_made_on', 'final_runs'}
EVIDENCE = {'ablation', 'cost', 'compared_methods'}
SETS = ('val', 'test', 'shift')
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


def spread(a, b):
    """Kolmogorov-Smirnov distance of two samples, times sqrt(nm / (n + m)). Same distribution: above 2.5 in about 1 of 100,000 cases."""
    a, b = np.sort(a), np.sort(b); x = np.concatenate([a, b]); d = np.abs(np.searchsorted(a, x, 'right') / len(a) - np.searchsorted(b, x, 'right') / len(b)).max()
    return float(d * math.sqrt(len(a) * len(b) / (len(a) + len(b))))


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
    if not isinstance(m, dict) or not KEYS <= set(m) <= KEYS | {'equal_runs_explained', 'notes', 'l3_evidence'}: raise Refused(1, f'manifest keys must be {sorted(KEYS)}')
    t, s = m['training'], m['statement']
    if not isinstance(m['files'], dict) or not isinstance(t, dict) or set(t) != TRAIN or not isinstance(s, dict) or set(s) != STATE: raise Refused(1, 'a part of the manifest has the wrong form')
    if any(blank(v) for v in t.values()) or any(blank(v) for v in s.values()): raise Refused(1, 'an answer is missing or still a template')
    if blank(m['outside_material']) or not isinstance(m['outside_material'], str): raise Refused(1, 'outside_material: write "none" or a description')
    if 'l3_evidence' in m and (not isinstance(m['l3_evidence'], dict) or set(m['l3_evidence']) != EVIDENCE or any(blank(v) for v in m['l3_evidence'].values())): raise Refused(1, f'l3_evidence must answer {sorted(EVIDENCE)}')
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


def read_submission(root, nval, ntest, nshift):
    m = load_manifest(root); files = walk(root); runs = {}
    for f in files:
        a = re.fullmatch(r'seed_([1-9][0-9]*)/(val|test|shift)\.npy', f)
        if a: runs.setdefault(int(a[1]), set()).add(a[2])
        elif f != 'manifest.json' and not f.startswith(('model/', 'training/')): raise Refused(2, f'unexpected file {f}')
    for d in os.listdir(root):
        if os.path.isdir(os.path.join(root, d)) and d not in ('model', 'training') and not any(d == f'seed_{k}' for k in runs): raise Refused(2, f'unexpected directory {d}')
    if set(runs) != {1, 2, 3} or any(v != set(SETS) for v in runs.values()): raise Refused(3, 'exactly seed_1, seed_2 and seed_3 are needed, each with val.npy, test.npy and shift.npy')
    for need in ('model/model.py', 'training/log.txt'):
        if need not in files: raise Refused(3, f'{need} is missing')
    if not any(f.startswith('training/') and f != 'training/log.txt' for f in files): raise Refused(3, 'training/ holds no code')
    if set(m['files']) != set(files) - {'manifest.json'}: raise Refused(4, 'the file list of the manifest differs from the directory')
    for f in files:
        if f != 'manifest.json' and m['files'][f] != sha(os.path.join(root, f)): raise Refused(4, f'{f} does not match its SHA-256')
    out = {k: [load_run(f'{root}/seed_{k}/{q}.npy', n) for q, n in zip(SETS, (nval, ntest, nshift))] for k in sorted(runs)}
    for k, v in out.items():
        for x in v:
            if not np.isfinite(x).all(): raise Refused(6, f'seed_{k}: a value is NaN or infinite')
            if (x == x[0]).all(): raise Refused(7, f'seed_{k}: all scores are equal')
    ks = list(out)
    for i, a in enumerate(ks):
        for b in ks[:i]:
            if np.array_equal(out[a][1], out[b][1]) and blank(m.get('equal_runs_explained')): raise Refused(8, f'seed_{b} and seed_{a} are equal and not explained')
    return m, out


def check_copies(runs, truth):
    """The file of the changed simulation also holds copies of validation and test events. A model must score a copy like the original (rule 9)."""
    for k, (v, t, z) in runs.items():
        for kind, own in ((3, v), (4, t)):
            m = truth['shift_kind'] == kind; d = np.abs(z[m].astype(np.float64) - own[truth['shift_origin'][m]].astype(np.float64))
            if 1000 * int((d > 0.01 * np.std(v.astype(np.float64))).sum()) > len(d): raise Refused(9, f'seed_{k}: shift.npy gives other scores to copies of events than val.npy or test.npy')


def other_scores(name, v, t, truth):
    """Warnings if validation and test events have different scores. No warning proves nothing."""
    for i, kind in enumerate(('three-tag', 'top', 'signal')):
        a, b = v[truth['val_label'] == i], t[truth['test_label'] == i]
        if len(a) and len(b) and (d := spread(a, b)) > 2.5: print(f'   WARNING: {name}: {kind} events have different scores in validation and test ({d:.1f}, at most 2.5 expected). Were validation events used in the fit, or treated in another way?')


def counts(milestone, verification):
    """What a milestone means at this stage of verification (task.md, section 7)."""
    if milestone is None: return ''
    if verification < 2: return f'PREVIEW ONLY: {milestone} does not count before the training is repeated with new seeds and the code is read'
    if milestone in ('L3', 'L4'): return f'{milestone} counts only if these three runs are the three new trainings of the evaluator and the code was read'
    return f'{milestone} counts only if the repeated training was accepted, or if these are the three new trainings, and the code was read'


def load_truth(prep):
    ref = json.load(open(os.path.join(HERE, 'arrays.json'))); info = json.load(open(os.path.join(prep, 'truth/info.json'))); t = {'totals': [ref['totals'][s] for s in ('threetag', 'top', 'signal', 'mixed')]}
    if info != ref: raise SystemExit('prep/truth/info.json differs from arrays.json')
    for k in ('val_label', 'val_weight', 'test_label', 'test_weight', 'test_group', 'test_region', 'shift_label', 'shift_weight', 'shift_kind', 'shift_origin'):
        v = np.load(f'{prep}/truth/{k}.npy', allow_pickle=False)
        if hashlib.sha256(v.astype(v.dtype.newbyteorder('<')).tobytes()).hexdigest() != ref['sha256'][f'truth/{k}']: raise SystemExit(f'{k} is not the published array')
        t[k] = v
    return t


def plain(x):
    """Infinite values as text, so that the report is valid JSON."""
    if isinstance(x, dict): return {k: plain(v) for k, v in x.items()}
    if isinstance(x, (list, tuple)): return [plain(v) for v in x]
    return 'inf' if isinstance(x, float) and math.isinf(x) else x


def main():
    p = argparse.ArgumentParser(); p.add_argument('--prep', required=True); p.add_argument('--submission', required=True); p.add_argument('--report'); p.add_argument('--verification', type=int, choices=(0, 1, 2), default=0); p.add_argument('--record', type=float); g = p.add_mutually_exclusive_group(); g.add_argument('--repeat'); g.add_argument('--submitted', type=float); a = p.parse_args()
    v = dict(valid=False, level='Self-reported' if a.verification == 0 else 'Predictions rerun' if a.verification == 1 else 'Training rerun', verification=a.verification, milestone=None, score=None, improves_record=False, rule=None, message='')
    def end(code): print(json.dumps(v)); sys.exit(code)
    try: truth = load_truth(a.prep); levels = json.load(open(os.path.join(HERE, 'levels.json')))
    except (OSError, ValueError, KeyError, SystemExit) as e: v['message'] = f'no verdict: {e}'; end(2)
    try: man, runs = read_submission(a.submission, *(len(truth[f'{q}_label']) for q in SETS)); check_copies(runs, truth)
    except Refused as e: v.update(rule=e.rule, message=f'refused, rule {e.rule}: {e}'); end(1)
    rep = None
    if a.repeat:
        try: rep = [load_run(f'{a.repeat}/{q}.npy', len(truth[f'{q}_label'])) for q in SETS]
        except Refused as e: v['message'] = f'no verdict: repeated run: {e}'; end(2)
        if not all(np.isfinite(x).all() for x in rep): v['message'] = 'no verdict: repeated run holds NaN or infinite values'; end(2)
        try: check_copies({'new': rep}, truth)
        except Refused as e: v['message'] = f'no verdict: repeated run: {e}'; end(2)
        for k, x in runs.items():
            if np.array_equal(x[1], rep[1]) and blank(man.get('equal_runs_explained')): print(f'   WARNING: the repeated run is equal to seed_{k}. Were the shipped weights deleted, and was the seed new?')
        other_scores('repeated run', rep[0], rep[1], truth)
    res = [scoring.score_run(x, y, truth, z) for x, y, z in runs.values()]; c = scoring.combine(res, levels); pr, mx = c['primary'], c['mixed']
    if c['milestone'] in ('L3', 'L4') and 'l3_evidence' not in man: c['reasons'].append(f"{c['milestone']} needs l3_evidence in the manifest"); c['milestone'] = 'L2'
    outside = man['outside_material'].strip().lower() != 'none'
    if outside and c['milestone']: c['reasons'].append('outside material declared: listed separately, no level'); c['milestone'] = None
    for k, r in zip(runs, res):
        print(f"seed_{k}: limit {r['primary']['limit']:.4f} (statistics only {r['primary']['limit_stat']:.4f}), mixed {r['mixed']['limit']:.4f}; size of the shape terms {100 * r['primary']['shape_size']:.2f}%; bins", len(r['primary']['cells']))
        far = max(abs(i - j) for i, j in enumerate(sorted(range(len(r['primary']['cells'])), key=lambda i: r['primary']['cells'][i][0])))
        if far > 2: print(f'   WARNING: the score does not order events by signal over background; a bin moved by {far} places when the bins were sorted')
        print('   s', ' '.join(f'{x:.2f}' for x in r['primary']['signal'])); print('   b', ' '.join(f'{x:.1f}' for x in r['primary']['background']))
    for k, (x, y, _) in runs.items(): other_scores(f'seed_{k}', x, y, truth)
    f4 = lambda x: 'undefined' if x is None else f'{x:.4f}'
    for n, q in (('primary', pr), ('mixed', mx)): print(f"{n}: mean {f4(q['mean'])}, statistical error {f4(q['stat'])}, scatter of runs {f4(q['seed_sd'])}, upper 95% bound {f4(q['upper95'])}")
    yes = lambda b: 'met' if b else 'NOT met'; worth = lambda a: 'outside the table' if (f := scoring.data_equivalent(a, levels['data_equivalent'])) is None else f'{f:.2f} times'
    print(f"gain over the trees: primary {c['gain_primary']:.4f}, mixed {c['gain_mixed']:.4f}, transfer condition {yes(c['transfer'])}; against the network reference (for L3, L4 and records) {yes(c['transfer_network'])}")
    print('changed simulation, model unchanged:', ', '.join(f"{q} {x:.4f} (reference {levels['network']['changed'][q]})" for q, x in pr['changed'].items()), '- condition', yes(c['frozen']))
    print('four-jet mass, statistics only:', ', '.join(f"{q} {x:.4f} (reference {levels['network']['regions'][q]})" for q, x in pr['regions'].items()), '- condition', yes(c['all_regions']))
    print(f"side result, statistics only (the score of version 1.2): {f4(pr['stat_only'])} +- {f4(pr['stat_only_error'])}, mixed {mx['stat_only']:.4f}")
    print(f"data equivalent with uncertainties: A = {pr['mean']:.4f} is worth {worth(pr['mean'])} the data of the network reference" + ('' if pr['upper95'] is None else f"; at the upper 95% bound {worth(pr['upper95'])}"))
    if rep:
        goal = levels[{'Entry': 'entry'}.get(c['milestone'], c['milestone'])] if c['milestone'] in ('Entry', 'L1', 'L2') else math.inf
        rep = scoring.repeat([r['primary']['limit'] for r in res], scoring.score_run(rep[0], rep[1], truth, rep[2])['primary']['limit'], goal)
        print(f"repeated training: limit {rep['limit']:.4f}, {100 * rep['change']:+.2f}% against the mean, allowed +{100 * scoring.REPEAT:.0f}%" + (f", and at most {goal} for {c['milestone']}" if goal < math.inf else '') + ':', 'no level to confirm' if c['milestone'] is None else 'accepted' if rep['accepted'] and goal < math.inf else 'train three runs with new seeds; they decide')
    if a.submitted:
        d = pr['mean'] / a.submitted - 1; print(f'three new trainings: mean {100 * d:+.2f}% against the submitted runs. The new runs decide' + (f'.\n   WARNING: more than {100 * scoring.REPEAT:.0f}% worse than submitted. Find the cause before any level is given' if d > scoring.REPEAT else ''))
    better = a.record is not None and pr['upper95'] is not None and c['milestone'] is not None and c['transfer'] and c['transfer_network'] and c['frozen'] and c['all_regions'] and pr['upper95'] < a.record
    v.update(valid=True, milestone=c['milestone'], score=pr['mean'] if math.isfinite(pr['mean']) else None, improves_record=bool(better), message='; '.join(c['reasons']) or f"upper 95% bound {f4(pr['upper95'])}")
    if not (math.isfinite(pr['mean']) and math.isfinite(mx['mean'])): v.update(milestone=None, message='a limit is infinite, because the scores put nearly all events into one bin: no level')
    if v['milestone'] == 'L4': v['message'] += '; L4 candidate until the gain is confirmed on real four-tag data'
    if (q := counts(v['milestone'], a.verification)): print(q); v['message'] += '; ' + q
    if a.report:
        with open(a.report, 'w') as f: json.dump(plain({'verdict': v, 'summary': c, 'data_equivalent': scoring.data_equivalent(pr['mean'], levels['data_equivalent']), 'repeat': rep, 'runs': {f'seed_{k}': r for k, r in zip(runs, res)}, 'manifest': man}), f, indent=1, allow_nan=False)
    end(0)


if __name__ == '__main__': main()
