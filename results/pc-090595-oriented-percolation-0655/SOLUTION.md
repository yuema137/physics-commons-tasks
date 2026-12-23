# PC-90595 — p_c ≤ 0.655 for oriented bond percolation on ℤ² (survival side, top milestone)

**Result.** For oriented bond percolation on ℤ² at p = 131/200 = 0.655 the origin is joined to
infinitely many sites with probability θ(0.655) ≥ 0.2578 > 0. Hence **p_c ≤ 0.655**, which is
the third survival-side milestone (and implies the first two, p_c ≤ 0.665 and p_c ≤ 0.660).

**Form of the proof.** A written proof (Sections 1–7) that reduces the statement to finitely
many inequalities between rational numbers, and a certificate (`cert/certificate.json`, 5.6 kB of
rational data) whose inequalities are checked in exact integer/rational arithmetic by
`cert/verify.py` (standard-library Python, about 2 seconds). No floating point enters any check.

**Relation to earlier work (details in Section 9).** The proof uses the set function and the
exact one-step drift identity of L. Eriksson's unrefereed working paper *Oriented bond
percolation on the square lattice below 0.65675* (airr.science, ARR-2026-23Y8JZVEBX91S9BN v1,
2026-12-21), which claims p_c < 0.65675; these parts are re-proved here in full (Lemmas 1–3)
and are credited to that paper. What is new here is the estimate of the interior term: the
chain points are exposed one at a time, so that *every* interior point is bounded by a
backward-exploration probability with exact two-sided boundary corrections (Lemmas 4–5), the
resulting non-geometric chain sum is put in closed form (Lemmas 7–9), and ten layers are used.
This reaches 0.655, which that paper does not claim and which, in our floating-point tests, its
own estimate does not reach with 5 to 9 layers.

Contents: 1 model; 2 the set function; 3 one step and the drift identity; 4 layers and
exposure; 5 the coefficient condition; 6 closed form, majorants, the quadratic and the tail;
7 proof of the theorem; 8 the certificate and what the program checks; 9 what is and is not
established, relation to the two working papers; 10 reproduction; 11 draft submission fields.

---

## 1. Model

Sites are (x, n) ∈ ℤ² with x + n even; each site has bonds to (x − 1, n + 1) and (x + 1, n + 1),
open independently with probability p. Put y = (x + n)/2. Then level n is a copy of ℤ and the
site y at level n has bonds to the sites y and y + 1 at level n + 1. For a finite A ⊂ ℤ let A_n
be the set of sites of level n reached by open paths from A at level 0, and write P^A, E^A.
A site y of level n + 1 belongs to A_{n+1} iff the bond from y is open and y ∈ A_n, or the bond
from y − 1 is open and y − 1 ∈ A_n. Different sites y use disjoint bonds.

θ(p) := P^{{0}}(A_n ≠ ∅ for all n). If θ(p) > 0 then with positive probability the origin is
joined to a site of every level, hence to infinitely many sites, so p_c ≤ p.

Throughout: 1/2 < p < 1, s = 1 − p, w = s²/p², m = 1/p². For a bounded function f of finite
subsets of ℤ put (𝒯f)(A) = E^A f(A_1). 𝒯 is linear and positive, and (𝒯ⁿf)(A) = E^A f(A_n).

**Theorem.** θ(131/200) ≥ 0.2578. Consequently p_c ≤ 131/200 = 0.655.

## 2. The set function F (Eriksson, eqs. (1)–(3))

**Hypothesis (H).** (a_n)_{n≥1} is a real sequence with a_1 = w, a_n ≥ a_{n+1} ≥ 0 for all n, and
Σ a_n < 1. Put u_0 = 1, u_h = 1 − Σ_{i≤h} a_i, ρ = 1 − Σ_{i≥1} a_i > 0. Then 1 = u_0 ≥ u_1 ≥ … ≥ ρ.

For a finite list x_1 ≤ x_2 ≤ … ≤ x_n of integers (repetitions allowed) let W be the n × n matrix
with W_{αβ} = u_{x_β − x_α} for α ≤ β and 0 for α > β (unit diagonal, hence invertible). The left
weights ℓ and right weights v are defined by ℓᵀW = 1ᵀ and Wv = 1, i.e.

  ℓ_β = 1 − Σ_{α<β} ℓ_α u_{x_β − x_α},    v_α = 1 − Σ_{β>α} u_{x_β − x_α} v_β,

and F(list) := 1ᵀW⁻¹1 = Σ ℓ_β = Σ v_α; F(∅) := 0.

**Lemma 1.** Under (H): (a) ℓ_β ≥ 0 and v_α ≥ 0. (b) 1 ≤ F ≤ 1/ρ for a nonempty list. (c) F of a
list equals F of the set of its points. (d) ℓ_β depends only on x_1, …, x_β, and v_α only on
x_α, …, x_n.

