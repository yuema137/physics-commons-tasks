#!/usr/bin/env python3
"""Exact checker for the maximum-overhang block-stacking task.

Model: Paterson & Zwick, "Overhang", Amer. Math. Monthly 116 (2009) 19-44,
Section 2. Two-dimensional, frictionless, n identical homogeneous blocks of
length 1 and weight 1, all forces vertical, only pushing contacts. The table
occupies x <= 0, y <= 0. A stack is balanced iff a balancing set of contact
forces exists (their Theorem 2.2: LP feasibility).

Python standard library only. All decisions use exact rational arithmetic.
"""
import argparse
import bisect
import json
import re
import sys
from fractions import Fraction as Q
from pathlib import Path

if hasattr(sys, 'set_int_max_str_digits'):
    sys.set_int_max_str_digits(0)

HERE = Path(__file__).resolve().parent

MAX_BYTES = 16 * 1048576
MAX_BLOCKS = 100000
MAX_TOKEN_CHARS = 2000
MAX_RATIONAL_BITS = 4096
# Exact simplex (used only when no force certificate is submitted).
MAX_SIMPLEX_BLOCKS = 300
MAX_PIVOTS = 200000
MAX_WORK = 15 * 10**7         # deterministic arithmetic work units
SCORED_N = (100, 1000)


class Invalid(ValueError):
    pass


class ResourceLimit(ValueError):
    """A finite checker budget was exhausted; the stack is not declared invalid."""


# ---------------------------------------------------------------- parsing

def rational(s, what='number'):
    if not isinstance(s, str):
        raise Invalid(f'{what}: every rational must be a JSON string.')
    if len(s) > MAX_TOKEN_CHARS:
        raise ResourceLimit(f'{what}: numeric string longer than {MAX_TOKEN_CHARS} characters.')
    if not re.fullmatch(r'[+-]?(?:\d+(?:/\d+)?|\d*\.\d+|\d+\.\d*)', s):
        raise Invalid(f'{what}: use integer, decimal or numerator/denominator strings.')
    try:
        v = Q(s)
    except (ValueError, ZeroDivisionError):
        raise Invalid(f'{what}: invalid rational {s!r}.')
    if max(v.numerator.bit_length(), v.denominator.bit_length()) > MAX_RATIONAL_BITS:
        raise ResourceLimit(f'{what}: numerator or denominator exceeds {MAX_RATIONAL_BITS} bits.')
    return v


def no_duplicates(pairs):
    out = {}
    for k, v in pairs:
        if k in out:
            raise Invalid('Duplicate JSON key: ' + k)
        out[k] = v
    return out


def json_int(tok):
    if len(tok) > 12:
        raise Invalid('JSON integers are limited to levels, indices, n and schema.')
    return int(tok)


def json_float(tok):
    raise Invalid('JSON floating-point numbers are not accepted; use rational strings.')


def plain_int(v, what):
    if type(v) is not int:
        raise Invalid(f'{what} must be a JSON integer.')
    return v


def read_submission(path):
    if path.is_dir():
        path = path / 'stack.json'
    if path.stat().st_size > MAX_BYTES:
        raise ResourceLimit('stack.json exceeds the 16 MiB input budget.')
    try:
        data = json.loads(path.read_text(encoding='utf-8'), object_pairs_hook=no_duplicates,
                          parse_int=json_int, parse_float=json_float,
                          parse_constant=json_float)
    except json.JSONDecodeError as exc:
        raise Invalid('Malformed JSON: ' + str(exc))
    if not isinstance(data, dict):
        raise Invalid('Top level must be a JSON object.')
    allowed = {'schema', 'n', 'blocks', 'forces', 'comment'}
    if not {'schema', 'n', 'blocks'} <= set(data) or not set(data) <= allowed:
        raise Invalid('Expected keys schema, n, blocks and optionally forces, comment.')
    if plain_int(data['schema'], 'schema') != 1:
        raise Invalid('schema must be 1.')
    n = plain_int(data['n'], 'n')
    if not 1 <= n <= MAX_BLOCKS:
        raise Invalid(f'n must be between 1 and {MAX_BLOCKS}.')
    raw = data['blocks']
    if not isinstance(raw, list) or len(raw) != n:
        raise Invalid(f'blocks must be a list of exactly n={n} entries.')
    blocks = []
    for k, row in enumerate(raw):
        if not isinstance(row, list) or len(row) != 2:
            raise Invalid(f'block {k}: expected [x_left, level].')
        x = rational(row[0], f'block {k} x')
        level = plain_int(row[1], f'block {k} level')
        if not 0 <= level < MAX_BLOCKS:
            raise Invalid(f'block {k}: level must be an integer in [0, {MAX_BLOCKS}).')
        blocks.append((x, level))
    forces = None
    if 'forces' in data:
        rawf = data['forces']
        if not isinstance(rawf, list) or len(rawf) > 4 * n:
            raise Invalid('forces must be a list with at most 4n entries.')
        forces = []
        for k, row in enumerate(rawf):
            if not isinstance(row, list) or len(row) != 4:
                raise Invalid(f'force {k}: expected [upper, lower or "table", f_left, f_right].')
            up = plain_int(row[0], f'force {k} upper')
            low = row[1]
            if low != 'table':
                low = plain_int(low, f'force {k} lower')
            forces.append((up, low, rational(row[2], f'force {k} f_left'),
                           rational(row[3], f'force {k} f_right')))
    return n, blocks, forces


