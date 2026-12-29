# PC-2737 work log — retrospective compilation

This is a retrospective account of AI-assisted research, not a contemporaneous diary or a full session export. It draws on the two mathematical texts, `APPENDIX.txt`, the 14 numerical logs named below and the eight redacted tool pairs in `trace/research.jsonl`. Times below are UTC on 2026-12-29, rounded to the minute from those records. Some computations overlapped. No times are inferred for undated outputs. The excerpts do not document every search, failed attempt or intermediate derivation.

## From a connected family to a selection

The starting point was the small-parameter existence result of Huang, Tong and Zheng and the connected family through 1/9 of Zhang and Cui (PCR-9735; links in `README.md`). A connected projection need not give an ordered continuous choice. The argument uses their local wedge calculation, not a prescribed member of their family.

- **02:44, trace pair 1 and r1.** Rewrite the equation with distance from the corner `u`, profile `b(u)` and correction `f` in `b(u) = u + u f(u)/(1 + log(pi/u))`. Work in a space that does not assume monotonicity of nearby profiles.
- **Unsuccessful anchor test, r2.** On 192 points the second-power traces ranged from 2.37 to 3.17. The fourth-power traces were below 2, but the corner truncation error was uncontrolled. This was not a certificate. Instead r13–14 anchor spatial monotonicity at zero, and r2 propagates it along the negative-diagonal branch.
- **Center, r12–13.** The integer sign check on `2737_surface44.dat` printed `55 180 3`, `38 190 3`, `90 1000 5`. The coarse bounds alone do not give the peak used in r13. At zero parameter the alternating sum of the 45 row sums is -93455152384658, giving `b_0(pi) = 58825540074167/52776558133248 < 1.12`.

## Building and checking the finite data

- **04:13–04:18.** `2737_farcheck-0413.log` records 481 tail checks. The largest printed midpoint, at index 0, is `5.287315902e-11` with printed radius `1.16e-22`. The appendix r25 gives the separate analytic bounds needed between nodes.
- **04:41–05:12.** `2737_tensor-0442.log` and `2737_tensor-0443.log` cover 9 and 232 rows. `2737_tensor-check.log` reports the two refined peak magnitudes 563595 at (71,160) and 367643 at (272,944). These are scaled integers, not unscaled residual bounds.
- **04:48–05:01.** `2737_dlayer-0448.log` records rows 0, 112 and 224; `2737_dlayer-fixed.log` records the other 222. `2737_dcheck-run.log` gives zero in both printed tail entries; `2737_inverse-run.log` reports `reciprocal 46`. **05:20:** `2737_recheck.log` reports product defect 46 in units of 1e-16 and a Lebesgue bound below 4.429. The supplied recheck now imports the corrected table helpers; the historical log predates that import change.
- **05:07–05:22.** `2737_btable-first.log` records arguments `0 225 28` for the first nine rows and `2737_btable-rest.log` covers the other 216 (`j % 28 != 0`). The degree-eight interpolation trial in r32 gave discrepancies .00344 and .00124 against the proxy, too large for the intended bound. The final check used degree 32.

## Withdrawn AQ check and correction

**05:26, trace pair 2.** The r36 theorem states the ordered selection. Its adjacent-cell verification must be read with r37, not as a standalone certificate.

**05:31–05:32, trace pairs 3–8.** The old AQ sum transposed the neighboring input and output cells. With output `i` fixed, sum `2 T(F_i) p_{e,1}(G_j)` over valid inputs `j`, restoring `c_j/c_i`. `2737_direction-r37.log` records two underestimates at the first sample of each segment:

| Segment | Cell | Old AQ | Corrected AQ |
|---|---:|---:|---:|
| 0 | 124 | 0.011734318231473723 | 0.011752271754685083 |
| 1 | 92 | 0.016525629917221216 | 0.01656131841370259 |

The single-block checks passed. **The old AQ row sum, its pass judgment and the pooled two-direction minimum are withdrawn.** The corrected run checked 1,025 parameter points per segment and 128 output cells. `2737_fullcheck-r37.log` gives the separate minima below; `2737_envelope-r37.log` gives the eighth integer feedback values, divided here by 1e9.

| Parameter s | QA | AQ | Feedback |
|---|---:|---:|---:|
| [0,.8] | .010014827901118536 | .010188966886541492 | .334891935 |
| [.8,1] | .01002492790059907 | .010355874994228898 | .784045583 |

All four margins exceed .007. The decimal check in pair 7 gives `.010014 - .003949776 - .00002 = .006044224`. The feedback bounds are below .47 and .82 respectively. Pair 8 records the correction to the proof. Read r37 before r36. Local uniqueness in contraction balls is used for gluing, not for global uniqueness.

## Commands and limits

The two commands recorded in trace pairs 4 and 5 are:

```sh
python3 -B 2737_fullcheck_r37.py
python3 -B 2737_envelope.py
```

Other documented checks, not a reconstruction of the original shell history:

```sh
python3 -B 2737_sign.py 2737_surface44.dat
python3 -B 2737_farcheck.py 0 481
python3 -B 2737_bcheck_r37.py tensor
python3 -B 2737_recheck.py
```

Use the environment and native compilation instructions in `README.md` before running these checks, with assertions enabled. The last two commands use the current helpers. The supplied tables are fixed inputs; do not overwrite them. Direct execution of `2737_blocks.py` and proxy generation require the unbundled exploratory module `2737_low.py`, not needed for the fixed-table checks. This log does not claim a fresh regeneration, a complete trajectory or a formal verification of the analytic estimates.
