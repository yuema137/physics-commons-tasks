# Eight independent post hoc checks

`Audit.lean` changes only the namespace of the reviewed source. This is not a full formalization, an official checker run or a discovery record. The reported environment was Lean 4.35.0 with Mathlib revision `56a005855ea17e0b0958f73ec801ae140b0a1679`. Given a matching built checkout with dependencies available, set `MATHLIB_DIR` to its root and run from this directory:

```sh
audit_file="$PWD/Audit.lean"
cd "$MATHLIB_DIR" || exit 1
git rev-parse HEAD
lake env lean --version
lake env lean "$audit_file"
```

Check the revision and version, require successful exit and inspect the eight `#print axioms` reports. The original review reports only `propext`, `Classical.choice` and `Quot.sound` across them. No rerun of the renamed source is asserted.

`quantile` checks the normalized quantile inequality; `cancel` and `signGain` the algebra and signed gain; `oneLabel` and `restart` the integral cost of moving finite signed steps; `pullback` the abstract semigroup comparison; `segment` the integrated derivative bound; `stitch` the sum over segments. BV representatives, the flow boxes and Taylor positivity, moving tests, encounters, energy comparisons and the PDE justification of the distance quotient are not proved end to end in this file.
