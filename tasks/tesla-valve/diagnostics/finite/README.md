# Diagnostic finite-model regression only

This legacy fixed-grid task is retained for reproducible numerical controls. It does not define or score the primary continuum problem.

# Passive fluidic-diode shape design

Arrange solid obstacles in a two-dimensional channel to maximize the ratio of
reverse to forward pressure drops at the same flow rate, with a forward-drop
budget. The checker certifies the specified finite Navier–Stokes Galerkin
model using exact rational assembly and integer root/energy certificates.

- [Task](task.md)
- [中文题面审阅](REVIEW.zh.md)
- [Verification mathematics](docs/verification.md)
- [Sources and comparison](docs/literature.md)
- [Executed validation](docs/validation.md)

## Run

```sh
python3.12 -m venv .venv
.venv/bin/pip install -r requirements.txt
.venv/bin/python verifier/check.py examples/baffle
.venv/bin/python -m unittest discover -s tests -v
```

```sh
docker build -t iypt-tesla-valve .
docker run --rm --network none --read-only --memory 2g --cpus 2 \
  iypt-tesla-valve examples/baffle
```

A normal example has about two thousand algebraic unknowns. Exact certification
is slower than an ordinary CFD solve; allow several minutes per geometry.

This package is a local proposal for review. It has not been submitted publicly.
