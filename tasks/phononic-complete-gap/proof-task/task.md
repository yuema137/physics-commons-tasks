# Prove a useful elastic band-gap guarantee across a material family

## Physical question

A periodic structure optimized for one constituent pair may work differently
with another pair. This problem asks for a design rule with a rigorous
performance guarantee over an entire specified family of constituent
materials. The parameter region represents different material choices.

The continuum model, admissible geometry, perfect bonding and all-direction,
all-polarization meaning of a complete gap are the same as in [the construction
problem](../task.md). Material fractions, lattice, topology and band index
remain free. This is a separate uniform-performance proof problem, not an
extra condition imposed on individual construction answers.

## Input and objective

The evaluator supplies a compact four-dimensional box P in

    p = (rho_B/rho_A, E_B/E_A, nu_A, nu_B).

All endpoints are rational, both ratio intervals are positive, and the
Poisson intervals lie strictly inside (-1,1/2). Every REAL parameter point
in the box is part of the claim, including its boundaries.

The sole initial research benchmark is **M**, supplied in
[`instances/uniform-benchmark-M.json`](../instances/uniform-benchmark-M.json):

| Coordinate | Closed interval |
| --- | --- |
| rho_B/rho_A | [10,14] |
| E_B/E_A | [75,105] |
| nu_A | [17/50,39/100] = [0.34,0.39] |
| nu_B | [8/25,37/100] = [0.32,0.37] |

M is a family of high-contrast material choices, not an assumed measurement
error or manufacturing tolerance. It contains the supplied epoxy/WC point.
Its density-ratio lower bound is greater than one, so it is strictly separated
from the equal-density, equal-shear no-gap locus. The existing 2% anchor and
its supplied transport bound do not give a positive guarantee on M.

Other evaluator-supplied stable boxes remain meaningful extensions, including
degenerate intervals, without a general contrast cap. Results on different
domains are reported separately and are not ranked against the score on M.

Construct a material-dependent design rule D and prove that for every p in P,
D(p) supplies a complete gap of relative width at least G. Maximize G for the
same evaluator-supplied domain. The geometry, band index and frequency
interval may change with p. G is a lower performance guarantee, not an
upper bound on what other designs can achieve.

The implemented proof representation uses a finite parameter partition.
Each leaf chooses a reference geometry with a fully checked continuum gap.
The selector chooses the left branch when a coordinate is <= the split,
and the right branch otherwise. Thus the family itself is an executable
piecewise design rule. A finite certificate is not a fixed small geometry
grid: the number of branches and the geometry in each branch can grow.
There is no minimum number of leaves or references. A single-anchor proof
that genuinely covers all of M is fully admissible; partition complexity is
not itself an objective. Other proof representations would require their
own justified checker.

## Exact theorem certified

For every p in P, let i be its selected leaf. The certificate establishes
an integer j_i and normalized angular frequencies a_i,b_i satisfying

    omega_j_i(D_i,p,k) < a_i < b_i <= omega_(j_i+1)(D_i,p,k)

for every real Bloch wave vector k. It then proves

    G = min_i 2(b_i-a_i)/(b_i+a_i) > 0.

This is a statement about an uncountable parameter domain. It follows from
energy and mass inequalities, not from sampling parameter points. The
claimed domain is explicit; acceptance says nothing about parameters outside
P or global optimality. Some domains, including those containing identical
constituents, cannot have a strictly positive uniform guarantee. Failure to
produce a certificate is not itself a proof of that impossibility.

## Submission

Submit `family.json` and a self-contained directory for each reference:
`instance.json`, `structure.json`, `certificate.json`. The evaluator's
`domain.json` remains external. From the parent task directory run

    python3 verifier/check_uniform.py FAMILY_DIRECTORY --domain DOMAIN_JSON

The checker independently verifies every reference used in the cover. It
then checks the entire parameter partition and all transfer inequalities.
No previous acceptance receipt or declared reference bandwidth is trusted.
The format and derivation are in [uniform-verification.md](../docs/uniform-verification.md).

## Known results and verification controls

No positive uniform guarantee on M is currently claimed by the supplied
examples. Finding and certifying one is part of the open challenge. This is
not a claim that no such construction exists or that the best G on M is zero.

The accepted control in `examples/uniform-cube` has G=2/125 (1.6%) on the very
narrow `instances/uniform-cube-domain.json`. That domain is **smoke-test-only**:
it tests continuum-anchor replay, whole-real-domain coverage and exact
transport. It is not a research benchmark or an invitation to optimize G on
that tiny box. Its classical geometry and historical receipts are retained.
The exact diagnostic and the distinction are recorded in
[benchmark revision](../docs/benchmark-M-revision.md).

The uniform checker defaults to 240 seconds and 20 billion shared work units.
Each distinct reference is reverified once, and repeated leaves reuse it.
Larger proof families can require explicitly increased budgets; resource
exhaustion is inconclusive. Compare research results on the same domain and
report their verification costs.

This problem makes no requirement to prove globally optimal bandwidth across
all geometries. Such a theorem would require a separately formulated problem.