# ---------------------------------------------------------------- geometry

def contacts_of(blocks):
    """Return non-overlap check and the list of contacts.

    A contact is (upper, lower, a, b): `upper` rests on `lower` (a block index
    or 'table') along the contact interval [a, b] (Paterson-Zwick Sec. 2).
    """
    by_level = {}
    for i, (x, lev) in enumerate(blocks):
        by_level.setdefault(lev, []).append(i)
    for lev in by_level:
        by_level[lev].sort(key=lambda i: blocks[i][0])
        row = by_level[lev]
        for i, j in zip(row, row[1:]):
            if blocks[j][0] - blocks[i][0] < 1:
                raise Invalid(f'Blocks {i} and {j} overlap on level {lev}.')
    contacts = []
    for lev, row in by_level.items():
        if lev == 0:
            for i in row:
                x = blocks[i][0]
                if x < 0:
                    contacts.append((i, 'table', x, min(x + 1, Q(0))))
            continue
        below = by_level.get(lev - 1, [])
        xs = [blocks[j][0] for j in below]
        for i in row:
            x = blocks[i][0]
            k = bisect.bisect_right(xs, x - 1)       # first lower block with xj > x-1
            while k < len(below) and xs[k] < x + 1:
                j = below[k]
                xj = xs[k]
                contacts.append((i, j, max(x, xj), min(x, xj) + 1))
                k += 1
    contacts.sort(key=lambda c: (c[0], -1 if c[1] == 'table' else c[1]))
    supported = {c[0] for c in contacts}
    for i, (x, lev) in enumerate(blocks):
        if i not in supported:
            where = 'beyond the table edge (x >= 0) on level 0' if lev == 0 else \
                f'on level {lev} with no block below it on level {lev - 1}'
            raise Invalid(f'Block {i} rests on nothing: it is {where}.')
    return contacts


# ---------------------------------------------------------------- balance

def equilibrium_rows(n, blocks, contacts):
    """Sparse equality system A f = rhs with f >= 0.

    Variables 2k, 2k+1: forces at the left/right endpoints of contact k.
    Row 2i: vertical force balance of block i (sum up - sum down = 1).
    Row 2i+1: moment balance about the block's own centre c_i = x_i + 1/2
              (sum (p - c_i) f_up - sum (p - c_i) f_down = 0).
    """
    cols = []
    rhs = [Q(0)] * (2 * n)
    for i in range(n):
        rhs[2 * i] = Q(1)
    for (u, low, a, b) in contacts:
        for p in (a, b):
            col = {}
            cu = blocks[u][0] + Q(1, 2)
            col[2 * u] = Q(1)
            if p != cu:
                col[2 * u + 1] = p - cu
            if low != 'table':
                cl = blocks[low][0] + Q(1, 2)
                col[2 * low] = Q(-1)
                if p != cl:
                    col[2 * low + 1] = -(p - cl)
            cols.append(col)
    return cols, rhs


