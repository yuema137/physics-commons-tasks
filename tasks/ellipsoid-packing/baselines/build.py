#!/usr/bin/env python3
"""Build verifier/instances.json and the reference example packings.

Run from anywhere with:  python3 -I baselines/build.py
Deterministic; takes about a minute. Every reference packing written to
examples/ is re-verified by the exact checker before its density is used.
"""
import json
import math
import sys
from fractions import Fraction as Q
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT))

from baselines.sm2 import sm2_density_bounds, sm2_packing, sm2_tau_bounds           # noqa: E402
from baselines.sqtr import parse, rational_packing                  # noqa: E402
from verifier.check import verify, density_bounds, decimal_bound, Overlap  # noqa: E402


INSTANCES = [
    {'id': 'self-dual-93-64', 'semi_axes_squared': ['93/64', '1', '64/93'],
     'alpha': '93/64', 'beta': '1/2',
     'why': 'Headline shape of Jin et al. (2017): self-dual ellipsoid at the SQ-TR density peak. '
            'Semi-axes sqrt(93/64) : 1 : sqrt(64/93) are exactly the published ones (scaled b=1).'},
    {'id': 'alpha-3-2-beta-0.35', 'semi_axes_squared': ['9/4', '4/3', '1'],
     'alpha': '3/2', 'beta': 'ln(4/3)/(2 ln(3/2)) = 0.3547...',
     'why': 'alpha inside (1.365,1.5625) with beta<1/2, an unexplored skewness.'},
    {'id': 'prolate-sqrt3', 'semi_axes_squared': ['3', '1', '1'],
     'alpha': 'sqrt(3)', 'beta': '0 (prolate spheroid)',
     'why': 'Control at the SM2 maximum 0.770732 of Donev et al. (2004), the densest known ellipsoid '
            'packing of any shape.'},
]


def interval(lo, hi, places=40):
    return [decimal_bound(lo, False, places), decimal_bound(hi, True, places)]


def to_json(lattice, ells, name):
    return {'schema': 1, 'instance': name,
            'lattice': [[str(x) for x in v] for v in lattice],
            'ellipsoids': [{'center': [str(x) for x in c], 'quaternion': [str(x) for x in q]}
                           for c, q in ells]}


def write_example(folder, payload):
    path = ROOT / 'examples' / folder
    path.mkdir(parents=True, exist_ok=True)
    (path / 'packing.json').write_text(json.dumps(payload, indent=1) + '\n')


def abc2(sq):
    return Q(sq[0]) * Q(sq[1]) * Q(sq[2])


def best_sm2(sq):
    sq = [Q(x) for x in sq]
    options = []
    for i in range(3):
        for k in range(3):
            if i != k and sq[i] >= sq[k]:
                lo, hi, g = sm2_density_bounds(sq[i], sq[k])
                options.append(((lo, hi), (i, k), g))
    options.sort(key=lambda t: t[0][0], reverse=True)
    return options


def sqtr_reconstruction(record):
    parsed = parse()
    inst = {'semi_axes_squared': ['93/64', '1', '64/93']}
    n, semi, cell, parts = parsed
    # Density of the data exactly as printed (cuboid cell, printed semi-axes).
    vol = Q(cell[0][0]) * Q(cell[1][1]) * Q(cell[2][2])
    from verifier.check import pi_bounds
    plo, phi = pi_bounds()
    abc_printed = Q(semi[0]) * Q(semi[1]) * Q(semi[2])
    printed = (Q(4, 3) * plo * abc_printed * n / vol, Q(4, 3) * phi * abc_printed * n / vol)
    lat, ells = rational_packing(parsed, 40, Q(1))
    geo = verify(inst, lat, ells)
    at_one = density_bounds(inst, n, lat)
    # Uniform compression until the first exact overlap (bisection on the scale).
    lo, hi = Q(1) - Q(1, 10 ** 8), Q(1)   # lo assumed invalid, hi valid
    lat_lo, ells_lo = rational_packing(parsed, 40, lo)
    try:
        verify(inst, lat_lo, ells_lo)
        raise AssertionError('expected overlap at 1-1e-8')
    except Overlap:
        pass
    while hi - lo > Q(1, 10 ** 14):
        mid = (lo + hi) / 2
        mid = Q(math.ceil(mid * 10 ** 15), 10 ** 15)
        if mid >= hi:
            break
        L2, E2 = rational_packing(parsed, 40, mid)
        try:
            verify(inst, L2, E2)
            hi = mid
        except Overlap:
            lo = mid
    lat_c, ells_c = rational_packing(parsed, 40, hi)
    geo_c = verify(inst, lat_c, ells_c)
    dens_c = density_bounds(inst, n, lat_c)
    record['sqtr'] = {
        'source': 'Jin et al., arXiv:1608.07697v1 Supplementary Data (alpha=93/64, beta=1/2, 24 particles)',
        'printed_density_interval': interval(*printed),
        'rational_reconstruction_scale_1': {'density_interval': interval(*at_one), 'checker': geo},
        'uniformly_compressed': {'scale': str(hi), 'first_invalid_scale_tested': str(lo),
                                 'density_interval': interval(*dens_c), 'checker': geo_c},
        'quaternion_rounding_bits': 40,
    }
    write_example('sqtr-published-93-64', to_json(lat, ells, 'self-dual-93-64'))
    write_example('sqtr-compressed-93-64', to_json(lat_c, ells_c, 'self-dual-93-64'))
    # Decisions use the reduced density tau = N*(4/3)/|det L| = density/(pi*abc); abc = 1 here.
    abc_exact = Q(1)
    assert Q(93, 64) * Q(64, 93) == abc_exact ** 2
    tau_printed = Q(4, 3) * n * abc_printed / (abc_exact * vol)
    tau_c = Q(4, 3) * n / abs(__import__('verifier.check', fromlist=['det3']).det3(lat_c))
    record['sqtr']['tau_printed'] = str(tau_printed)
    record['sqtr']['tau_compressed'] = str(tau_c)
    tau = max(tau_printed, tau_c)
    dens_thr = (max(printed[0], dens_c[0]), max(printed[1], dens_c[1]))
    return tau, dens_thr


