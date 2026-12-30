# Independent post hoc checks only

`Audit.lean` is an independent local audit, not the discovery record, an official checker or a formalization of the whole theorem. Only the namespace has been anonymized. The reported environment was Lean 4.35.0 with Mathlib revision `56a005855ea17e0b0958f73ec801ae140b0a1679`.

With a prepared Mathlib checkout at that revision, its matching Lean toolchain and dependencies already built, set `MATHLIB_DIR` to the checkout. From this directory run:

```sh
audit_file="$PWD/Audit.lean"
cd "$MATHLIB_DIR" || exit 1
git rev-parse HEAD
lake env lean --version
lake env lean "$audit_file"
```

Check the revision and version against the values above. Require a successful exit and inspect the eight `#print axioms` reports. The original review reported only `propext`, `Classical.choice` and `Quot.sound` across the eight items. This is not a claim that the anonymized copy was rerun.

`row` checks the row decomposition and real Gram identity; `support` handles a one-sided power limit; `tangent` and `bright` check scalar inequalities; `residual` and `envelope` use a division-free alternative bound and a conditional envelope; `strict` checks the two strict constants; `witness` selects a finite off-diagonal maximum. These are local results, not a literal formal translation of every intermediate estimate. Phase reduction, passage from unitarity to all column constraints, refinement and summation, physical construction of the readout and the interpretation of the exponent still rely on the written argument.
