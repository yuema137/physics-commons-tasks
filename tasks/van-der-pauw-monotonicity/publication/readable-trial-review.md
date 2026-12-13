# Independent readable-statement and trial review: selected VDP section

Date: 2026-12-13. This is the VDP section of the independent combined review; interpreter paths were normalized. It is selected review material, not a complete session export.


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
python3 research/iypt-batch/tasks/van-der-pauw-monotonicity/verifier/check.py research/iypt-batch/tasks/van-der-pauw-monotonicity/examples/symmetric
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

