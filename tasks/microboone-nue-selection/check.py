"""Checks and scores a submission (SCORING.md). Exit code 0 scored, 1 refused, 2 no verdict.
  python check.py --truth WORK/truth.csv --submission DIR [--verification 1] [--record M] [--report FILE]"""
import argparse, hashlib, json, os, re, stat, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import numpy as np
import scoring as sc

HERE = os.path.dirname(os.path.abspath(__file__)); TASK, VERSION = 'microboone-nue-selection', '1.1'
NUM = re.compile(rb'-?[0-9]+(\.[0-9]+)?([eE][+-]?[0-9]+)?\Z'); KEY = re.compile(rb'[0-9a-f]{16}\Z')
NEED = ('val.csv', 'test.csv'); EXTRA = tuple(f'test_{s}.csv' for s in sc.SHIFTS)
TEXTS = ('tried', 'artefact_checks', 'no_shortcuts'); COST = ('parameters', 'gpu_hours', 'hardware')


class Refused(Exception):
    def __init__(self, rule, text): self.rule, self.text = rule, text


class NoVerdict(Exception): pass


def read_truth(path, full):
    raw = open(path, 'rb').read(); sha = hashlib.sha256(raw).hexdigest(); lines = raw.split(b'\n')
    if lines[0] != b'key,split,kind,cosmic,group,ebin,category' or lines[-1] != b'': raise NoVerdict('truth.csv has a wrong header or is cut')
    rows = [l.split(b',') for l in lines[1:-1]]
    if not rows or any(len(r) != 7 or not KEY.match(r[0]) or not all(re.fullmatch(rb'[0-9]{1,2}', x) for x in r[1:]) for r in rows): raise NoVerdict('truth.csv: a line is damaged')
    key = np.array([int(r[0], 16) for r in rows], 'u8'); a = np.array([[int(x) for x in r[1:]] for r in rows], 'i8')
    if (a > [2, 3, 1, 99, 80, 5]).any(): raise NoVerdict('truth.csv: a value is outside its range')
    if len(np.unique(key)) != len(key): raise NoVerdict('truth.csv: a key occurs twice')
    try: t = {n: sc.Truth(key[a[:, 0] == i], *[a[a[:, 0] == i, j] for j in range(1, 6)]) for i, n in ((1, 'val'), (2, 'test'))}
    except ValueError as e: raise NoVerdict(str(e))
    return t, sha == full


def read_manifest(d):
    p = os.path.join(d, 'manifest.json')
    if not os.path.lexists(p) or not stat.S_ISREG(os.lstat(p).st_mode): raise Refused('1.1', 'manifest.json is missing or not a regular file')
    def pairs(x):
        if len({k for k, _ in x}) != len(x): raise ValueError('a key occurs twice')
        return dict(x)
    try: m = json.loads(open(p, 'rb').read().decode('utf-8'), object_pairs_hook=pairs)
    except (ValueError, RecursionError) as e: raise Refused('1.2', f'manifest.json is not valid JSON: {e}')
    if not isinstance(m, dict): raise Refused('1.2', 'manifest.json is not an object')
    keys = {'task', 'version', 'name', 'statement', 'signed_by', 'test_evaluations', 'outside_material', 'cost', 'files'}
    if set(m) != keys: raise Refused('1.3', 'keys of the manifest: missing ' + str(sorted(keys - set(m))) + ', unknown ' + str(sorted(set(m) - keys)))
    if m['task'] != TASK or m['version'] != VERSION: raise Refused('1.4', f'task or version is not {TASK} {VERSION}')
    text = lambda x: isinstance(x, str) and x.strip() != '' and '<' not in x and '>' not in x
    if not (isinstance(m['statement'], dict) and set(m['statement']) == set(TEXTS) and isinstance(m['cost'], dict) and set(m['cost']) == set(COST)): raise Refused('1.5', 'statement or cost has wrong keys')
    if not all(text(x) for x in [m['name'], m['signed_by'], m['cost']['hardware'], *m['statement'].values()]): raise Refused('1.5', 'a text is empty or still holds a template')
    num = lambda x: isinstance(x, (int, float)) and not isinstance(x, bool) and 0 <= x < 1e300
    if not (num(m['cost']['parameters']) and num(m['cost']['gpu_hours'])): raise Refused('1.5', 'parameters and gpu_hours must be numbers from 0')
    if not (isinstance(m['test_evaluations'], int) and not isinstance(m['test_evaluations'], bool) and m['test_evaluations'] >= 1): raise Refused('1.6', 'test_evaluations must be an integer from 1')
    if not (isinstance(m['outside_material'], list) and all(text(x) for x in m['outside_material'])): raise Refused('1.7', 'outside_material must be a list of texts, [] for none')
    if not (isinstance(m['files'], dict) and all(isinstance(v, str) and re.fullmatch('[0-9a-f]{64}', v) for v in m['files'].values())): raise Refused('1.8', 'files must map paths to SHA-256 values')
    return m