*Proof.* (a) ℓ_1 = 1. Let β ≥ 2 and ℓ_α ≥ 0 for α < β. Since u is nonincreasing and x_β ≥ x_{β−1},
Σ_{α<β} ℓ_α u_{x_β − x_α} ≤ Σ_{α≤β−1} ℓ_α u_{x_{β−1} − x_α} = 1, the last equality being the
defining relation at β − 1 (its diagonal term is ℓ_{β−1}u_0). So 0 ≤ ℓ_β ≤ 1. The argument for v
is the mirror image. (b) F ≥ ℓ_1 = 1. The defining relation at β = n gives
1 = Σ_{α≤n} ℓ_α u_{x_n − x_α} ≥ ρ Σ ℓ_α. (c) If x_β = x_{β−1} the inequality in (a) is an equality,
so ℓ_β = 0; removing the entry β from the list then leaves all other ℓ's unchanged (they solve
the same recursion), so F is unchanged. Repeat until no repetition is left. (d) is read off the
recursions. ∎

## 3. One step and the exact drift identity (Eriksson, eqs. (4)–(9))

Let B = {i_1 < … < i_n} be finite and nonempty. Each i ∈ B has two *slots*, (i,1) at position i
and (i,2) at position i + 1 (the targets of its two bonds). List the 2n slots in the order
(i_1,1), (i_1,2), (i_2,1), …; their positions are nondecreasing. Let K_B be the 2n × 2n upper
triangular matrix with diagonal entries 1/p and entries u_{x_β − x_α} for slots α < β.

**Lemma 2.** Under (H), (𝒯F)(B) = 1ᵀK_B⁻¹1. The solution v̄ of K_B v̄ = 1 is nonnegative and
v̄_α depends only on the slots β ≥ α.

*Proof.* Let χ_α be the indicator that the bond of slot α is open; these are independent with
mean p, and B_1 is the set of positions of the retained slots (χ_α = 1). By Lemma 1(c), F(B_1) is
F of the list of retained slots, i.e. the sum of its right weights. Extend these weights by
v_α := 0 on slots that are not retained. Then for every slot α

  v_α = χ_α (1 − Σ_{β>α} u_{x_β − x_α} v_β),

and v_β, β > α, is a function of (χ_γ)_{γ≥β} only, hence independent of χ_α. Taking expectations,
v̄_α := E v_α satisfies v̄_α = p(1 − Σ_{β>α} u_{x_β − x_α} v̄_β), i.e. K_B v̄ = 1, and
(𝒯F)(B) = E Σ v_α = 1ᵀv̄. v̄ ≥ 0 by Lemma 1(a); the dependence is clear from the triangular
system. ∎

For h ≥ 1 define

  G_h = p² a_{h+1} − s² a_h,   L_h = s a_h + p a_{h+1},   e_h = a_h − a_{h+1}.

Under (H), L_h ≥ 0 and e_h ≥ 0.

**Lemma 3 (drift identity).** Assume (H). Let ℓ be the left weights of B, let v̄ be as in Lemma 2
and g_j := v̄_{(j,1)} + v̄_{(j,2)} for j ∈ B. Then

  (𝒯F − F)(B) = Σ_{i<j, i,j∈B} ℓ_i ( G_{j−i} − N_B(i,j) ) g_j,

  N_B(i,j) = Σ_{k≥1} Σ_{i<x_1<…<x_k<j, all x_a ∈ B} m^{−k} L_{x_1−i} ( Π_{a=1}^{k−1} e_{x_{a+1}−x_a} ) L_{j−x_k}.

Moreover ℓ_i ≥ 0 depends only on B ∩ (−∞, i] and g_j ≥ 0 depends only on B ∩ [j, ∞).

*Proof.* Write K_B in 2 × 2 blocks indexed by B. The diagonal block is D_0 = [[1/p, u_1],[0, 1/p]]
with u_1 = 1 − w; the block (i, j), h = j − i > 0, is M_h = [[u_h, u_{h+1}],[u_{h−1}, u_h]]; blocks
below the diagonal vanish. With R = [[p, s],[1, −1]] and S = [[s, 1],[p, −1]] (det S = −1) a direct
multiplication, using p + s = 1 and p²w = s², gives

  R D_0 S = [[1, 0],[0, m]],    R M_h S = [[u_h − G_h, L_h],[−L_h, −e_h]].

(Entries of R D_0 S, with u_1 = 1 − w, p²w = s², 1 − p = s, 1 − s = p:
(1,1) = s + p(p u_1 + s/p) = 2s + p² − s² = 2s + (p − s) = 1;
(1,2) = 1 − p u_1 − s/p = (1 − p) − s(1 − s)/p = s − s = 0;
(2,1) = s/p + p u_1 − 1 = s(1 − s)/p − (1 − p) = s − s = 0;
(2,2) = 2/p − u_1 = (2p − p² + s²)/p² = 1/p². Entries of R M_h S:
2ps u_h + s²u_{h−1} + p²u_{h+1} = u_h + s²a_h − p²a_{h+1}; (p u_h + s u_{h−1}) − (p u_{h+1} + s u_h)
= s a_h + p a_{h+1}; s(u_h − u_{h−1}) + p(u_{h+1} − u_h) = −L_h; (u_h − u_{h−1}) − (u_{h+1} − u_h) = −e_h.)
Let v̄ = 𝐒v′ with 𝐒 = diag(S, …, S) and write v′ = (g′_j, b′_j)_{j∈B}. Multiplying K_B v̄ = 1 by
diag(R, …, R) and using R(1,1)ᵀ = (1,0)ᵀ gives

  (W_B − G_B) g′ + L_B b′ = 1,    −L_B g′ + (mI − E_B) b′ = 0,

