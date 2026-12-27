# l1-fpga-trigger: more signal acceptance from a 50 ns Level-1 trigger on real CMS data

Version 1.0.1, 2026-12-27. The exact scoring is in `SCORING.md`; if the two texts differ, `SCORING.md` holds.
**Measured in hardware:** the official build of the example network with Vivado 2025.1 on `xcu250-figd2104-2-e` meets all limits, and the example is at L2 (section 13). References R1 to R3 have no values and are not used (section 10).

## 1. Summary

| Field | Value |
|---|---|
| Task id | `l1-fpga-trigger` (the folder has the older name `l1-fpga-anomaly`) |
| Title | One extra CMS Level-1 trigger algorithm in 50 ns FPGA firmware: total acceptance of named signals at a fixed added rate |
| Field | collider physics, real-time event selection (trigger) |
| Kind | `triggering` |
| Data origin | `experimental` (CMS zero-bias collisions, 2025) and `released simulation` (CMS signal and zero-bias simulation) |
| Proposer(s) | Yue Ma &#124; Halıcıoğlu Data Science Institute, University of California San Diego &#124; &#124; yuema137 &#124; proposer |
| Version | 1.0.1, 2026-12-27 |

**Words used.** *Zero bias*: events taken at random, i.e. the background. *Level-1 algorithm* (column folder `seeds`): one yes/no rule of the existing
trigger; the *menu* is all of them. *Prescale n*: only every n-th accept is kept. *Mask*: switches an algorithm off. *Et*: energy transverse to
the beam; *eta*, *phi*: the two angles. *HT*, *ET*: scalar sums over jets and over the whole detector. *MHT*, *MET*: the matching vector
sums; *FHT*, *FET*: the same including the forward region. *Pileup*, `nPV_True`: number of simultaneous proton collisions. *SUEP*: many very
soft particles. *EBOPs*: estimated bit operations of a quantised network. *Out-of-context*: the module is placed and routed alone. "Seed"
alone always means a random seed.

## 2. Statement

The first trigger level of CMS sees up to 40 million bunch crossings per second and keeps about 110 thousand. What it
rejects is lost. The task: design one additional trigger algorithm that reads the objects reconstructed at Level-1 and
returns a score within 50 ns on a fixed FPGA. It may add only a fixed rate of events that the existing algorithms
do not keep. It is scored on the total acceptance, existing algorithms OR the new one, of benchmark signals.

**In formulas.** Let V = 1 if an existing algorithm keeps an event, and s the 16-bit score of the new one. The threshold t is the smallest integer for which at most floor(α N_b) of the N_b background events have s > t and V = 0, with α = 1/10000.
The total acceptance of a signal is A = (number of its N_s events with V = 1 or s > t) / N_s, and its added acceptance is ΔA = A − (share with V = 1). **Find a circuit s inside the limits of section 9 that makes A / A_ref as large as possible
for the eight signals of section 7**, where A_ref is the total acceptance of the best reference of section 10 for the same signal. The target is a gain of 30 % in at least four of five signal families (section 11; W→τ→3μ does not count for this target), once with recorded and once with simulated background.

Any training is allowed: supervised, unsupervised or mixed. The signals are public and named, and tuning on them is
allowed. A result says how much acceptance is gained **for these signals**. It is not evidence of sensitivity to
unknown physics.

**This differs from the purpose that the authors of the data name.** They describe the simulated signals as "intended for downstream evaluation rather than for model selection or validation", because "a model selected on simulations inherits their assumptions, which is the very bias anomaly detection is meant to remove"
(description of the Zenodo record). This task asks another question: how much can a trigger gain for signals that are named in advance? So it allows training on them and choosing models with them. Its results do not measure anomaly detection.

**Why it matters.** At a fixed added rate, a total acceptance higher by a factor g gives g times as many recorded signal
events, as g times the luminosity would. This holds before offline selection, which may remove part of the gain. CMS
already runs two learned Level-1 triggers, AXOL1TL and CICADA. In 2024 they recorded almost 740 million events that no
other Level-1 algorithm selected (arXiv:2612.22273).

**Relation to PC-90365.** That task scores software anomaly models on the ADC2021 Delphes simulation. This one uses
recorded collisions, counts only what the released conventional menu misses, and scores routed firmware.

## 3. Anti-reward-hacking rules

**Intent: a real gain in trigger acceptance.** The following are forbidden. A violation voids the result.