def check_force_certificate(n, blocks, contacts, forces):
    index = {(c[0], c[1]): k for k, c in enumerate(contacts)}
    values = [Q(0)] * (2 * len(contacts))
    seen = set()
    for (u, low, fa, fb) in forces:
        if not 0 <= u < n or (low != 'table' and not 0 <= low < n):
            raise Invalid(f'Force entry refers to a nonexistent block ({u}, {low}).')
        key = (u, low)
        if key not in index:
            raise Invalid(f'Force entry ({u}, {low}): block {u} does not rest on {low}.')
        if key in seen:
            raise Invalid(f'Force entry ({u}, {low}) is listed twice.')
        if fa < 0 or fb < 0:
            raise Invalid(f'Force entry ({u}, {low}) is negative: contacts can only push.')
        seen.add(key)
        k = index[key]
        values[2 * k], values[2 * k + 1] = fa, fb
    cols, rhs = equilibrium_rows(n, blocks, contacts)
    lhs = [Q(0)] * (2 * n)
    for col, v in zip(cols, values):
        if v:
            for r, a in col.items():
                lhs[r] += a * v
    for i in range(n):
        if lhs[2 * i] != rhs[2 * i]:
            return False, f'Block {i}: vertical forces do not balance its weight.'
        if lhs[2 * i + 1] != rhs[2 * i + 1]:
            return False, f'Block {i}: moments about its centre do not balance.'
    return True, None


class Work:
    def __init__(self):
        self.units = 0
        self.pivots = 0

    def charge(self, q):
        self.units += 1 + (q.numerator.bit_length() + q.denominator.bit_length()) // 64
        if self.units > MAX_WORK:
            raise ResourceLimit('Exact simplex arithmetic budget exhausted.')


def exact_phase_one(cols, rhs, work):
    """Exact phase-I simplex (Bland's rule) for A f = rhs, f >= 0.

    Returns ('feasible', f) or ('infeasible', y) where y is a Farkas vector:
    A^T y <= 0 and rhs . y > 0. Both outcomes are re-verified independently
    by the caller, so this routine is not trusted.
    """
    m = len(rhs)
    nv = len(cols)
    sign = [1 if r >= 0 else -1 for r in rhs]
    # Tableau rows: dict col -> value. Artificial for row r has column nv + r.
    rows = [dict() for _ in range(m)]
    colrows = {}
    for j, col in enumerate(cols):
        for r, a in col.items():
            rows[r][j] = a * sign[r]
            colrows.setdefault(j, set()).add(r)
    for r in range(m):
        rows[r][nv + r] = Q(1)
        colrows.setdefault(nv + r, set()).add(r)
    b = [rhs[r] * sign[r] for r in range(m)]
    basis = [nv + r for r in range(m)]
    # Phase-I objective: minimise sum of artificials; reduced costs d.
    d = {}
    for j, col in enumerate(cols):
        s = -sum((rows[r][j] for r in col), Q(0))
        if s:
            d[j] = s
    def ratio_test(j):
        best = None
        for r in colrows.get(j, ()):
            a = rows[r][j]
            if a > 0:
                ratio = b[r] / a
                work.charge(ratio)
                key = (ratio, basis[r])
                if best is None or key < best[0]:
                    best = (key, r)
        if best is None:      # cannot happen in phase I (objective bounded below by 0)
            raise ResourceLimit('Unbounded phase-I direction (internal error).')
        return best

    while True:
        # Dantzig's rule (most negative reduced cost); any pivot that would be
        # degenerate is replaced by Bland's rule (smallest index), so every
        # degenerate pivot actually performed is a Bland pivot: no cycling.
        entering = None
        for j, v in d.items():
            if v < 0 and (entering is None or v < d[entering]
                          or (v == d[entering] and j < entering)):
                entering = j
        if entering is None:
            break
        work.pivots += 1
        if work.pivots > MAX_PIVOTS:
            raise ResourceLimit('Exact simplex pivot budget exhausted.')
        best = ratio_test(entering)
        if best[0][0] == 0:
            entering = min(j for j, v in d.items() if v < 0)
            best = ratio_test(entering)
        pr = best[1]
        piv = rows[pr][entering]
        prow = {j: v / piv for j, v in rows[pr].items()}
        for v in prow.values():
            work.charge(v)
        pb = b[pr] / piv
        old = rows[pr]
        for j in old:
            colrows[j].discard(pr)
        rows[pr] = prow
        for j in prow:
            colrows.setdefault(j, set()).add(pr)
        b[pr] = pb
        for r in list(colrows[entering]):
            if r == pr:
                continue
            row = rows[r]
            factor = row[entering]
            for j, v in prow.items():
                nvv = row.get(j, Q(0)) - factor * v
                work.charge(nvv)
                if nvv:
                    if j not in row:
                        colrows.setdefault(j, set()).add(r)
                    row[j] = nvv
                elif j in row:
                    del row[j]
                    colrows[j].discard(r)
            b[r] -= factor * pb
        factor = d.get(entering, Q(0))
        for j, v in prow.items():
            nvv = d.get(j, Q(0)) - factor * v
            if nvv:
                d[j] = nvv
            elif j in d:
                del d[j]
        basis[pr] = entering
    # Phase-I value
    value = sum((b[r] for r in range(m) if basis[r] >= nv), Q(0))
    if value == 0:
        f = [Q(0)] * nv
        for r in range(m):
            if basis[r] < nv:
                f[basis[r]] = b[r]
        return 'feasible', f
    # Dual: reduced cost of artificial r is 1 - y'_r (scaled system), so
    # y'_r = 1 - d_r; translate back to the unscaled rows.
    y = [(Q(1) - d.get(nv + r, Q(0))) * sign[r] for r in range(m)]
    return 'infeasible', y