def read_files(d, m):
    runs, files, bad = [], [], []
    for n in sorted(os.listdir(d)):
        p = os.path.join(d, n); s = os.lstat(p)
        if n == 'manifest.json': continue
        if not stat.S_ISDIR(s.st_mode) or not (n == 'model' or re.fullmatch('run_[1-9][0-9]*', n)): bad.append(n); continue
        if n != 'model':
            runs.append(n)
            for x in sorted(os.listdir(p)):
                if x not in NEED + EXTRA or not stat.S_ISREG(os.lstat(os.path.join(p, x)).st_mode): bad.append(f'{n}/{x}')
                else: files.append(f'{n}/{x}')
        else:
            for b, ds, fs in os.walk(p):
                for x in ds + fs:
                    q = os.path.join(b, x); r = os.path.relpath(q, d).replace(os.sep, '/')
                    if x in ds and stat.S_ISDIR(os.lstat(q).st_mode): continue
                    if stat.S_ISREG(os.lstat(q).st_mode): files.append(r)
                    else: bad.append(r)
    if bad: raise Refused('2.1', 'not allowed in a submission: ' + ', '.join(bad[:5]))
    if sorted(runs) not in (['run_1'], ['run_1', 'run_2', 'run_3']): raise Refused('2.2', 'the run directories must be run_1 alone, or run_1, run_2 and run_3')
    if len(runs) == 3 and 'model/train.sh' not in files: raise Refused('2.2', 'three runs need model/train.sh, which repeats the training')
    for r in runs:
        have = [x.split('/')[1] for x in files if x.startswith(r + '/')]
        if any(x not in have for x in NEED) or 0 < sum(x in have for x in EXTRA) < 3: raise Refused('2.2', f'{r}: val.csv, test.csv and either none or all of the three shifted files are needed')
    if set(files) != set(m['files']): raise Refused('2.3', 'files listed and files present differ: ' + ', '.join(sorted(set(files) ^ set(m['files']))[:5]))
    for f in files:
        if hashlib.sha256(open(os.path.join(d, f), 'rb').read()).hexdigest() != m['files'][f]: raise Refused('2.4', f'{f} has changed after the manifest was made')
    return sorted(runs, key=lambda r: int(r[4:]))


def read_predictions(path, name, truth):
    raw = open(path, 'rb').read()
    if raw[:17] != b'key,score,energy\n' or not raw.endswith(b'\n'): raise Refused('3.1', f'{name}: the first line must be key,score,energy and every line must end with a line feed')
    rows = [l.split(b',') for l in raw[17:-1].split(b'\n')] if len(raw) > 17 else []
    if any(len(r) != 3 or not KEY.match(r[0]) or not NUM.match(r[1]) or not NUM.match(r[2]) for r in rows): raise Refused('3.2', f'{name}: a line is not "16 hexadecimal digits,number,number"; NaN and infinity are not numbers')
    key = np.array([int(r[0], 16) for r in rows], 'u8'); o = np.argsort(key, kind='stable'); key = key[o]
    if len(key) != len(truth.key) or not np.array_equal(key, truth.key): raise Refused('3.3', f'{name}: the keys are not exactly the events of this split, each once')
    s, e = [np.array([float(r[i]) for r in rows])[o] for i in (1, 2)]
    if not np.isfinite(s).all() or not np.isfinite(e).all() or (e <= 0).any(): raise Refused('3.4', f'{name}: a value is too large for binary64, or an energy is not above 0')
    if (s == s[0]).all(): raise Refused('3.5', f'{name}: all scores are equal')
    return s, e


def award(level, verification):
    """L3 and L4 need repeated trainings: a rerun of the submitted weights cannot show that they were trained on test events"""
    return 'L2' if level in ('L3', 'L4') and verification < 2 else level


def closure(truth, p, sel, lo, hi):
    """reported only: energy over true bin centre for selected signal events"""
    m = sel & (truth.kind == 1) & (truth.ebin >= lo) & (truth.ebin < hi); r = np.sort(p[1][m] / (50. * truth.ebin[m] + 25)); return None if len(r) < 10 else [round(float(np.quantile(r, q)), 3) for q in (.16, .5, .84)]


