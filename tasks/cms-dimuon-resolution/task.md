# cms-dimuon-resolution: a narrower Z -> mu mu peak from per-muon momentum corrections (CMS 2016 open data)

## 1. Summary

| Field | Value |
|---|---|
| Task id | `cms-dimuon-resolution` |
| Title | Per-muon momentum corrections that narrow the reconstructed Z -> mu mu peak in CMS 2016 open data while keeping the J/psi, Upsilon and Z mass scale |
| Field | collider detector calibration (muon momentum scale and resolution) |
| Kind | `reconstruction` (calibration) |
| Data origin | `experimental` (real CMS detector data; no simulation is used) |
| Proposer(s) | Yue Ma &#124; Halıcıoğlu Data Science Institute, University of California San Diego &#124; &#124; yuema137 &#124; proposer |
| Version | 1.2.1, 2026-12-27 (portable pair mass in `skim.py`, test files completed; digest, scores and rules unchanged; section 15); 1.2, 2026-12-21 (unit-response guard, fixed-tail scoring fit, impact parameters relative to the primary vertex removed; after the first solution, physics-commons#3801, and the notes on it in #3276); 1.1, 2026-12-19 (fixed scored pair set, tail-aware fit, retention/fit-quality/correction-size guards after review of physics-commons#3276); 1.0, 2026-12-18 |

## 2. Statement

The Z boson has a known natural width (Gamma_Z = 2.4955 GeV). When the dimuon mass peak of Z -> mu mu is fitted
with that width held fixed, what remains of the peak width is the detector's momentum resolution. The task is to
supply a correction of each muon's transverse momentum, computed only from that muon's own reconstructed
quantities, that makes the fitted Gaussian resolution of the Z peak as small as possible on later, held-out runs.
The corrected momenta must still put the J/psi, the Upsilon(1S) and the Z at their correct masses, including in
bins of muon pseudorapidity and charge.

**Why it matters.** The dimuon mass resolution sets the sensitivity of every narrow-resonance measurement and search
in dimuon final states (H -> mu mu, Z and W mass measurements, high-mass Z' searches). It is mostly set by the
tracker, but part of it comes from things a calibration can fix: local biases from alignment, magnetic field
and material, and information that the standard track fit does not use. A better per-muon estimator gives a
narrower peak without new detectors. The physics truth is the resonance line shape, so no labels are needed.

## 3. Data

| Field | Value |
|---|---|
| Source | CERN Open Data Portal |
| Record and version | record 30522, `/DoubleMuon/Run2016G-UL2016_MiniAODv2_NanoAODv9-v2/NANOAOD`, DOI 10.7483/OPENDATA.CMS.ZQS3.LGLP (published 2024; 29 files, 45,235,604 events, 42.2 GB). Validated runs: record 14220, `Cert_271036-284044_13TeV_Legacy2016_Collisions16_JSON.txt` (full validation, 2023) |
| Files used | 9 of the 29 files (9.48 GB), listed with adler32 (as published by the record) and SHA-256 in `data_manifest.json`; all adler32 values matched after download |
| Size to download | 9.48 GB (measured) |
| License | CC0-1.0 (record metadata: `"license": {"attribution": "CC0-1.0"}`) |
| Required citations | the dataset DOI: CMS Collaboration (2024). DoubleMuon primary dataset in NANOAOD format from RunG of 2016 (/DoubleMuon/Run2016G-UL2016_MiniAODv2_NanoAODv9-v2/NANOAOD). CERN Open Data Portal. DOI:10.7483/OPENDATA.CMS.ZQS3.LGLP. Also the validated-runs record 14220 |
| How results may be described | see below |
| Download command | `reference/download.sh` (HTTPS from `eospublic.cern.ch` with the CERN Grid CA bundle `reference/cern_ca_bundle.pem`); equivalently `cernopendata-client download-files --recid 30522` restricted to the 9 file names |
| Reference reader | `skim.py` (uproot) writes `work/skim.npz`; its content digest is pinned in `check.py`. Since v1.2.1 `sinh` is computed in float64 and rounded to float32, so the digest no longer depends on the system math library. An arm64 CPU, or an x86-64 CPU with AVX2 and FMA3, is needed (section 15) |

**How results may be described (verified 2026-12-17/18).** The record page states: "These open data are released under
the Creative Commons Zero v1.0 Universal license", "Neither the experiment(s) ( CMS ) nor CERN endorse any works,
scientific or otherwise, produced using these data", and "This release has a unique DOI that you are requested to
cite in any applications or publications." The CERN Open Data Policy for the LHC experiments (2020-12-11) asks that
"appropriate acknowledgements of the experiment(s) should be included in publications released using such data",
that "the publications made clearly distinguishable from those released by the collaboration", and states that
"Any scientific claims in such publications are the responsibility of their authors and not of the experiments."
The CMS data policy v1.3 (approved by the CMS Collaboration Board on 25 September 2020, record 415) expects third
parties to cite the data through its persistent identifiers. **No page we read prescribes an exact phrase such as
"using CMS open data"**; the portal's terms of use (https://opendata.cern.ch/terms-of-use) only state the CC0 waiver.
This task therefore describes every result as "obtained using CMS open data (DOI 10.7483/OPENDATA.CMS.ZQS3.LGLP)",
never as a CMS result or a CMS calibration, and the task page cites the DOI and acknowledges the CMS Collaboration.

## 4. Inputs and outputs

A submission is **not** a list of corrected momenta. It is a correction function in a declarative table format
that `check.py` applies itself to every test muon. This is what makes "per-muon" enforceable: the checker never
gives the function the partner muon, the pair mass or any event-level quantity.

### Allowed inputs

Per muon, from the NanoAOD `Muon_*` branches of the selected muon itself:

| Field | Units | Notes |
|---|---|---|
| `pt`, `eta`, `phi`, `charge` | GeV, -, rad, +-1 | `pt` is the quantity being corrected |
| `relPtErr` = `ptErr / pt` | - | |
| `nTrackerLayers`, `nStations` | - | track and muon-station counts |
| `dxybs`, `dxyErr`, `dzErr` | cm | transverse impact parameter w.r.t. the beam spot, and the uncertainties of the track's impact parameters |
| `tunepRelPt` | - | TuneP / tracker pt ratio |

**Unit response (v1.2).** A correction must be a better measurement of the muon's momentum from its other
measured quantities. It may not pull the momentum toward where muons of the sample usually are (a momentum-spectrum
prior, or any other sample-dependent shrinkage). Such a prior compresses the response: with Gamma_Z fixed in the
fit, the narrower Breit-Wigner part is booked as resolution. `check.py` tests this (section 6), and the level 2
audit applies the rule to the code whatever form the prior takes.

Participants may use anything they like to *derive* the table (training-run data, the validation runs, public
CMS simulation, published corrections), as long as the training manifest lists every run used.

### Forbidden inputs

| Field | Why forbidden |
|---|---|
| `dxy`, `dz` (impact parameters w.r.t. the primary vertex; allowed in v1.0 and v1.1, removed in v1.2) | the primary vertex is fitted from the tracks of the event, including the partner muon, so these are event information. On the training runs, one muon's `dxy - dxybs` has a correlation of +0.18 with the other muon's `dxybs` (+0.23 with the muons exchanged). The published CMS correction uses the beam spot only |
| any property of the other muon, the pair, or the event (pair mass, partner pt, `PV_*`, number of vertices, trigger bits) | per-event information can pull each pair to the Z mass and shrink the peak without improving any muon measurement |
| `run`, `luminosityBlock`, `event` | the split is by run; a table indexed by test runs could only have been fitted on test data |
| isolation (`pfRelIso*`, `tkRelIso`, `miniPFRelIso*`), `FsrPhoton_*`, `Muon_fsrPhotonIdx`, jets, any non-muon collection | photon and hadronic activity can recover final-state radiation, which changes the line shape rather than the momentum measurement; kept out so the task stays a tracking calibration |
| any field not listed under allowed inputs | closed list |

### Output (`corrections.json`)

```json
{"format": "cms-dimuon-resolution/correction-table/v1",
 "tables": [
   {"features": [{"name": "eta", "edges": [...]}, {"name": "charge", "edges": [-2, 0, 2]}],
    "a": [...], "b": [...],
    "linear": {"dxybs": [...]}}
 ]}
```

Each table maps the signed curvature q/pt -> a * q/pt + b + sum_f c_f * x_f, with (a, b, c_f) taken from the bin
of the muon's features (C order over bins; values outside the edges use the first or last bin, as in RoccoR).
Tables are applied in order; binning on `pt` uses the pt from the previous tables. Limits: at most 4 tables, 4
binning features and 4 linear features per table, 20,000 bins in total, a in [0.9, 1.1], b in [-0.01, 0.01] /GeV,
c in [-10, 10]. The public Rochester correction is exactly one such table (a = M, b = A in RoccoR's notation).
A correction that changes the sign of any muon's curvature is refused.

A second file, `training_manifest.json`, lists `train_runs` and `selection_runs` (every run used to fit or
select the table).

## 5. Split

| Field | Value |
|---|---|
| Official split exists | no (defined here) |
| Unit of independence | CMS run |
| Why this unit | events of one run share the detector conditions that a calibration absorbs (alignment, magnetic field, beam-spot position); a time-ordered split by run is how calibrations are used in practice (derived on earlier data, applied to later data) |
| Train | 35 runs (278820-279841), 906,116 selected pairs |
| Validation | 11 runs (279844-280018), 228,939 pairs; participants may also use it for training if they list it |
| Test | 13 runs (280024-280385), 357,016 pairs, of which about 290,000 are in the Z window |
| Test labels public | yes. There are no labels, but the test data are public, so a participant can fit on them. See section 13 |

The boundaries were fixed once from the cumulative count of Z candidates (about 61 / 15 / 24 %), before any
correction was evaluated on the test runs. `split_check.py` checks the expected sizes, run-level disjointness, the
time order and consistency with the skim, and fails when a test run is copied into train. Membership refers to the
skim produced by `skim.py` from the 9 pinned files; runs are only partly contained in these files.

## 6. Ground truth

- **Source:** physics-defined: the resonance line shapes and their PDG masses (PDG 2026 edition: m_Z = 91.1879 ±
  0.0020 GeV, Gamma_Z = 2.4955 ± 0.0023 GeV; m_J/psi = 3096.900 ± 0.006 MeV; m_Upsilon(1S) = 9460.40 ± 0.10 MeV).
- **Selection (`skim.py`):** lumisections in the validated-runs list; one of `HLT_Mu17_TrkIsoVVL_(Tk)Mu8_TrkIsoVVL(_DZ)`
  fired; muons with `tightId`, |eta| < 2.4, pt > 5 GeV, |dxy| < 0.2 cm, |dz| < 0.5 cm; the two highest-pt such
  muons, of opposite charge, with pt > 20 and > 10 GeV; uncorrected mass in [2.5, 4.5], [8, 12] or [60, 120] GeV.
- **Scored pair set, fixed independently of the submission (v1.1):** test pairs whose mass after the public
  Rochester correction (`reference/rochester_2016bUL.json`, part of the task) lies in [70, 110] GeV: 296,534 pairs.
  The submission only changes the masses of these pairs and never which pairs are scored. The J/psi and Upsilon
  guard sets are fixed the same way (Rochester mass in [2.8, 3.4] and [8.7, 10.3] GeV, both muons |dxybs| < 0.01 cm).
- **Resolution truth:** the corrected masses of **all** pairs of the fixed Z set, in three categories of the larger
  |eta| of the two muons ([0, 0.9), [0.9, 1.6), [1.6, 2.4]). Each category is fitted with a non-relativistic
  Breit-Wigner of fixed width Gamma_Z convolved with a Crystal Ball resolution function (Gaussian core sigma,
  low-side power-law tail for final state radiation), plus an exponential background, by a binned Poisson
  likelihood. **Since v1.2 the tail parameters are fixed** per category to the values fitted on the training runs
  with the Rochester correction: (alpha, n) = (1.7391, 1.01), (1.7775, 1.01), (1.6494, 1.431)
  (`reference/derive_tails.py`, `dimuon.Z_TAILS`). With free tails the core width could be traded against the
  tails, and n sat at its lower bound 1.01 in two categories for every table we fitted, so the score depended on
  that bound. The power-law tail describes radiation, which a momentum correction does not change. Fixing it costs
  at most 10 units of chi2 per category for the references and the first solution, and lowers the statistical
  uncertainty of S from 0.010 to 0.008 GeV. Free parameters: M, sigma, signal fraction, background slope. There are 120 bins in [75, 105] GeV plus **one underflow and one overflow bin** that hold every
  set pair whose corrected mass is below 75 or above 105 GeV. Their expected counts are the model integrals over
  [70, 75] and [105, 110] GeV, with the model normalised on [70, 110] GeV (`dimuon.fit_z`, `ZTailFit`). A pair pushed
  out of the window therefore stays in the likelihood and must be explained by the line shape. In v1.0 only pairs
  with corrected mass in [75, 105] GeV entered the fit, so a correction could remove badly measured pairs by
  pushing them out (review of physics-commons#3276; see the attack tests in section 13).
- **Scale truth (guards that refuse a submission):**
  - J/psi and Upsilon(1S) peak positions (Gaussian plus linear background in [2.9, 3.3] and [9.0, 9.9] GeV) on
    prompt-enriched pairs (both muons |dxybs| < 0.01 cm) within 8e-4 and 1.1e-3 of the PDG masses. Non-prompt J/psi from
    b-hadron decays are excluded because any beam-spot-type correction (section 10) legitimately mis-measures them.
  - Z fitted mass parameter in each eta category within ±0.07 GeV of M_Z_TARGET = 91.08 GeV, and in 12 bins
    (mu+ eta and mu- eta, 6 bins each) within ±0.17 GeV. All Z guard fits use the fixed set and the tail-aware fit
    (fixed tails for the category fits, free tails for the 12 bins).
  - **Retention (v1.1, one-sided):** the number of fixed-set pairs with corrected mass in [75, 105] GeV may not fall
    more than 6e-4 (relative) below the count with Rochester. Increases are allowed, since a genuinely better
    resolution pulls pairs in.
  - **Fit quality (v1.1):** chi2/ndf <= 2.9 for each category fit (ndf = 118 with the fixed tails).
  - **Correction size (v1.1):** over all muons of the test pairs, the 99th percentile of |delta(q/pt)| / |q/pt| must
    be <= 0.124, and the 90th and 99th percentiles of |delta(q/pt)| / (relPtErr |q/pt|), i.e. the shift in units of
    the muon's own error, must be <= 1.4 and <= 8.4. Quantiles rather than maxima are used because the legitimate
    beam-spot correction is large for the few strongly displaced muons.
  - **Unit response (v1.2):** for every muon of the fixed Z set, the local response of the submitted table is
    r = d ln pt' / d ln pt, computed by a central difference with the reconstructed pt scaled by exp(±0.05) and
    every other feature held at its value (`dimuon.response_slope`). The mean of r - 1 must be within ±0.0005
    over all muons, and within ±0.0015 in each of five bins of reconstructed pt (below 35, 35-42, 42-50, 50-65,
    above 65 GeV). A correction that uses only other measurements (a scale factor, a term in `dxybs`) changes r
    for single muons, but the changes average out: the references give at most 1.2e-4 over all muons and 3.6e-4
    in a bin. The spectrum prior of solution #3801 gives -0.010 over all muons and -0.042 for 42-50 GeV. A prior
    at the limit of the guard can lower S by about 0.05 %, a tenth of the improvement threshold.
  - **How the tolerances were set (train and validation runs only; v1.1 frozen 2026-12-19, v1.2 re-derived
    2026-12-21 with the fixed-tail fit, both before the test rerun).** `reference/derive_tolerances.py` evaluates the reference corrections where they are out of sample
    or public: Rochester on train and on validation, the published beam-spot correction (section 10) on train and
    on validation, and the pilot on validation (it was fitted on train). All of them use the fixed sets and the
    tail-aware fit. The rules:
    - scale guards: (largest |shift| over references, parts and bins) + 3 x (largest fit error, scaled to the test
      size by sqrt(n_part / n_test)), rounded up;
    - retention: 2 x (largest relative change) + 3 x (its binomial error at test size);
    - fit quality: ndf + 2 x (largest chi2 - ndf, scaled to the test size by n_test / n_part) + 3 sqrt(2 ndf),
      expressed per ndf;
    - correction size: 2 x the largest reference quantile;
    - response: 2 x (largest |mean r - 1|) + 3 x (its statistical error at test size), rounded up to 5e-4.

    Inputs, from `reference/derive_tolerances_output.txt` (frozen values also in `reference/tolerances.json`):

    | Guard | reference input | tolerance |
    |---|---|---|
    | J/psi (relative) | max \|shift\| 4.1e-4, 3 sigma 3.8e-4 | 8e-4 |
    | Upsilon(1S) (relative) | 2.5e-4, 8.1e-4 | 1.1e-3 |
    | Z per category | 0.038 GeV, 0.032 GeV | 0.07 GeV |
    | Z per eta x charge bin | 0.085 GeV, 0.081 GeV | 0.17 GeV |
    | retention (one-sided) | max change 2.1e-4, 3 sigma 1.3e-4 | 6e-4 |
    | chi2/ndf per category | largest excess scaled to test 89 | 2.9 |
    | q99 \|dk\|/\|k\| | 0.062 | 0.124 |
    | q90 / q99 \|dk\|/(relPtErr \|k\|) | 0.65 / 4.19 | 1.4 / 8.4 |
    | response, all muons | max 1.2e-4, sigma 2e-5 | 5e-4 |
    | response, pt bins | max 3.6e-4, sigma 1.6e-4 | 1.5e-3 |

    Earlier versions: tolerances chosen after looking at test values (draft: 7e-4, 1e-3, 0.08, 0.15 GeV), then
    v1.0 values from train and validation with the window-only fit (8e-4, 1.1e-3, 0.08, 0.18 GeV). M_Z_TARGET is a
    train-only quantity; with the v1.1 fit, Rochester on train again gives 91.079 GeV, so it stays 91.08 GeV.
  - The declared Z model gives a mass parameter below the pole mass even for a perfectly calibrated detector
    (missing gamma*/Z interference, parton luminosity, the effect of FSR on the core). We measured this offset once,
    on **train** runs with the public Rochester correction applied (91.079 GeV), and fixed M_Z_TARGET = 91.08 GeV,
    an offset of -0.108 GeV. This makes the published CMS calibration the reference for the absolute Z scale; the
    J/psi and Upsilon guards are pure PDG checks. A simulation-based offset from released CMS Drell-Yan open-data
    simulation would remove this dependence; this is open.
- **Known impurity:** the Z window holds a few percent of non-resonant Drell-Yan and other background (fitted
  background fraction 1-5 % per category). The J/psi and Upsilon windows hold continuum and, for the J/psi,
  non-prompt decays, reduced but not removed by the prompt cut. The Upsilon(2S, 3S) peaks are outside the fit window.
- **Nuisance variables:** run and time (handled by the run split and by forbidding `run`), pileup (forbidden;
  per-muon only), and the muon's kinematics, which carry real calibration information and are allowed. The Z mass
  parameter depends strongly on the leading-muon pt through selection kinematics (about ±0.2 GeV for Rochester
  as well), so no pt-differential Z guard is used. The momentum lever arm comes instead from the J/psi and Upsilon
  guards (muon pt about 10-25 GeV) against the Z (about 30-60 GeV).
- **Can a correction reach the truth without the physics?** The function sees one muon at a time, so it cannot
  use the pair mass. A global compression of all momenta by a factor s narrows the peak by s but moves every
  peak by s; the guards allow |s - 1| of about 8e-4 at most, below the 0.5 % improvement threshold. A pt-local
  squeeze around the Z muon momentum moves the J/psi and Z peaks and is refused (test
  `reject_local_squeeze_pt_toward_45`). A correction can also shift the curvature of badly measured muons (high
  relPtErr) so far that their pairs leave the Z window. In v1.0 this lowered the fitted width by about 12-20 %
  without improving any measurement. Since v1.1 the scored set is fixed, out-of-window pairs stay in the fit, and
  the retention, fit-quality and correction-size guards refuse it, even when only the 0.1 % worst-measured muons
  are shifted (tests `reject_attack_*`). A momentum prior that compresses the response around the Jacobian peak
  and leaves the momentum unchanged elsewhere keeps every peak in place and passes all v1.1 guards; the first
  solution (#3801) disclosed that its main table did this. Since v1.2 the unit-response guard refuses it (tests
  `reject_momentum_prior_*`). A prior hidden in a feature correlated with pt is not excluded by the checker; the
  rule in section 4 and the level 2 audit apply to it.

## 7. Metric

| Field | Value |
|---|---|
| Name | `S`, event-weighted Gaussian resolution of the Z peak |
| Direction | lower is better |
| Definition | S = sum_k w_k sigma_k over the three eta categories; sigma_k is the Crystal Ball core width of the fit in section 6 with Gamma_Z and the tail parameters fixed; w_k = fraction of the fixed Z set in category k (0.1940, 0.3681, 0.4379) |
| Computed on | the fixed Z set of the test runs (section 6: 296,534 pairs, selected by the Rochester-corrected mass in [70, 110] GeV); every pair enters the fit |
| Statistical uncertainty | bootstrap with Poisson(1) weights per luminosity section (2,369 test lumisections), 100 resamples, seed 20261218; the improvement test uses the paired difference to the scoring line on the same resamples |
| Reported precision | 4 decimals in GeV |

Secondary quantities, printed and never scored: sigma_k with fit errors, the J/psi and Upsilon peak shifts, the
12 Z peak shifts in eta and charge bins, and chi2/ndf of every fit.

Lumisections, not runs, are the bootstrap blocks. The test set has only 13 runs and one of them holds about 40 %
of the Z candidates, so a run-level bootstrap would mostly measure run-to-run detector variation, which is not the
statistical uncertainty of S. A lumisection (23 s of data) keeps any short-time correlations together.

## 8. Validity checks

`check.py` refuses a submission, with a stated reason and no score, when:

- [x] `corrections.json` or `training_manifest.json` is missing, unreadable, or not in the format of section 4;
- [x] a binning or linear feature is not an allowed input, or a parameter is out of range, NaN or infinite;
- [x] the table has more than 20,000 bins (memorisation cap);
- [x] the correction flips the sign of any muon's curvature;
- [x] the training manifest lists any test run;
- [x] any scale guard of section 6 fails, or any peak fit fails to converge;
- [x] (v1.1) the in-window count of the fixed Z set drops below the reference by more than 6e-4, a category fit has
  chi2/ndf > 2.9, or the per-muon correction-size quantiles exceed their limits (section 6);
- [x] (v1.2) the mean local response of the table differs from 1 by more than 5e-4 over all muons of the fixed Z
  set, or by more than 1.5e-3 in a pt bin (section 6);
- [x] the skim does not match the pinned content digest.

There is no per-event output, so "missing, duplicated or unknown event_id" and "constant scores" cannot occur. The
closest analogue of a constant output, the identity table (uncorrected momenta), is refused by the scale guards.

### Output of `check.py`

```json
{"valid": true, "level": "B", "verification": 0, "milestone": null, "score": 1.2048, "improves_record": false, "message": "S = 1.2048 +- 0.0078 GeV ...; scoring line 1.2048; line - S = +0.0000 +- 0.0000 GeV (paired); ..."}
```

`level` is the evidence grade (B: experimental data with a physics-defined truth). `verification` is the
verification level of section 12: 0 for a plain run, and 2 only when the evaluator passes `--reproduced <dir>`
with a table from its own retraining that reproduces S. `score` is S in GeV (lower is better). **`milestone` and
`improves_record` are non-null/true only at verification 2** (section 12). At verification 0, a would-be improvement
is written into `message` as a CANDIDATE. At level 2, `milestone` is `beats-scoring-line` when the improvement
threshold is met, and `beats-public-best` when S is at least 0.5 % below the best public result (Rochester plus the
published beam-spot correction, `reference/geofit_2016_rochester.json`).

## 9. Scoring

| Field | Value |
|---|---|
| Points | the metric S itself (GeV, lower is better); ranking by S |
| Improvement threshold | an improvement counts only if (S_line - S) > 3 x sigma_paired, where sigma_paired is the paired bootstrap uncertainty of the difference, **and** (S_line - S) >= 0.5 % of S_line |
| Ties | differences below the threshold are ties; the earlier submission is listed first |

The 0.5 % floor is above everything a submission can gain by moving the scale within the guard tolerances (at
most about 0.08 % from a global factor) and above the difference between the two fit variants we tried.

## 10. Baselines

All values on the test runs, computed by `check.py` v1.2 and unchanged in v1.2.1 (fixed-tail fit, 100 bootstrap resamples). Values of v1.1
(free tails) are given in brackets for comparison with earlier results.

| Baseline | S (GeV) ± stat | Source |
|---|---|---|
| Simple reference: uncorrected NanoAOD pt | refused by the scale guards (prompt J/psi -12.7e-4, Upsilon -16.7e-4, Z categories -0.087 GeV and below) [v1.1: 1.2808] | `tests/cases/reject_uncorrected_identity` |
| Best public scale correction for this NanoAOD: Rochester UL2016 (RoccoR2016bUL.txt, data scale) | 1.2863 ± 0.0083 (sigma_k = 0.826, 1.182, 1.578) [v1.1: 1.2882 ± 0.0106] | public file (two byte-identical public copies, first committed 2021-12-07); converted by `reference/rochester_table.py`, rerun through `check.py` |
| Best public result: Rochester UL2016 + the published CMS beam-spot pT correction (CMS, JHEP 01 (2021) 148, Section 5), 2016 coefficients from public analyst code | 1.2076 ± 0.0080 (sigma_k = 0.772, 1.112, 1.481) [v1.1: 1.2137 ± 0.0100], first-order table applied for \|dxybs\| < 0.1 cm; the exact published functional form (same restriction), evaluated outside `check.py`, gives 1.2074 | `reference/geofit_table.py` -> `reference/geofit_2016_rochester.json`, rerun through `check.py` (test `accept_published_geofit_rochester`); exact form: `reference/geofit_exact_check.py` |
| Internal pilot (scoring line) | **1.2048 ± 0.0078** (sigma_k = 0.768, 1.111, 1.477) [v1.1: 1.2115 ± 0.0099]; published technique - pilot = 0.0029 ± 0.0011 GeV (paired; 0.24 %, below the 0.5 % threshold); Rochester - pilot = 0.0815 ± 0.0027 GeV (paired) | `reference/pilot.py`: a re-derivation of the published technique on the training runs. Rochester scale, then a beam-spot correction linear in `dxybs`, with coefficients per (eta, charge, pt) bin fitted on train runs, then a global scale |
| Strong target | open-ended; 1.15 GeV (about 5 % below the line) is an illustrative milestone only | any further significant narrowing beyond the published beam-spot technique. That technique is reported to be already equivalent to a full beam-spot-constrained refit (section 10 below), so we do not claim a known physics route to a specific value |

**Is the line easy to beat?** The pilot was built in about one hour. Two easy variants did not beat it: 6
iterations instead of 3 gave -0.08 % (v1.0 fit, far below the 0.5 % threshold), and finer pt bins made the
linearised fit diverge. Fitting the same model on the test runs gains 0.0005 ± 0.0010 GeV (v1.2). The strong target is
open-ended, and we say so plainly. The published analytical correction is reported to be equivalent to a full
beam-spot-constrained refit, so we know of no physics route to a specific further gain. Ideas a participant might
try include per-muon constraint weights from `dxyErr` and the beam-spot width, phi dependence, protection against
non-prompt muons. (The primary-vertex impact parameters, suggested here in v1.1, are no longer allowed: section 4.) 1.15 GeV is only an
illustrative milestone. We have not shown that further gains are hard to get, only that the obvious tweaks give
nothing.

| Field | Value |
|---|---|
| Freeze date | 2026-12-18 |
| Scoring line | the internal pilot (1.2048 in v1.2; 1.2115 in v1.1; 1.2107 in v1.0). It is close to the best public result (1.2076; difference 0.0029 ± 0.0011 GeV, 0.24 %) and is the better of the two numerically |
| Cost to retrain the reference model | pilot fit: about 3 min on one CPU core (Apple M5), < 2 GB RAM; skim: 64 s wall on 6 processes, 0.9 GB peak RSS; checker: about 75 s CPU with 100 bootstrap resamples. Resource class CPU-small |

**What is public, and why the scoring line is a re-derivation of a published technique.** The muon momentum scale corrections that CMS provides for
UL2016 data are the "Rochester" corrections (method: Bodek et al., Eur. Phys. J. C 72 (2012) 2194, arXiv:1208.3710;
UL files described in the muon POG presentation https://indico.cern.ch/event/981770/, which needs a CERN login, so
its date is unverified). The official repository (gitlab.cern.ch/akhukhun/roccor) needs a CERN login. The file
`RoccoR2016bUL.txt` (Run2016F-H, "postVFP") is publicly mirrored, byte-identical (SHA-256 53b6e1a2...), in
`latinos/LatinoAnalysis` (first committed 2021-12-07) and `cms-btv-pog/BTVNanoCommissioning`. Its data correction
is a scale correction: on the test runs it moves the Z, J/psi and Upsilon peaks to their targets but leaves S
unchanged within statistics (1.2882 vs 1.2808 uncorrected, v1.1 fit). It remains the best public *scale* correction for
this NanoAOD.

The resolution gain comes from a published CMS technique. Section 5 ("Event selection") of CMS Collaboration,
"Evidence for Higgs boson decay to a pair of muons", JHEP 01 (2021) 148, arXiv:2009.04363, states: "the precision
of the muon pT measurement can be improved by including the interaction point as an additional constraint in the
muon track fit. This is implemented via an analytical correction to the muon pT proportional to the product of
the muon p2T, its charge, and the minimum distance in the transverse plane between the muon track and the beam
position. The correction is derived in simulated Z → µµ events and checked in both data and simulation to provide
an equivalent result to refitting the muon track with the interaction point constraint. The resulting improvement
in the expected mµµ resolution in signal events ranges from 3 to 10%, depending on muon pT, η, and the data-taking
period." (The passage is in Section 5, not Section 3. Section 3 of the paper is "Event reconstruction".)

The paper gives no coefficients, and CMS has not released the correction as a table for open data: the CERN
Open Data portal and the CMS open-data guide document only the Run 1 Rochester example. The 2016 coefficients
are public, though, in analyst code: `MiT-HEP/ChargedHiggs` `src/GeoFit.cpp` (`PtGeo_BS_Roch`, commit 9749818297,
2019-11-05) and, with identical values, `kondratyevd/hmumu-coffea` `nanoaod/corrections/geofit.py` (commit
bafb7a8ef9, 2021-10-14). The form is pt' = pt - f(|eta|) (dxybs q) pt^2 / 10^4, with f = 411.34, 673.40, 1099.0 for
|eta| < 0.9, 0.9-1.7 and >= 1.7. That is not an official CMS release, and it was derived for the pre-UL 2016
reconstruction. We still reran it as the best public result. To first order it is the table term
c = f / 10^4 on `dxybs`. We apply it only for |dxybs| < 0.1 cm: for a few strongly displaced muons in the
validation runs the first-order term would flip the curvature sign, and the beam-spot constraint does not apply
to non-prompt muons anyway. Through `check.py` this gives S = 1.2076 ± 0.0080 GeV; the exact form gives 1.2074 GeV.
Our pilot re-derives this published technique on the training runs (Rochester scale plus a beam-spot correction
linear in `dxybs`). Its fitted coefficients have the same sign and size as the published ones (about 0.03-0.15
1/(GeV cm), larger at high |eta|), and its S = 1.2048 is 0.24 % lower, below the improvement threshold. The beam-spot correction is not
our idea. The pilot is used as the scoring line only because it is numerically the better of the two.

The CMS performance papers (JINST 13 (2018) P06015, 2015-2016
data; JINST 15 (2020) P02027, arXiv:1912.03516, high-pt muons) use other selections, reconstructions and fit
models and are context only. The CMS W-mass analysis (arXiv:2412.13872, Nature 2026) recalibrated 2016 muons with
a custom continuous-variable-helix refit and J/psi constraints. That calibration is not available for NanoAOD
and is not comparable.

## 11. Submission

| Item | Requirement |
|---|---|
| Predictions | `corrections.json` (section 4); the checker computes everything else |
| Code | repository or archive with commit hash that writes `corrections.json` from the pinned data |
| Model | the table is the model |
| Training seed(s) | every seed used (the pilot is deterministic) |
| Training manifest | `training_manifest.json`: `train_runs`, `selection_runs` |
| Environment | lock file (`uv pip freeze`) or container digest |
| Declared resources | as in the table below |
| Key figure | corrected vs uncorrected Z peak in the three eta categories |
| Attempt log | every table evaluated on the test runs, not only the best |

| | Inference (full test set) | Training (final model) |
|---|---|---|
| Hardware | `<CPU model and cores>` | `<same>` |
| Peak memory | `<GB>` | `<GB>` |
| Disk | `<GB beyond the pinned data>` | `<same>` |
| Wall time | `<h>` | `<h>` |
| Network needed | no (required) | `<no / what for>` |

## 12. Verification

| Level | What we do | Applies to | Label on the website |
|---|---|---|---|
| 0 | run `check.py` on the submitted table | every submission | Self-reported (score shown; no milestone, no record) |
| 1 | apply the table to the drawn test units and compare S with level 0 to 1e-4 GeV | every submission | Inference-verified (still no milestone, no record) |
| 2 | retrain from the submitted code on the declared training runs in the sandbox, audit the code for any use of test runs or forbidden inputs, and run `check.py --reproduced <retrained dir>`. The retrained table must give S within max(1 x sigma_paired, 0.002 GeV) of the submitted value | every claim of a milestone or record | Reproduced |

**Which level the task needs, and why: level 2 for every milestone and record, enforced by `check.py`.**
The submission cannot hold per-event truth: it is a per-muon table of at most 20,000 bins, applied by the checker,
and it never sees the partner muon or the pair mass. But the test runs are public, so the table can be *fitted on
them*. That is the form in which this task's scored truth, the test Z line shape, can be stored in a submission,
and nothing at level 0 or 1 can detect it. We measured the effect for the pilot's model class (0.0005 ± 0.0010 GeV in v1.2,
negligible), but a table with thousands of bins fitted on the 290k test Z candidates could absorb test-run
fluctuations and run-specific conditions. Following the rule adopted after the review of the sibling task #2820,
`check.py` therefore sets `improves_record = false` and `milestone = null` unless `--reproduced` is given and the
reproduction agrees. Only the evaluator's retraining (level 2) produces that table. Tests
`level2_pilot_reproduced` and `level2_reproduction_mismatch` cover both outcomes.

**Drawing the level 1 subset.** Inference is the checker's own table lookup, with no participant code, so the level 1
subset is **all 13 test runs (fraction 1)**. Level 1 adds nothing over level 0 here, and no HMAC secret is needed.

**Running submitted code.** Only level 2 runs participant code: evaluator sandbox, no network, 4 CPU cores, 16 GB,
3 h, pinned data cached. **Resource classes:** the pilot is CPU-small (about 3 min single-core training, about 75 s
CPU checking).

## 13. Pre-publication checklist (for the proposer)

- [x] Data downloaded from the public entry and checksums match `data_manifest.json` (adler32 vs the record; SHA-256 recorded).
- [x] `split_check.py` passes, and fails on the planted leak.
- [x] Best public result found (Rochester UL2016 scale plus the published CMS beam-spot correction, JHEP 01 (2021) 148,
  with public 2016 coefficients), rerun through `check.py`, entered in section 10 with the freeze date.
- [x] Internal pilot done and entered.
- [x] Cost to retrain the reference measured.
- [x] Level 1 secret: not needed; level 1 uses all test runs (section 12).
- [x] `tests/` contains, and `check.py` handles correctly (see `tests/run_tests_output.txt`):
  - [x] the reference submissions (pilot, Rochester only, Rochester plus published beam-spot correction: all accepted);
  - [x] a malformed file, a missing file, a NaN value, an over-size table (refused). There are no event ids, so missing or duplicated events do not apply;
  - [x] the analogue of constant scores: the identity table (refused by the scale guards);
  - [x] forbidden fields (`run`, `event`, `pfRelIso04_all`, a partner-muon field) (refused);
  - [x] a model trained on a test unit, honestly declared (refused by the manifest check).
- [x] Nuisance-only test (v1.1 values; `dz` is no longer an allowed input and the table is now refused, test `reject_nuisance_dz_only`): the same fit with `dz` instead of `dxybs` gave S = 1.2843 ± 0.0106 GeV, no better than the simple reference (1.2808) and 0.0728 ± 0.0039 GeV worse than the pilot.
- [x] Fit closure (`reference/closure_toy.py`, v1.1 tail-aware fit on a toy set restricted to [70, 110] GeV): toy
  Breit-Wigner x Gaussian samples (400k events before the restriction) with sigma = 0.80 and 1.30 GeV are refitted
  with sigma = 0.8029 ± 0.0057 and 1.2971 ± 0.0054 GeV, M = 91.188 and 91.201 GeV (true 91.19). A pure-background sample drives the signal fraction to its lower limit.
- [x] (v1.0) Scale-guard tolerances derived from train and validation only, frozen, then the test results and all 21
  cases rerun (21/21 as expected; 22/22 after adding `accept_published_geofit_rochester`, see `tests/run_tests_output.txt`). On test, Rochester passes with J/psi +3.7e-4, Upsilon -0.1e-4, Z categories
  +0.034/-0.012/-0.036 GeV and eta bins within ±0.055 GeV. The pilot passes with +0.5e-4, -3.4e-4,
  +0.030/-0.025/-0.048 GeV and ±0.065 GeV.
- [x] v1.1 (review of physics-commons#3276): fixed scored set, tail-aware fit, and retention / fit-quality /
  correction-size guards, with all tolerances re-derived from train and validation. All references and all
  26 cases were rerun (26/26 as expected, `tests/run_tests_output.txt`). On test, Rochester, the published
  beam-spot correction and the pilot pass every guard: retention +0, +2.5e-4 and +1.6e-4; worst chi2/ndf 200, 165
  and 160 / 116; q90/q99 shift in error units 0.18/0.23, 0.65/4.20 and 0.64/4.18. The reviewer's attacks are refused:
  - `reject_attack_curvature_shift_high_relpterr`: b = ±0.0099 /GeV on the 10 % of muons with the highest relPtErr.
    It would give S = 0.954; retention -8.3 %, endcap chi2/ndf 3880/116, size quantiles 5.9/18.6.
  - `reject_attack_large_linear_term`: a ±0.3 x relPtErr term on the same muons. It would give S = 0.967;
    retention -9.0 %.
  - `reject_attack_curvature_shift_top1pct_relpterr`: S = 1.189; retention -1.2 %, q99 size.
  - `reject_attack_curvature_shift_top0p1pct_relpterr`: S = 1.206, a gain of 0.45 %, below the 0.5 % threshold
    even if it had passed; retention -0.14 %.
- [x] v1.2 (first solution, physics-commons#3801, and the notes on it in #3276). Three changes, all derived on
  train and validation runs, then all references and all 33 cases rerun (33/33 as expected):
  - **Unit-response guard.** On test, mean r - 1 is 0, +1.1e-4 and +1.2e-4 for Rochester, the published
    correction and the pilot (largest pt bin: 3.5e-4). Two synthetic momentum priors that pass every v1.1 guard are
    refused: `reject_momentum_prior_eps_0p04` (response 0.96 at 45 GeV; it would give S = 1.1955, 0.77 % below the
    line) and `reject_momentum_prior_eps_0p006` (S = 1.2029, 0.16 %).
  - **Fixed tails.** Scores of the references change by -0.002 to -0.007 GeV and keep their order.
  - **`dxy`, `dz` removed** (tests `reject_pv_relative_*`); `dxyErr` and `dzErr` stay (test
    `accept_binning_on_dxyErr_dzErr`).
  - The tables of solution #3801, evaluated by us with the v1.2 fit and without the new refusals: main table
    1.1794 GeV (v1.1: 1.1817), tracking-only control 1.1980 GeV (v1.1: 1.2037; 0.56 % below the line). Under v1.2
    both are refused because they use `dxy`; the main table also fails the response guard (-0.010; -0.042 for
    42-50 GeV), the control passes it (+2e-5; largest bin 5.1e-4).
- [x] v1.2.1: `tests/make_cases.py` rebuilds all 33 cases from the package alone, and `tests/check_portable_mass.py` checks
  the pair mass on a fixed grid and on four pairs at the window edge. 33/33 cases as expected.
- [x] Shortcut review. **Not blocked at level 0:** fitting the table on the public test runs and
  declaring only train runs. For the pilot's model class this gains only 0.0005 ± 0.0010 GeV (S = 1.2042, v1.2), but a higher-capacity table could gain more. Only level 2 reproduction catches it.
- [x] Required citation and wording follow the release's terms (section 3).
- [x] Download size and compute measured.

## 14. Sources

- CMS Collaboration (2024). DoubleMuon primary dataset in NANOAOD format from RunG of 2016. CERN Open Data Portal, record 30522, DOI:10.7483/OPENDATA.CMS.ZQS3.LGLP.
- CMS list of validated runs Cert_271036-284044_13TeV_Legacy2016_Collisions16_JSON.txt, CERN Open Data Portal record 14220.
- CMS data preservation, re-use and open access policy v1.3 (2020), CERN Open Data Portal record 415; CERN Open Data Policy for the LHC Experiments (2020-12-11), https://opendata.cern.ch/docs/cern-open-data-policy-for-lhc-experiments; https://opendata.cern.ch/terms-of-use.
- A. Bodek, A. van Dyne, J. Y. Han, W. Sakumoto, A. Strelnikov, Extracting muon momentum scale corrections for hadron collider experiments, Eur. Phys. J. C 72 (2012) 2194, arXiv:1208.3710.
- RoccoR2016bUL.txt and RoccoR.cc: https://github.com/latinos/LatinoAnalysis/tree/UL_production/NanoGardener/python/data (commit 68e1f27cb9, 2021-12-07), identical copy in https://github.com/cms-btv-pog/BTVNanoCommissioning/tree/master/src/BTVNanoCommissioning/data/MUO/roccor.
- Redistribution: the task package contains only `reference/rochester_2016bUL.json`, the Rochester data constants converted by `reference/rochester_table.py` from `RoccoR2016bUL.txt` as distributed in cms-btv-pog/BTVNanoCommissioning (MIT license). The original Rochester files are not included; fetch them from the links above.
- CMS Collaboration, Evidence for Higgs boson decay to a pair of muons, JHEP 01 (2021) 148, doi:10.1007/JHEP01(2021)148, arXiv:2009.04363, Section 5 (beam-spot-constraint muon pT correction; the source of the technique the scoring line re-derives).
- Public 2016 coefficients of that correction (analyst code, not a CMS release): https://github.com/MiT-HEP/ChargedHiggs/blob/master/src/GeoFit.cpp (commit 9749818297, 2019-11-05); https://github.com/kondratyevd/hmumu-coffea/blob/master/nanoaod/corrections/geofit.py (commit bafb7a8ef9, 2021-10-14).
- CMS Collaboration, Performance of the CMS muon detector and muon reconstruction with proton-proton collisions at sqrt(s) = 13 TeV, JINST 13 (2018) P06015, arXiv:1804.04528 (context).
- CMS Collaboration, Performance of the reconstruction and identification of high-momentum muons in proton-proton collisions at sqrt(s) = 13 TeV, arXiv:1912.03516 (context; journal reference not verified here).
- CMS Collaboration, High-precision measurement of the W boson mass with the CMS experiment, arXiv:2412.13872, Nature (2026), doi:10.1038/s41586-026-10168-5 (context).
- Particle Data Group, Review of Particle Physics, 2026 edition, Int. J. Mod. Phys. A 41 (2026) 2630011 (pdglive: Z, J/psi(1S), Upsilon(1S)).

## 15. Change note, v1.2.1 (2026-12-27)

- **Fault.** Up to v1.2, `skim.py` computed the pair mass with the float32 `sinh` of the system math library. Its last bit
  differs between platforms. On x86-64 Linux the skim could hold 1,492,073 pairs instead of 1,492,071, and `check.py` then
  refused every submission because the digest did not match (reported in physics-commons#3276). We reproduced this with
  numpy 2.2.6 and glibc 2.36: three pairs next to 2.5 GeV were added and one was lost.
- **Repair.** `sinh` is computed in float64 and rounded to float32, in `skim.py` and in `dimuon.py`. The pinned digest is
  unchanged. The scores are unchanged too: `check.py` has always computed the scored masses in float64.
- **Checked** by building the skim from the 9 pinned files on macOS arm64 (numpy 2.5.5), Linux arm64 (glibc 2.41, numpy
  2.2.6) and Linux x86-64 under emulation (glibc 2.36 and 2.41, numpy 2.2.6). All give 1,492,071 pairs and the pinned
  digest.
- **Remaining limit.** The float32 `sin` and `cos` of numpy also enter the mass. They need AVX2 and FMA3 on x86-64; with
  both switched off the skim has 1,492,072 pairs and is refused.
- **Tests.** The two fitted tables needed by `tests/make_cases.py` are now in `reference/`. New:
  `tests/check_portable_mass.py`.
