# Binary-disc radius: independent scientific review

This is the initial review of the 256-disc interface. The later removal of that
cap and the new spatial-bin checker are reviewed in
[`broad-interface-report.md`](broad-interface-report.md).

Task: `binary-disc-radius`  
Review date: 2026-12-13  
Outcome: no scientific defect found in the two reviewed directions.  
Confidence: supported by mathematical reconstruction and executed controls.

The task asks for a periodic two-radius packing whose density exceeds equal-disc
hexagonal density while making the radius ratio as large as possible. It checks
the submitted construction, not an optimality proof. The implemented statement
and returned quantities agree on this point. There are no graded levels.

## Direction 1: periodic nonoverlap

The suspected failure was an overlap hidden beyond adjacent cells by an oblique
or highly skew lattice basis. A second possibility was rejecting a legal
packing solely because the same lattice had been reparametrized.

I reconstructed the geometry independently using the original, unreduced Gram
matrix. Completing the square bounds each coordinate of a displacement shorter
than two. An independent rational-loop implementation chooses an oversized
integer rectangle and tests every pair and every self-image in that rectangle.
It does not use the production lattice reducer, square-root routine, or
integer-denominator distance implementation.

The executed checks were:

- 250 deterministic random small integer bases and rational motifs, including
  9 legal packings and 241 overlapping configurations: no disagreement.
- 200 positive/negative controls obtained by large unimodular basis changes
  of one known legal square-grid motif and a motif with an injected overlap:
  no disagreement. Matrix coefficients reached approximately one million.
- Independent nonoverlap checks of all five supplied fixtures: all legal.
- A legal 256-disc motif, the interface maximum: accepted after 816,024 exact
  translate tests.

Code inspection also supports the stated full-interface work bound. Lattice
reduction gives `a<=c` and `|b|<=a/2`. A radius-one disc requires `a>=4`, which
implies `D>=3ac/4`. Thus the enumerated integer half-widths are at most three,
and all 256-disc motifs that pass the self-image prerequisite fit below the
two-million-test cap. Radius-one self-image checks cover small-disc self-images.

Stopping condition: disagreement with the independent complete enumeration,
basis-change invariance, or the analytic enumeration bound would establish a
finding. None occurred; no broader geometry search was performed.

## Direction 2: density and the published comparison

The suspected failures were granting improvement for a rounded reproduction,
treating equality with hexagonal density as a strict advantage, or importing
a more general multi-radius record as the binary record.

For `S=p+q*r²` and `D=det(G)`, I independently obtained
`density=pi*S/sqrt(D)` and the exact strict condition `12*S²>D`. The equal-density
fixture returns an exact zero margin and does not meet the target. The published
near-endpoint fixture has density in
`[0.9068996821245318814906183223271974617751,
0.9068996821245318814906183223271974617752]`, but is correctly reported as
not improving the published family. Independent 90-digit Decimal evaluations
fall inside every displayed density interval; these evaluations are cross-checks,
while the production interval and strict inequalities use rational arithmetic.

I opened the author's ancillary worksheet and reconstructed its generic
`stick` tangent-circle construction rather than reusing the builder's simplified
radicals. At the two proposed reference endpoints this independent calculation
gave area-margin signs approximately `-1.59e-49` and `+7.89e-50`, consistent with
the exact interval certificate. I inspected the latter's outward square-root
bounds, interval derivative propagation, subdivision, and endpoint-sign checks.
It certifies the crossing near `0.64570721591656427477`; the paper's rounded
`0.6456` is not used as the record.

The primary 2025 survey identifies the historical binary family near uniformity
0.6457 and separately describes denser-than-HCP ternary packings with greater
uniformity. This supports the package's binary restriction and its distinction
between binary and multi-radius results. The checker names the reference family,
and the literature note does not claim a new universal optimality theorem.

Stopping condition: a false strict comparison, a baseline reconstruction
disagreement, or a directly applicable stronger cited construction would establish
a finding. None was found in this focused comparison. This review does not prove
that every later publication has been found.

## Reproduction and scope

From the repository root:

```sh
python3 research/iypt-batch/red-team/binary-disc-radius/independent_checks.py
```

The run completed successfully. Detailed quantities are in
[`results.json`](results.json) and [`run-output.txt`](run-output.txt).
[`reviewed-hashes.json`](reviewed-hashes.json) identifies the reviewed statement,
checker, verification note and endpoint certificate. No task files were modified.

The interface explicitly restricts certificates to rational Gram entries,
rational motif coordinates and at most 256 discs. The review found no mismatch
between this declared interface and the implemented geometric target. It does
not certify global optimality, mechanical jamming, or an unrestricted-size
search. Those are not required by this task.

## Primary sources opened

- Fernique, *Density of Binary Disc Packings: Lower and Upper Bounds*,
  ancillary worksheet, section `r1 <-> 1`:
  https://arxiv.org/src/2107.14079v3/anc/lower_bound.sage
- Fernique, *Packing Unequal Disks in the Euclidean Plane*, author version v2,
  Sections 3–4, especially Figure 6 and the historical uniformity discussion:
  https://arxiv.org/pdf/2305.12919v2

## Issues to report

None from this bounded scientific pass. The task can proceed to the user's
statement review on the evidence above.