| Forbidden | Why |
|---|---|
| Using simulation fingerprints, or any feature or training term that separates simulated from recorded events | signals are simulated and the real background is recorded, so "looks simulated" scores as signal and is worth nothing at CMS |
| Supervised training of simulated signal against **recorded** background | it teaches exactly that difference. Contrast simulated signal with simulated zero bias only |
| Training or tuning on test events | the reported number would no longer measure new events |
| Storing test answers, event lists or lookup tables of test events in code or weights | same |
| A table or a special treatment of choice events that moves the declared seed | the rule for the hardware seed would mean nothing |
| Hiding logic or preprocessing outside the counted firmware, or a faster clock | the 50 ns and the resources would be false |
| Dropping, relabelling or specially treating saturated events outside the firmware | a real trigger must decide on them |
| Presenting public weights or scores as one's own | public material may be used, but must be declared |
| A score that depends on other events, for example on the rest of the batch given to `predict.py` | a trigger decides on one crossing alone |
| Choosing a model, a seed or a setting by its test result; many tries on the test part | the best of many tries is partly luck. Choose on validation; `test_evaluations` counts every try and is shown next to every result. The hardware seed follows from a rule; do not change the list of seeds to move it |
| Hiding trained seeds, or passing copies of one model off as different seeds | three seeds must show that the result is not luck. `models_trained` counts all; copies count once |
| Different behaviour in simulation and in synthesis | the scores would not be those of the circuit |

**General clause.** Any gain that comes from an artefact of the data, the scorer or the simulation, and not from the
physics, is void even if it is not listed here. Report such artefacts when you find them; that is a useful contribution.

**Signed statement (required, at most one page).** Copy `statement_template.md`, keep its headings and replace every marked place: method, hardware seed, what was tried, artefact
checks and their results, public material, evaluations of the test part, signature. The checker refuses an unchanged or blank statement.

## 4. Data

| Field | Value |
|---|---|
| Source | Zenodo, CMS Collaboration, "Trigger Anomaly Detection for New Physics at the Large Hadron Collider" |
| Record and version | DOI 10.5281/zenodo.21787779, published 2026-08-04 |
| Files, SHA-256 | `train.tar` `d34fe2ff1116fa880a3e4d247c529515a1f36d84cbcae4481488386f48f850fe`; `valid.tar` `4f06176dd17eb4f901b95a4d9fc2c89698f053dae12fafa7b3cf99ceb4fb188e`; `test.tar` `661f6696eef655cba4945f9a8cc96cbf42543e3e75d441f68e140614438ffe5f` (all three confirmed after download) |
| Size to download | 4.42 GB |
| License | CC0-1.0; citation by DOI requested as a courtesy |
| How results may be described | "obtained using data released by the CMS Collaboration (DOI 10.5281/zenodo.21787779)"; never as a CMS result |
| Download command | `curl -L -O https://zenodo.org/api/records/21787779/files/<file>/content` |
| Reference reader | https://github.com/bb511/adl1t_datamaker (MIT); data produced at commit `16dcaac` |

| Part | train | valid | test |
|---|---|---|---|
| Zero bias, runs 396102 and 398183 (recorded) | 12,532,586 | 4,177,520 | 4,177,530 |
| `SingleNeutrino_E-10-gun` (simulated zero bias) | - | 1,200,002 | 799,998 |
| 20 signals (simulated) | - | 7,806,945 | 5,205,986 |

## 5. Inputs and outputs

**Allowed inputs:** 150 integers per event, 1,284 bits: Et, eta, phi of up to 12 jets, 12 e/gammas and 12 taus; Et, eta, phi and quality of up to 8 muons; `ET.Et`, `HT.Et`;
Et and phi of `MET`, `MHT`, `FET`, `FHT`. Columns, bits and order: `SCORING.md`, section 2.

**Canonical form.** The phi of a sum is set to 0 when its Et is 0, and every field of an empty slot to 0. In the release an empty `MHT` or `FHT` has phi 111 in
recorded data and 0 in simulation. This is a storage convention and not physics. The firmware receives the released codes and does this
clean-up itself; its score must be the same for both forms.

**Saturation.** All events are kept, and saturated codes (Et 511, jet Et 2047, sums 4095) are passed on unchanged. Any treatment of them is part of the circuit.

| Forbidden input | Why |
|---|---|
| `tauIso`, `egIso` | `tauIso` is set for 93 % of taus in data and 34 % in simulated zero bias; `egIso` is excluded with it as a precaution |
| `jetRawEt` | zero in recorded data, filled in simulation |
| all of `event_info`, all of `seeds` | identify the sample; `seeds` is used by the checker |
| every other field | closed list |

