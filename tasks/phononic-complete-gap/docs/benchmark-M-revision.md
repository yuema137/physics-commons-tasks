# Benchmark M revision

The uniform problem asks whether a design rule can guarantee a useful
complete elastic band gap for a whole family of different materials. Its
sole initial public research benchmark is now
[`uniform-benchmark-M.json`](../instances/uniform-benchmark-M.json).
The density ratio varies from 10 to 14, Young modulus ratio from 75 to 105,
and Poisson ratios over [0.34,0.39] and [0.32,0.37]. These are choices of
constituent materials, not invented manufacturing errors.

Both phases remain stable throughout M: density and Young modulus are
positive and each Poisson ratio is strictly between -1 and 1/2. The existing
epoxy/WC point lies inside M. Equal density and equal shear modulus would
make a complete gap impossible in this model; M excludes that locus.
In fact rho_B/rho_A >= 10 and mu_B/mu_A >= 75(1.34)/1.37 > 73.
Excluding this known obstruction does not establish that a positive uniform
gap exists on M.

## What is known, and what remains open

The supplied continuum anchor certifies frequencies (99/20,101/20), a 2%
relative gap, at the epoxy/WC point. Exact transport across the whole M box
has squared-frequency factors

    L = 12893924159750/21894687654693
    U = 22470068431230/13553854262429.

A positive interval derived from that anchor by this bound would require
L(101/20)^2 > U(99/20)^2. The difference is exactly

    -72872749749681577/2846309395110090 < 0.

Thus the current one-leaf transport of the supplied anchor does not solve M.
This is a limitation of that certificate and bound, not a proof of physical
impossibility. There is no positive certified M guarantee currently claimed,
and the best achievable G is not known to be zero. Improving structures,
certificates and material-dependent selection is the research challenge.
There is no minimum leaf count: any future single-anchor proof genuinely
covering M is admissible. Geometry, fractions, lattice and band index stay free.

The original `uniform-cube-domain.json` and its accepted 1.6% example are
retained **only as a verifier smoke test**. Its intervals are about 10^-5
wide in Poisson ratio and small relative to the other material coordinates.
It tests the mechanism on an easy small box; it is not a research benchmark.
Historical receipts and source manifests retain their original bytes and
identify the old source version. No score on that box is a record on M.

## Verification budget and revision evidence

The uniform checker defaults to 240 seconds and 20 billion shared work
units. One retained continuum-anchor replay costs about 5.94 billion work
units. Each distinct reference index is checked once; repeated leaves reuse
it. Two similar references need about 11.87 billion units, so the old
10-billion default was inadequate for that basic case. More expensive
families can explicitly increase `--seconds` and `--work`; record verification
costs and compare certified G only on the same fixed domain. Resource
exhaustion is inconclusive, not a zero-gap result.

Revision tests and real CLI receipts are under
[`validation/benchmark-M/`](../validation/benchmark-M/). They check the
unchanged small-domain positive control, failure of the same family on M,
resource exhaustion, and a two-reference smoke replay. The two-reference
control duplicates the existing anchor under two indices to exercise cost
accounting; it makes no new physical claim. Exact domain diagnostics cover
stable material bounds, the known no-gap locus, and anchor transport.
