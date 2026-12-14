# Classical cube-inclusion control

The hard phase is the cube `[1/6,5/6]^3` inside an epoxy-filled unit cubic
cell. Its volume fraction is 8/27. This unoptimized classical geometry is
used to exercise the complete verifier; it is not submitted as a new discovery.

The certificate proves the open angular-frequency interval `(99/20,101/20)`
is a complete gap, with relative width `1/50`. The sixth band lies below the
interval and the seventh above it for every real Bloch vector. These endpoints
are conservative and do not claim to be the actual band edges.

From the task root:

    python3 tools/build_native.py
    python3 verifier/check.py examples/classic-cube

The optional accelerator needs Rust1.86 or newer (the Dockerfile pins1.97.1).
The checker otherwise has an exact-rational fallback, which can be much slower.
The submitted ordering is only a permutation proposal; no ordinary solver
output is trusted. The verifier recomputes the continuum bounds and matrix
certificate. The supplied shift `1/100000` is a matrix verification parameter,
not an extra physical parameter.
