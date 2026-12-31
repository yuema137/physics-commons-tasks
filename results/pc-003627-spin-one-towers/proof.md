# Volume-uniform local persistence on a staggered bimagnon tower

English draft for bilingual review. Numbers L refer to [the Chinese baseline](original-zh.txt). See [model limits and prior work](SOURCES.md) and [verification boundaries](README.md).

## Statement (L2–17)

Consider N≥1 spin-one sites on an open chain or an even periodic chain, with

    H₀ = Σ_{r=1,3} J_r Σ_j (Sˣ_j Sˣ_{j+r} + Sʸ_j Sʸ_{j+r})
         + h Σ_j Sᶻ_j + D Σ_j (Sᶻ_j)².

Use only valid bonds between distinct sites, with periodic indices modulo N. J₃ may vanish. More generally allow opposite-color XY bonds of uniformly bounded strength, range and incidence on this one-dimensional geometry. The field h is uniform. Couplings are real and uniformly bounded. Each bond joins opposite signs of (−1)ʲ; for a different two-coloring use its signs in both the tower and the site gauge.

Let V=Σᵢ vᵢ, with self-adjoint terms of nonempty supports Xᵢ of diameter ≤r₀, size ≤k, norm ≤J and at most b terms incident on each site. The bounds are independent of N. Drop scalar terms. A finite-range term anchored at each site has this incidence property, whereas unbounded repetitions at a site need not. If only the sum is self-adjoint, replace each term by (vᵢ+vᵢ†)/2 **before** defining truncations, retaining the original support bounds without increasing norms. Let O be self-adjoint on fixed support Y of size q with ‖O‖≤M.

Let P project orthogonally onto the **entire** tower spanned by the normalized vectors

    |n⟩ ∝ [Σ_j (−1)ʲ (S⁺_j)²/2]ⁿ |−1,…,−1⟩,    0≤n≤N.

For any unit ψ in ran P, t≥0 and real |λ|≤1, let Δ_O(t) be the difference of expectations from the **same** ψ under H₀+λV and H₀ at time t. Then

    |Δ_O(t)| ≤ |λ|t [4MJ√(kb m) + 2MJ kq m/N + CM exp(−cR)],        (1)
    R = ⌈a(1+t)⌉,   m = #{i : Xᵢ ⊆ B_R(Y)} ≤ min(bN,C₁(1+t)).

Choose a sufficiently large. Constants depend only on the fixed local bounds, probe size and geometry. With one term per site the total count is at most N; in general b cannot be dropped. We require no translation invariance, tower or magnetization conservation by V, summable correlations or spectral gap.

For a tower eigenstate or stationary tower state, the free expectation equals its initial value. For fixed δ>0 the first time the absolute difference reaches δ (∞ if never) satisfies

    t_δ ≥ c_δ |λ|^(−2/3)

for sufficiently small nonzero λ, simultaneously in all volumes and tower levels. For **nonstationary superpositions** this is only a comparison with the free trajectory, not the initial expectation. Unperturbed oscillations do not count as perturbative deviations.

## 1. The physical tower and the site gauge (L19)

In the Sᶻ basis |+⟩, |0⟩, |−⟩, (S⁺)²/2=|+⟩⟨−|. The XY operator on each opposite-color bond kills ++ and −− and maps both +− and −+ to 00. At fixed outside configuration the two amplitudes have opposite signs, so cancellation holds bond by bond. The energy is DN+h(2n−N); self-adjointness gives [H₀,P]=0 even at accidental degeneracies.

Multiply |+⟩ at site j by (−1)ʲ and leave the other states unchanged. This product unitary preserves supports and norms and converts the tower into the fully symmetric Dicke space on the ± levels. Use the same symbols in the transformed basis. Let Q project onto the space with every site in ± and U_g permute sites for g∈S_N. Then

    P = (1/N!) Σ_g U_g Q.

This is not the symmetric projector on all three levels. Only on the tower do we identify H₀ with a scalar plus hΣ_j Sᶻ_j.

## 2. Leakage of an arbitrary partial sum (L21–26)

For W=Σ_{i∈I} vᵢ and m=|I|,

    ‖(1−P)WP‖ ≤ 2J√(kb m).                                         (2)