where W_B is the matrix W of the list B and G_B, L_B, E_B are the strictly upper triangular
matrices with entries G_{j−i}, L_{j−i}, e_{j−i}. From v̄ = 𝐒v′: v̄_{(j,1)} = s g′_j + b′_j and
v̄_{(j,2)} = p g′_j − b′_j, so g′ = g and (𝒯F)(B) = 1ᵀg. E_B is nilpotent, so
(mI − E_B)⁻¹ = Σ_{k≥1} m^{−k} E_B^{k−1} and b′ = (mI − E_B)⁻¹L_B g. Hence (W_B − G_B + N_B) g = 1 with
N_B = L_B (mI − E_B)⁻¹ L_B, whose (i,j) entry is the stated chain sum. Multiplying on the left by
ℓᵀ = 1ᵀW_B⁻¹: 1ᵀg − ℓᵀ(G_B − N_B)g = ℓᵀ1 = F(B). The last assertions are Lemma 1(a),(d) and
Lemma 2. ∎

(An independent exact check: `independent/check_drift_identity.py` confirms the identity, the two
block equations, ℓ ≥ 0 and g ≥ 0 in rational arithmetic for all 255 nonempty B ⊂ {0,…,7} at
p = 2/3 and p = 13/20 with a_k = w/k².)

## 4. Layers, exposure, and one chain point at a time

Fix an integer K ≥ 1 (the number of layers). The *target* of a bond is its upper end; the
site (y, t), 1 ≤ t ≤ K, is the target of two bonds, from (y, t−1) and from (y−1, t−1).

**Backward exploration.** For a site x of level K put C_0 = {x} and let C_{a+1} be the set of
sites z of level K − a − 1 having an open bond to some site of C_a. Then x ∈ A_K iff C_K ∩ A ≠ ∅.
A site of C_a has the form x − b with 0 ≤ b ≤ a, where b is the number of bonds of the second
kind (from y − 1 to y) on a path from it to (x, K).

**Definition.** For h, h′ ∈ {1, 2, …} ∪ {∞}, under i.i.d. bonds,

  f_{h,h′} := P( C_K = ∅, and for every 1 ≤ a ≤ K − 1 every site x − b of C_a has b < h and a − b < h′ ),
  φ(h, h′) := 1 − f_{h,h′}.

Since b ≤ a ≤ K − 1 in the condition, f_{h,h′} = f_{min(h,K), min(h′,K)}. Reflection exchanges the
two kinds of bonds, so f_{h,h′} = f_{h′,h} (not used; the program computes all pairs).
f_{∞,∞} = P(C_K = ∅) = P^{{0}}(A_K = ∅), because the backward exploration from one site is the
mirror image of the forward process from one site.

**Lemma 4 (one point).** Let −∞ ≤ c_L < x < c_R ≤ +∞, A finite, and let E be the set of sites
(y, t), 1 ≤ t ≤ K, with y ≤ c_L or y ≥ c_R − (K − t). Let ℋ be the σ-field generated by the bonds
whose targets lie in E. Then
(i) A_K ∩ ((−∞, c_L] ∪ [c_R, ∞)) is ℋ-measurable;
(ii) P^A(x ∈ A_K | ℋ) ≤ φ(x − c_L, c_R − x) almost surely.

*Proof.* (i) E is closed under taking parents: if (y, t) ∈ E and t ≥ 2 then (y, t−1), (y−1, t−1) ∈ E
(y ≤ c_L gives y − 1 ≤ c_L; y ≥ c_R − (K − t) gives y > y − 1 ≥ c_R − (K − (t − 1))). By induction on t,
A_t ∩ {y : (y,t) ∈ E} is a function of A and of the bonds with targets in E; take t = K.
(ii) Let ω be the bond configuration, ω′ an independent copy, and ω̂ := ω on bonds with targets
outside E, ω̂ := ω′ on bonds with targets in E. Then ω̂ is i.i.d. with parameter p and independent
of ℋ. Let Ĉ_a be the backward exploration from (x, K) in ω̂. Suppose x ∈ A_K, and let
(y_0, 0), …, (y_K, K) = (x, K) be an ω-open path with y_0 ∈ A; the bond into (y_t, t) has target
(y_t, t), and (x, K) ∉ E. If no (y_t, t), 1 ≤ t ≤ K − 1, lies in E, all bonds of the path have
targets outside E, the path is ω̂-open and Ĉ_K ≠ ∅. Otherwise let t* be the largest t ≤ K − 1
with (y_t, t) ∈ E; the bonds into (y_t, t), t > t*, have targets outside E, so (y_{t*}, t*) ∈ Ĉ_{K−t*},
with 1 ≤ K − t* ≤ K − 1. A site x − b of Ĉ_a lies in E iff b ≥ x − c_L or a − b ≥ c_R − x. Hence
{x ∈ A_K} is contained in the complement of the event defining f_{x−c_L, c_R−x} for Ĉ, whose
probability given ℋ is φ(x − c_L, c_R − x). ∎

**Lemma 5 (chains).** Let A be finite, B = A_K, i < j, and let 𝒟 = 𝒟(i, j) be the σ-field generated
by the bonds whose targets (y, t), 1 ≤ t ≤ K, satisfy y ≤ i or y ≥ j − (K − t). Then
B ∩ ((−∞, i] ∪ [j, ∞)) is 𝒟-measurable, and for all i < x_1 < … < x_k < j, with x_{k+1} := j,

  P^A( x_1, …, x_k ∈ B | 𝒟 ) ≤ Π_{a=1}^{k} φ(x_a − i, x_{a+1} − x_a).

