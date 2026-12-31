# PC-3627 · r33 · local review package

[English proof](proof.md) · [Chinese result](original-zh.txt) · [Chinese scope](scope-zh.txt) · [sources](SOURCES.md) · [work stages](log.md) · [trajectory excerpts](trajectory.md)

For a fixed local probe the combination of whole-tower leakage O(√m) and projected commutator O(m/N) gives a uniform Ω(|λ|^(−2/3)) time scale on the specified one-dimensional tower. Here m counts perturbing terms retained inside a growing ball. For stationary states use the initial expectation; otherwise use only the free trajectory. The all-adjacent double-raising/lowering witness is not XX. The §10 restrictions on one-site generators and exactly tower-preserving finite-range sums are separate.

The English text awaits bilingual review. `Result.txt` in the source notes means the baseline represented here by `original-zh.txt`; its original hash in the scope does not identify the redacted copy. The result replaces only the header and two internal role labels on lines 47 and 55. The scope omits internal routing, paths and review instructions and describes AI work by phase. The English §5 incorporates the constants from L41; §7 includes the earlier example at L43. The two limitations are stated first in §10. No additional examples or claims are supplied by the later review.

## Local checks

Run `shasum -a 256 -c SHA256SUMS` here. For a repeat of the [Lean checks](Proof.lean), use Lean 4.35.0 with built Mathlib `56a005855ea17e0b0958f73ec801ae140b0a1679`. Set `file="$PWD/Proof.lean"` in this directory, then in the prepared Mathlib checkout run `lake env lean -j2 -DwarningAsError=true "$file"`. Compare the eleven declarations with [the captured output](lean-output.txt). The packaging replay instead set the compiled import path directly and ran `lean -j2 -DwarningAsError=true Proof.lean` in a fresh temporary directory.

| Declarations | What is conditional |
|---|---|
| `disjoint` | Inner-product cancellation given an isometry, fixed and moved vectors, and the two reductions. |
| `sparseRow`, `overlapCount`, `leakage` | Finite row, incidence and squared-norm estimates. Use 2kb for the bad-row bound, not the single-ion coupling D. Identification of the average and disjoint cases is on paper. |
| `projectedComm` | Norm of a sparse average, using B=2JM and p=kq/N after fixing one permutation. The support probability and operator construction are external. |
| `interpolate` | Derivative-to-endpoint estimate with L=2M, C=2 abs(λ) J√(kb m), ε=2 abs(λ) JM kq m/N. Operator derivatives and their bounds are inputs. |
| `farPair`, `noDoubleJump` | Polynomial identity and coefficient consequence assuming the distant-pair recurrence. |
| `pairCount`, `matrixSquare` | Binomial identities and normalization from the stated counts. |
| `residualFloor` | A norm lower bound given an orthogonal channel. |

Tensor-product identification, permutation extension, dynamical differentiations, Lieb–Robinson input, thermal comparison, asymptotics, divisibility argument and physical QFI formula remain written arguments. These are **not** eleven independent proofs of the theorem or an official verdict.