def main():
    p = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter); p.add_argument('--truth', required=True); p.add_argument('--submission', required=True)
    p.add_argument('--verification', type=int, choices=(0, 1, 2), default=0); p.add_argument('--record', type=float); p.add_argument('--report'); a = p.parse_args()
    out = dict(valid=False, conditions_met=None, level=['Self-reported', 'Inference-verified', 'Reproduced'][a.verification], verification=a.verification, milestone=None, score=None, F=None, exposure=None, improves_record=False, rule=None, message='')
    try:
        ref = f'{HERE}/reference/reference.json'; full = json.load(open(ref))['truth_sha256'] if os.path.exists(ref) else None
        T, complete = read_truth(a.truth, full); m = read_manifest(a.submission); names = read_files(a.submission, m); runs, seen = [], {}
        for n in names:
            d = os.path.join(a.submission, n); P = {f: read_predictions(os.path.join(d, f), f'{n}/{f}', T['val' if f == 'val.csv' else 'test']) for f in (*NEED, *EXTRA) if os.path.exists(os.path.join(d, f))}
            s0 = P['test.csv'][0]
            seen[n] = s0; r = sc.score_run(T['val'], T['test'], P['val.csv'], P['test.csv'], {s: P[f'test_{s}.csv'] for s in sc.SHIFTS} if EXTRA[0] in P else None)
            sel = P['test.csv'][0] >= r['threshold']; r['energy_closure_200_600'], r['energy_closure_600_1500'] = closure(T['test'], P['test.csv'], sel, 4, 12), closure(T['test'], P['test.csv'], sel, 12, 30); runs.append(r)
        for i, j in ((0, 1), (0, 2), (1, 2)) if len(names) == 3 else ():
            if sc.same_order(seen[names[i]], seen[names[j]]): raise Refused('3.6', f'{names[i]} and {names[j]} order all test events in the same way, so they are not two trainings')
        lev, why = sc.level(runs); mid = runs[sc.headline(runs)]; out.update(valid=True, conditions_met=lev, milestone=lev, score=mid['M'], F=mid['F'], exposure=mid['exposure'], message='; '.join(why[:4]) or 'all levels reached')
        out['milestone'] = award(lev, a.verification)
        if out['milestone'] != lev: out['message'] = f'meets the conditions of {lev}, which is given only after the evaluator has repeated the trainings (verification 2). ' + out['message']
        for n, r in zip(names, runs):
            print(f"{n}: M {r['M']:.4f} (bound {r['bound_M']:.4f})  efficiency {r['efficiency']:.4f}  purity {r['purity']:.4f}  F {r['F']:.3f} (bound {r['bound_F']:.3f})  equivalent exposure {'more than any' if r['exposure'] is None else format(r['exposure'], '.3f')}")
            print(f"   raw background {r['b']}, below 600 MeV {r['b_low']}; cosmic-only {r['c']} (each counted as {r['beam_off_per_cosmic']:.1f} beam-off events, by convention); sample test z {r['sample']['z']:.2f}")
            print(f"   by kind {r['selected_background']}; energy / truth 16-50-84%: 200-600 MeV {r['energy_closure_200_600']}, 600-1500 MeV {r['energy_closure_600_1500']}")
            for k, x in r.get('shifts', {}).items(): print(f"   {k}: M {x['M']:.4f}  F {x['F']:.3f}  cosmic-only {x['c']}")
        for L in sc.LEVELS: print(L, 'runs that meet its conditions:', ', '.join(n for n, r in zip(names, runs) if all(ok for _, ok in sc.conditions(r, L))) or 'none')
        if len(runs) == 3: S = [seen[n] >= r['threshold'] for n, r in zip(names, runs)]; print('test events selected by all three runs / by any run: %d / %d' % ((S[0] & S[1] & S[2]).sum(), (S[0] | S[1] | S[2]).sum()))
        if m['outside_material']: out.update(milestone=None, message='outside material is declared: listed separately, no level. ' + out['message'])
        if not complete: out.update(conditions_met=None, milestone=None, score=None, F=None, exposure=None, message='pipeline test, no score: truth.csv is not the published table')
        else: out['improves_record'] = out['milestone'] in ('L3', 'L4') and (a.record is None or mid['bound_M'] > a.record)
        if a.report: json.dump(dict(verdict=out, runs=dict(zip(names, runs)), manifest=m), open(a.report, 'w'), indent=1)
        code = 0
    except Refused as e: out.update(rule=e.rule, message=e.text); code = 1
    except (NoVerdict, OSError) as e: out.update(message=str(e)); code = 2
    print(json.dumps(out)); sys.exit(code)


if __name__ == '__main__': main()