*Proof.* The first statement is Lemma 4(i) with (c_L, c_R) = (i, j). For the second use induction
on k. Let ℋ_1 be the σ-field of Lemma 4 for (c_L, c_R) = (i, x_2). Its set E contains that of 𝒟
(as x_2 ≤ j), so 𝒟 ⊂ ℋ_1; by Lemma 4(i) the event Q = {x_2, …, x_k ∈ B} is ℋ_1-measurable (Q is the
sure event if k = 1); by Lemma 4(ii) P(x_1 ∈ B | ℋ_1) ≤ φ(x_1 − i, x_2 − x_1). Therefore
P({x_1 ∈ B} ∩ Q | 𝒟) = E[1_Q P(x_1 ∈ B | ℋ_1) | 𝒟] ≤ φ(x_1 − i, x_2 − x_1) P(Q | 𝒟), and P(Q | 𝒟) is
bounded by the induction hypothesis for the chain x_2 < … < x_k between i and j. ∎

*Remark.* Eriksson's Lemma 2 bounds the same conditional probability by
q^{k−1}(r + δ_{x_1−i} + δ_{j−x_k}) with q = 1 − s², r ≥ φ(∞,∞), δ_l ≥ f_{∞,∞} − f_{l,∞}: only the first
point is explored, the others get the two-parent bound q. Lemma 5 explores every point and
uses the exact two-sided probability; each factor is at most q.

## 5. The coefficient condition

Let φ̂ : {1,…,K}² → [0,1] with φ̂ ≥ φ, extended by φ̂(h, h′) := φ̂(min(h,K), min(h′,K)). Under (H)
define, for n ≥ 1 (with x_{k+1} := n; N̄_1 = 0),

  N̄_n := Σ_{k≥1} Σ_{0<x_1<…<x_k<n} m^{−k} L_{x_1} ( Π_{a=1}^{k−1} e_{x_{a+1}−x_a} ) L_{n−x_k} Π_{a=1}^{k} φ̂(x_a, x_{a+1} − x_a).

**Proposition 6.** Assume (H) and G_n ≥ N̄_n for all n ≥ 1. Then 𝒯^{K+1}F ≥ 𝒯^K F on all finite sets,
and θ(p) ≥ ρ (1 − f_{∞,∞}) > 0.

*Proof.* Fix a finite A and put B = A_K. By the Markov property and Lemma 3 (for B = ∅ the
identity of Lemma 3 reads 0 = 0: F(∅) = 0 = (𝒯F)(∅) and the sum is empty),

  (𝒯^{K+1}F − 𝒯^K F)(A) = E^A (𝒯F − F)(B) = Σ_{i<j} E^A[ 1{i,j ∈ B} ℓ_i g_j ( G_{j−i} − N_B(i,j) ) ],

a finite sum over i < j in A + {0,…,K}. Fix i < j. The factor 1{i,j∈B} ℓ_i g_j is nonnegative and
𝒟(i,j)-measurable (Lemma 3, Lemma 5); it is read as 0 when i ∉ B or j ∉ B. On {i, j ∈ B},
N_B(i,j) is the sum over all chains i < x_1 < … < x_k < j in ℤ of the nonnegative weights
m^{−k} L (Π e) L times the indicator 1{x_1,…,x_k ∈ B}; by Lemma 5, φ ≤ φ̂ and translation by i,
E[N_B(i,j) | 𝒟(i,j)] ≤ N̄_{j−i} ≤ G_{j−i}. So every term of the sum is nonnegative.
Applying the positive operator 𝒯^{n−K}: 𝒯^{n+1}F ≥ 𝒯ⁿF for n ≥ K. By Lemma 1(b), for n ≥ K,
P^A(A_n ≠ ∅) ≥ ρ E^A F(A_n) = ρ (𝒯ⁿF)(A) ≥ ρ (𝒯^K F)(A) ≥ ρ P^A(A_K ≠ ∅). For A = {0} the events
{A_n ≠ ∅} decrease to survival, and P^{{0}}(A_K ≠ ∅) = 1 − f_{∞,∞}. ∎

## 6. Closed form, majorants, the quadratic, the tail

All series are formal power series in z; ⪯ is coefficientwise inequality. For a sequence with
a_1 = w put U(z) = Σ_{h≥0} a_{h+1} z^h. Then

  L(z) := Σ_{h≥1} L_h z^h = (p + sz)U − pw,   e(z) := Σ_{h≥1} e_h z^h = w + (z − 1)U,
  G(z) := Σ_{h≥1} G_h z^h = (p² − s²z)U − s².

Put R_g := φ̂(K, g) and r := φ̂(K, K), so R_g = r for g ≥ K.

**Definition (prefix polynomials).** From a_1, …, a_K (hence L_g, e_g for g ≤ K − 1) and φ̂ define

  J_L(z) = Σ_{g=1}^{K−1} (R_g − r) L_g z^g,     J_e(z) = Σ_{g=1}^{K−1} (R_g − r) e_g z^g,