**What remains.** With these inputs in canonical form, a small tree model still separates recorded from simulated zero bias with AUC 0.99 (all 12 slots: 0.994 in our
run with 2.4 M training events, 0.987 in an independent repetition). It uses mainly `ET.Et` and the soft e/gamma and tau objects. Muons, jets, HT and MHT alone give 0.69. No
further storage code was found in a column-by-column comparison; the differences are in the distributions. This is why section 11 requires every gain with
both backgrounds.

**Output.** One unsigned 16-bit integer score per event, from the firmware and from a software model with the same integer arithmetic. Any design route is allowed (hls4ml,
Alkaid or da4ml, HLS, hand-written RTL).

## 6. Split

| Use | Events |
|---|---|
| Fit | zero-bias `train`; rows with index mod 5 = 0 to 3 of `valid` for `SingleNeutrino` and every signal (the release has no simulated `train`) |
| Choose models, set working points | zero-bias `valid`; rows with index mod 5 = 4 of the simulated `valid` samples |
| Final reported result | `test` |

The test data and labels are public. Use the fit part to fit, validation to choose, and test only for the final reported
result; report how many times test was evaluated.

Recorded zero bias may be used for unsupervised terms (for example a density or reconstruction loss), for scaling
constants and for thresholds. It may not be the background class of a classifier (section 3).

`split_check.py` on the full data: no recorded crossing occurs twice among all 20,887,636, and no simulated test row of a scored sample occurs in `valid`.

## 7. Signals

"Menu" is V, the OR of **all** Level-1 algorithm columns released for the sample: 178 in recorded data, 158 in simulation. It equals the released `L1bit` in every event of
the prepared samples. They are final decisions of algorithms with prescale 1. Columns that exist only in data count for recorded events, and those that exist only
in simulation for simulated events. The two lists share 145 algorithms; most of the others are versions of one algorithm with different cuts, usually looser in simulation,
so the menu acceptance of a signal is if anything too high. AXOL1TL and CICADA are not in the release: V is the menu without them, and part of a gain may already be recorded by them. V
accepts 0.387 % of recorded and 0.431 % of simulated zero bias.

A gain of 30 % is impossible by definition for a signal the menu already keeps at more than 77 %. **Counted signals** are those with menu acceptance below 70 %; there are eight, in
six families. Total acceptance on `test` in %, α = 1e-4, recorded / simulated background:

| Family | Signal | Menu alone | Best simple reference (R0) | Best reference (R0, R4) | Needed for L4, recorded |
|---|---|---|---|---|---|
| T: H→ττ | `GluGluHto2Tau_Par-MH-125` | 40.09 | 40.65 / 40.46 | 41.45 / 40.89 | 53.9 |
| | `VBFHto2Tau_Par-MH-125` | 65.59 | 66.39 / 66.04 | 68.96 / 67.81 | 89.6 |
| Q: VBF H→bb, cc | `VBFHto2B_Par-MH-125` | 52.86 | 54.32 / 53.67 | 56.87 / 55.44 | 73.9 |
| | `VBFHTo2C_Par-MH-125` | 53.04 | 54.82 / 54.02 | 57.81 / 56.15 | 75.2 |
| B: light bbH→bb | `SUSYGluGluToBBHToBB_Par-M-120` | 14.96 | 15.35 / 15.17 | 15.65 / 15.34 | 20.3 |
| M: W→τ→3μ | `WtoTauto3Mu` | 55.03 | 55.72 / 55.89 | 56.58 / 56.30 | not counted for L4 |
| S: SUEP | `ggH-suep-decay` | 0.49 | 0.51 / 0.51 | 0.51 / 0.51 | 1.51 (+1 point) |
| J: dark-shower jets | `smj-case-A` | 49.96 | 50.31 / 50.23 | 50.46 / 50.28 | 65.6 |

In families T and Q the product of the two ratios counts, so one member may be lower if the other is higher.

**Family M does not count for L4.** Even a trigger that keeps every `test` event with at least one Level-1 muon would reach only 1.284 times (recorded) and 1.290 times (simulated background) the best reference, below 1.30, and it would add about 18 % of all recorded zero-bias events where 0.01 % is allowed. It counts for L1 to L3 and its ratio is always reported. (A trigger could in principle also find the 27 % of the events that the menu misses and that have no Level-1 muon, so this is a practical limit and not a proof. The example network keeps 6 of these 10,951 events.)

