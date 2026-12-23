# PC-090541: certified enclosure of the PQGT1T2′ relaxation energy, half-filled periodic 4×4 Hubbard model

Problem: Physics Commons PC-090541, accepted proposal issue #3743 (t = 1, U = 4, periodic 4×4 lattice, 32 bonds,
N↑ = N↓ = 8, no singlet constraint, no energy shift). Task: enclose the optimum E* of the PQGT1T2′ relaxation
defined there in an interval of width at most 1e-5, with a dual cone decomposition for the lower endpoint and a
feasible moment functional for the upper endpoint, every identity and positivity test exact or rigorously enclosed.

## 1. Result

    b  ≤  E*  ≤  u,        u − b = 4.633e-7  <  1e-5

    b = −47631048086822349605 / 3458764513820540928  = −13.771116216932…   (lower endpoint)
    u = −15504897944169701 / 1125899906842624        = −13.771115753664…   (upper endpoint)

Rounded outward: **E* ∈ [−13.7711162170, −13.7711157536]**.

* Upper endpoint: `cert/primal_4x4.json`, an exact rational two-particle reduced density matrix (172 orbit values
  plus 5 one-body values over a common denominator). `verify.py primal` proves in exact integer arithmetic that it
  defines a functional on the quotient and that all P, Q, G, T1, T2′ moment matrices are positive semidefinite.
* Lower endpoint: `cert/dual_4x4.json.gz`, 58 exact rational multiplier matrices. `verify.py dual` proves in exact
  arithmetic that they are positive definite and that H − b equals the corresponding cone element (plus an explicit
  diagonally dominant P-type term) on every symmetric functional; Section 5 explains why this is a cone
  decomposition of H − b·I modulo the kernel.
* The floating-point interior-point solve that produced the certificates (not part of the proof) ended at primal
  −13.771116051376, dual −13.771116111403.

SHA-256: `faec6376…f6ea951` (primal_4x4.json), `9e9c8558…5dfdaf334` (dual_4x4.json.gz); full digests in
`logs/SHA256SUMS`.

## 2. Conventions

The 4×4 torus (Z/4)² is the hypercube graph Q₄: write each coordinate in Gray code (0,1,2,3 → 00,01,11,10); sites are
b ∈ {0,…,15} and nearest neighbours differ in exactly one bit (16·4/2 = 32 bonds). Spin orbital P = 16·spin + b,
spin 0 = ↑. For a functional ℓ:

    G4[p,q,r,s] = ℓ(a†_p a†_q a_r a_s),      D1[p,q] = ℓ(a†_p a_q),      ℓ(1) = 1.

    ℓ(H) = − Σ_{x~y, s} (D1[xs,ys] + D1[ys,xs]) + 4 Σ_x G4[x↑, x↓, x↓, x↑].

𝓗 = Λ⁸(C¹⁶) ⊗ Λ⁸(C¹⁶) is the sector, Π its projector.

## 3. Mathematical statements used

### Lemma 1 (the quotient). 
Let 𝒜₄ be the normally ordered polynomials of degree ≤ 4 and K = {A ∈ 𝒜₄ : ΠAΠ = 0}. A linear functional on the
monomials of 𝒜₄ vanishes on K if and only if (i) it vanishes on every monomial that changes N↑ or N↓, and
(ii) for all same-spin pairs (p,q) of spin s (s′ the other spin):

    Σ_j G4[p_s, j_s, j_s, q_s] = 7·D1[p,q],     Σ_j G4[p_s, j_s′, j_s′, q_s] = 8·D1[p,q],     Σ_p D1[p_s,p_s] = 8·ℓ(1).

