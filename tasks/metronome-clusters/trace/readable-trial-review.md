# Readable statement and actual trial review

Date: 2026-12-13. Scope: undergraduate-readable statements and honesty of actual
CLI trials for metronome clusters and van der Pauw monotonicity. This pass does
not repeat the earlier full scientific audit or attempt to solve either target.

## Metronome clusters

Status: reviewed and passed after three wording corrections. The Lean definition
is unchanged, SHA256
`2cf874750dea426878e1b4445e5d69d9a221268464d80c4a089328eeceda2761`.

The English statement and Chinese review now explain the beam/pendulum coupling,
the four-state push/wait drive, and a cluster as identical histories at the same
instant. They distinguish choosing one fixed shared physical parameter set for
an existence example from excluding every admitted population and parameter set
in a nonexistence proof. Stability permits perturbations that break clusters and
free phase along the reference orbit, rather than requiring the same position
at the same wall-clock time.

The initial rewrite had two small semantic ambiguities, both corrected by the
builder: perturbations retain the reference drive state, rather than choosing
an arbitrary compatible drive; nongrazing concerns a boundary of the currently
active mode, rather than any numerical threshold in every mode. The Chinese
pairing exclusion now explicitly requires distinct partner histories.

Reviewed `trials/run.py`, all three concrete proof files, `trials/results.json`
and the four receipt files. The runner invokes actual public subprocess CLIs,
not mocked return values, and requires the appropriate rejection stage/reason.

| Trial | Actual result | What it establishes |
|---|---|---|
| Wrong theorem (`True`) | Solution compiled, exact `NewClusterMotion` wrapper rejected | A correct unrelated proof does not answer the challenge |
| New target axiom | Source admission rejected `axiom` | Assuming the desired result is not accepted |
| Placeholder | Source admission rejected `sorry` | An unfinished proof is not accepted |
| Known model controls | Definitions and controls compiled, axioms audited, kernel replay exited zero | Real known model facts can be checked through the separate control command |

The positive control includes substantive known facts, such as the resting
trajectory satisfying the equations and mass-denominator positivity. It is
explicitly labelled `model_control`, not an accepted research submission.
`full_research_claim_acceptance_tested` is correctly `false`: no complete proof
of existence or nonexistence of the requested motion was available. Four matched
trial outcomes do not imply that a full research answer has passed the checker.

## Van der Pauw monotonicity

Readable English draft reviewed: the material/thickness and outer circle stay
fixed, only a concentric hole grows, and the four contacts remain fixed for
both measurements. The two current/voltage measurements and sheet resistance
are defined before introducing the response. The universal proof includes every
real ordered contact placement and radius pair; one strict increasing pair at
the same contacts suffices to refute it. Rational and work limits apply to
the numerical interface, rather than restricting the universal statement.

One minor wording issue was corrected by the builder: describing the whole
geometry as fixed is misleading when the hole grows; the text now says “fixed
material and outer boundary”. No other semantic drift found. The Chinese
review preserves the same quantifiers, sign conventions and distinction between
finite calculations and the universal proof.

Independently executed the actual public numerical CLI on the symmetric example:

```sh
/tmp/iypt-batch-py312/bin/python research/iypt-batch/tasks/van-der-pauw-monotonicity/verifier/check.py research/iypt-batch/tasks/van-der-pauw-monotonicity/examples/symmetric
```

It returned `input_valid: true`, `counterexample_verified: false`, and
`status: not_a_counterexample`, with certified strictly negative bounds for
F(a2)-F(a1). Approximate responses were 0.777784 and 0.336781, respectively.
This validates a particular decreasing pair, not universal monotonicity.
The full exact output agrees with the archived symmetric example receipt.

Reviewed the real subprocess trial runner, the no-hole model-control proof and
its checker. The new disk control is substantive, rather than an identity of
the form F=F: it proves G(0,t)=sin(pi*t) and F(0;1/4,1/2,3/4)=1. The receipt
`trials/outputs/known_disk_response.json` records fresh compilation, conventional
axioms and actual kernel replay of both `Challenge` and `DiskControl`. It
correctly marks `research_problem_resolved: false` and limits its scope to the
known a=0 case, outside the conjecture comparisons with positive radii.

The numerical receipts also show a legitimate close-contact input returning
`inconclusive` because the product-ratio denominator needs greater precision.
It is not reclassified as invalid input or evidence for monotonicity.

The final seven-case `trials/results.json` and every receipt were reviewed.
All seven outcomes match expectations: two particular decreasing pairs, one
inconclusive numerical input, the separate known-disk model theorem, and three
incorrect proof submissions. The `sorry` proof was rejected for `sorryAx`, the
assumed theorem for `inventedMonotonicity`, and the genuine proof of `True` for
an exact-target type mismatch against `VanDerPauw.Monotonicity`. These are
scientific/interface rejections, rather than environment failures.

The runner explicitly sets both successful counterexample acceptance and
successful full-monotonicity-proof acceptance to untested. Their absence is
stated in the readable task and trial README; no research solution was produced.
The reported number of research answers accepted is correctly zero.

## Outcome

Both readable rewrites and the actual-trial narratives match their mathematical
targets after the wording fixes above. The metronome four-case run and van der
Pauw seven-case run both behaved as expected. Positive model-control proofs
remain clearly separated from the still-untested successful acceptance of a
full open-problem solution. No unresolved finding remains in this scoped pass.
