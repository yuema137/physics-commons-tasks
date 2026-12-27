# Where every number comes from

"Pilot" is our earlier study of 2026-12-26 on all selected events or with a slightly different score. "Package" can be repeated with the files here.

## Published

| Number | Source |
|---|---|
| Record, DOI, licence CC0-1.0, 202 files, 15,607,566,100 bytes, 31,315,583 events, cross sections, "SpanNet", no four-tag data | metadata of CERN Open Data record cms-93965, read 2026-12-26 |
| Preselection: four jets, pT > 40 GeV, \|η\| < 2.4 | same record, section on methodology |
| Expected limit 5.9 (+3.8, −1.9), observed 10.0, 138 fb⁻¹; classifier HCR; 47 bins of equal signal | arXiv:2604.27044, sections 5.4 to 5.6.1 and Fig. 18 |
| Run 3, 62 fb⁻¹: expected 4.4; with Run 2: expected 2.8 | same paper, abstract and combination |
| 3,000 fb⁻¹ planned for the high-luminosity LHC | O. Brüning, M. Zerlauth, arXiv:2505.03535; for ATLAS and CMS each: arXiv:2102.06074 |
| Method of mixed data and three-tag weights | arXiv:2403.20241 |
| Mixed and real four-tag data differ by 15 to 20% at high score | arXiv:2403.20241, Fig. 10, read from the plot by us |

## Measured or calculated by us

| Number | How | Where |
|---|---|---|
| 4.36 statistics-only limit of the paper; 20.1 signal events; 5.15 with 17.0 events | Fig. 18 read from its vector graphic, then the formula of `SCORING.md`, section 5, without the bias correction. The plot shows the fitted background | pilot |
| Shipped score 5.82, 4.74, 6.21, 5.06 | all selected events whose largest class is Higgs pairs (column `hh`), 47 bins of equal signal, no top, no bias correction, no rule of 60; column `phh` or the sum `phh` + `pzz` + `pzh`. With only the 2016G repair: 5.98 and 6.37. An independent calculation found the same values | private study script |
| 11% and 18% weaker | 4.74/4.28 and 5.06/4.28, where 4.28 is the published histogram without top | as above |
| `jcmWeight`: 49,468 and 13,675 events, +13% | the same calculation with the other weight | as above |
| Signal events: 20.3 and 17.0 as released, 25.9 and 21.7 after the repair (signal region, Higgs-pair category) | sums of `weight` | as above, `arrays.json` |
| 2018 signal: 499 of 1,000 blocks; 2017: 999 of 1,000 (27 + 486 + 488, two shared); 146 to 150 events per block | different values of `luminosityBlock` in the raw files; file list of the record read 2026-12-26 | raw files |
| 1.35 and 0.66 signal events per fb⁻¹ | sum of `weight` over all rows: 56.1 for 41.5 fb⁻¹, 39.4 for 59.8 fb⁻¹ | raw files |
| ZH control: 0.962 and 0.903; Higgs pairs 0.487 and 0.469 as released, 0.975 and 0.941 repaired | sum of `weight` over all rows and over `SR`, `fourTag`, `passHLT`, divided by 41.48 and 59.83 fb⁻¹; ten files `ZH4b/part_UL17_*` and `part_UL18_*`, which the task does not use | raw files |
| Equal weights in both years | median of the absolute weight divided by the luminosity: 0.990 to 0.992 · 10⁻⁵ for 2017, 0.990 · 10⁻⁵ for 2018 | raw files |
| Shares of 2018: 43% of signal, 44% of top | sums of W in the signal region | private study script |
| Format of the numbers: 99.0% of mixed test events recognised before, 0 after; areas under the curve 0.500, 0.498, 0.509, 0.501 | rule found in an independent test; boosted trees on grid positions modulo 2, 8 and 16 | private study script |
| b-jet correction in candidate jets | pT and mass against `Jet_pt` · `Jet_bRegCorr` in one file of each sample | raw files |
| 9 of 100,000 mixed events with a repeated jet | equal pT before rounding | private study script |
| Best bins hold about twice the background | last bins of the published histogram against the shipped score | pilot |
| Shipped score 4.83 ± 0.08 (mixed 5.26), without top | definition of this package, column `phh`, top set to zero, all signal-region events | private study script |
| Event numbers, sums of weights, hashes | `prepare.py`, `arrays.json` | package |
| 3,790 and 338,391 events, 26 and 70 runs in 2016G; ratios 1.026 to 1.046 | counts of the raw files | pilot |
| 798,590/460,199 | mixed events in 2016 `postVFP`: F 116,084, G 338,391, H 344,115 | package (file rows) |
| Changes of the limit for other repairs; effect of ZH and ZZ (39 and 46 events) | run 1 of the reference with changed weights; model not retrained. ZH and ZZ: in version 1.0, with an earlier training of the same network | private study script |
| 23% shared identities | pilot | pilot |
| 85% repeated jets; 99% of mixed test events | exact comparison of pT and mass in binary32, all jets of the signal region, 60% as training sample: 84.7% surplus copies, 96.6% of entries belong to a jet that occurs more than once, 99.1% of test events share two or more jets | private study script |
| Area under the curve 0.64 to 0.66 | boosted trees on the example features, with and without all jets, half of the test events for training, half for testing. The 0.73 of version 1.0 came from the pilot and could not be repeated | private study script |
| Gain from doubling the training sample; larger network worse | networks trained on 10, 25, 50 and 100% of the events | pilot |
| Best of 200 random changes: −2.1% (example trees); none better for our reference | run 1 of each, linear bends with jet features, picked on test events | private study script |
| Scatter 1.4% and 0.062; 97% for L2; 95% for the repetition | nine complete runs (27 trainings), Student's t with 8 degrees of freedom for L2, the same distribution for one new run against the mean of three | `reference/results.json` |
| Ratios of gains 1.11, 0.97, 0.81; cost of the rule of 60: 0.4 to 2.1% | means over the nine runs; average of all 27 networks | `reference/results.json`; private study script |
| Run periods: 0.65 to 0.73 | trees on all inputs, three-tag data, one period against the others; half of the events for training | private study script |
| 0.2% from the true period | independent test with averaged boosted trees; not repeated by us | – |
| Data equivalents 0.82, 1.34, 2.00 (formula 0.81, 1.35, 2.03) | mean limit of runs 1 to 3 of the reference with s, b and v scaled to another luminosity | private study script |
| 3,200, 2,600, 1,900 and 1,250 fb⁻¹ for A = 1 | the same scaling: 3,197, 2,585, 1,884 to 1,901, 1,241 to 1,260. For L1: noise added to the scores of run 1; for L3 and L4: signal moved up, or part of the background moved down, until the limit is 4.9, 3.8 or 3.1 | private study script |
| One third and 60% less background; cost of the rule of 60 at A = 3.0 | the same artificial scores: 33% for 3.67 and 59% for 2.98; limits with and without the rule, runs 1 to 3 of the reference | private study script |
| Perfect scores: 15.5 before 1.2.2, now 0.61 to 0.62; lowest limit 0.4 to 0.7; no rise down to A = 1.5, up to 5% below 1.2 | scores of runs 1 to 3 of the reference; signal moved up by up to 20 standard deviations, a growing part of the signal put above all other events, or a growing part of the background below all others. Also 1,200 perfect scores with random order or added noise for the background: no main limit above 0.64 | private study script |
| 4.20 for the earlier study | 5.35 · 20.3/25.9 | calculated |
| Results in section 9 | `reference/results.json` | package for the trees; the code of the attention networks is held back and can be given to the platform's maintainers |