*Proof.* Non-conserving monomials map 𝓗 into another sector, so they lie in K and K is the sum of their span and
K_c = K ∩ (conserving polynomials). The conserving monomials are 1, the 512 a†_p a_q (same spin), and the quartic
ones: 120² (↑↑), 120² (↓↓), 16⁴ (↑↓): total 94849. The relations
R0_s = Σ_p a†_{ps}a_{ps} − 8, R1 = Σ_j a†_{ps}a†_{js′}a_{js′}a_{qs} − 8a†_{ps}a_{qs},
R2 = Σ_j a†_{ps}a†_{js}a_{js}a_{qs} − 7a†_{ps}a_{qs} lie in K_c because on 𝓗 they equal
a†_p N̂_{s′} a_q − 8a†_p a_q = 0 and a†_p N̂_s a_q − 7 a†_p a_q = a†_p a_q (N̂_s − 8) = 0.
They span a space of dimension ≥ 1025, because R0_↑, the 512 relations R1 and the 512 combinations 8·R2 − 7·R1 are
independent: only R0_↑ has a constant term; the R1 have distinct quadratic monomials a†_p a_q; the 8·R2 − 7·R1 are
purely quartic and independent (for p ≠ q the
same-spin monomial a†_p a†_j a_j a_q occurs in no other relation; for p = q the 16 "stars" Σ_{j≠p} n_p n_j per spin
are independent vectors on the edges of K₁₆).
Conversely dim(Π 𝒜₄ Π) ≥ 93824 = 94849 − 1025. Indeed let O_k ⊂ End(Λ⁸C¹⁶) be the span of the restrictions of the
monomials a†_I a_J with |I| = |J| = k. These restrictions are linearly independent for k ≤ 2: writing
a†_I a_J = ± a†_{I∖J} a_{J∖I} Π_{k∈I∩J} n_k, a vanishing combination gives, for fixed disjoint A = I∖J, B = J∖I of
size m, a function f on the (k−m)-subsets of the remaining 16−2m orbitals with Σ_{K′⊂C} f(K′) = 0 for all
(8−m)-subsets C; the inclusion matrices of (k−m)-subsets in (8−m)-subsets of a (16−2m)-set have full column rank
(exact determinants in `tests/lemma_inclusion.py`), so f = 0. Hence
dim O_1 = 256, dim O_2 = 14400, and O_0 = C·1 ⊂ O_1 ⊂ O_2 by the relations. With complements O_1 = O_0 ⊕ W_1,
O_2 = O_1 ⊕ W_2 (dimensions 1, 255, 14144), Π𝒜₄Π = O_2⊗O_0 + O_1⊗O_1 + O_0⊗O_2 contains the direct sum
W_2⊗O_0 ⊕ W_1⊗O_0 ⊕ O_0⊗O_0 ⊕ W_1⊗W_1 ⊕ O_0⊗W_1 ⊕ O_0⊗W_2 of dimension 14144+255+1+65025+255+14144 = 93824.
So dim K_c = 1025 and K_c is exactly the span of the relations. ∎

So a functional on the quotient is a spin-resolved 2-RDM (G4 antisymmetric in (p,q) and in (r,s), Sz-conserving,
G4[s,r,q,p] = conj G4[p,q,r,s]) satisfying the contraction identities; D1 and ℓ(1) are determined by it.

### Lemma 2 (blocks). 
Split B, D, C, L by the change (ΔN↑, ΔN↓) they produce. Products of components with different changes do not
conserve the sector, so modulo K each quadratic form is the direct sum of its sector blocks. The blocks are
(ℓ of X_a† X_b for P, Q, G, one-body; ℓ of X_a† X_b + X_b X_a† for T1, T2):

| block | basis X_a | dimension |
|---|---|---|
| g1, h1 | a_{i↑}; a†_{i↑} | 16, 16 |
| Paa, Pab | a_{i↑}a_{j↑} (i<j); a_{i↑}a_{j↓} | 120, 256 |
| Qaa, Qab | a†_{i↑}a†_{j↑} (i<j); a†_{i↑}a†_{j↓} | 120, 256 |
| G00 | a†_{i↑}a_{j↑}, a†_{i↓}a_{j↓} (and the constant 1, see Lemma 3) | 512 (+1) |
| Gpm | a†_{i↑}a_{j↓} | 256 |
| T1aaa, T1aab | a_{i↑}a_{j↑}a_{k↑} (i<j<k); a_{i↑}a_{j↑}a_{k↓} (i<j) | 560, 1920 |
| T2a | a†_{i↑}a_{j↑}a_{k↑} (j<k), a†_{i↓}a_{j↓}a_{k↑} (and L = a_{k↑}, see Lemma 3) | 6016 (+16) |
| T2b | a†_{i↓}a_{j↑}a_{k↑} (j<k) | 1920 |