and, for x = K − 1, K − 2, …, 1 (sums over 1 ≤ g ≤ K − 1 − x use the polynomials already defined),

  α_x  = φ̂(x,K) + (1/m) Σ_{g=1}^{K−1−x} φ̂(x,g) e_g z^g α_{x+g},
  α′_x = Σ_{g=1}^{K−1} (φ̂(x,g) − φ̂(x,K)) L_g z^g + (1/m) Σ_{g=1}^{K−1−x} φ̂(x,g) e_g z^g α′_{x+g},
  γ_x  = − φ̂(x,K) Σ_{g=1}^{K−1−x} e_g z^g + Σ_{g=K−x}^{K−1} (φ̂(x,g) − φ̂(x,K)) e_g z^g + (1/m) Σ_{g=1}^{K−1−x} φ̂(x,g) e_g z^g γ_{x+g},

  Λ = Σ_{x=1}^{K−1} L_x z^x α_x,   Λ_0 = Σ_{x=1}^{K−1} L_x z^x α′_x,   Γ = (1/m) Σ_{x=1}^{K−1} L_x z^x γ_x − Σ_{x=1}^{K−1} L_x z^x.

All five polynomials have zero constant term. (In `certificate.json` and the program they are
called J, K, Lam, Lam0, Gam.)

**Lemma 7 (closed form of the chain sum).** For any sequence with a_1 = w, N̄(z) := Σ_{n≥1} N̄_n z^n is

  N̄ = (1/m)(Λ L + Λ_0) + ( Λ e/m + Γ + L ) · (rL + J_L) / (m − r e − J_e).

*Proof.* For 1 ≤ x ≤ n − 1 let H_n(x) be the sum over the chains with first point x_1 = x of
m^{−(k−1)} (Π e) L_{n−x_k} Π φ̂. Splitting according to the second point,

  H_n(x) = φ̂(x, n−x) L_{n−x} + (1/m) Σ_{y=x+1}^{n−1} φ̂(x, y−x) e_{y−x} H_n(y),   N̄_n = (1/m) Σ_{x=1}^{n−1} L_x H_n(x).

For x ≥ K, φ̂(x, g) = R_g, so by downward induction on x, H_n(x) = Ĥ_{n−x}, where
Ĥ_d = R_d L_d + (1/m) Σ_{g=1}^{d−1} R_g e_g Ĥ_{d−g}. With 𝓛 := Σ_g R_g L_g z^g = rL + J_L and
𝓔 := Σ_g R_g e_g z^g = re + J_e this reads Ĥ(z) = 𝓛 + 𝓔Ĥ/m, i.e. Ĥ = m𝓛/(m − 𝓔) (the constant
term of 𝓔 is 0). For 1 ≤ x ≤ K − 1 let H_x(z) := Σ_{n>x} H_n(x) z^{n−x}; then

  H_x = Σ_{d≥1} φ̂(x,d) L_d z^d + (1/m) Σ_{g=1}^{K−1−x} φ̂(x,g) e_g z^g H_{x+g} + (1/m) ( Σ_{g≥K−x} φ̂(x,g) e_g z^g ) Ĥ.

Since φ̂(x,d) = φ̂(x,K) for d ≥ K, the first sum is φ̂(x,K) L(z) + Σ_{d<K}(φ̂(x,d) − φ̂(x,K)) L_d z^d and
Σ_{g≥K−x} φ̂(x,g) e_g z^g = φ̂(x,K) e(z) − φ̂(x,K) Σ_{g<K−x} e_g z^g + Σ_{g=K−x}^{K−1} (φ̂(x,g) − φ̂(x,K)) e_g z^g.
By downward induction on x, H_x = α_x L + α′_x + (1/m)(α_x e + γ_x) Ĥ. Finally

  N̄ = (1/m) [ Σ_{x<K} L_x z^x H_x + (L − Σ_{x<K} L_x z^x) Ĥ ] = (1/m) [ ΛL + Λ_0 + ( Λe/m + Γ + L ) Ĥ ]. ∎

**Lemma 8 (majorants).** Assume (H), and let Ĵ_L, Ĵ_e, Λ̂, Λ̂_0, Γ̂ be polynomials with zero
constant terms and Ĵ_L ⪰ J_L, Ĵ_e ⪰ J_e, Λ̂ ⪰ Λ, Λ̂_0 ⪰ Λ_0, Γ̂ ⪰ Γ. Then N̄ ⪯ N̂, where

  N̂ := (1/m)(Λ̂ L + Λ̂_0) + ( Λ̂ e/m + Γ̂ + L ) · (rL + Ĵ_L) / (m − r e − Ĵ_e).

*Proof.* Under (H), L ⪰ 0 and e ⪰ 0. (1) ΛL + Λ_0 ⪯ Λ̂L + Λ̂_0. (2) 0 ⪯ 𝓛 = rL + J_L ⪯ rL + Ĵ_L
and 0 ⪯ 𝓔 = re + J_e ⪯ re + Ĵ_e (𝓛, 𝓔 have the nonnegative coefficients R_gL_g, R_ge_g), so
0 ⪯ 𝓛/(m − 𝓔) = Σ_{k≥0} 𝓛𝓔^k/m^{k+1} ⪯ (rL + Ĵ_L)/(m − re − Ĵ_e) =: X̂. (3) The prefactor
Π := Λe/m + Γ + L equals Σ_{x<K} L_x z^x C_x + Σ_{x≥K} L_x z^x, where C_x := (1/m)(α_x e + γ_x) is the
coefficient of Ĥ in H_x; by its recursion, C_x = (1/m) Σ_{g≥K−x} φ̂(x,g) e_g z^g +
(1/m) Σ_{g<K−x} φ̂(x,g) e_g z^g C_{x+g} ⪰ 0. So Π ⪰ 0, and Π̂ := Λ̂e/m + Γ̂ + L ⪰ Π. Hence
Π·𝓛/(m − 𝓔) ⪯ Π·X̂ ⪯ Π̂·X̂. ∎