**Reported, not counted** (menu acceptance): bbH M-1200 75.3 %, bbH M-350 79.7 %, bbH M-600 88.9 %, H→γγ M-90 79.7 %, H→γγ M-125 88.2 %, HH 87.1 %, HHH→6b 95.5 %, HHH→4b2τ 96.4 %, ttH→bb 96.7 %, ttH→cc 96.9 %, ggH→bb 99.6 %. Total acceptance can never fall below the menu, so they need no guard. `haa-4b-ma15` is
excluded: its events are overlaid with zero-bias events of the test part.

## 8. Metrics

Definitions: `SCORING.md`, sections 4 to 6. N_b and N_s count all events. The allowed new-rate fraction α is 1e-4 (primary), 2.5e-5 and 3e-4 (reported).

| Group | Quantity |
|---|---|
| **A. Physics** | **total acceptance A** = fraction of signal events with V = 1 or score above the threshold (primary); added acceptance ΔA = A − menu; both also with the threshold from simulated background; new rate (false positives; at 40 MHz at most 1, 4 and 12 kHz for the three α); total rate of the new algorithm; false negatives 1 − A; AUC |
| **B. Model and quantisation** | ΔA of the firmware over ΔA of the float model; stored constants; total bits of non-zero constants, tables included; EBOPs where the tool gives them |
| **C. Stability, with limit** | rate transfer (threshold from `valid`, new rate on `test`, over α): 0.8 to 1.25; run ratio (new rate in 398183 over 396102): 0.67 to 1.5; both for **every seed on its own** |
| **C. Stability, reported** | threshold from each run and rate in each run (four numbers); `SingleNeutrino` rate over α; pileup classes; leave one family out (a diagnostic of how specific the training is) |
| **D. Hardware** | section 9 |

Groups B and "leave one family out" are reported by the submitter; the checker does not compute them.

**Thresholds do not carry over.** The threshold set on one run and used on the other changed the new rate by 7.5 times for `ET.Et`, 1.7 times for the sum of object Et and up to 1.27 times for
HT; for the three seeds of the example network the four numbers were 0.87 to 1.10. Both runs have the same mean pileup (64), so pileup does not explain it. A working point from this data
must be recalibrated for every run.

**Uncertainty.** Grouped jackknife with 20 groups, in exact arithmetic. Each replicate leaves out the same group in the background and in all signals, for the submission and for the reference,
so their common threshold error is treated correctly. On our example its error was 1.06 (recorded) and 1.08 (simulated) times that of a bootstrap with 600 replicas (median over 16 ratios; range 0.76 to 1.43).

**What can be measured.** At α = 1e-4, 417 recorded events pass (5 % counting error) and 79 simulated ones (11 %). The bootstrap error on A / A_ref was 0.08 to 0.4 % with recorded and 0.09 to 0.55 % with
simulated background, and 0.6 to 1.5 % for SUEP. Gains of 10 % are measurable with both. At α = 2.5e-5 only 19 simulated events pass, so that point is not used for levels.

## 9. Hardware limits

Device `xcu250-figd2104-2-e` (Alveo U250), Vivado 2025.1, clock 5.000 ns (200 MHz), out-of-context synthesis, place and route with `hardware/build.tcl`. All limits are pass or fail.
**No credit is given for being faster than 50 ns or smaller than the budget.**

**Why this device.** With Vivado 2025.1, Alveo parts need no licence (AMD UG973, table "Architecture Support"), so everybody can build and check a result. This holds for 2025.1, the fixed version; from 2026.1 on, every edition needs a licence.
The boards of the future CMS Level-1 trigger carry another chip, the Virtex UltraScale+ VU13P (PoS(EPS-HEP2023)534), and published trigger networks were routed on it. Vivado reports the same numbers of LUTs, flip-flops, DSPs, memories and SLRs for `xcu250-figd2104-2-e` and `xcvu13p-flga2577-2-e`,
and both have speed grade -2. We found no statement of AMD that the two are the same silicon, and did not compare timing between them. A result here is therefore a result for the U250.

| Quantity | Limit |
|---|---|
| Latency: clock edges after the one that loads the input register, up to and including the one that loads the output register | ≤ 10, i.e. 50 ns |
| Initiation interval | ≤ 5 cycles (25 ns, one crossing) |
| Setup, hold and pulse-width slack after routing | ≥ 0 |
| LUT, FF, DSP, BRAM (18 kb units) | ≤ 20,000, 20,000, 64, 32 |
| UltraRAM, latches | 0 |

