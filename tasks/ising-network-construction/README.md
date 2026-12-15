# Planar Ising construction: small-degree published benchmarks

Choose a neighbour budget from 7 through 12 and strictly improve its frozen
published attainable reference. One budget suffices; global optimality is not
required.

- [English statement and technical model](task.md)
- [Chinese problem statement](task.zh.md)
- [Chinese submission and verification guide](submission-and-verification.zh.md)
- [Frozen evaluator benchmark](benchmarks/benchmark.json)

Python >=3.9, standard library only:

    python3 verifier/check.py examples/laves-star
    python3 -m unittest discover -s tests -v

The included Laves-Star network is a known reference, so the first command should
return exit 1, status target_not_met, valid false, and admissible true.

Only target_met/valid true completes the research target. A valid graph and an
accurately computed temperature alone do not complete it.

Original task text is CC BY 4.0 and original code Apache-2.0, as declared in the
associated Physics Commons proposal. Cited articles retain their own rights.
No third-party article PDF or unpublished author answer is included.

Contributor: Yue Ma, Halicioglu Data Science Institute,
University of California San Diego.