**Lemma 9 (the quadratic).** Let r > 0 and let Ĵ_L, Ĵ_e, Λ̂, Λ̂_0, Γ̂ be polynomials with zero
constant terms. For a formal series U, with L, e, G as above,

  G (m − re − Ĵ_e) − (1/m)[ Λ̂ (mL − Ĵ_e L + e Ĵ_L) + Λ̂_0 (m − re − Ĵ_e) ] − (Γ̂ + L)(rL + Ĵ_L) = − r z U² + Y U − Z   (∗)

with polynomials Y, Z, Y(0) = 1, Z(0) = w. The equation r z U² − Y U + Z = 0 has a unique formal
solution, U_k = Z_k + r Σ_{i=0}^{k−1} U_i U_{k−1−i} − Σ_{i≥1} Y_i U_{k−i}; it has U_0 = w, and for
a_n := U_{n−1}:
(a) G = N̂ as formal series;
(b) a_n = (Y_n + b_n)/(2r) for n ≥ 1, where P := Y² − 4rzZ and √P = 1 − Σ_{n≥1} b_n z^n is the formal
square root with constant term 1 (2b_n = Σ_{i=1}^{n−1} b_i b_{n−i} − P_n).

*Proof.* The left side of (∗) is a polynomial of degree 2 in U with polynomial coefficients. Its
U² coefficient is −r(z − 1)(p² − s²z) − r(p + sz)² = −rz, because
(z − 1)(p² − s²z) + (p + sz)² = z(p + s)² = z; the terms with Λ̂ and Λ̂_0 are linear in U. The
values Y(0) = 1, Z(0) = w follow by setting z = 0 (and are checked by the program for the
certificate, which expands (∗) exactly). (a) For the solution, (∗) vanishes; since
N̂ (m − re − Ĵ_e) = (1/m)[Λ̂(L(m − re − Ĵ_e) + e(rL + Ĵ_L)) + Λ̂_0(m − re − Ĵ_e)] + (Γ̂ + L)(rL + Ĵ_L)
and L(m − re − Ĵ_e) + e(rL + Ĵ_L) = mL − Ĵ_eL + eĴ_L, this says (G − N̂)(m − re − Ĵ_e) = 0; the
series m − re − Ĵ_e has constant term m (e(0) = w − U_0 = 0), so G = N̂. (b) (2rzU − Y)² = P and
2rzU − Y has constant term −1, so 2rzU − Y = −√P; compare coefficients of zⁿ. ∎

**Lemma 10 (tail of the square root; after Eriksson, Section 4.2).** Let
P = 1 − c_1 z + Σ_{i=2}^{D} c_i z^i with c_1 > 0, c_i ≥ 0, c_1 > Σ_{i≥2} i c_i and P(1) > 0, and let
√P = 1 − Σ b_n z^n. Let D ≥ 2, n_0 ≥ 3D/2, n_0 > D, and κ > 1 be such that

  (1 − 3/(2n_0)) c_1 − Σ_{i=2}^{D} c_i κ^{i−1} ≥ 1/κ,   and   0 < b_k ≤ b_{k−1} ≤ κ b_k  for n_0 − D + 1 ≤ k ≤ n_0 − 1.

Then for all n ≥ n_0: 0 < b_n ≤ (1 − P(1)) b_{n−1} and b_{n−1} ≤ κ b_n. Moreover P > 0 on [0,1],
Σ b_n < ∞ and S(1) := 1 − Σ b_n > 0.

*Proof.* Let S = √P = Σ σ_k z^k, σ_0 = 1, σ_k = −b_k. From S² = P, 2PS′ = P′S. The coefficient of
z^{n−1}, for n > D, gives 2 Σ_{i=0}^{D} P_i (n − i) σ_{n−i} = Σ_{i=1}^{D} i P_i σ_{n−i}, i.e.
b_n = −Σ_{i=1}^{D} P_i (1 − it) b_{n−i} with t = 3/(2n):

  b_n = (1 − t) c_1 b_{n−1} − Σ_{i=2}^{D} (1 − it) c_i b_{n−i}.

Let n ≥ n_0 and assume 0 < b_k ≤ b_{k−1} ≤ κ b_k for n − D + 1 ≤ k ≤ n − 1 (true for n = n_0). Then
b_{n−1} ≤ b_{n−i} ≤ κ^{i−1} b_{n−1} for 2 ≤ i ≤ D, and 0 ≤ 1 − it ≤ 1 for i ≤ D because n ≥ 3D/2. Hence
b_n ≤ b_{n−1}[c_1 − Σ c_i − t(c_1 − Σ i c_i)] ≤ (1 − P(1)) b_{n−1} and
b_n ≥ b_{n−1}[(1 − t)c_1 − Σ c_i κ^{i−1}] ≥ b_{n−1}[(1 − 3/(2n_0))c_1 − Σ c_i κ^{i−1}] ≥ b_{n−1}/κ > 0.
So the assumption holds for n + 1, and the claim follows by induction. Since 0 < P(1) and
b_n > 0, 0 ≤ 1 − P(1) < 1, so Σ b_n converges geometrically; S converges absolutely on the closed
unit disc and S² = P there. On [0,1], P′(z) ≤ −c_1 + Σ i c_i < 0, so P ≥ P(1) > 0; S is continuous,
real and nonvanishing on [0,1] with S(0) = 1, hence S(1) > 0. ∎

