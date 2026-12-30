# Seven independent post hoc checks

`Audit.lean` differs from the reviewed source only by an anonymized namespace. It is not a formal proof of I or II, a discovery trace or an official test. The original review reports Lean 4.35.0 and Mathlib `56a005855ea17e0b0958f73ec801ae140b0a1679`. With that checkout and its dependencies already built, set `MATHLIB_DIR` to its root and run from this directory:

```sh
audit_file="$PWD/Audit.lean"
cd "$MATHLIB_DIR" || exit 1
git rev-parse HEAD
lake env lean --version
lake env lean "$audit_file"
```

Compare the version and revision above, require successful exit and inspect the seven `#print axioms` reports. The original report lists only `propext`, `Classical.choice` and `Quot.sound` across them. The renamed copy has not been rerun here.

`complement` checks the packing error inequality; `rootMean` the circular integral; `rootUpper` the nonzero-factor bound (a zero factor is handled separately); `rotatedDistance` and `clippedLog` the modulus estimates; `phaseLower` a probability-space lower-bound implication; `inverseEntry` the norm estimate after the square identity. Domain counting, random determinants, conditional integration, the moving-arc construction, elimination, periodic comparison, spectral limits and amoeba topology are not jointly formalized.
