"""Derives reference/constants.json from the digitised Wire-Cell figures and from three counts of the public files (counts.json). Not needed for scoring."""
import json, math, os
H = os.path.dirname(os.path.abspath(__file__)); W = json.load(open(f'{H}/wirecell_figures.json')); K = json.load(open(f'{H}/counts.json'))
sm, eff = W['beam_nue_per_100MeV'], [0.] + W['efficiency_per_100MeV_from_100']; eff += [eff[-1]] * (41 - len(eff))
tail = K['nue_fv_from_4GeV'] / (K['nue_fv'] - K['nue_fv_from_4GeV']); true = sm + [math.fsum(sm) * tail]                       # share above 4 GeV from the open sample
k = W['selected_nue'] / math.fsum(a * b for a, b in zip(true, eff)); t = [k * (true[0] + true[1])] + [k * x for x in true[2:]]; T = [f'{x:.3f}' for x in t]; S = math.fsum(map(float, T))
ratio = K['nue_cc_active_nue_sample'] / K['nue_cc_active_inclusive']                                                            # exposure of the electron-neutrino sample / inclusive sample
# closure: Wire-Cell itself in the formulas of SCORING.md, with its efficiency curve (fully and partially contained), its published background and a smeared energy
def cdf(z): return .5 * (1 + math.erf(z / math.sqrt(2)))
lee = W['excess_per_100MeV']; published = 30.3 ** 2 / (61.5 + (.072 * 61.5) ** 2); reference = None
for bias in (1., .93, .9):
    for res in (.10, .15):
        low = [cdf((600 / (100 * i + 50) - bias) / res) for i in range(40)]; ex = k * math.fsum(lee[i] * eff[i] * low[i] for i in range(6)); n = k * math.fsum(sm[i] * eff[i] * (1 if i < 6 else low[i]) for i in range(40)); B = n + 18.9; reco = k * math.fsum(sm[i] * eff[i] * low[i] for i in range(40))
        print(f'closure: energy scale {bias}, resolution {res:.0%}: excess {ex:.1f}, beam nu_e counted {n:.1f} (plain cut at 600 MeV: {reco:.1f}; published, contained only: 42.6), sensitivity / published table = {ex ** 2 / (B + (.072 * B) ** 2) / published:.2f}')
        if reference is None: reference = f'{ex:.1f}', f'{B:.1f}'                                                     # first case: no bias, 10% resolution; the most favourable one for Wire-Cell
print(f'excess selected by Wire-Cell on this scale, all energies: {k * math.fsum(a * b for a, b in zip(lee, eff)):.1f} (published 39.8)')
c = dict(true_nue_per_bin=T, excess_weight_per_50MeV=['0', '0', '0', '0', '6.37', '5.64', '3.74', '1.51', '1.07', '0.75', '0.476', '0.476', '0.152', '0.152', '0.152', '0.152'], inclusive_events_full=K['inclusive_events'],
         inclusive_weight_full=f'{S * ratio / K["nue_fv"]:.4f}', beam_off_events='1589065.5', dirt='1.0', beam_off_all='6.4', beam_off_low='1.9', ref_excess=reference[0], ref_total=reference[1], ref_efficiency='0.46', f='0.072')
json.dump(c, open(f'{H}/constants.json', 'w'), indent=1)
print(f'scale {k:.4f}; T = {S:.1f}; Wire-Cell efficiency on this spectrum {W["selected_nue"] / S:.4f}; exposure ratio {ratio:.2f} +- {ratio / math.sqrt(K["nue_cc_active_inclusive"]):.2f}; inclusive weight {c["inclusive_weight_full"]}')
print(f'inclusive sample: {6.369e20 / float(c["inclusive_weight_full"]):.3g} POT, electron-neutrino sample {6.369e20 / float(c["inclusive_weight_full"]) * ratio:.3g} POT')
