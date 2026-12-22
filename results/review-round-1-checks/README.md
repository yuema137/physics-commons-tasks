# Checks of arguments supplied in the first review round (2026-12-21)

The reviews of our Physics Commons proposals supplied several short arguments and stronger baselines. Before relying
on them in the revised statements we rechecked each one. This folder holds the computations; the table says what was
checked and how.

| Issue | Claim from the review | How we checked it | Result |
|---|---|---|---|
| #4231 → #4913 | the entropy s is not concave (ε = 1/100) | derived the two inequalities (Q ≤ 100 m² for radial densities from the shell-averaged kernel; h(ρ) ≤ log ∫_B e^{15w} − 15m from the Gibbs variational principle), then `nonconcavity_constants.py` | confirmed: ∫_B e^{15w} = 35.3 ≤ 64; sup bound −1.067 < −1; lower bounds −12.94 > −13.2 and 3.113 > 3 |
| #4194 | e_P > −0.11446 and f(2.21) < 2e_P | reconstructed the bound from sharp HLS, sharp Hausdorff–Young and Hölder; found our own three-Gaussian trial function; `bipolaron_certificate.py` (40 digits; two independent implementations of the energy agree) | confirmed: e_P ≥ −0.114454; P_{2.21}[ψ] = −0.229570; margin 6.6×10⁻⁴ |
| #4198 | β₁ ≥ (4/3) log(4 − 2√2) | read Kiani's Lemma 3.1 and Proposition 3.2; derived ‖D_U‖ ≤ (e^{3β/4} − 1)^{\|U\|} for whole bonds from the Taylor expansion; `separability_weights.py` for the weights; positivity for all n proved from the recurrence | confirmed; the method stops exactly at t* = 3 − 2√2 |
| #4198 | four-site ring entangled for β > log 2; witness crossings | exact diagonalization for L = 4, 6, 8, 10 (in the issue thread) | confirmed: 0.6931, 0.6984, 0.6986, 0.6986; energy witness 1.2576, equal to Wang's T = 1.5903 in his convention |
| #4164 | bounded full orbits outside the trapping region reduce to the fixed point q⁻ | `henon_exterior.py`: pruning on a 1/64 grid leaves 6 boxes around q⁻, all with x ≤ −1.5625; there \|d_{n+1}\| ≥ 3.125\|d_n\| − 0.3\|d_{n−1}\| forces two bounded full orbits to coincide | confirmed (floating point with padding, not interval arithmetic) |
| #4227 | no real eigenvalue for large k: ‖K(ν + λ + ikξ_z)⁻¹‖_{∞→∞} < 1300/√(2k) | checked the logic; `resolvent_bound.py` evaluates sup_ξ ∫(k₁ + k₂)/\|ν − ν₀ + ikη_z\| with Grad's kernels (constant of k₂ fixed by the collision-invariant identity) | the inequality holds with a wide margin (0.0008 at k = 10⁶); numerically the integral is below 1 from k ≈ 330 |
| #4227 | gap estimate giving k_c ≥ 0.67 | arithmetic only | **not reproduced**: we could not reconstruct the derivation |
| #4225 | short-time bound; free diffusion with a weight | derived both in full (energy balance σ = (γ/T)(⟨v²⟩ − T/m); velocity Fisher information m/T from the stationary entropy balance; conditional Cramér–Rao; Hölder; Cauchy–Schwarz; law of total variance) | confirmed |
| #4193 | 0 < λ₁ ≤ (√1201 − 11)/2 − 8/3 | read Leonov et al., Definition 2, Theorem 3(2), Eq. (20), Lemma 2, and Araújo et al., Theorem B and Corollary 4 | confirmed |
| #4192 | runs on one wing are bounded | read Luzzatto–Melbourne–Paccaut, Section 2; a Lorenz-like expanding map has no fixed point in (0, 1], so x − f(x) is bounded below there | confirmed for the one-dimensional map; Tucker's sections not read |
| #4197 | time range starts at λ⁻² | derived the bound (4d/3)T²; read Eq. (2.13) of arXiv:2611.27707 and Theorem 1.1 of arXiv:2506.06468 | confirmed |
| #4199 | all milestones follow for the Gaussian profile | checked the change of measure and Hölder step; read Kirkpatrick–Nawaz, Theorem 3 | confirmed |
| #4200 | odd subspace at L = 22 | read arXiv:0709.2944, Section 2 | confirmed (quoted sentence found) |
| #4195, #4912 | p_c < 2/3 strictly; λ_c ≤ 1.9413 (Konno 1997) | read the abstracts of Liggett (1995, two papers) and Bezuidenhout–Grimmett (1990) | **not confirmed**: we could not find Konno's text, and could not check that Liggett's survival statement includes p = 2/3 |