def internal_pilot_baseline(record):
    """Internal pilot (not a published record) for alpha-3-2-beta-0.35.

    examples/sqtr-continued-3-2/packing.json: SQ-TR continued from Jin et al.'s printed
    coordinates by a 6-step shape homotopy with SLSQP relaxation (~1.5 CPU-h; scripts in
    baselines/internal_pilot/, numpy/scipy). Re-verified here exactly; its exact rational
    reduced density is the threshold."""
    from verifier.check import read_submission, det3
    name, lat, ells = read_submission(ROOT / 'examples' / 'sqtr-continued-3-2')
    assert name == 'alpha-3-2-beta-0.35'
    inst = {'semi_axes_squared': ['9/4', '4/3', '1']}
    geo = verify(inst, lat, ells)
    dens = density_bounds(inst, len(ells), lat)
    tau = Q(4, 3) * len(ells) / abs(det3(lat))
    record['internal_pilot_alpha_3_2'] = {'density_interval': interval(*dens), 'checker': geo,
                                          'particles': len(ells)}
    return {
        'name': 'SQ-TR continued to this shape (internal pilot)',
        'status': 'verified',
        'kind': 'internal_pilot',
        'label': 'Internal (not a published record)',
        'threshold_interval': interval(*dens),
        'reduced_threshold_interval': [str(tau), str(tau)],
        'source': 'internal pilot by the task builders: SQ-TR continued from Jin et al.\'s printed '
                  'coordinates by a 6-step shape homotopy with SLSQP relaxation (~1.5 CPU-h); '
                  'examples/sqtr-continued-3-2, scripts in baselines/internal_pilot/',
        'how': 'Lower bound for SQ-TR-type packings at this shape; five other continuation paths and '
               '48/96-particle supercells returned to the same local maximum.',
    }


def main():
    record = {'instances': {}}
    out = {}
    sqtr_tau, sqtr_thr = sqtr_reconstruction(record)
    for spec in INSTANCES:
        name = spec['id']
        opts = best_sm2(spec['semi_axes_squared'])
        (lo, hi), pair, g = opts[0]
        lat, ells = sm2_packing([Q(x) for x in spec['semi_axes_squared']], pair)
        inst = {'semi_axes_squared': spec['semi_axes_squared']}
        geo = verify(inst, lat, ells)
        dens = density_bounds(inst, 2, lat)
        assert dens[1] <= hi, 'rational SM2 must not exceed the exact SM2 supremum'
        write_example('sm2-' + name, to_json(lat, ells, name))
        baselines = [{
            'name': 'SM2 (Donev et al. 2004), exact',
            'status': 'verified',
            'threshold_interval': interval(lo, hi),
            'reduced_threshold_interval': interval(*sm2_tau_bounds(Q(spec['semi_axes_squared'][pair[0]]),
                                                                  Q(spec['semi_axes_squared'][pair[1]]),
                                                                  abc2(spec['semi_axes_squared'])), places=50),
            'kind': 'published',
            'label': 'Published (Donev et al. 2004)',
            'source': 'published paper (Donev et al., PRL 92, 255506 (2004)); exact SM2 density derived in docs/verification.md',
            'how': 'Exact supremum of the SM2 family for this shape; in-plane semi-axes are body axes %d,%d. '
                   'A rational SM2 packing within 1e-11 (examples/sm2-%s) passes the checker.' % (pair[0], pair[1], name),
        }]
        if name == 'self-dual-93-64':
            baselines.append({
                'name': 'SQ-TR (Jin et al. 2017), reconstructed from published Supplementary Data',
                'status': 'verified',
                'threshold_interval': interval(*sqtr_thr),
                'reduced_threshold_interval': [str(sqtr_tau), str(sqtr_tau)],
                'kind': 'published',
                'label': 'Published (Jin et al. 2017, printed data)',
                'source': 'public data (Jin et al., arXiv:1608.07697v1 Supplementary Data), reproduced and verified',
                'how': 'The larger of two densities: Jin et al.\'s printed data, and that packing (as an exactly '
                       'verified rational reconstruction) compressed uniformly until just before its first exact '
                       'overlap. The second is the larger '
                       '(examples/sqtr-compressed-93-64).',
            })
        if name == 'alpha-3-2-beta-0.35':
            baselines.append(internal_pilot_baseline(record))
        out[name] = {'semi_axes_squared': spec['semi_axes_squared'], 'alpha': spec['alpha'],
                     'significance_margin': '0.000001',
                     'beta': spec['beta'], 'why': spec['why'], 'baselines': baselines}
        record['instances'][name] = {
            'sm2_all_inplane_choices': [{'inplane_axes': list(p), 'density_interval': interval(*d, places=20),
                                         'g_min_interval': interval(*gg, places=30)}
                                        for d, p, gg in opts],
            'rational_sm2_density_interval': interval(*dens), 'rational_sm2_checker': geo,
        }
    (ROOT / 'verifier' / 'instances.json').write_text(json.dumps(out, indent=1) + '\n')
    (ROOT / 'baselines' / 'baselines-record.json').write_text(json.dumps(record, indent=1) + '\n')
    print(json.dumps(record, indent=1))


if __name__ == '__main__':
    main()
