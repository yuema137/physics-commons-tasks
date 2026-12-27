# Package 8: M1 (reflection positivity) and M3 (Lemma 9.3)

**Status.** M1 and M3 are PROVED, for the literal `PK` of `Model.lean`, with no convergence hypothesis:
the convergence K -> infinity of `PK` is proved too (part 1 of `MainStatement`). No `sorry`, no axiom
beyond propext, Classical.choice, Quot.sound. `main_theorem` is proved since (Statement.lean).

## Main statements

| Name (`Schmid.Lat.` unless noted) | File | Statement |
|---|---|---|
| `friction_mixture` | LatticeKernel | w/(1+kappa w) = (2/pi) int_0^inf w^2/((w^2+s^2)(1+kappa^2 s^2)) ds, kappa, w >= 0, with integrability |
| `crossM_action` | LatticeKernel | the couplings of the lattice action across the bond have the good sign |
| `crossM_inv_psd`, `crossM_cov` | LatticeKernel | hence the covariance satisfies sum x_i x_j C(i+j+1) >= 0 |
| `Schmid.gaussian_rp` | GaussianRP | reflection positivity of a centred Gaussian vector |
| `lattice_rp` | ReflectionPositivity | **M1**: E[f(X_0..X_{n-1}) f(X_{-1}..X_{-n}) exp(h sum cos X_m)] >= 0 for all measurable f with f(X_0..X_{n-1}) in L^2, h >= 0 |
| `lattice_antitone` | ReflectionPositivity | lattice form of Lemma 9.3, from `fourier_antitone` |
| `Schmid.cos_compare`, `Schmid.wrap` | CosCompare | L^2 stability of the interaction; a broad Gaussian zero mode is nearly uniform |
| `dC_lim`, `dL_lim` | UVLimit | the L^2 distances of the models tend to 0 |
| `exists_limit`, `lattice_sub` | UVConv | the mode model converges; the lattice model has the same limit |
| `PK_eq` | Transfer | the literal `PK` as a ratio of expectations over standard Gaussians |
| `tendsto_PK` | MonotoneLimit | for alpha, M, L > 0, g, kappa >= 0 there is P with PK(K,k) -> P(k) (k >= 1), P >= 0, P(k+1) <= P(k) |
| `lemma_9_3` | MonotoneLimit | **M3**: any pointwise limit P of `PK` is antitone on k >= 1 |
| `tendsto_rK` | MonotoneLimit | part 1 of `MainStatement`; r >= 0; r(w_m) <= (m/k) r(w_k) for m >= k (used in Theorem 9.5, step 5) |

## The argument on paper

1. *Lattice.* 2n times, spacing a = L/(2n), n = m+1. Symbol B(k) = A(w^_k) + eps, w^_k = (2/a)|sin(pi k/2n)|,
   eps = 1/(m+1), interaction g a sum cos X_j. The regulator eps sits on **all** modes: on the zero mode
   alone it would give couplings of the wrong sign.
2. *Action.* The nearest neighbour term crosses the bonds {-1,0} and {n-1,n} only: two rank one terms.
   For v = 4 sin^2(theta/2): v + u is a nearest neighbour action, so by step 3 1/(v+u) is
   reflection positive, and v/(v+u) = 1 - u/(v+u) has the good sign. The friction term is the mixture over s.
3. *Covariance.* With P, Q the diagonal and the cross block, the two parities decouple:
   (P+Q)(P'+Q') = 1 = (P-Q)(P'-Q'), P', Q' the blocks of the inverse. With E = -Q >= 0:
   Q' = (P'-Q')E(P'-Q') + 2(P'-Q')E(P'+Q')E(P'-Q') >= 0.
4. *Reflection positivity.* (X_+, X_-) has the law of (U+Z, U+Z') with U ~ N(0,Q'), Z, Z' ~ N(0,P'-Q')
   independent, so the expectation is E_U (E_Z F(U+Z))^2. The exponential of the cross terms is not expanded.
5. *Monotonicity.* Translation invariance and `fourier_antitone`. Lattice Fourier modes are the modes of
   the path, so no change of variables is needed.
6. *Limit.* Both models are written on one space with the same standard Gaussians, amplitudes sigma_k (modes) and
   tau_k (lattice), both with squares <= L/(8M k^2). tau_k -> sigma_k for each k, dominated convergence gives
   L^2 convergence uniformly in time, and exp(g int cos) is bounded and Lipschitz. The Gaussian zero mode,
   wrapped on the circle, tends to the uniform one in total variation.

## Hypothesis on package 1

None. J4-J6 (charge expansion) are not used and are not proved in this package; J4 and J6 are proved in package 1
(`charge_rep`, `Lat.Tests.gas_limit`), and so is J7 (`Lat.r_le`). Of J5 only the existence of the limit of `PK` is
proved; its expression as a charge series in continuous time was dropped because nothing uses it.

## Check of Lemma 9.3 in the paper

No gap; the proof is correct. Two steps are terse (none is an error):
- "the potential is periodic, so P_eps(w) -> P(w)": needs that the wrapped Gaussian zero mode becomes uniform
  (`wrap`) and that eps also changes the other modes, continuously.
- The lemma is about the continuum path measure; the formal target is lim P_K. That the limit exists is now proved.
The formal proof replaces (F2), (F3) and the continuum step; it does not verify these two theorems.
The formula in the M1 line of BLUEPRINT.md is correct as written.

## Lines for BLUEPRINT.md

Section 1, replace J5 and add J5a:

| J5a | `Lat.tendsto_PK`, `Lat.tendsto_rK`: the limit K -> infinity of `PK`, `rK` exists; r >= 0. Part 1 of the statement | PROVED | - | - |
| J5 | K -> infinity in J4: the limit equals the charge series | dropped, not used | - | - |

Section 6, replace M1 and M3:

| M1 | `Lat.lattice_rp`: reflection positivity about a bond, symbol A(w^)+eps. Friction by `Lat.friction_mixture`; action to covariance by `Lat.crossM_inv_psd`; `gaussian_rp` | PROVED | - |
| M3 | `Lat.lemma_9_3`: lim P_K(w_k) nonincreasing in k >= 1 | PROVED | - |

Section 7: M3 no longer depends on J5; J5a feeds `main_theorem` directly.

## Lines for Schmid.lean

    import Schmid.LatticeKernel
    import Schmid.GaussianRP
    import Schmid.ReflectionPositivity
    import Schmid.CosCompare
    import Schmid.UVLimit
    import Schmid.UVConv
    import Schmid.Transfer
    import Schmid.MonotoneLimit

## Lines for Audit.lean

    #print axioms Schmid.Lat.friction_mixture
    #print axioms Schmid.Lat.crossM_action
    #print axioms Schmid.Lat.crossM_inv_psd
    #print axioms Schmid.Lat.crossM_cov
    #print axioms Schmid.gaussian_rp
    #print axioms Schmid.Lat.lattice_rp
    #print axioms Schmid.Lat.lattice_antitone
    #print axioms Schmid.cos_compare
    #print axioms Schmid.wrap
    #print axioms Schmid.Lat.exists_limit
    #print axioms Schmid.Lat.lattice_sub
    #print axioms Schmid.Lat.PK_eq
    #print axioms Schmid.Lat.tendsto_PK
    #print axioms Schmid.Lat.lemma_9_3
    #print axioms Schmid.Lat.tendsto_rK

## Line for GAPS.md

- **Lemma 9.3.** Machine-checked for lim P_K by a time lattice; (F2) and (F3) are not used. No gap found.
