# Planar Ising construction: higher critical temperature at fixed neighbour budget

Choose a neighbour budget q from 7 through 11 and construct a periodic planar ferromagnetic Ising network of maximum degree q whose exact critical temperature exceeds both frozen references for that budget by the stated margin.

- [Statement](task.md) ([Chinese](task.zh.md))
- [Frozen two-layer benchmark](benchmarks/benchmark.json): for each q, the strongest public construction and an internal certified design, labelled "Internal (not a published record)"
- [Reference networks](benchmarks/references/)
- [Internal search record](verification/internal-search.json)

Run the checker on a submission directory:

    python3 verifier/check.py examples/square
    python3 -m unittest discover -s tests

Only `target_met` with `valid: true` completes the research target. A reference network, a supercell of one, or a design inside the margin returns `target_not_met`.