and their images under the global spin flip ↑↔↓. For a spin-flip invariant ℓ the flipped blocks are the same
matrices. For real G4 the matrices are real symmetric, and positivity for complex coefficients is equivalent to
positivity of the real symmetric matrix.

### Lemma 3 (structural null vectors; T2′ = T2 in this sector). 
(a) N̂↑ − 8 and N̂↓ − 8 annihilate 𝓗, so in the G00 block with the constant, the vectors N̂_s − 8·1 are null for
every ℓ on the quotient, and the form is determined by its restriction to span{a†a} modulo N̂↑ − N̂↓.
(b) n_k = Σ_i a†_{i↑}a_{i↑}a_{k↑} − Σ_i a†_{i↓}a_{i↓}a_{k↑} + a_{k↑}: its cubic part C₀ satisfies C₀†Π = 0
(a†_k(N̂↑ − N̂↓) acting on 𝓗 gives 8 − 8) and (C₀ + a_k)Π = (7 − 8 + 1)a_kΠ = 0. Hence (C₀, L = a_k) is a null
vector of the T2′ form (C+L)†(C+L) + CC† for every ℓ on the quotient, every (C, L) is equivalent to some (C′, 0),
and the T2′ cone equals the plain T2 cone C†C + CC† modulo K.
Neither statement is assumed by the verifier: check P4 confirms both null-vector identities exactly at the
certificate point, for every symmetry sector, on the blocks that include 1 and L.

### Lemma 4 (symmetry). 
Let Γ be generated by the 384 automorphisms of Q₄ acting on site labels, the global spin flip, and complex
conjugation in the site basis. Γ preserves H, Π, the degree filtration and each of the three families, so it maps
feasible functionals to feasible functionals with the same energy, and the average of a feasible functional over Γ
is feasible with the same energy. Γ-invariant functionals on the quotient form an affine space of dimension 166
(172 orbit values of G4, 5 of D1, 11 independent linear relations from Lemma 1). (Particle-hole symmetry is not
used in the certificates.)

### Lemma 5 (reduction by the bit-flip group). 
Let T = (Z/2)⁴ act by b ↦ b⊕t; ρ(t) is the induced signed permutation of a block basis. For a T-invariant ℓ the
block matrix M commutes with ρ(t). For the character χ_w(t) = (−1)^{|w∧t|} let V_w have the nonzero columns
Σ_t χ_w(t) ρ(t) e_a, a running over orbit representatives; columns have disjoint supports, and all V_w together
span the block. Then V_wᵀ M V_w = 16·B_w with B_w := M[reps_w, :]·V_w, and M ⪰ 0 iff B_w ⪰ 0 for all 16 w. All
entries are integer combinations of G4 and D1 entries. Reduced sizes: T2a 376, T2b 120, T1aab 120, T1aaa 35, G00 32
(31 for w = 0), Gpm 16, Pab/Qab 16, Paa/Qaa 8 (absent for w = 0), g1/h1 1.

### Lemma 6 (exact positivity test). 
For a symmetric integer matrix A, an integer matrix W and positive integers p_i: if S = WᵀAW satisfies
p_i S_ii > Σ_{j≠i} p_j |S_ij| for all i, then diag(p) S diag(p) is strictly diagonally dominant with positive
diagonal, so S ≻ 0, W is nonsingular and A ≻ 0. W is obtained by rounding floating-point eigenvectors; the test
itself is integer arithmetic (FLINT `fmpz_mat` products, Python integers).

## 4. Upper endpoint (primal certificate)

`cert/primal_4x4.json` gives ℓ by one value per Γ-orbit. `verify.py primal` checks, all exactly:

* P1: the contraction and trace identities of Lemma 1 on the full tensors, for both spins;
* P2: invariance under the generators of Q₄-automorphisms and spin flip, antisymmetry, G4[s,r,q,p] = G4[p,q,r,s],
  Sz conservation;
* P3: for each of the 12 block types and each of the 16 characters, B_w is symmetric and positive definite by
  Lemma 6, and the reduced dimensions add up to the block dimension (6016 of 6016 for T2a, …, 511 of 512 for G00);
* P4: Lemma 3 at this ℓ: the w = 0 block of G with the constant is symmetric, has the two null vectors, and its
  remaining part is the G00 block; the T2′ block with L (377 per character) is symmetric, has the null vector with
  nonzero L-component, and its C-part is the T2a block (a symmetric matrix with a positive definite leading block
  and a null vector outside that block's coordinate space is positive semidefinite);
* the energy, evaluated in two ways, giving u exactly.

By Lemmas 1–5 this ℓ is a functional on the quotient, ℓ(1) = 1, nonnegative on all three families, so E* ≤ u.
The point is the solver's primal iterate moved by 1e-8 towards the maximally mixed sector state and rounded to
multiples of 2⁻⁶⁰ in the 166 free coordinates; smallest eigenvalue estimate 1.2e-10 (T2a), largest
dominance ratio in Lemma 6: 3.7e-7.

## 5. Lower endpoint (dual certificate)

`cert/dual_4x4.json.gz` gives symmetric rational matrices X_k (entries are multiples of 2⁻⁶⁰) for the 58 pairs
k = (block type, w), w ∈ {0, 1, 3, 7, 15} (one character per weight; other characters and the spin-flipped blocks
are not needed). `verify.py dual` checks, all exactly:

* D0: the 172 + 5 orbit values parametrise exactly the Γ-invariant tensors (connected components of the signed
  generator graph, computed independently of the orbit code), and the 166-parameter family y = y₀ + N z is exactly
  the solution set of the contraction and normalisation relations (rank 11). Only the easy direction of Lemma 1
  (these relations hold for every functional on the quotient) is needed here;
* D1: every X_k is positive definite (Lemma 6; largest dominance ratio 1.8e-2);
* D2: the affine functional ρ(ℓ) = ℓ(H) − Σ_k ⟨X_k, B_k(ℓ)⟩ on the 166-dimensional affine space of Γ-invariant
  functionals, as exact rationals: constant −13.771116210753…, absolute coefficients summing to 2.2e-8. The
  non-constant part is written as ⟨R_ab, P_ab(ℓ)⟩ + ⟨R_aa, P_aa(ℓ)⟩ with explicit symmetric rational R on the full
  256- and 120-dimensional P blocks (each orbit variable is an entry of one of them), λ = max absolute row sum of
  R, and tr P_ab(ℓ) = 64, tr P_aa(ℓ) = 28 are verified as identities on the affine space. Z′ = λ·1 + R is
  diagonally dominant with nonnegative diagonal, hence PSD.

Therefore, for every Γ-invariant functional ℓ on the quotient,

    ℓ(H) − b = Σ_k ⟨X_k, B_k(ℓ)⟩ + ⟨Z′_ab, P_ab(ℓ)⟩ + ⟨Z′_aa, P_aa(ℓ)⟩,   b = ρ₀ − 64 λ_ab − 28 λ_aa,

with total shift 64λ_ab + 28λ_aa = 6.2e-9. Each term on the right is ℓ(σ) for an element σ of the cone:
⟨X_k, B_k(ℓ)⟩ = (1/16)⟨V_w X_k V_wᵀ, M(ℓ)⟩ with V_w X_k V_wᵀ ⪰ 0, i.e. a sum of B†B (P, Q, G, one-body),
D†D + DD† (T1) or C†C + CC† (T2′ with L = 0). Let σ̄ be the average of σ_total over Γ (a finite sum of cone
elements, because Γ preserves the cone). For an arbitrary functional ℓ on the quotient,
ℓ(H − b·1 − σ̄) = ℓ̄(H) − b − ℓ̄(σ_total) = 0 with ℓ̄ the Γ-average of ℓ. So H − b·1 − σ̄ lies in the kernel:
**H − b·1 ≡ σ̄ is a cone decomposition modulo the kernel**, and E* ≥ b. (Direct version: for feasible ℓ,
ℓ(H) = ℓ̄(H) = b + ℓ̄(σ_total) ≥ b.)

The multipliers are the solver's dual iterate plus 1e-10·1, rounded to multiples of 2⁻⁶⁰.

## 6. Cross-checks (not part of the proof)

* Formula engine (`v2rdm.py`: automatic Wick normal ordering, degree-6 terms cancel identically) against explicit
  Fock-space operators: all 12 blocks plus the two extended blocks, random states, 4 sites
  (`tests/test_bruteforce.py`) and 8 sites (`tests/test_bruteforce_d3.py`): agreement to 1e-15.
* Same pipeline on smaller hypercubes: 4-site ring, relaxation −2.1027484834 = exact ground energy −2.1027484835;
  cube (8 sites, N↑ = N↓ = 4), relaxation −5.99463373 ≤ exact −5.95423668; certified enclosure
  [−5.994633733192, −5.994633588381] by the same verifier (`cert/*_d3*`).
* Literature: with only P, Q, G the same code gives −14.947776291 and with P, Q, G, T1 −14.512287308, just above the
  exact-arithmetic lower bounds −14.9477773 and −14.5122908 of Daugherty, Ryan, Ward (Zenodo 10.5281/zenodo.23381094,
  §4.2; same sector N↑ = N↓ = 8, no singlet constraint), as required. Their T2 bound −14.0780644 does not include T1
  and is stated there to be affected by early stopping. Anderson et al. (arXiv:1207.4847, Table 4) report −13.7711
  for PQGT1T2′ with S² = 0 imposed; the present optimum without singlet constraint is −13.771116.
* Total spin (observation, not a certified statement about the minimiser): on the sector S² = S₋S₊, so
  ℓ(S²) = 8 − Σ_{i,j} G4[i↓, j↑, i↑, j↓] ≥ 0 for every feasible ℓ. At the certified primal point its exact value is
  201316215 / 4503599627370496 = 4.47e-8 (`tests/spin_s2.py`; the auditor's independent computation gives the same
  4.47e-8). Of this, 4e-8 comes from the 1e-8 shift towards the maximally mixed sector state, where ℓ(S²) = 4; the
  unshifted floating-point solver iterate gives 4.7e-9. So the relaxation's minimiser is, to this accuracy, already
  a singlet, which is why the value agrees with the singlet-constrained −13.7711 of Anderson et al.
* Solve with particle-hole symmetry also imposed on the variables (114 instead of 166): primal −13.771116051271,
  dual −13.771116268 (stopped earlier), same optimum.
* Without T1 (P, Q, G, T2 only) the solver gives primal −13.771116051732, dual −13.771116075168
  (`logs/sdp_d4_PQGT2.log`; an earlier run with a different thread count stopped at −13.771116051018, −13.771116135): at this precision T1
  is not binding once T2 is imposed. (Solver output, not certified.)
* E* ≤ E₀: the certified interval lies below the physical ground energy −13.6218548 (Daugherty et al.), gap 0.1493.
* Independent recomputation by the Gemini partner with its own normal-ordering code
  (`tests/independent_check_partner.py`, output in `logs/independent_check_partner.log`): same exact
  energy fraction for the primal file; contractions exact; smallest eigenvalues of all twelve condition matrices in
  the full site basis positive (smallest 1.1814e-10 in the 6016-dimensional T2 block, equal to the verifier's
  estimate); 16 null vectors of the 6032-dimensional T2′ block; all 58 multipliers positive definite;
  ℓ(H) − Σ_k⟨X_k, B_k(ℓ)⟩ = −13.7711162107 at the certificate point, at the maximally mixed state and at the
  group-averaged Néel configuration, within 1.1e-10 of the exact constant −13.771116210753. Verdict: PASS.

## 7. What is and is not established

Established (exact arithmetic, given the correctness of the verifier code and of Lemmas 1–6):
* E* ∈ [b, u] with the rationals of Section 1, width 4.633e-7.

Not established / limits:
* The verifier is a Python program (`v2rdm.py`, `exact.py`, `verify.py`, about 1000 lines), not a formally verified one. Its
  matrix-element formulas are generated by a normal-ordering routine that is tested against brute-force operators
  on 4 and 8 sites, not proved correct. Lemma 6 relies on FLINT integer matrix products and Python integers.
  Large integers are evaluated through 24-bit limbs in 64-bit arithmetic; a-priori bounds excluding overflow are
  asserted at run time (`exact.py`, `verify.py`).
* Lemma 1 uses exact determinants for the five inclusion matrices (`tests/lemma_inclusion.py`); the rest of the
  proof is by hand.
* The dual identity is verified on Γ-invariant functionals; the decomposition for general functionals is the
  Γ-average described in Section 5, which is not written out as an explicit list of operators.
* T2′ is treated through Lemma 3 (T2′ = T2 modulo the kernel in this sector). On the primal side this is verified
  exactly at the certificate; on the dual side it is not needed (L = 0 is allowed).
* Nothing is claimed about the physical ground energy, compactness of certificates, or other fillings.
* The digits of E* itself beyond the interval are solver output (−13.77111605 to −13.77111611), not certified.

## 8. Reproduction

Tested environment (`logs/ENV.txt`): Python 3.12.14, numpy 2.5.5, scipy 1.18.1, python-flint 0.9.0, macOS arm64
(the certificates were first produced and verified under Python 3.12.0 with the same package versions).
Pass `--python 3.12` to `uv` explicitly: in the audit the unpinned command failed on a host whose default is
Python 3.14. From this directory:

    uv run --python 3.12 --with numpy,scipy,python-flint python verify.py primal cert/primal_4x4.json   # about 4 min, exact upper bound
    uv run --python 3.12 --with numpy,scipy,python-flint python verify.py dual   cert/dual_4x4.json.gz  # about 1 min, exact lower bound

Each run first prints the model it certifies (lattice, number of bonds, t, U, N↑, N↓). Further checks, with the same
prefix `uv run --python 3.12 --with numpy,scipy,python-flint python` written as `PY`:

    PY tests/lemma_inclusion.py                   # determinants for Lemma 1
    PY tests/test_bruteforce.py 2                 # formulas vs explicit operators, 4 sites
    PY tests/test_bruteforce_d3.py                # same, 8 sites
    PY tests/spin_s2.py cert/primal_4x4.json      # exact value of l(S^2) at the certificate (diagnostic)
    PY tests/independent_check_partner.py         # partner's independent float64 recomputation, about 6 min
    PY verify.py primal cert/primal_d3.json       # 8-site cube certificates
    PY verify.py dual   cert/dual_d3.json.gz
    shasum -a 256 -c logs/SHA256SUMS              # file digests

`run_all.sh` (zsh) reruns all of these and all solver logs.

Regenerating certificates from scratch (floating point, about 5 min on 3 cores, then rounding):

    VECLIB_MAXIMUM_THREADS=3 PY sdp.py 4 0 all d4_ph0 1e-10     # writes out/sol_d4_ph0.pkl
    PY make_certs.py out/sol_d4_ph0.pkl d4 1e-8 1e-10           # writes cert/primal_d4.json, cert/dual_d4.json.gz

Small-system pipeline: `PY tests/ed.py 3`, `PY sdp.py 3 0`, `PY make_certs.py out/sol_d3_ph0.pkl d3`.

## 9. Files

`v2rdm.py` (normal ordering, symmetry orbits, block definitions), `exact.py` (exact evaluation, positivity test),
`verify.py` (verifier), `sdp.py` (floating-point interior-point solver), `make_certs.py` (rounding),
`cert/` (certificates), `logs/` (solver and verifier logs), `tests/` (brute-force and lemma checks),
`log.md` (trajectory; condensed from the working notes PLAN.md, DISCUSSION.md, LOG.md, STATUS.md).