## 7. Proof of the Theorem

Take p = 131/200, K = 10, the table φ̂ and the polynomials Ĵ_L, Ĵ_e, Λ̂, Λ̂_0, Γ̂ of
`cert/certificate.json`, r = φ̂(10,10) = 673098847717/10¹², and let (a_n) be the sequence of
Lemma 9. The program `cert/verify.py` establishes, in exact arithmetic (Section 8):

- [A] φ̂(h,h′) ≥ 1 − f_{h,h′} for all h, h′ ∈ {1,…,10}, 0 ≤ φ̂ ≤ 1, and r > 0;
- [B] the expansion (∗): U² coefficient −rz, Y(0) = 1, Z(0) = w; deg Y = 19, deg Z = 27; the five
  hatted polynomials have zero constant term;
- [C] a_1 = w; a_n = (Y_n + b_n)/(2r) and a_n > a_{n+1} > 0 for n ≤ 62;
- [D] the hatted polynomials dominate coefficientwise the polynomials J_L, J_e, Λ, Λ_0, Γ computed
  from a_1, …, a_10 and φ̂ by the Definition of Section 6;
- [E] P = Y² − 4rzZ has degree D = 38, P(0) = 1, c_1 = 1.0244… > 0, c_i ≥ 0 (2 ≤ i ≤ 38),
  c_1 > Σ i c_i = 0.0832…, P(1) = 2.9976 × 10⁻³ > 0; with n_0 = 60 and κ = 2:
  (1 − 3/120)c_1 − Σ c_i 2^{i−1} = 0.7270 ≥ 1/2, and 0 < b_k ≤ b_{k−1} ≤ 2b_k for 23 ≤ k ≤ 59;
  deg Y < n_0;
- [F] Y(1) < 2r, with 1 − Y(1)/(2r) = 0.38312…, and (1 − Y(1)/(2r))(1 − f_{∞,∞}) ≥ 2578/10000.

*(H) holds.* a_1 = w by [C]. By Lemma 10 and [E], b_n > b_{n+1} > 0 for n ≥ 59; for n > deg Y = 19,
a_n = b_n/(2r) by Lemma 9(b); with [C] this gives a_n > a_{n+1} > 0 for all n ≥ 1. By Lemma 9(b)
and absolute convergence, Σ_{n≥1} a_n = (Y(1) − 1 + Σ b_n)/(2r) = (Y(1) − S(1))/(2r) < Y(1)/(2r) < 1
by Lemma 10 and [F]. So ρ = 1 − Σ a_n > 1 − Y(1)/(2r) > 0.38312.

*The coefficient condition holds.* By (H), [D] and Lemma 8, N̄ ⪯ N̂; by Lemma 9(a), N̂ = G. With
Lemma 7 this is G_n ≥ N̄_n for all n ≥ 1, for the function φ̂ ≥ φ of [A].

*Conclusion.* By Proposition 6 and [F], θ(131/200) ≥ ρ(1 − f_{∞,∞}) > (1 − Y(1)/(2r))(1 − f_{∞,∞})
≥ 0.2578 (the exact value of the last product is 0.257879…). ∎

## 8. The certificate and what the program checks

`cert/certificate.json` contains: p = 131/200, K = 10; the 10 × 10 table φ̂ (rationals with
denominator dividing 10¹²; index 10 stands for "no restriction"); the five polynomials (58
nonzero rational coefficients, denominators dividing 10¹⁵). It was produced by
`cert/make_certificate.py`, which rounds 1 − f up to 12 decimals and rounds the polynomials of
Section 6 up with a relative slack 10⁻⁹; how it was found plays no role in the proof.

`cert/verify.py` (with `cert/exact.py`; Python standard library only):

- recomputes f_{h,h′} exactly for all 100 pairs: integer transfer over the occupied sets of the
  backward exploration (at most 2¹⁰ states per layer), common denominator 200¹³⁰;
  `cert/test_layers.py` cross-checks this routine against an explicit enumeration for K ≤ 5 (all
  pairs) and against the six integer parts printed in Eriksson's paper for p = 2627/4000, K = 5;
- expands (∗) symbolically with rational polynomial arithmetic, solves the recursion of Lemma 9
  for a_1, …, a_63 and the square-root recursion for b_1, …, b_63 as exact rationals;
- evaluates the Definition of Section 6 and compares coefficients ([D]);
- checks the list [A]–[F] of Section 7;
- two redundant consistency checks, not used in the proof: [G1] G_n = N̂_n for 1 ≤ n ≤ 40 by
  truncated series arithmetic directly from the formula for N̂; [G2] N̄_n ≤ G_n for 1 ≤ n ≤ 40 with
  N̄_n computed from its definition in Section 5 by the recursion for H_n(x). The smallest relative
  slack (G_n − N̄_n)/G_n is 9.3 × 10⁻¹⁰, as expected from the rounding.

