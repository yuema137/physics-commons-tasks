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
in the box is part of the claim, including its boundaries. Degenerate
intervals are allowed. There is no preset box width or contrast cap.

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
Other proof representations would require their own justified checker.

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

The accepted control in `examples/uniform-cube` has G=2/125 (1.6%) on
`instances/uniform-cube-domain.json`. It reuses the classical cube and is a
control for the proof mechanism, not an optimized scientific finding or a
restriction on allowable material domains. Research improvements may produce
larger G on the same domain or useful guarantees on other specified domains.

This problem makes no requirement to prove globally optimal bandwidth across
all geometries. Such a theorem would require a separately formulated problem.
