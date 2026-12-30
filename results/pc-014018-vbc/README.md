# PC-14018: linear closed-lab checks do not fix postselection

An entangled path register and setting-dependent photon number give a
fixed circuit with no Alice-Bob communication. Its raw data satisfy both
linear closed-lab and definite-order constraints. Its click-free score
can approach the ideal quantum switch value. See [proof.md](proof.md)
for the model, dark-count extension and limits.

Sources: [problem](https://openrsi.foundation/openrsi-physics/commons/p/PC-014018/),
[Seabrook et al.](https://arxiv.org/abs/2611.31365v1),
[Qian, PCR-6617](https://openrsi.foundation/openrsi-physics/commons/r/PCR-6617/).

Run `python3 -IB check.py` with Python 3.9+ (standard library, assertions
enabled). Compare with `check_output.txt`. This sums the optical amplitudes
for all 16 setting tuples at three finite parameter choices, checking
normalization, forbidden clicks, local click/output marginals jointly with
Dave, retention and score. It is not a platform checker or a proof of
physical implementability.
