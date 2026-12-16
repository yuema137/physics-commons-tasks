# Actual trial submissions

```sh
python3 trials/run_trials.py
```

The script builds every `packing.json` itself. It does not import the
checker or `baselines/`. SM2 is rebuilt with Decimal golden-section
arithmetic, and SQ-TR is read from `data/sqtr-jin2017-coordinates.json`, our
verbatim transcription of Jin et al.'s printed data. Each case is checked by
`python3 verifier/check.py trials/submissions/CASE` in a separate process.
`results.json` records the expected fields, the verdict summary, the match
and the wall time. `submissions/CASE/` keeps the input, command, stdout and
stderr.

Last run: 2026-12-15 (after the revision), CPython 3.9.6, macOS arm64. All
16 cases matched. No arXiv PDF is needed.

"Primary" is `exceeds_all_verified_baselines_by_significance_margin`
(margin 1e-6). "Strict" is `strictly_exceeds_all_verified_baselines`,
which is secondary.

| case | what it is | verdict | density (lower end) | primary | strict |
| --- | --- | --- | --- | --- | --- |
| sm2-self-dual-93-64 | SM2, lengths +1e-20 | valid | 0.750854758814 | false | false (2e-20 below) |
| sm2-alpha-3-2-beta-0.35 | SM2 | valid | 0.753407463554 | false | false |
| sm2-prolate-sqrt3 | SM2 at its 0.770732 peak | valid | 0.770731577660 | false | false |
| sqtr-published | Jin et al. printed data (rotations to 2^-40) | valid | 0.758060008487 | false (beats SM2 by 0.0072, not SQ-TR) | false |
| sqtr-polished-1e-10 | printed data shrunk by 1e-10 | valid | 0.758060008714 | false | false |
| sqtr-shrunk-1e-8 | printed data shrunk by 1e-8 | invalid (Sturm: overlap, witness printed) | - | - | - |
| sqtr-supercell-4x4x6 | 2304 ellipsoids | valid, 6.4 s | 0.758060008487 | false | false |
| sqtr-transplant-3-2 | beta=1/2 SQ-TR coordinates on the beta=0.35 shape, scale 1.228 | valid | 0.709037349689 | false | false |
| sqtr-continued-3-2-pilot | the internal-pilot packing (verbatim copy of examples/sqtr-continued-3-2) | valid | 0.756634497033 | false (beats SM2 by 0.0032, not itself) | false (exact equality) |
| affine-fcc-3-2 | stretched FCC lattice | valid | 0.740480489688 | false | false |
| sm2-layers-too-close | SM2 spacing -1e-9 | invalid (Sturm) | - | - | - |
| boundary-overlap | overlap only through a periodic image | invalid (Sturm) | - | - | - |
| duplicate-particle | same particle listed twice, one period apart, dilute cell | invalid | - | - | - |
| malformed-float | JSON floats | invalid | - | - | - |
| unknown-instance | instance "sphere" | invalid | - | - | - |
| precision-budget | 4300-bit denominator | inconclusive (exit 2) | - | - | - |

Further controls outside this runner:

* `tests/polish-control.json`: axis-wise compression of the SQ-TR threshold
  packing gains 1.74e-11. Strict = true, primary = false. Unit test
  `test_trivial_polish_is_strict_but_not_significant` reproduces this.
* `large-cell-validation.json`: a 38,400-ellipsoid supercell, valid, 130 s.
  It was recorded with the earlier output schema.
