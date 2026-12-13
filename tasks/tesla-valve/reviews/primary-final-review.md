# Independent final review of the continuum primary-branch task

Result: passed after two independently detected interface defects were repaired and retested. The final self-contained image accepted the complete primary-branch reference proof, and all eight packaged trial outcomes matched their intended causes.

## Review scope

I did not author the task model or its proof modules. This review examined the full new solution class and the closed straight-channel theorem, then checked the actual public-CLI receipt and independently exercised two additional public interfaces. The previous finite-element audit and endpoint-only controls were not counted as evidence of primary-branch acceptance.

Two attack directions were used:

1. The formal model or proof might replace the physical problem by an assumed energy bound, uniqueness condition, finite-dimensional flow model, or an unrelated pair of endpoints.
2. A passing simple baseline might conceal broken geometry binding, an unchecked local proof module, an extra axiom, or a rejected input being mistaken for a successful negative test.

## Physical and mathematical correspondence

`Definitions.lean` retains actual derivative witnesses, the pointwise incompressible Navier–Stokes equations, periodic pressure fluctuation, prescribed cross-sectional flux, zero wall/solid velocity and finite viscous energy. Obstacles are genuine periodic triangle unions generated from the submitted polygons.

`WeakVelocity.lean` makes the usual integral meaning of these equations explicit. Its scalar tests have genuine continuous derivatives and horizontal periodicity. Its weak derivative conditions are integration-by-parts identities, not Poincaré or energy estimates. `WeakMomentum` is the rotational weak momentum equation against actual admissible divergence-free no-slip fields. Rotational convection differs from advective convection by the gradient of half the squared speed, absorbed by pressure in this test formulation. The solution class requires these standard weak conditions as well as the pointwise equations. No coercivity, uniqueness, or assumed solution operator is present in that definition.

The `PrimaryBranch` graph condition remains intact: all signed fluxes in [-1,1] are covered, the family passes through rest, the velocity-and-gradient separation is continuous, and all sufficiently close actual steady competitors at nearby flux must have the same physical state as the family. Pressure constants and arbitrary derivative-witness values in solids are not compared. This prevents selecting unrelated forward and reverse states. It makes no claim of time-dependent stability.

The research problem still permits arbitrary finite admitted polygon unions and any positive submitted Reynolds parameter. Re=1/100 and the empty channel occur only in the reference proof.

## Closed positive theorem

The final theorem in `PrimaryPoiseuille.lean` has the closed type

```lean
TeslaContinuum.ContinuumClaim [] (1/100) 6 6 6 6
```

It has no energy, Poincaré, regularity-certificate or uniqueness premise to be supplied by the candidate. The proof chain establishes those facts from the stated equations:

- `WeakPoiseuille` proves the actual parabolic flow, its distributional derivatives, weak momentum and cell flux 4t.
- `VelocityDifference` proves that an actual competitor minus that flow is an admissible test.
- `RelativeEnergy` derives the energy identity by subtracting the two weak momenta and testing against this difference.
- `ChannelPoincare` and `ChannelPoincareLift` prove the vertical inequality from FTC and lift it through Fubini. No wall derivative continuity was inserted.
- `RotationalCoercivity` bounds the actual convection integral and gives zero difference energy at the selected Reynolds number.
- `EnergyZero` and `CellZero` recover pointwise zero velocity from the zero square integral, continuity and periodicity.
- `GradientRecovery` uses an actual nonzero-flux momentum probe to recover the same mean pressure gradient.
- `PoiseuilleContinuity` proves continuity in the exact distance used by `PrimaryBranch`.

This gives uniqueness for every competitor at each admitted signed flux, which is stronger than the local graph condition needed for this reference family. The resulting forward and reverse pressure drops are both 6, so D=1. This is a classical control, not an optimized diode design.

## Actual receipt checked

The final rebuilt, self-contained image was run offline and read-only, with 2 CPUs and 4 GiB, using its packaged source and no host task mount. The actual public CLI accepted `examples/primary-poiseuille`: exact Re=1/100, pressure bounds [6,6] in each direction, D=[1,1], checker elapsed 43.736 seconds (44.116 seconds including trial process overhead).

I independently reconstructed the new noncomputable `Instance.lean`, matched its instance hash `cf3426fd50e8330df6d606a1ab0738e0d2ebd275f7453dc3f034e3da6940da75`, matched all 17 current frozen module hashes, and checked the exact ordered replay list of all 20 local modules including Instance, Solution and Audit. Its only axioms were `propext`, `Classical.choice` and `Quot.sound`. The target was the full `ContinuumClaim`, not `EndpointClaim`.

Evidence: `primary-final-packaged-receipt-review.json`, `trials/logs/primary-poiseuille.stdout` and the final `docs/primary-poiseuille-check.json`. The earlier `primary-final-receipt-review.json` records the pre-repair successful empty-channel run and is retained as historical evidence, not used in place of the fresh packaged run.

The final `trials/results.json` contains eight actual packaged cases, all matched. The independently executed geometry-tamper and high-precision controls below are additional checks, not counted as new optimized designs.

## Confirmed issues and repairs

### High: nonempty geometry could not reach proof checking

The independent geometry-tamper case submitted an admitted nonempty triangle with the unchanged empty-channel proof. Initially it failed in `Instance.lean`, before the proof was examined: generated real-coordinate divisions made the ordinary `def obstacles` noncomputable. The empty-list control did not expose this.

The builder changed the generated declaration to `noncomputable def obstacles`. Repeating the actual public CLI then compiled the nonempty instance and rejected the proof at `Solution.lean` for the intended reason: a theorem about the empty geometry does not prove the claim for the submitted triangle. Thus the repair restores the free-geometry route rather than merely changing a rejection flag.

### Low: implicit Python precision restriction

A legal 5,137-byte triangle input used an exact denominator 10^5000. Python 3.9 admitted it, but the actual Python 3.12 container rejected it as an invalid rational because of Python's default integer-string limit. The stated interface imposed an 8 MiB file budget and computation budgets, not a separate 4,300-digit coordinate limit.

The builder disabled that interpreter guard where supported, retaining the explicit file/time budgets. The same actual container geometry CLI then admitted the input and generated its exact instance hash.

Evidence: `primary-initial-controls.json`, `primary-repaired-controls.json`, and the reproducible independent driver `primary_controls.py`. The repaired nonempty proof check took 31.549 seconds; the high-precision geometry check took 0.087 seconds.

The builder's separate wrong-pressure control also reached the new exact claim and correctly rejected a [5,5] forward pressure claim using the [6,6] reference theorem. Its actual receipt is `docs/primary-wrong-bound-check.json`.

## Proof pipeline review

The checker creates a fresh exact instance and snapshots the complete task-owned local import closure. Candidates cannot supply a replacement local compiled target. It checks the exact theorem type, audits transitive axioms, and independently replays every local module. The sequential replay loop retains a shared replay deadline, fails on every unsuccessful invocation, and requires the reported module names to match the complete ordered list. No partial loop can return success.

This is a scoped scientific and acceptance review, not a comprehensive hostile sandbox audit. The current findings concern actual model correspondence and actual public checking behavior.

## Final conclusion

No unresolved scientific or acceptance defect remains within this review. The specific earlier gap, absence of a complete primary-branch passing example, has been closed by a genuine full proof and actual public checker acceptance. The two interface issues above were repaired and their intended behaviors retested independently. The research optimization remains open; the passed straight channel has D=1 and establishes a usable reference answer rather than an improved valve.