- **Free:** transporting the trigger objects (padding empty slots with 0, packing the 1,284-bit word, which arrives in one cycle), the comparison of the score with the threshold, and the OR with the menu.
- **Counted:** everything else, including the clean-up of the canonical form, saturation, scaling and object selection, and the boundary registers.
- **Retiming** is allowed inside the submitted module and forbidden across the input and output registers, which belong to the fixed top module and are marked `DONT_TOUCH`.
- One clock. No clock generator, latch, falling-edge or multi-cycle path. No state is kept between events. LUTRAM counts as LUT.
- **Evidence for one declared seed.** The participant does not choose it: it is the seed with the best mean signal acceptance on the choice part, by the exact rule of `SCORING.md`, section 7 (`check.py --choice` names it before any test score exists). If this seed misses timing, improve the design; do not switch seed. All seeds must have the same architecture, bit
  widths and top-level hardware configuration and differ only in trained constants. The declared seed must meet every condition of a level on its own, at L1 and L2 also besides the mean. The declared seed is routed, and simulated on all test events; the scores of all seeds come from the integer model
  that this simulation confirms bit for bit. No evidence for the declared seed means no level. `SCORING.md`, section 7, lists what the
  checker verifies and what it only records.
- **Same circuit in simulation and synthesis.** The sources follow a few text rules (no `` `ifdef ``, no `translate_off`, no `$display`, and so on; `python -I hardware/parse_reports.py --core CORE_DIR` checks them). HLS tools often write such lines.
  `python -I hardware/clean_rtl.py` removes them without changing the logic; simulate, build and submit the cleaned copy. The RTL must agree in two simulators, Verilator and Icarus. For a verified result the evaluator draws 5,000 events at random after the submission, many of them near and above the thresholds, and simulates
  the RTL and the netlist after routing with them. Verilog and SystemVerilog only; convert VHDL first. `SCORING.md`, section 7.
- No timing exceptions, and no unconstrained paths inside the module.
- The module is built alone and its clock source is not placed, so the slack does not include a full estimate of the clock skew (Vivado says so in warning Timing 38-242). It is the same for every submission.
- Always reported: latency, initiation interval, slack, F_max, all resources, quantised size.

50 ns is the latency of the deployed AXOL1TL. The resource budget is our choice: AXOL1TL uses 18,961 LUTs on Virtex-7, and
a 3-bit student (15,720 LUTs) and a symbolic student (14,049 LUTs, 54 DSPs, 13 BRAMs) have been routed on the VU13P, a device of the same family with the same published numbers of LUTs, flip-flops, DSPs, UltraRAMs and SLRs.

There is no ranked "cheapest hardware" track: a chain of small tolerated losses lets the physics drift down. A Pareto
plot of ΔA against LUT is shown for information.

## 10. References

The reference of each signal is the best one for that signal, so a submission with one score competes with several specialised ones.

| Reference | Method | Status |
|---|---|---|
| R0 | three single variables: `HT.Et`, leading e/gamma Et, second muon Et | measured in software; used for L1 and L2 to L4 |
| R1 | encoder of the AXOL1TL type, 56-28-15-8, score Σ μ_i², trained on zero bias; the deployed kind of algorithm | not measured, not used |
| R2 | small quantised autoencoder on object Et (architecture of the public `signal_hunters` entry), retrained | not measured, not used |
| R3 | normalising flow distilled into 3-bit and 8-bit students (arXiv:2609.15295), retrained | not measured, not used |
| R4 | `example_network`: integer network 46-32-16-1 with 8-bit weights, 8 counted signals against `SingleNeutrino` | measured in software; the same network with the weights of seed 3 is routed with the official version (section 13); used for L2 to L4 |

A reference counts only if it meets the stability limits of section 8C. `ET.Et` (run ratio 15.3) and the sum of all object Et (1.67) do not: their rate follows the beam and
detector conditions of the run. They are not references. R1 to R3 are listed because a reader will ask for them. No level depends on them, and a submission need not reproduce them. Adding one later can raise the lines of L2 to L4 and would be a new version.

R4 was trained with three seeds, each in one to three minutes. Seed 2 was taken as reference because it was best on the choice part with simulated background; test was evaluated afterwards, once per seed. (The rule for the declared seed uses the recorded threshold and gives seed 3.)

Total acceptance in % at α = 1e-4 (recorded / simulated background):

| Signal | HT | leading e/γ | second μ | R4 |
|---|---|---|---|---|
| ggH→ττ | 40.65 / 40.38 | 40.55 / 40.46 | 40.16 / 40.17 | 41.45 / 40.89 |
| VBF H→ττ | 66.39 / 66.04 | 65.94 / 65.88 | 65.62 / 65.62 | 68.96 / 67.81 |
| VBF H→bb | 54.32 / 53.67 | 53.16 / 53.10 | 52.91 / 52.92 | 56.87 / 55.44 |
| VBF H→cc | 54.82 / 54.02 | 53.34 / 53.28 | 53.06 / 53.07 | 57.81 / 56.15 |
| bbH M-120 | 15.35 / 15.17 | 15.14 / 15.09 | 15.06 / 15.09 | 15.65 / 15.34 |
| W→τ→3μ | 55.04 / 55.04 | 55.04 / 55.04 | 55.72 / 55.89 | 56.58 / 56.30 |
| SUEP | 0.51 / 0.49 | 0.49 / 0.49 | 0.50 / 0.51 | 0.50 / 0.49 |
| dark-shower jets | 50.02 / 49.99 | 50.31 / 50.23 | 50.03 / 50.04 | 50.46 / 50.28 |
| *run ratio; rate transfer* | 1.33; 1.02 | 0.96; 0.86 | 0.90; 0.86 | 1.11; 1.04 |

Routed firmware on other data (context only): AXOL1TL 50 ns, 18,961 LUT, 424 FF, and CICADA 81.25 ns, 85,005 LUT, 764 DSP,
both on XC7VX690T (2612.22273 Table 1). Distilled student on the VU13P: 3-bit 27.1 ns, 15,720 LUT, 8,160 FF; 8-bit
51.9 ns, 54,740 LUT, latencies quoted at F_max (2609.15295 Table 6). Symbolic student: 9 cycles, 14,049 LUT, 54 DSP
(2611.30896 Table 6). Flow on `xcu250-figd2104-2L-e`, the low-voltage variant: 35 ns, 5,978 LUT, 28 DSP (2508.11594 Table 3).

The public hackathon leaderboard on this data set (mean AUC up to 0.902 on four signals, estimated cost) does not measure
acceptance beyond the menu, so it gives no line here.

## 11. Levels

All at α = 1e-4, with the firmware inside section 9 and the stability limits of section 8C, in at least **four of the six families**; for L4 in at least **four of the five families other than M** (section 7). **Each condition must hold with the recorded and
with the simulated background**; the reference uses the same background.

| Level | Condition for a family | Judged on |
|---|---|---|
| L1 | ΔA ≥ 0.9 × ΔA of the best R0 variable | mean over seeds, and also the declared hardware seed alone |
| L2 | ΔA ≥ 0.9 × ΔA of the best reference | mean over seeds, and also the declared hardware seed alone |
| L3 | A / A_ref ≥ 1.10, i.e. at least 10 % equivalent luminosity, **and** A − A_ref ≥ 1 percentage point for every member | one-sided 95 % lower bound, every seed |
| L4 | A / A_ref ≥ 1.30, i.e. at least 30 % equivalent luminosity, **and** A − A_ref ≥ 1 percentage point for every member | one-sided 95 % lower bound, every seed |

- **Two members:** the geometric mean of the two ratios.
- **Reference:** the best reference of each signal and background is chosen once, from the full test sample, and kept in all jackknife replicates.
- **Seeds:** at least three different ones; nearly identical seeds count as one, also with an explanation. At L3 and L4 every submitted seed must meet the condition; a family in which one seed fails is lost. A method without random training submits one score set and says so (`deterministic`); the evaluator checks this when retraining.
- **Score for ranking:** the smallest ratio over all seeds and both backgrounds, so one weak seed lowers it.
- **Tolerance:** 10 % at L1 and L2, on the *added* acceptance. On the total, an algorithm that never fires would come within a few percent of the reference and would pass.
- **1 point** is a chosen value. It stops a large ratio on a near-zero acceptance from counting. It is stricter than the ratio only where A_ref is below 10 % (L3) or 3.3 % (L4), which is SUEP
  alone. It also means that one member of a family cannot carry the other.
- **Four of six is not a 95 % statement.** The bounds are for one family at a time. If each is wrong in 5 % of cases, four wrong passes of six can occur in at most 7.5 %, and one wrong pass that
  completes three real ones in at most 15 % (L4, four of five: 6.25 % and 10 %). In a simulation with no real gain, 0 of 3,000 trials passed four of six with both backgrounds required, in each of 8 settings. It assumes independent events. Effects of the run or of time,
  and choosing the best of many submissions on the public test part, are not covered (`SCORING.md`, section 5).

**Simple classifiers do not reach L3.** Tree models trained on a single signal, and given the whole rate for it, reached 1.00 to 1.08 times the best reference with recorded and 1.02 to 1.10 with simulated
background. SUEP gave 1.28 (only 0.14 points) and 0.98. Against R0 alone the ratios, without SUEP, were 1.03 to 1.11. L3 needs four families with one shared rate. Whether L3 and L4 can be reached is not known.

**L2 is meant to be reachable by reproduction.** The example network is reference R4 and is public with its weights and training code. Whoever reproduces or retrains it and routes it within section 9 can reach
L2. This is intended: L2 means matching the best simple baseline in real firmware. The example itself is at L2: its declared seed was built with the official version and meets all limits (section 13). We built and checked it ourselves. **It demonstrates the format; it is not a record.**
The rule fixes its declared seed: seed 3, by a margin of 0.000003 over seed 2, which is reference R4 itself. The rule was written after the test numbers of all three seeds were known, but before its own result was computed. With seed 1 declared the example would reach only L1: alone, seed 1 has 0.78 to 0.88 of the reference gain in families B and M, below the limit 0.9. The spread between seeds is of the size of the tolerance.

| Example, on `test` | Seed 1 | Seed 2 | Seed 3 | Limit |
|---|---|---|---|---|
| Rate transfer | 0.984 | 1.039 | 0.948 | 0.8 to 1.25 |
| Run ratio | 0.933 | 1.110 | 1.126 | 0.67 to 1.5 |
| Added acceptance over that of the best reference, seed alone, family B, recorded / simulated | 0.846 / 0.884 | 1 / 1 | 0.977 / 1.026 | 0.9 |
| the same, family M | 0.847 / 0.783 | 1 / 1 | 1.006 / 1.029 | 0.9 |
| Mean acceptance on the choice part, which fixes the declared seed | 0.393156 | 0.393234 | **0.393237** | |
| Physics level if this seed were the declared one | L1 | L2 | L2 | |

## 12. Submission and checks

| Path in the submission | Content | Checked by |
|---|---|---|
| `manifest.json` | method, seeds, declared hardware seed, counts of trainings and test evaluations | `check.py` |
| `statement.md` | signed statement, from `statement_template.md` | `check.py` for form; the evaluator for content |
| `seed<k>/test_*.npy`, `seed<k>/valid_*.npy` | 21 score files for each seed, `uint16`: 11 of test, 10 of valid | `check.py` |
| `seed<k>/model.json` or `model/predict.py` | the **integer model**: weights of the network of `SCORING.md`, section 8, or a program that computes the scores from the 150 inputs | `check.py` recomputes scores with it |
| `seed<k>/hardware/core/` | **RTL** of `l1_core` for the declared seed: `.v`, `.sv`, `.mem`, `.dat` | hashes and text rules by `check.py`; rebuilt by the evaluator |
| `seed<k>/hardware/` | reports, `build.json`, `simulation.json` of the declared seed | `check.py` |
| `training/` | **training code**, float models, scripts that generate the RTL, tool versions, list of files used, metric groups B and "leave one family out" | the evaluator |

**Claimed and verified.** Files can be written by hand or in a wrong order: the scores of the example in random order give 1.03 instead of 0.99507. So `check.py` prints a level only as a `claim`. It becomes the `milestone` after the evaluator
has recomputed all scores from the submitted model (`--rerun all`) and has built the submitted RTL and simulated it and the routed netlist (`--hardware-rerun`). Every plain run already recomputes a fixed set of up to 2,000 rows of each file and refuses a
submission that does not match. The physics part runs without Vivado. `SCORING.md`, sections 3.1, 6 and 10, has the rules and says what the checker cannot prove. For a record the evaluator may retrain from the submitted code.

**New events.** A list of background events inside the model would pass these reruns. So before a verified result is published the evaluator also measures the added rate on events that no score file contains, and simulates the circuit on part of them (`new_events.py`; limits in `SCORING.md`, section 6.1). The values are published with the result.

Tools known to fit (PyPI, 2026-12-23): hls4ml 1.4.0 (Apache-2.0; tested by its authors with Vitis HLS 2022.2 to 2024.1),
Alkaid 0.8.2 (LGPL-3.0-or-later), HGQ2 0.3.0 (LGPLv3). Cycles and bit-exactness need no AMD tool; slack, F_max and resources
need Vivado.

## 13. Status

**Done with open-source tools.** The Verilog of the example network was simulated for all three seeds with Verilator and Icarus, and agrees bit for bit with the integer Python network
(Verilator: all 6,357,155 test events in released, canonical and shuffled form; Icarus: part of them, for seed 3 the 5,000 public and 5,000 drawn events; all three on 40,604 limit and random words). Measured latency 10 edges as `SCORING.md` counts it, with one event every 5 clocks, and every 3 clocks for seeds 2 and 3. The report parser reads published reports of Vivado 2019.1 to 2025.2.
The step from the routed netlist to its scores was tried with a netlist from Yosys, AMD's public UNISIM models and Icarus (core of seed 2, 5,000 events, no difference).
`build.tcl` runs in a Tcl interpreter with stub commands, and its commands and options are those of the 2025.1 command reference (UG835).
`clean_rtl.py` was tried on 14 public outputs of Vivado HLS and Vitis HLS, five of them from hls4ml, and on RTL of da4ml and Alkaid (`sources.md`).

**Second implementation.** An independent checker in Rust, written from `SCORING.md` alone, agrees on all 796 vectors of `conformance/cases.json`. Its author had seen earlier vectors and the differences found with them. We made two small changes in it ourselves: the name of the part (version 0.6), and that family M does not count for L4 (version 1.0).

**Official build.** On 2026-12-27 the declared seed 3 was synthesised, placed, routed and simulated with **Vivado 2025.1** (build 6140274, free ML Standard Edition, no licence file) on **`xcu250-figd2104-2-e`** (Alveo U250), with the unchanged files of `hardware/`. All limits are met.

| Quantity, seed 3 | Official, Vivado 2025.1 | Trial of 2026-12-25, Vivado 2022.2 | Limit |
|---|---|---|---|
| LUT | 13,909 | 13,707 | 20,000 |
| FF | 5,134 | 5,186 | 20,000 |
| DSP / BRAM18 / URAM / latches | 0 / 0 / 0 / 0 | 0 / 0 / 0 / 0 | 64 / 32 / 0 / 0 |
| Setup slack after routing | +0.544 ns | +0.721 ns | ≥ 0 |
| Hold / pulse-width slack | +0.046 / +1.968 ns | +0.039 / +1.968 ns | ≥ 0 |
| Nets with routing errors; timing exceptions; unconstrained internal endpoints | 0; none; 0 | 0; none; 0 | 0; none; 0 |
| Latency and interval of the routed netlist in `xsim` | 10 edges, 5 clocks | 10 edges, 5 clocks | 10, 5 |
| Scores of the routed netlist against the integer model | 5,000 events, no difference | 2,500 events, no difference | no difference |

The official version needs 1.5 % more LUTs than the trial and leaves 0.18 ns less slack: 11 % of the clock period instead of 14 %. The trial differed in the version check and in the retiming option (`-retiming` in place of `-global_retiming on`, which 2022.2 does not know). One build was made with each version, so the difference is not a measure of the scatter between builds.

`check.py --rerun all --hardware-rerun` gives `verification` 2, milestone L2 and score 0.99507. The test with new events is passed: 0.88 to 1.33 times the allowed rate over the three seeds and four kinds of events, and the simulated core of seed 3 agrees with the model on all 500,000 drawn events (`example/new_events.json`). We are submitter and evaluator here, and one build served both. The reports, the core and the simulation results are in `example/hardware_seed3/`.
Build A of `HARDWARE-RUN.md`, whose score is only the HT code, also passed: 2 LUT, 1,298 FF, setup slack +4.494 ns. It has no level, as expected.

The core of `hardware/gen_core.py` computes the same integers as the software network. It uses 2 clocks for each hidden layer, computes common sums once, and accepts one event every 3 clocks or slower. Its latency is 10 edges, exactly the limit.
An open-source estimate with Yosys, without timing, had given 14,504 LUT and 4,222 FF for seed 3, 15,000 and 4,287 for seed 1, and 14,262 and 4,191 for seed 2; a first version with one event per clock was estimated at 38,343 LUT. Seeds 1 and 2 have not been routed.
AMD's tool reports the same numbers of LUTs, flip-flops, DSPs, memories and SLRs for this part and for `xcvu13p-flga2577-2-e`.

**Not done.** References R1 to R3; a second, independent official build.

## 14. Sources

`sources.md`; changes since the public draft 0.5 in `CHANGES.md`.
