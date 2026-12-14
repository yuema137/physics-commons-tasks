Proposal submitted for review: [#901](https://github.com/OpenRSI-Foundation/physics-commons/issues/901).

# Planar Ising network construction

Design a periodic planar uniform-coupling Ising network with a high critical
temperature at a fixed maximum-neighbour budget. The public checker verifies
geometry, periodic connectivity, the exact critical polynomial and a strict
temperature interval. Read [task.md](task.md) for the model and answer contract,
or [REVIEW.zh.md](REVIEW.zh.md) for the Chinese review.

Python 3.9 or later is sufficient; there are no external Python dependencies.

```sh
python3 verifier/check.py examples/square
python3 verifier/check.py examples/triangular
python3 verifier/check.py examples/laves-star
python3 trials/run_trials.py
```

The square and triangular temperatures are 2/log(1+sqrt(2)) and 4/log(3).
The Laves-Star temperature is the first exact Apollonian recurrence applied
to the triangular value. All are controls, not optimized submissions.

An output interval is an enclosure for the infinite network, justified by the
2013 critical-temperature theorem and exact arithmetic. The supplied algorithm combines degree-one/two elimination with exact frontier
dynamic programming and can be exponential in graph width. Larger cells may exhaust the disclosed computation
budget, yielding inconclusive. The mathematical design space has no small
cell cap. Accepted known controls do not demonstrate acceptance of a new
research improvement.

Exit codes are 0 verified, 1 invalid, 2 inconclusive. `--work-limit` and
`--seconds` configure resource budgets. Interval endpoints are exact rational
strings; `theta_decimal_interval` is also rounded outwards. Polynomial
coefficients are in increasing powers of x.

A frozen container can be built and run with:

```sh
docker build -t ising-network-construction .
docker run --rm --network none --read-only --cpus 2 --memory 2g \
  ising-network-construction examples/laves-star
```

The companion task asks whether the proposed universal curve bounds all allowed
networks. Author research answers are prepared separately and do not change this
task's frozen published comparison baseline.
This construction task does not require a universal optimality proof. Both task proposals have been submitted for review. Preparation and independent red-team results are
recorded in the parent batch directory.

Task text: CC BY 4.0. Code: Apache 2.0. Contributor: Yue Ma,
Halıcıoğlu Data Science Institute, University of California San Diego.