def verify_farkas(cols, rhs, y):
    for col in cols:
        if sum((a * y[r] for r, a in col.items()), Q(0)) > 0:
            return False
    return sum((rhs[r] * y[r] for r in range(len(rhs)) if y[r]), Q(0)) > 0


# ---------------------------------------------------------------- baselines

def load_baselines():
    return json.loads((HERE / 'baselines.json').read_text(encoding='utf-8'))


def decimal_bound(x, upper=False, places=12):
    scale = 10 ** places
    z = -((-x.numerator * scale) // x.denominator) if upper else (x.numerator * scale) // x.denominator
    s = '-' if z < 0 else ''
    z = abs(z)
    return f'{s}{z // scale}.{z % scale:0{places}d}'


def _summary(e, overhang):
    out = {k: e.get(k) for k in ('id', 'type', 'n', 'published_value', 'comparison_interval',
                                 'reconstructed_exact', 'source')}
    if out['type'] == 'internal_pilot':
        out['label'] = 'Internal (not a published record)'
    out['reached_by_submission'] = overhang >= Q(e['reconstructed_exact'])
    return out


INTERNAL_RELATIVE_MARGIN = Q(1, 100)   # success needs overhang >= value * (1 + 1/100)


def internal_target(e):
    """Success threshold of an internal entry: its stated exact value (baselines.json), else value * 101/100."""
    if e.get('success_threshold'):
        return Q(e['success_threshold'])
    return Q(e['reconstructed_exact']) * (1 + INTERNAL_RELATIVE_MARGIN)


def entry_verdict(e, overhang):
    """True / False / None for one baseline entry.

    published: True if overhang > upper end of the printed rounding interval,
    False if overhang <= its lower end, None in between.
    internal_pilot: True iff overhang >= its success threshold (exact; see internal_target).
    """
    lo, hi = Q(e['comparison_interval'][0]), Q(e['comparison_interval'][1])
    if e.get('type', 'published') == 'internal_pilot':
        return overhang >= internal_target(e)
    if overhang > hi:
        return True
    if overhang <= lo:
        return False
    return None


def compare(n, overhang):
    """Compare with the binding threshold: the stronger of the best published stack
    and the best internal pilot stack with at most n blocks.

    Every entry with at most n blocks applies (spare blocks can lie on the
    table). The overall verdict is True only if every applicable entry is
    beaten, False if any entry is not beaten, otherwise None.
    Returns (verdict, binding entry, best published, best internal, note).
    """
    doc = load_baselines()
    if n > doc['coverage_max_n']:
        return None, None, None, None, ('No baseline comparison for n > %d: the verified '
                                        'table ends there.' % doc['coverage_max_n'])
    usable = [e for e in doc['baselines'] if e['n'] <= n]
    if not usable:
        return None, None, None, None, 'No verified stack with at most n blocks in the table.'
    verdicts = [entry_verdict(e, overhang) for e in usable]
    verdict = False if False in verdicts else (None if None in verdicts else True)

    def need(e):     # smallest overhang that could count as beating e
        if e.get('type', 'published') == 'internal_pilot':
            return internal_target(e)
        return Q(e['comparison_interval'][1])

    def best_of(kind):
        c = [e for e in usable if kind is None or e.get('type', 'published') == kind]
        if not c:
            return None
        e = max(c, key=lambda e: (need(e), -e['n']))
        out = _summary(e, overhang)
        out['margin_over_value'] = str(overhang - Q(e['reconstructed_exact']))
        if out['type'] == 'internal_pilot':
            out['success_threshold'] = str(internal_target(e))
            out['success_threshold_decimal_upper'] = decimal_bound(internal_target(e), True)
            out['rule'] = 'overhang >= success_threshold (exact)'
        else:
            out['rule'] = 'overhang > upper end of comparison_interval'
        out['beaten'] = entry_verdict(e, overhang)
        return out
    return (verdict, best_of(None), best_of('published'), best_of('internal_pilot'), None)


# ---------------------------------------------------------------- main

def evaluate(n, blocks, forces, expect_n=None, certificate_out=None):
    if expect_n is not None and n != expect_n:
        raise Invalid(f'This instance requires n={expect_n} blocks; the file has n={n}.')
    contacts = contacts_of(blocks)
    roots = sum(1 for c in contacts if c[1] == 'table')
    if forces is not None:
        ok, why = check_force_certificate(n, blocks, contacts, forces)
        if not ok:
            raise Invalid('Submitted force certificate fails: ' + why)
        method = 'submitted force certificate, checked exactly'
        extra = {}
    else:
        if n > MAX_SIMPLEX_BLOCKS:
            raise ResourceLimit(f'No force certificate supplied and n > {MAX_SIMPLEX_BLOCKS}; '
                                'submit forces to have balance checked.')
        cols, rhs = equilibrium_rows(n, blocks, contacts)
        work = Work()
        kind, vec = exact_phase_one(cols, rhs, work)
        extra = {'simplex_pivots': work.pivots, 'simplex_work_units': work.units}
        if kind == 'infeasible':
            if not verify_farkas(cols, rhs, vec):
                raise ResourceLimit('Simplex reported infeasibility but its Farkas '
                                    'certificate failed re-verification (internal error).')
            raise Invalid('Unbalanced: no set of non-negative vertical contact forces '
                          'balances every block (exact Farkas certificate verified).')
        cert = []
        for k, (u, low, a, b) in enumerate(contacts):
            fa, fb = vec[2 * k], vec[2 * k + 1]
            if fa or fb:
                cert.append((u, low, fa, fb))
        ok, why = check_force_certificate(n, blocks, contacts, cert)
        if not ok:
            raise ResourceLimit('Simplex solution failed re-verification (internal error): ' + why)
        method = 'exact phase-I simplex; resulting forces re-checked exactly'
        if certificate_out is not None:
            Path(certificate_out).write_text(json.dumps(
                [[u, low, str(fa), str(fb)] for (u, low, fa, fb) in cert]) + '\n')
    xmax = max(x for x, _ in blocks)
    principal = min((lev, i) for i, (x, lev) in enumerate(blocks) if x == xmax)[1]
    overhang = xmax + 1
    verdict, best, best_pub, best_int, note = compare(n, overhang)
    return {
        'status': 'valid', 'valid': True, 'balanced': True,
        'n': n, 'scored_n': n in SCORED_N,
        'overhang': str(overhang),
        'overhang_decimal_interval': [decimal_bound(overhang), decimal_bound(overhang, True)],
        'principal_block': principal,
        'levels': max(lev for _, lev in blocks) + 1,
        'table_contacts': roots, 'single_root': roots == 1,
        'contacts': len(contacts),
        'balance_method': method,
        'best_verified_baseline': best,
        'best_published_baseline': best_pub,
        'best_internal_baseline': best_int,
        'beats_best_verified_baseline': verdict,
        'baseline_note': note,
        **extra,
    }


def main(argv=None):
    p = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    p.add_argument('submission', type=Path, help='stack.json or a directory containing it')
    p.add_argument('--expect-n', type=int, default=None,
                   help='require exactly this many blocks (scored instances: 20, 30, 100, 1000)')
    p.add_argument('--write-certificate', default=None,
                   help='when balance is found by the simplex, write the exact forces here')
    args = p.parse_args(argv)
    try:
        n, blocks, forces = read_submission(args.submission)
        result = evaluate(n, blocks, forces, args.expect_n, args.write_certificate)
    except ResourceLimit as exc:
        result = {'status': 'inconclusive', 'valid': None, 'error': str(exc)}
    except (Invalid, ValueError, KeyError, TypeError, OSError, RecursionError) as exc:
        result = {'status': 'invalid', 'valid': False, 'error': str(exc)}
    print(json.dumps(result, sort_keys=True))
    return 0 if result['valid'] else (2 if result['valid'] is None else 1)


if __name__ == '__main__':
    raise SystemExit(main())
