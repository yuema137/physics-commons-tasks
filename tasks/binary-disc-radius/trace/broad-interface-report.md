# Binary-disc radius: broader-interface re-audit

Task: `binary-disc-radius`  
Review date: 2026-12-13  
Outcome: no unresolved scientific finding in the changed candidate enumeration.
One resource-status defect was identified and repaired.

The updated interface removes the motif-count cap and instead limits input bytes
and actual verification work. Exact spatial bins replace all-pairs enumeration.
This review revisits the original geometry direction and the newly changed
resource outcome; density and reference arithmetic were unchanged.

## Periodic bins are complete

After Lagrange reduction the squared metric is `a*x²+2b*x*y+c*y²`, with determinant
`D=a*c-b²`. Any overlapping pair has center distance below `R<=2`, so completing
the square gives `|x|<2 sqrt(c/D)` and `|y|<2 sqrt(a/D)` for at least one relevant
periodic displacement.

For `nx=floor(sqrt(D/(4c)))>=1`, the fractional bin width `1/nx` is at least
`2 sqrt(c/D)`. Thus an overlapping pair must lie in equal or adjacent bins in
that coordinate. The same argument applies to y. Periodic wrapping is included
in the 3-by-3 neighborhood. If a floor is zero, the implementation uses one bin,
which compares all positions in that coordinate and cannot omit a pair.

Once a candidate is selected, the checker encloses the tighter component reaches
`R sqrt(c/D)` and `R sqrt(a/D)` outward and enumerates the corresponding integer
translation rectangle. The square-root rounding enlarges the candidate set; the
final distance inequality remains exact. Radius-one self-images are checked
separately and also cover every small-disc self-image.

The independent unreduced-basis all-pairs oracle found zero disagreements in:

- 160 random integer Cartesian bases and rational motifs; 111 were legal.
  Representative resulting bin counts include 7-by-10 and 3-by-5, so these
  controls exercise actual pruning rather than only one-bin cases.
- 16 genuine oblique-grid, deliberately overlapping, and large-shear controls.
- A collision crossing the periodic boundary between the first and last bins.

The builder also executed a 20,000-disc supercell of its known published fixture:
3,495,119 input bytes, 308,102 candidate visits, 60,000 exact distances, 540,008
arithmetic work units, and the same density as the original four-disc motif.
Its reported host Python 3.9 runtime was 58.29 seconds. I inspected that log;
this large run was executed by the builder, not independently repeated here.

## Repaired finding: arithmetic budget reported as invalid geometry

Severity: Low. Confidence: Confirmed by code inspection and regression replay.

The first patch raised `ResourceLimit` for a rational exceeding 8192 bits inside
a `try` block that caught `ValueError`. Since `ResourceLimit` inherits from
`ValueError`, that branch converted exhaustion to `Invalid`. This conflicted
with the new statement that resource exhaustion reports an inconclusive outcome.

The builder added an explicit `except ResourceLimit: raise` before the generic
parse-error branch. I replayed a legal square-cell geometry with
`r=(2^8193-1)/2^8193`: its rational token has only 4935 characters, so it reaches
the bit-budget branch. The repaired CLI returned exit 2,
`status:"inconclusive"`, and `valid:null`, as required. The geometry is legal
without the arithmetic budget: the side-three square cell has minimum self-image
distance three and cross-species separation `sqrt(4.5)>1+r`.

The fixed regression is in [`resource-regression.json`](resource-regression.json).
There is no remaining requested repair from this pass.

## Reproduction

From the repository root:

```sh
python3 research/iypt-batch/red-team/binary-disc-radius/broad_interface_checks.py
```

This run completed successfully. Its exact-oracle counts and outcomes are in
[`broad-results.json`](broad-results.json) and
[`broad-run-output.txt`](broad-run-output.txt). Updated source hashes are in
[`broadened-reviewed-hashes.json`](broadened-reviewed-hashes.json).

The previous density/reference reconstruction remains applicable. This review
does not assert unlimited runtime or global optimality. A budget-exhausted input
is now explicitly undecided, while each accepted packing still has complete
periodic nonoverlap and exact density comparisons.