Fix a tower unit vector φ and put xᵢ=vᵢφ, w_{gj}=U_g Q xⱼ. Realify the Hilbert space, taking real parts of inner products. Orthogonal projection and permutation averaging give

    ‖(1−P)Wφ‖² = (1/N!) Σ_g Σ_{i,j∈I} (⟨xᵢ,xⱼ⟩−⟨xᵢ,w_{gj}⟩).

Fix i,g. If Xᵢ misses **both** Xⱼ and gXⱼ, the summand vanishes. Indeed (1−Q)xᵢ has at least one zero level in Xᵢ and none outside; such components on disjoint supports are orthogonal. The two inner products thus reduce to ⟨Qxᵢ,Qxⱼ⟩ and ⟨Qxᵢ,w_{gj}⟩. Extend the restriction of g to Xⱼ to a permutation τ fixing Xᵢ pointwise: within the complement of Xᵢ the remaining domain and image complements have equal cardinality. Symmetry of φ and commutation of Q with permutations give U_τ Qxᵢ=Qxᵢ and U_τ Qxⱼ=U_g Qxⱼ. Isometry proves equality.

Every remaining j meets Xᵢ∪g⁻¹Xᵢ. There are at most 2kb per row, each difference bounded in absolute value by 2J². The square is at most 4J²kb m; take the supremum over φ. This fixed-permutation row count needs no independence of the long-range-correlated tower state, even for small N or overlapping supports.

## 3. Slow local response inside the tower (L28–30)

For a local operator A write A° for its ± block on its support, acting in the two-level space Q, not a nonlocal extension to the full space. Let T(A°) be its permutation conjugation average there. It preserves the symmetric space and restricts to PAP on it. Set B=POP restricted to ran P, K=H₀ restricted to ran P and B_s=e^{isK} B e^{−isK}. By §1, B_s is the restriction of the permutation average of O° after longitudinal site rotations. Rotation does not enlarge support.

For one vᵢ use independent uniform permutations of the two supports. Their overlap probability is ≤kq/N by the union bound over pairs of sites, each pair having coincident images with probability 1/N. This holds even fixing the first permutation. Overlapping commutators have norm ≤2JM, others vanish, and restriction cannot increase norm. Thus uniformly for real s,

    ‖[PWP restricted to ran P, B_s]‖ ≤ 2JM kq m/N.                    (3)

Average first, then take the commutator on the common invariant space. A commutator of compressions cannot simply be replaced by the compression of a commutator.

## 4. Two exact interpolations (L32–34)

Fix the final time t and W=V_R, the sum of terms entirely inside the stated ball. Write H_R=H₀+λW, A=PWP restricted to ran P and φ_s=e^{−is(K+λA)}ψ embedded in the full space. On 0≤s≤t,

    f(s)=e^{−i(t−s)H_R}φ_s,
    f′(s)=iλ e^{−i(t−s)H_R}(1−P)Wφ_s.

By (2), ‖f(t)−f(0)‖≤2|λ|tJ√(kb m). The expectation difference for unit vectors costs at most 2M times their distance. Next put g(s)=⟨φ_s,B_{t−s}φ_s⟩. Then g′(s)=iλ⟨φ_s,[A,B_{t−s}]φ_s⟩. Equation (3) gives |g(t)−g(0)|≤2|λ|tJM kq m/N. Adding gives the first two terms in (1). There is no Dyson truncation and the projected state need not stay close to the initial ray.

## 5. Truncation and time scale (L36,41)

Truncate only V, keeping H₀ on the full chain. Put τ_H^u(O)=e^{iuH}Oe^{−iuH}. Differentiate τ_{H₀+λV}^s(τ_{H_R}^{t−s}(O)) and integrate. The norm difference is bounded by

    |λ| ∫₀ᵗ Σ_{i∉I} ‖[vᵢ,τ_{H_R}^{t−s}(O)]‖ ds.

The local parameters of H_R are uniform in N,R and |λ|≤1. A finite-range Lieb–Robinson bound controls distant terms by a constant times MJ exp(vt−μ dist(Xᵢ,Y)). Each omitted support has distance >R−r₀. In one dimension the count per distance shell is uniformly bounded for fixed Y. Take a>2v/μ and a>2r₀+2. Summing the geometric tail gives the last term in (1); if the ball covers the chain there is no tail.

