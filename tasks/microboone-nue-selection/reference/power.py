"""Expected results and errors on the test split for selections of a given quality, and how often they pass. Counts are drawn from Poisson and binomial distributions (fixed seed). The shift test and the sample test are not simulated."""
import json, math, os, sys
H = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, os.path.dirname(H))
import numpy as np, scoring as sc

R = json.load(open(f'{H}/reference.json')); hist = np.array(R['signal_test_per_50MeV']); R = R['splits']['test']; W = json.load(open(f'{H}/wirecell_figures.json')); eff = np.array([0.] + W['efficiency_per_100MeV_from_100']); eff = np.r_[eff, np.full(41 - len(eff), eff[-1])]
w = sc.W_FULL * sc.N_FULL / R['inclusive']; x = sc.EXT_EVENTS / R['cosmic_only']; rng = np.random.default_rng(1); LOW_SHARE = 1.9 / 6.4                 # share of the beam-off events below 600 MeV, as for Wire-Cell


def sample(scale_low, scale_high, bkg, bkg_low, beam_off, res, n):
    """scales multiply Wire-Cell's efficiency curve below and above 600 MeV; bkg: neutrino background at 6.369e20 POT; res: energy resolution, no bias"""
    e = np.array([min(.98, eff[min(j // 2, 40)] * (scale_low if j < 12 else scale_high)) for j in range(81)]); out = []
    cut = np.array([.5 * (1 + math.erf((600 / (50 * j + 25) - 1) / res / math.sqrt(2))) for j in range(81)])
    for _ in range(n):
        g = np.stack([rng.multinomial(q, np.full(100, .01)) for q in hist], 1); s = rng.binomial(g, e); low = rng.binomial(s, cut); b = rng.poisson(bkg / w); c = rng.poisson(beam_off / x)
        out.append(sc.evaluate(dict(n=g, sel=s, low=low, b=b, b_low=rng.binomial(b, bkg_low / bkg), c=c, c_low=rng.binomial(c, LOW_SHARE), n_inc=R['inclusive'], n_cos=R['cosmic_only'])))
    return out


def passes(r, L): r = {**r, 'sample': {'z': 0.}, 'shifts': {s: r for s in sc.SHIFTS}}; return all(ok for k in sc.LEVELS if k <= L for _, ok in sc.conditions(r, k))
CASES = [("0.8 times Wire-Cell's efficiency, same background", (.8, .8, 113, 16, 6.4, .1)), ("0.9 times", (.9, .9, 113, 16, 6.4, .1)), ('like Wire-Cell', (1, 1, 113, 16, 6.4, .1)), ('like Wire-Cell, energy resolution 15%', (1, 1, 113, 16, 6.4, .15)), ('like Note 1123 (16.5 beam-off events)', (1.6, 1.19, 45, 16, 16.5, .1)), ("1.25 times Wire-Cell's efficiency, same background", (1.25, 1.25, 113, 16, 6.4, .1)), ("1.9 times Wire-Cell's efficiency below 600 MeV", (1.9, 1.38, 30, 12, 6.4, .1)), ('2.2 times', (2.2, 1.38, 28, 9, 6.4, .1)),
         ('2.2 times, energy resolution 15%', (2.2, 1.38, 28, 9, 6.4, .15)), ('2.4 times', (2.4, 1.5, 25, 9, 6.4, .1)), ('nearly perfect: 95% efficiency, 10 background events', (99, 99, 10, 3, 1., .1))]
if __name__ == '__main__':
    print('| Selection with the true values | M | F | Equivalent exposure | Lower bounds of M and F | L3: one training / two of three | L4: one training / two of three |\n|---|---:|---:|---:|---:|---:|---:|')
    for name, a in CASES:
        r = sample(*a, 1000); q = lambda k: np.median([y[k] for y in r]); p = [np.mean([passes(y, L) for y in r]) for L in ('L3', 'L4')]; two = lambda p: 3 * p * p - 2 * p ** 3; E = sc.exposure(q('F'))
        print(f"| {name} | {q('M'):.2f} | {q('F'):.1f} | {'any' if E is None else format(E, '.1f')} | {q('bound_M'):.2f} and {q('bound_F'):.1f} | {p[0]:.0%} / {two(p[0]):.0%} | {p[1]:.0%} / {two(p[1]):.0%} |", flush=True)
    print('\nbeam-off events that a selection keeps and the score does not count, 30% of them below 600 MeV: median M and F')
    for name, a in CASES:
        if name not in ('like Note 1123 (16.5 beam-off events)', '2.2 times, energy resolution 15%'): continue
        r = sample(*a, 1000)
        for u in (0, 50, 100, 200): v = [sc.combine((y['efficiency'], y['S'], y['N']), y['b'], y['b_low'], y['c'] + u / x, y['c_low'] + LOW_SHARE * u / x, R['inclusive'], R['cosmic_only']) for y in r]; print(f"{name}: {u} unseen events: M {np.median([y['M'] for y in v]):.2f}, F {np.median([y['F'] for y in v]):.1f}", flush=True)
    for b in (6.4, 16.5, 100, 200): m = b / x; p = 1 - math.exp(-m) * (1 + m); print(f'cosmic gate, {b} events by our counting: more than one selected in {p:.1%} of trainings; two of three independent trainings fail in {3 * p * p - 2 * p ** 3:.2%} of submissions')
