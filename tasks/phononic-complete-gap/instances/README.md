# Material inputs and parameter domains

`uniform-benchmark-M.json` is the sole initial research benchmark for the
uniform-performance proof problem. It specifies every real material pair
with density ratio [10,14], Young modulus ratio [75,105], Poisson ratio A
[17/50,39/100] and Poisson ratio B [8/25,37/100]. No positive certified
uniform guarantee on this domain is currently supplied.

`uniform-cube-domain.json` is **smoke-test-only**. Its tiny intervals around
epoxy/WC exercise continuum-anchor replay and exact parameter transport.
The retained 1.6% guarantee is not a result on benchmark M. These bytes are
preserved so the historical validation receipts remain reproducible.

The single-pair JSON files are construction inputs. The fresh-test domain
and method suites belong to the separate reproducible-method evaluation
protocol; finite runs do not prove a uniform guarantee over M.

See [the proof task](../proof-task/task.md) and
[the benchmark revision](../docs/benchmark-M-revision.md).