Specifically, apply [Theorem 2.3, (2.11)–(2.12)](https://arxiv.org/abs/1004.2086v1) with F_μ(d)=exp(−μd)/(1+d)² for fixed μ>0. The support sum has at most kq site pairs. Equation (2.15) gives the exponential decay form, not the specific constants below. Set S=1+2Σ_{l≥1}(1+l)⁻². One convolution leg has length ≥d/2; C_F=8S is a uniform upper bound on the convolution constant. For total range ρ and per-site sum of interaction norms bounded by D_* (the H₀ bound plus bJ), the weighted norm is ≤K_* = D_* exp(μρ)(1+ρ)². The path series allows v=2C_F K_* as the coefficient of time in the exponent, and single-term bound 2MJkq exp(vt−μd). Assign each term to a nearest site, giving ≤2bq terms per positive shell. One may take

    c=μ/2,    C=4Jkbq² exp(μr₀)/(1−exp(−μ)),    C₁=bq(2a+3).

Here m≤bq(2R+1); small chains only reduce shell sizes. Since m/N≤b, (1) gives |Δ_O(t)|≤C₂|λ|t√(1+t). For 0≤t≤u|λ|^(−2/3) this is at most C₂(u|λ|^(1/3)+u^(3/2)). Choose u small, then |λ| small, to make it strictly below δ. No thermodynamic limit is taken first.

## 6. Application and a thermal comparison (L38–39)

The bound applies directly to any fixed O satisfying the problem's thermal separation, without computing ETH. For even N at half filling take D=0 and O=(Sᶻ_j)². Its tower expectation is 1. The normalized full-space trace gives H₀ mean energy zero and O mean 2/3. Disjoint local terms have zero trace covariance and each meets only boundedly many others. Hence the trace energy variance is O(N). By Chebyshev the fraction p outside |E|≤N^(2/3) is O(N^(−1/3)). Splitting the trace bounds the difference between the window and total means by 2Mp without requiring O to commute with H₀. The window mean tends to 2/3, leaving room for fixed δ<1/3 at sufficiently large even N.

This is a **full-space H₀** comparison only. It does not supply a prescribed symmetry-sector or perturbed equilibrium reference. Nonintegrability is not needed for the estimate and is not certified by level statistics here. Application to the original scar question still requires its physical hypotheses.

## 7. Scope and a preliminary example (L43–45)

The argument extends to a tower carried by site unitaries to the above symmetric space with a uniform sum of one-site generators on it, with arbitrary off-tower dynamics subject to invariance and the uniform locality bounds. It neither treats all nonintegrable scars nor proves a general inverse-linear lifetime or optimality of 2/3.

In the preliminary example after the site gauge, X flips ± and kills 0. The tower restriction of Σ_j X_j is 2J_x with half-filled variance N(N+2)/2. Yet product evolution compares the q sites of O at cost ≤2Mq|λ|t. Adding a single-site |0⟩⟨+| plus its adjoint costs at most another 2M|λ|t by full-space Duhamel. This already gives Ω(1/|λ|) there, so it is not our main witness. Summing the zero-creating term over all sites instead gives orthogonal outputs by zero position; leakage is √N on all-plus and √(N/2) at half filling. This tests only the general order in (2), not the local lifetime. See [the formalization map](README.md).

## 8. Main witness: double raising and lowering on every adjacent bond (L47–53)

In the transformed basis use an open chain N=2n≥6 and T_j=|+⟩⟨−|_j. Set

    V=Σ_{j=1}^{N−1}(T_j T_{j+1}+T_j† T_{j+1}†).

This is **not XX**: each bond converts only ++ to −− and −− to ++. There is no exchange between +− and −+ and no diagonal term. Each bond has norm 1, with k=b=2 and r₀=1. Undoing the gauge reverses every bond sign. No extra zero-creating term is needed. Adding one norm-one zero-creating term per site would change b to 3 without changing the following n+2 projection.

Write B=binom(N,n), C′=binom(N,n+2). Each output string with n+2 pluses has amplitude in V|n⟩ equal to its number of ++ bonds divided by √B: each such bond has a unique preimage. The strings +^(n+2) −^(n−2) and +^(n+1) − + −^(n−3) have n+1 and n such bonds, respectively. The output is not symmetric, so (1−P)V|n⟩≠0, including at n=3.

Counting by bonds instead gives A=(N−1)binom(N−2,n), choosing n pluses among the remaining sites. Counting the proportions of negative pairs in inputs and positive pairs in outputs gives

    d=⟨n+2|V|n⟩=A/√(BC′)>0,    NA=B n(n−1)=C′(n+1)(n+2),
    d²=n(n−1)(n+1)(n+2)/N²,
    d/N=√[(1−1/n)(1+1/n)(1+2/n)]/4 → 1/4.

Disjoint bonds have zero individual means. A contributing product must raise on one and lower on the other; both orientations together give 2 binom(N−4,n−2)/B → 1/8. At radius N the ball covers the chain, the reduced state is pure and F_Q=4 Var(V)≥4d². Thus F_Q is neither O(N) nor o(N²). This uses a single orthogonal channel for the lower bound, not a disjoint-XX coefficient or a small-ball mixed-state variance.

## 9. What an exactly tower-preserving finite-range sum cannot remove (L55–57)

Let L be a finite sum of linear terms of diameter ≤r with two sites a,b at distance >r, and require **L ran P ⊆ ran P**. For this proof, neither knowing only that L maps the chosen input into the tower nor replacing L by PLP suffices to establish these hypotheses. On an open chain N−1>r suffices for the distant pair; fixed-range families eventually meet this condition. No translation symmetry or self-adjointness is needed here.

For z∈ℂ let u=|−⟩+z|+⟩. Expand L u^⊗N using u,|+⟩ as the code basis. Whole-tower preservation makes the output symmetric and in the code. Any coefficient with a |+⟩ basis excitation at both a and b vanishes: every term misses at least one of them, leaving u there. Extend the basis by |0⟩ when extracting coefficients termwise. Symmetry then eliminates every component with at least two excitations.

Take the complex-linear functional ℓ_w=(w,1) in the −,+ order, without conjugating the variables. For each z, G=ℓ_w^⊗N L u^⊗N has a factor (w+z)^(N−1). Monic division in ℂ[z][w] gives remainder coefficients vanishing for every z, hence bivariate divisibility. Each variable has degree at most N in G by construction, so a nonzero quotient has degree at most one in each. No monomial of total degree N−2 occurs. In particular,

    [w^(N−n−2) z^n]G = √(BC′) ⟨n+2|L|n⟩ = 0,

with the corresponding binomial normalizations for any 0≤n≤N−2.

For the alternative recurrence let f_r(z) be the amplitude of any fixed string with r pluses in the output. Apply ⟨+|−z⟨−| at each distant site, fixing r pluses elsewhere. Termwise vanishing gives f_{r+2}−2zf_{r+1}+z²f_r=0. This implies [z^n]f_{n+2}=0; multiplying that coefficient by √(C′/B) gives the normalized matrix element. The recurrence consequences, not the physical identification of its hypotheses, are checked in Lean.

## 10. Two distinct restrictions on subtraction and frame changes (L59)

**One-site generators.** A sum of one-site terms cannot change two sites, even without tower preservation. The frame argument below is restricted to such generators; it does not cover entangling changes of frame.

**Finite-range subtraction.** For a more general finite-range sum the argument requires a pair farther apart than the range and exact preservation of the **whole tower**, as in §9. It does not follow merely from L|n⟩ belonging to the tower.

In either allowed class the n→n+2 matrix element vanishes. For self-adjoint L in these classes and any scalar c, ‖(V−L−c)|n⟩‖≥d. Taking c to be the mean gives F_Q(V−L)≥4d² in the half-filled pure state. A simultaneous static local basis change leaves QFI invariant. A differentiable product frame starting at the identity adds only a one-site sum initially. For a near-identity static change with one-site-sum generator G, the first-order term i[G,H₀] also has zero matrix element since both endpoints are eigenstates and G has no such element.

This obstructs only direct uses requiring low initial QFI. PVP can cancel the matrix element but is not such a local sum; §§3–4 instead prove slow local response to it. We do not rule out general time-dependent frames, different towers, approximate references, weight optimization or cancellations specific to O. A global-state obstruction supplies no upper bound on local persistence.