Output: `cert/verify_output.txt` (31 checks, "ALL CHECKS PASSED").

## 9. What is and is not established

**Established (proof above plus exact computation):** θ(0.655) ≥ 0.2578 for oriented bond
percolation on ℤ², hence p_c ≤ 0.655. All three survival-side milestones of PC-90595
(0.665, 0.660, 0.655) follow. The bound is consistent with the numerical value 0.6447002
(Jensen 1999; value quoted from the problem page, the paper was not opened), as the problem
page requires of an upper bound.

**Not established / limits.**
- No formal (Lean) verification. The paper proof (Sections 1–7) was checked line by line by the
  solver and independently by a second agent; the computation is exact but in Python.
- The extinction-side milestones are not addressed.
- Nothing below 0.655 is claimed. Floating-point exploration (not a proof; recorded in `log.md`) indicates
  that this method, with more layers, stops near 0.6543; the limiting factor is the correlation
  of chain points with the endpoint i (the boundary terms φ̂(x, ·) for x < K).
- Strict inequality p_c < 0.655 is not claimed here. It would follow from θ(p_c) = 0
  (Bezuidenhout–Grimmett 1990, a paper we did not open). It could presumably also be obtained
  by a continuity argument in p, as at the end of Section 5.2 of Eriksson's paper. That would
  need a separate treatment of the comparisons that hold with equality at p = 131/200, for
  instance the three table entries (1,1), (1,2), (2,1), where φ̂ = 1 − f exactly (there 1 − f, the
  probability of an increasing event, does not increase when p decreases). This is not carried
  out here; the program checks the single value p = 131/200.
- Of Liggett (1995) we read only the abstract (as given in the OpenAlex record of the DOI;
  the publisher's site refused an automated download); nothing from it is used in the proof.

**Relation to the two unrefereed working papers of L. Eriksson (airr.science, 2026-12-21).**
- *Oriented bond percolation on the square lattice below 0.65675*, ARR-2026-23Y8JZVEBX91S9BN v1,
  https://airr.science/papers/ARR-2026-23Y8JZVEBX91S9BN/versions/v1/ (claims p_c < 2627/4000).
  Taken from it, with credit, and re-proved here: the set function F and its bounds (his (1)–(3),
  our Lemma 1); the two-slot formula and the exact drift identity (his (4)–(9), our Lemmas 2–3);
  the idea of conditioning on the bonds that determine the two endpoint weights and bounding
  interior occupation by a backward exploration (his Lemma 2; our Lemma 4 is the two-sided exact
  version); the device of enforcing equality in a coefficientwise comparison and solving a
  quadratic; the square-root tail induction (his Section 4.2; our Lemma 10 with a general ratio κ).
  New here: (i) Lemma 5, the one-point-at-a-time exposure of the chain, which replaces his bound
  q^{k−1}(r + δ + δ) by a product of exploration probabilities over all chain points; (ii) exact
  two-sided probabilities instead of the union bound; (iii) the closed form of the resulting
  chain sum (Lemmas 7–9); with it the U² coefficient is exactly rz, so a_n = b_n/(2r) beyond
  deg Y and no zero of a denominator has to be cancelled; (iv) K = 10 layers; (v) the value
  0.655 < 0.65675. In our floating-point tests (not a proof) his chain bound, with the best
  admissible J and 5 to 9 layers, fails at p = 0.6565 and below
  (numbers in `log.md`; the partner's independent probe, `independent/probe_reach_0655.py`,
  agrees). We have not
  verified his Theorem 1 as stated, nor his Lean files; our theorem implies his bound on p_c, by
  a longer computation.
- *Survival below two thirds in planar oriented bond percolation*, ARR-2026-6C3ET639J88HMA25 v1,
  https://airr.science/papers/ARR-2026-6C3ET639J88HMA25/versions/v1/ (claims p_c ≤ 0.6659, which
  is above the first milestone 0.665). A different one-step method; read, not used.
- Neither paper had been submitted to Physics Commons when this was written (issue search for
  "PC-090595", "PC-90595", "oriented percolation" on 2026-12-22: only the proposal #4195).

**Independent checks.** Lemma 5 and the quadratic with U² coefficient rz were found
independently by the partner agent (mirror-image exposure order; `independent/APPROACH.md`) before it
saw this solution. Its exact recomputations are recorded in `log.md` and `independent/`.

## 10. Reproduction

Requirements: Python ≥ 3.9, standard library only (tested with Python 3.9.6, 3.12.0 and 3.14.5 on macOS).

```
cd cert
python verify.py                 # exact verification of certificate.json; about 2 s
                                 # (from the package root: python cert/verify.py cert/certificate.json)
python test_layers.py            # cross-checks of the layer table routine
python make_certificate.py       # (optional) regenerate certificate.json from scratch
```

Expected last lines of `python verify.py`:

```
ALL CHECKS PASSED  (31 checks)
Conclusion: theta(131/200) >= 0.257879 > 0, hence p_c <= 131/200 = 0.655
```

Non-rigorous floating-point sanity tests (numpy; the scripts are not part of this package, the
results are recorded in `log.md`): the exact table against an independent floating-point routine
(difference 1.7 × 10⁻¹⁶), Lemma 5 against exact joint probabilities for several chains, and
𝒯^{11}F − 𝒯^{10}F > 0 by direct evaluation for nine small initial sets.
