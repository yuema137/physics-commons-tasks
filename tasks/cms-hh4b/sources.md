# Where every number comes from

"Pilot" is our earlier study of 2026-12-26 on all selected events or with a slightly different score. "Package" can be repeated with the files here.

## Published

| Number | Source |
|---|---|
| Record, DOI, licence CC0-1.0, 202 files, 15,607,566,100 bytes, 31,315,583 events, cross sections, "SpanNet", no four-tag data | metadata of CERN Open Data record cms-93965, read 2026-12-26 |
| Preselection: four jets, pT > 40 GeV, \|η\| < 2.4 | same record, section on methodology |
| Expected limit 5.9 (+3.8, −1.9) on gluon fusion, observed 10.0, 138 fb⁻¹; classifier HCR; 47 bins of equal signal | arXiv:2604.27044, sections 5.4 to 5.6.1 and Fig. 18 |
| Run 3, 62 fb⁻¹: expected 4.4; with Run 2: expected 2.8 | same paper, abstract and combination |
| Method of mixed data and three-tag weights | arXiv:2403.20241 |
| Mixed and real four-tag data differ by 15 to 20% at high score | arXiv:2403.20241, Fig. 10, read from the plot by us |

## Measured or calculated by us

Limits in this table are with statistical uncertainties only. Levels and results with uncertainties are in the last table.

| Number | How | Where |
|---|---|---|
| 4.36 statistics-only limit of the paper; 20.1 signal events; 5.15 with 17.0 events | Fig. 18 read from its vector graphic, then the formula of `SCORING.md`, section 5.2, without the bias correction. The plot shows the fitted background | pilot |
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
| Run periods: 0.65 to 0.73 | trees on all inputs, three-tag data, one period against the others; half of the events for training | private study script |
| 0.2% from the true period | independent test with averaged boosted trees; not repeated by us | – |
| 4.20 for the earlier study | 5.35 · 20.3/25.9 | calculated |
| Results in section 9 | `reference/results.json` | package for the trees; the code of the attention networks is held back and can be given to the platform's maintainers |

## Limits with uncertainties and levels

"Measured" means: definition of `SCORING.md`, runs of `reference/results.json`. The study scripts are not part of the package.

| Number | Source or method |
|---|---|
| b-tagging ±20%, trigger 5%, luminosity 1.6%; shape terms "up to 3%"; closure of the background model | arXiv:2403.20241, sections 7.2 and 8; found for **ZZ and ZH** in the four-b final state, 133 fb⁻¹ |
| Cross section +2.1/−4.9, 1.5, 1.7, +4/−18, branching fraction 2.5%; log-normal normalisations | arXiv:2604.27044, section 5.5 |
| Free background yield; 5 to 6% in the top bins; jet scale 1 to 2%, resolution 4 to 8% | arXiv:2604.27044, sections 4.3 and 5.5, on **Run 3**, with two-tag control data and another b-jet correction. We did not find the statement on the free yield for Run 2 |
| 12%, factor 1.24 | √(3.5² + 1.5² + 1.7² + 11² + 2.5²) = 12.0; with 20, 5 and 1.6: 23.9, rounded |
| 1.53% total shape size | published histogram (Fig. 18 of arXiv:2604.27044, after the fit to data): statistics only 4.36, free yield 4.75, with signal rate 5.14, with a sample 15 times the data 5.28; 1.53% gives 5.90. With a sample 10 or 30 times the data 1.40 or 1.66%, with a signal rate of 12% 2.19%. Found by two independent calculations |
| 0.011 and 0.19 | the shipped score has a model difference √C = 5.6%; half of 1.53² each: 1.08% and 19.2%, rounded. Total with the rounded values: 1.53%. Reference with a share of 0, ½, 1: 6.23, 6.42, 6.58 |
| Effect of each source; variations | means of runs 1 to 3 of the reference; size changed, everything else kept. Half or double shape sizes 5.70 and 7.88; signal rate 12 or 36% 6.06 and 6.92 |
| 5.88 if the models agreed; −1% | difference term set to zero; output of trees that separate mixed from three-tag test events added to the scores with several weights |
| Top yield and tilted signal shape; limit 2 to 3% too low | independent test with an earlier choice of the sizes (reference at 6.71): ±10 to 50% on the top yield gave 6.72 to 6.83, a tilt of 10% 6.81; 3,000 pseudo-experiments per point |
| Jet scale and resolution: 0.01 | 2% and 8% as terms of the fit, inputs calculated again, same earlier choice of the sizes |
| Signal region and pairing conditions | arXiv:2403.20241, equations 1 to 3. Our recalculation agrees with the column `SR` for about 97% of the events; the rest are events with several equal pairings, for which the stored decision is used |
| Jet resolution √(0.0012 + 0.44/p + 8/p²) | our fit to the CMS estimate `Jet_bRegRes` in the signal files; the top files do not have this column, so one function is used for both |
| 15 to 37% raw difference of the models | mixed over three-tag yield in the upper bins of run 1 of the reference |
| 96% of mixed test events marked | jets that occur more than once within the test set, two or more per event: 96.0% of mixed, below 0.01% of all others |
| Changed simulation shows signal and top events of the test set | the four η values of the candidate jets |
| Reordered scores: no gain | ranges of the score exchanged in 24 ways: 6.42 to 6.69 |
| Grouping: at most about 3% without test labels | search over groupings of fine cells, chosen on validation events: 6.43 to 7.03 as submissions. Groups of equal signal chosen on validation events, nine runs in threes: between 1% worse and 3% better |
| False validation scores: 20%, no warning, L3 in the preview | runs 1 to 3 of the reference; 800 cells, made of the score and of a second output that separates the two background models, put into 20 groups by a search with all test labels: mean 5.144, bound 5.352, all conditions of L3 met. Edges alone moved: 5.99 to 6.04 |
| The same after new trainings: 6.5 to 7.1; best that survives: 10% | the same tables on runs 4 to 6 and 7 to 9: means 6.54 to 7.12. Tables tuned on six runs together, on the three others: mean 5.75, bound 6.07 |
| 11% of events between two precisions | 16,384 validation events, reference networks: difference above 0.01 standard deviations between bfloat16 and float32 for 11.5%, float16 and float32 0.085%; other batch size, order, CPU or GPU: none |
| Best of 60 random changes −2.4% | run 1 of the reference, noise of 2% of the score spread, chosen on test events |
| Artificial scores: 0.70 for a perfect one; 36% and 55% less background; three tests met; cost of the rule of 60 | run 1 of the reference; signal moved up, part of it put on top, or part of the background put at the bottom |
| Scatter 0.136 (2.1%); 95% for L2; 98% for the repetition; means 5.05 and 4.1 | nine runs of the reference; 300,000 simulated submissions with this scatter and a statistical error of 2.9%, for L2 and L1 in addition 2.2% for another reaction to the test sample (measured paired error between two reference runs) |
| Data equivalents | yields scaled, background shape and sample terms reduced as 1/√(data), signal rate kept |
