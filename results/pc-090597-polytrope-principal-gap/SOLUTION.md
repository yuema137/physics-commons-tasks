# PC-090597: no principal-gap eigenvalue for the isotropic polytrope with k = 2

Status: complete answer to the accepted statement (issue #4224, milestone 1, k = 2), computer-assisted.
All numerical ingredients are enclosed in Arb ball arithmetic (`cert/cert.py`).

## 0. Result

Model and operator are those of the accepted statement: G = 1, ΔU = 4πρ, f0 = (E0 − E)_+^k with k = 2,
E = |v|²/2 + U0(|x|), isolated regular steady state of finite mass and compact support; L = −𝒯² − ℛ is the
Hadžić–Rein–Straub (HRS) operator A = −D² − B restricted to spherically symmetric functions odd in v, on
H = L²({f0 > 0}, dx dv/|φ′(E)|), with domain D(𝒯²) ∩ H^odd.

**Theorem 1 (k = 2, every E0 < 0).**
1. sup_{D0} T = T(E0, 0) := the radial period of the centre-crossing orbit with E = E0, L = 0 (the limit of
   T(E, L) as (E, L) → (E0, 0)); the supremum is not attained in D0, and T(E, L) < T(E0, 0) on D0.
   Hence λ0 := 4π²/(sup_{D0} T)² = 4π²/T(E0, 0)².
2. For every f ∈ D(L),
       ⟨ℛf, f⟩_H ≤ c (‖𝒯f‖²_H − λ0 ‖f‖²_H)   with c = 0.7876 < 1,
   and therefore
       ⟨Lf, f⟩_H ≥ λ0 ‖f‖²_H + (1 − c)(‖𝒯f‖²_H − λ0‖f‖²_H) ≥ λ0 ‖f‖²_H.
3. σ(L) ⊂ [λ0, ∞), and every eigenvalue of L is strictly larger than λ0. In particular L has no eigenvalue
   in the principal gap (0, λ0), and λ0 itself is not an eigenvalue. Equivalently inf σ(L) = λ0
   = inf σ_ess(L).

In the normalisation y(0) = 1 (y := E0 − U0) the certified values are
T(E0,0) = 2 t1 ∈ 8.3672446232839333 ± 3.0e-17, λ0 ∈ 0.56389053437495803 ± 6.5e-18,
R ∈ 1.6346495996464502873 ± 7.2e-20, M ∈ 0.32408362842375937016 ± 4.6e-21.

The statement does not exclude eigenvalues inside the essential spectrum or in higher gaps (see §9).

Checklist of the problem page ("How an answer can be checked"):
- *rigorous enclosures of the steady state and of sup T, including where it is attained*: §6 (validated
  integration), Theorem 1(1), proved in §7 Step 1 (the supremum is the corner value, approached only as
  (E, L) → (E0, 0));
- *treatment of the singular orbits near the maximiser of T*: there is no singular kernel in this proof. The
  corner enters through one function ψ0 (§4) and the inequality G = δ·A(r) + L·B(r) > 0 of Lemma 5, which
  holds on all of D0 with A, B > 0 certified up to both ends r → 0 and r → R (§5, §6);
- *every λ in the gap is covered*: the inequality is proved at the edge λ0 itself and gives L ≥ λ0 (§7).

## 1. Setting, notation, cited facts

Coordinates for spherically symmetric functions: r = |x|, w = x·v/r, L = |x × v|²; f = f(r, w, L),
dv = (π/r²) dw dL, d(x, v) = 4π² dr dw dL. Ψ_L(r) = U0(r) + L/(2r²), E = w²/2 + Ψ_L(r).
D0 = {(E, L): L > 0, E_min(L) < E < E0}; for (E, L) ∈ D0 the radial motion ṙ = w, ẇ = L/r³ − U0′(r) is
periodic between turning points 0 < r_−(E, L) < r_+(E, L) < R with period T(E, L).

Steady state (k = 2). y := E0 − U0 satisfies y″ + 2y′/r = −4π g(y), g(y) = C2 y_+^{7/2},
C2 = ∫(1 − |v|²/2)_+² dv = 64√2 π/105, so ρ0 = g(y). m(r) = −r² y′(r) is the mass inside r, U0′ = m/r²,
y is strictly decreasing with first zero R, M = m(R), E0 = −M/R. We write
    δ := E0 − E > 0,   |φ′(E)| = 2δ,   κ²(r) := 4πρ0(r) + U0′(r)/r,
and note U0″ + 2U0′/r = 4πρ0, i.e. U0″ + 3U0′/r = κ².

Scaling. If y solves the equation with y(0) = 1 then y_κ(r) = κ y(κ^{5/4} r) solves it with y_κ(0) = κ, and
(x, v) ↦ (κ^{−5/4} x, κ^{1/2} v) carries one steady state to the other (HRS 2022 §3.4). Explicitly,
(V f)(x, v) := κ^{13/8} f(κ^{5/4} x, κ^{−1/2} v) is unitary from H_1 onto H_κ (the Jacobian is κ^{−9/4} and
|φ′| scales by κ), times scale by κ^{−7/4}, so 𝒯_κ = κ^{7/4} V 𝒯_1 V^{−1}, ℛ_κ = κ^{7/2} V ℛ_1 V^{−1},
L_κ = κ^{7/2} V L_1 V^{−1} and T_κ = κ^{−7/4} T_1 on corresponding orbits. Moreover R_κ = κ^{−5/4} R_1,
M_κ = κ^{−1/4} M_1 and E0 = −M_κ/R_κ = κ·(−M_1/R_1), which takes every value in (−∞, 0) exactly once; since
the regular solution of the equation for y is determined by y(0) > 0, every steady state of the statement
is obtained for exactly one κ > 0. All statements of Theorem 1 are invariant under this scaling (λ0 is
multiplied by κ^{7/2}), so we fix y(0) = 1 from now on.

Cited facts (HRS = Hadžić, Rein, Straub, ARMA 243 (2022), arXiv:2102.11672; their D, B, A are our 𝒯, ℛ, L;
the isotropic polytropes (their (2.2) with L0 = 0 = l) with 0 < k < 7/2 are among the steady states they
treat, see their §2.1; all four statements were read in the paper):
- (F1) Lemma 4.5: L is self-adjoint on D(D²) ∩ H^odd.
- (F2) Definition 4.4 (B is defined in (4.4)): for g ∈ D(D²),
      ⟨Lg, g⟩_H = ‖Dg‖²_H − (2π)⁴ ∫_0^∞ r^{−2} J(g)(r)² dr,   J(g)(r) = ∫_0^∞∫_ℝ w g(r, w, L) dw dL.
- (F3) (5.2) and Lemma 5.2: with θ ∈ [0, 1] the orbit phase measured from the pericentre,
  d(x, v) = 4π² T(E, L) dθ dE dL; g ∈ D(D) iff g ∈ H, g(·, E, L) ∈ H¹_θ = {h ∈ H¹(0,1): h(0) = h(1)} for
  a.e. (E, L) and T^{−1}∂_θ g ∈ H; then Dg = T(E, L)^{−1} ∂_θ g.
- (F4) Theorem 5.9, (5.13): σ_ess(L) is the closure of {(2πn/T(E, L))²: n ∈ ℕ, (E, L) ∈ D0}; its infimum
  is λ0 = 4π²/(sup_{D0} T)².

(F4) is used only to identify the gap; the inequality of Theorem 1(2) does not use it.

## 2. A criterion

**Lemma 1 (Cauchy–Schwarz reduction).** Let λ ∈ ℝ, c > 0, and let Q > 0 be a measurable function on
Ω0 ∩ {L > 0}, even in w. Assume
(a) for every (E, L) ∈ D0 and every h ∈ H¹_0((0, T/2)), T = T(E, L),
        ∫_0^{T/2} Q̃(t) h(t)² dt ≤ ∫_0^{T/2} (ḣ(t)² − λ h(t)²) dt,
    where Q̃(t) := Q(r(t), w(t), L) along the half orbit from pericentre (t = 0) to apocentre (t = T/2);
(b) for every r ∈ (0, R):  C(r) := 4π ∫ |φ′(E)| w² / Q dv ≤ c   (integral over {v: (x, v) ∈ Ω0}).
Then for every f ∈ D(𝒯) ∩ H^odd
    (2π)⁴ ∫_0^∞ r^{−2} J(f)(r)² dr ≤ c ∫_{Ω0} Q f²/|φ′| d(x, v) ≤ c (‖𝒯f‖²_H − λ‖f‖²_H).

*Proof.* Fix r. By the Cauchy–Schwarz inequality on the section {(w, L)} with the weight |φ′|w²/Q,
    J(f)(r)² ≤ (∫∫ |φ′| w²/Q dw dL)(∫∫ Q f²/|φ′| dw dL) = (r² C(r)/(4π²)) ∫∫ Q f²/|φ′| dw dL,
since dv = (π/r²) dw dL. Multiplying by (2π)⁴ r^{−2}, integrating in r and using d(x, v) = 4π² dr dw dL
gives the first inequality (Tonelli; all integrands are non-negative).
For the second, let f ∈ D(𝒯) ∩ H^odd. The point with phase 1 − θ on an orbit is the mirror image (r, −w, L)
of the point with phase θ (time reversal), so oddness in v reads f(1 − θ, E, L) = −f(θ, E, L) (HRS,
Remark 5.3). By (F3),
for a.e. (E, L) the function f(·, E, L) is in H¹_θ, hence continuous with f(0) = f(1); with oddness,
f(0) = f(1/2) = f(1) = 0. So h(t) := f(t/T, E, L) lies in H¹_0((0, T/2)), and the other half orbit carries
−h with the same Q̃ (Q is even in w). Applying (a) on both halves and changing t = θT,
    T ∫_0^1 Q f² dθ ≤ T ∫_0^1 (T^{−2}|∂_θ f|² − λ f²) dθ    for a.e. (E, L) ∈ D0.
Multiplying by 4π²/|φ′(E)| and integrating over D0 gives, by (F3),
∫_{Ω0} Q f²/|φ′| d(x, v) ≤ ‖𝒯f‖² − λ‖f‖². (The sets {L = 0}, circular orbits and {E = E0} are null sets.) ∎

**Lemma 2 (Barta's inequality).** Let I = (0, a), U ∈ C²(I), U > 0 on I, λ ∈ ℝ, and suppose
Q̃ := (−Ü − λU)/U ≥ 0 on I. Then ∫_I Q̃ h² ≤ ∫_I (ḣ² − λh²) for all h ∈ H¹_0(I).

*Proof.* For h ∈ C_c^∞(I) write h = Uφ, φ ∈ C_c^2(I). Then
∫ ḣ² = ∫ (U̇²φ² + U U̇ (φ²)˙ + U² φ̇²) = ∫ (−U Ü φ² + U² φ̇²) ≥ ∫ (−Ü/U) h² = ∫ (λ + Q̃) h²,
with no boundary terms. For h ∈ H¹_0(I) take h_n ∈ C_c^∞(I), h_n → h in H¹ (and, along a subsequence,
pointwise); the right side converges and Fatou's lemma applies on the left because Q̃ ≥ 0. ∎

Consequently (a) holds as soon as, for every orbit in D0, there is a positive C² function U on the open
half orbit with −Ü − λU = Q̃U.

## 3. Test functions U = w ψ(r)

**Lemma 3.** Let (E, L) ∈ D0, let ψ ∈ C²((0, R)), and put U(t) := w(t) ψ(r(t)) along the orbit. Then
    −Ü − λU = w · G,
    G = −w² ψ″ − 3(L/r³ − U0′) ψ′ + (3L/r⁴ + U0″ − λ) ψ,     w² = 2(y(r) − δ) − L/r².
Equivalently G = G0[ψ] + 2δ ψ″ + L b[ψ] with
    G0[ψ] := −2y ψ″ + 3U0′ ψ′ + (U0″ − λ) ψ,     b[ψ] := ψ″/r² − 3ψ′/r³ + 3ψ/r⁴.

*Proof.* ṙ = w, ẇ = L/r³ − U0′, ẅ = −(3L/r⁴ + U0″) w. Hence U̇ = ẇψ + w²ψ′ and
Ü = ẅψ + 3wẇψ′ + w³ψ″ = −w[(3L/r⁴ + U0″)ψ − 3(L/r³ − U0′)ψ′ − w²ψ″]. The second form follows from
−w² = −2y + 2δ + L/r². ∎

Examples: G0[r] = r(κ² − λ) and b[r] = 0, so ψ = r gives G = r(κ² − λ) and, in Lemma 1,
C(r) = 4πρ0/(κ² − λ) (using 4π∫|φ′|w² dv = 4πρ0): this is Antonov's bound L ≥ inf U0′/r.

## 4. The corner function and the trial function

Let t(r) := ∫_0^r ds/√(2y(s)) be the time of the centre-crossing orbit E = E0, L = 0 from the centre to
radius r, t1 := t(R) < ∞ (y vanishes linearly at R), so T(E0, 0) = 2 t1. Put
    ω0 := π/t1,   λ* := ω0²,   ψ0(r) := sin(ω0 t(r))/√(2y(r)),   0 < r < R.
ψ0 > 0, and ψ0 ∈ C³((0, R)) because y ∈ C³((0, R]).

**Lemma 4.** G0[ψ0] = 0 for λ = λ*, i.e. −2y ψ0″ + 3U0′ ψ0′ + (U0″ − λ*) ψ0 = 0 on (0, R).

*Proof.* Along the extreme radial orbit, w0(t) = √(2y(r(t))) and u(t) := sin(ω0 t) = w0 ψ0(r(t)) solves
−ü − λ*u = 0. The computation of Lemma 3 (with δ = 0, L = 0) gives −ü − λ*u = w0 G0[ψ0]. ∎

**Lemma 5 (trial function).** Fix α, β > 0 and, for each orbit (δ, L), let
    ψ(r) := ψ0(r) + (αδ + βL) r,     U := w ψ(r).
Then, with λ = λ*,
    G = δ·A(r) + L·B(r),
    A(r) := 2ψ0″(r) + α r (κ²(r) − λ*),     B(r) := b[ψ0](r) + β r (κ²(r) − λ*).
If A > 0 and B ≥ 0 on (0, R), then U > 0 and G > 0 on every half orbit in D0, Q := G/ψ satisfies
hypothesis (a) of Lemma 1 with λ = λ*, and
    C(r) ≤ C̄(r) := (16π²/A(r)) · (8√2/15) y^{5/2} [ψ0 + (2/7) α r y + (4/7) β r³ y]     (y = y(r)).

*Proof.* G is linear in ψ. By Lemmas 3 and 4, G[ψ0] = 2δψ0″ + L b[ψ0], and G[r] = r(κ² − λ*); this gives
the formula. ψ ≥ ψ0 > 0, w > 0 on the open half orbit and G ≥ δA > 0, so Lemma 2 applies with
Q̃ = G/ψ, which is continuous on the half orbit since 0 < r_− ≤ r ≤ r_+ < R.
For C(r): at fixed r use the variables δ and l := L/r², so that w² = 2(y − δ) − l, w dw = −dδ, and, summing
the two signs of w, dv = (2π/w) dδ dl on Δ_r := {δ > 0, l > 0, 2δ + l < 2y(r)}. With |φ′| = 2δ,
    C(r) = 16π² ∫∫_{Δ_r} δ w ψ/G dδ dl ≤ (16π²/A) ∫∫_{Δ_r} w (ψ0 + αδ r + β r³ l) dδ dl,
because G ≥ δA. The three elementary integrals are ∫∫ w = (8√2/15) y^{5/2}, ∫∫ wδ = (16√2/105) y^{7/2},
∫∫ w l = (32√2/105) y^{7/2}. ∎

So the theorem follows from three one-dimensional inequalities on (0, R): A > 0, B ≥ 0, sup C̄ < 1.

## 5. Formulas used for the enclosures

All three functions live on the extreme radial orbit. We parametrise it by its time t ∈ (0, t1):
    ṙ = w,   ẇ = −m/r²,   ṁ = c_m r² w⁸,   c_m := 32π²/105,                               (5.1)
where w = √(2y(r)) and m = m(r(t)). Indeed y = w²/2 on this orbit, so 4πρ0 = 4πC2 (w²/2)^{7/2} = c_m w⁷
and ṁ = 4πr²ρ0 w. The system is polynomial apart from the factor r^{−2}; for 0 < t < t1 its solution is the
steady state, and t1 is the first zero of w (ẇ < 0).

Notation: q := r², P := r w, Φ := P² = 2q y, μ := m/r³, χ := ψ0/r = sin(ω0 t)/P; a subscript q denotes d/dq.
Then κ² = c_m w⁷ + μ and
    Φ_q = 2y − m/r = w² − μ q,      Φ_qq = −κ²/2.

**Lemma 6.** On (0, R):  A(r)/r = 4(2q χ_qq + 3χ_q) + α(κ² − λ*),   B(r)/r = 4χ_qq + β(κ² − λ*), and
    C̄ = (32π²/15) w⁵ [χ + (α/7) w² + (2β/7) q w²] / (A/r).
Moreover χ ∈ C³ in q on (0, R²) and
    4Φ χ_qq + 6Φ_q χ_q = (κ² − λ*) χ,                                                        (5.2)
    (Φ^{3/2} χ_q)_q = (1/4) Φ^{1/2} (κ² − λ*) χ,                                             (5.3)
    (Φ^{5/2} χ_qq)_q = (1/4) Φ^{3/2} H,    H := (4κ² − λ*) χ_q + (κ²)_q χ,                    (5.4)
    2q μ_q + 3μ = 4πρ0,     (q^{5/2} μ_q)_q = (1/2) q^{3/2} (4πρ0)_q,   (4πρ0)_q = −(7/2) c_m w⁵ μ.   (5.5)

*Proof.* ψ0 = rχ gives ψ0′ = χ + 2qχ_q, ψ0″ = 6rχ_q + 4r³χ_qq and b[ψ0] = (χ′/r)′ = 4rχ_qq; with y = w²/2
this gives the three formulas. Inserting into Lemma 4 and dividing by r gives
8qy χ_qq + (12y − 6rU0′)χ_q = (U0″ + 3U0′/r − λ*)χ, which is (5.2). (5.3) is (5.2) times Φ^{1/2}/4.
Differentiating (5.2) and using Φ_qq = −κ²/2 gives 4Φχ_qqq + 10Φ_qχ_qq = H, which is (5.4).
m_q = 2π q^{1/2} ρ0 gives the first identity in (5.5); differentiating it gives 2qμ_qq + 5μ_q = (4πρ0)_q, and
ρ0′ = (7/2) C2 y^{5/2} y′ gives the last one. ∎

**Lemma 7 (behaviour at the two ends, mean-value formulas).**
(i) As q → 0 and as q → R², χ and χ_q stay bounded, Φ^{3/2}χ_q → 0 and Φ^{5/2}χ_qq → 0; as q → 0,
    q^{5/2}μ_q → 0.
(ii) If Φ_q > 0 on (0, q1], then for every q ∈ (0, q1]
    χ_q(q) ∈ conv{ (κ² − λ*)χ/(6Φ_q) (q′): 0 < q′ ≤ q },
    χ_qq(q) ∈ conv{ H/(10Φ_q) (q′): 0 < q′ ≤ q },
    μ_q(q) ∈ conv{ (1/5)(4πρ0)_q (q′): 0 < q′ ≤ q }.
(iii) If Φ_q < 0 on [q2, R²), then for every q ∈ [q2, R²)
    χ_q(q) ∈ conv{ (κ² − λ*)χ/(6Φ_q) (q′): q ≤ q′ < R² },
    χ_qq(q) ∈ conv{ H/(10Φ_q) (q′): q ≤ q′ < R² }.

*Proof.* (i)
dχ/dr = N/(2r²y) with N := ω0 r cos(ω0 t) − sin(ω0 t)(√(2y) − rU0′/√(2y)) (use
t′ = 1/√(2y)). Near r = 0: y = 1 + O(r²), U0′ = O(r), t = (r/√2)(1 + O(r²)), so N = O(r³) and
χ_q = (dχ/dr)/(2r) = O(1); χ → ω0/2. Near r = R write s := t1 − t. From ẇ = −m/r², w = g s (1 + O(s²))
with g := M/R², R − r = O(s²), U0′ = g + O(s²), and sin(ω0 t) = sin(ω0 s), cos(ω0 t) = −cos(ω0 s) because
ω0 t1 = π. Hence χ → ω0/(R g), N = −ω0 r + ω0 r + O(s²) = O(y), and χ_q is bounded. In both cases
Φ^{3/2}χ_q → 0, and by (5.2) χ_qq = O(1/Φ), so Φ^{5/2}χ_qq → 0. Finally μ_q = (4πρ0 − 3μ)/(2q) = O(1/q).
(ii) Integrating (5.3) from 0 (boundary term zero by (i)) and writing Φ(q)^{3/2} = ∫_0^q (3/2)Φ^{1/2}Φ_q,
    χ_q(q) = ∫_0^q Φ^{1/2}Φ_q · [(κ² − λ*)χ/(6Φ_q)] dq′ / ∫_0^q Φ^{1/2}Φ_q dq′,
a weighted mean with positive weight. The same with (5.4) and Φ^{5/2} = ∫(5/2)Φ^{3/2}Φ_q, and with (5.5)
and q^{5/2} = ∫(5/2)q′^{3/2}. (iii) Integrate (5.3), (5.4) from q to R²; the weight −Φ^{k/2}Φ_q is
positive. ∎

Quadrature form along the orbit (dq = 2P dt). Define J := P³χ_q, J2 := P⁵χ_qq, J3 := r⁵μ_q. By (5.3)–(5.5),
    J̇  = (1/2) P (κ² − λ*) sin(ω0 t),
    J̇3 = −(7/2) c_m r m w⁶,
    J̇2 = (1/2) [ (4κ² − λ*) P J + ( −(7/2) c_m m w⁸ + J3 w³/r² ) sin(ω0 t) ].               (5.6)
These are integrals of explicit functions of (r, w, m, t): no cancellation occurs at the centre, where
χ_q = J/P³ and χ_qq = J2/P⁵ are quotients of small quantities with small relative error.

## 6. Computer-assisted part

**Proposition 8.** For α = 25, β = 1 and all r ∈ (0, R):
    A(r)/r ≥ 8.0414,     B(r)/r ≥ 0.38208,     C̄(r) ≤ 0.78760.

*Proof (program `cert/cert.py`, Arb ball arithmetic at 256 bits, python-flint 0.9.0; log
`cert/logs/cert_a25_b1.log`).* The interval (0, R) is covered by three zones; in each, enclosures of A/r,
B/r and C̄ are computed from Lemma 6 and the program asserts A/r > 0, B/r > 0, C̄ < 1; for α = 25, β = 1 and
the default numerical parameters (those of the log) it also asserts the three constants of the proposition
for the extrema over all zones. (The program and its
logs write `Bb` for B and `Cbar` for C̄.)

*Centre data, r ≤ r0 = 2^{−20}.* With a := (2π/3)C2 and D := (7/2)C2·a: since y decreases, g is increasing
and convex on [0, 1], m(r) = 4π∫_0^r s² g(y) ds ≤ (4π/3)C2 r³, so y ≥ 1 − a r²; then
g(y(s)) ≥ C2 − D s² gives m(r) ≥ (4π/3)C2 r³ − (4π/5) D r⁵ and y(r) ≤ 1 − a r² + (π/5) D r⁴. Also
r/√2 ≤ t(r) ≤ r/√(2y(r)).

*Validated orbit.* Starting from these boxes at r = r0, the system (5.1) is integrated by the interval
Taylor method (order 24): Taylor coefficients by Picard iteration on truncated Arb series, an a priori
box B with X0 + [0, h] f(B) ⊂ int B, and the Lagrange remainder given by the 24th Taylor coefficient over
B. The integration variable is τ = t − t(r0) with exact dyadic nodes; t(r0) is kept as an interval. w > 0 is
certified at the end of every step but the last, on which w changes sign; since ẇ < 0, bisection gives the
enclosure of t1 quoted in §0, hence of ω0 and λ*. A second pass on the same grid integrates the
quadratures (5.6) with the same Taylor models (the remainder of J2 uses the ranges of J and J3 over the
step). The polynomial right side w⁸ equals |w|⁷w only for w ≥ 0; the solution is used for t ≤ t1 only.

*Zone I, 0 < r ≤ r0.* Ranges of y, w, μ, t/r from the centre data; χ = ω0 (t/r) sinc(ω0 t)/w with
1 − x²/6 ≤ sinc x ≤ 1; χ_q, μ_q, χ_qq from Lemma 7(ii) (Φ_q > 0 is asserted). Result:
A/r ∈ 1137.0695418 ± 2.2e-8, B/r ∈ 34.67091524 ± 4.6e-9, C̄ ∈ 0.7875302692 ± 5.4e-11. The same enclosures
give the initial values of J, J2, J3 at r0.

*Zone II, r0 ≤ r ≤ r(t_e), t1 − t_e ≈ 0.25.* 4117 sub-cells of the Taylor steps. On each cell the
functions A/r, B/r, C̄ of τ are enclosed by the mean value form F(c) + F′(cell)·[−d, d]: F(c) from the
Taylor models at the cell centre, F′ by automatic differentiation (Arb series of length 2) from the ranges
of (r, w, m, J, J2, J3) over the cell and of their time derivatives (right sides of (5.1), (5.6)). A cell
on which an assertion cannot be decided is bisected.

*Zone III, t_e ≤ t < t1.* Ranges R_z, M_z of r, m over the zone, W_z = [0, w(t_e)]; with s = t1 − t ≤ s_e,
w = s·(mean of m/r²) and sin(ω0 t) = sin(ω0 s), so χ ∈ ω0 [1 − (ω0 s_e)²/6, 1]/(R_z · M_z/R_z²);
Φ_q = w² − m/r < 0 is asserted; χ_q, χ_qq from Lemma 7(iii) with (κ²)_q = −(7/2)c_m w⁵ m/r³ +
(c_m w⁷ − 3m/r³)/(2r²). Result: A/r ∈ 13 ± 0.83, B/r ∈ 0.7 ± 0.06, C̄ ≤ 1.7e-7.

The minima over all cells are A/r ≥ 8.04148 (float: attained near r ≈ 1.20), B/r ≥ 0.382082 (float: near
r ≈ 0.91), and the maximum of C̄ is ≤ 0.787595 (float: C̄ is largest as r → 0, where C̄ → 0.78753…). ∎

## 7. Proof of Theorem 1

Step 1 (sup T). By Lemma 5 and Proposition 8, on every half orbit in D0 the function U = wψ is positive
with −Ü − λ*U = wG > 0. Lemma 2 with h(t) = sin(2πt/T) gives (2π/T(E, L))² > λ*, i.e. T(E, L) < 2t1 on D0.
Conversely, for 0 < r1 < r2 < R and (δ, L) small, y(r) − δ − L/(2r²) > 0 on [r1, r2], so
[r1, r2] ⊂ (r_−, r_+) and T(E, L) ≥ 2∫_{r1}^{r2} dr/√(2(y − δ) − L/r²) ≥ 2∫_{r1}^{r2} dr/√(2y); letting
(δ, L) → 0 and then r1 → 0, r2 → R gives liminf T ≥ 2t1. Hence sup_{D0} T = 2t1 = T(E0, 0), not attained,
and λ0 = λ*.

Step 2 (inequality). Lemma 5 and Proposition 8 give hypotheses (a) and (b) of Lemma 1 with λ = λ0,
Q = G/ψ and c = 0.7876. By (F2) and Lemma 1, for f ∈ D(L):
    ⟨ℛf, f⟩ = (2π)⁴ ∫ r^{−2} J(f)² dr ≤ c ∫ Q f²/|φ′| ≤ c (‖𝒯f‖² − λ0‖f‖²),
    ⟨Lf, f⟩ = ‖𝒯f‖² − ⟨ℛf, f⟩ ≥ λ0‖f‖² + (1 − c)(‖𝒯f‖² − λ0‖f‖²) ≥ λ0‖f‖² + (1 − c) ∫ Q f²/|φ′| d(x, v).

Step 3 (spectrum). L is self-adjoint (F1) with ⟨Lf, f⟩ ≥ λ0‖f‖² on D(L), so σ(L) ⊂ [λ0, ∞). If Lf = λf
with f ≠ 0, then λ‖f‖² ≥ λ0‖f‖² + (1 − c)∫Qf²/|φ′| > λ0‖f‖² since Q > 0 a.e.; so λ > λ0. (H is a real
Hilbert space in HRS, §4.1. For the complexification the same holds, because
⟨L(u + iv), u + iv⟩ = ⟨Lu, u⟩ + ⟨Lv, v⟩ for real u, v ∈ D(L).) With (F4),
inf σ(L) = λ0 = inf σ_ess(L). By the scaling of §1 this holds for every E0 < 0. ∎

Remark (quantitative gap of the period). The proof gives, for every orbit in D0,
(2π/T(E, L))² − λ0 ≥ min over r ∈ [r_−, r_+] of (δA(r) + LB(r))/(ψ0(r) + (αδ + βL)r) > 0.

## 8. Checks performed (none of them is part of the proof)

- Identity of Lemma 3/5: −Ü − λ*U = w(δA + LB) checked on numerically integrated orbits (float, relative
  error ≤ 1e-6, exploration script, see `log.md`); the partner checked the algebra symbolically and on an orbit.
- Formulas of §5: the enclosures of A/r, B/r, C̄ obtained from J, J2, J3 contain a 45-digit mpmath
  reference that uses the direct formulas for ψ0, ψ0′, ψ0″ (166 sample times × 3 quantities, no mismatch;
  `cert/refcheck.py`, `cert/logs/refcheck.log`).
- At the junction of zones II and III the integrated values χ_q = 1.5556322591, χ_qq = 0.2889804742 lie in
  the independent enclosures of Lemma 7(iii) (asserted by the program).
- R and M overlap the enclosures of the independent validated code `steady.py` of the earlier result
  `results/vlasov-polytrope-oscillatory-modes` in github.com/yuema137/physics-commons-tasks
  (R ∈ 1.63464959965 ± 3.6e-12, M ∈ 0.32408362842 ± 6.1e-12).
- Negative tests: the program stops with an assertion error for (α, β) = (1, 1) (C̄ ≥ 1.2777 at the
  centre), (25, 0) (B/r = −10.1389 at the centre) and (200, 1/100) (`cert/logs/neg_*.log`).
- Centre values by hand: χ(0) = ω0/2, χ_q(0) = (κc² − λ*)χ(0)/12 = 1.40204,
  χ_qq(0) = [(4κc² − λ*)χ_q(0) − (7/10)(4πρc)²χ(0)]/20 = −2.535, A/r(0) = (κc² − λ*)(ω0/2 + α) = 1137.07,
  with κc² = (16π/3)C2 and 4πρc = 4πC2; they agree with the zone I enclosures.
- The certificate also passes with other numerical parameters (order 20, r0 = 2^{−16}, zone 0.35, cells
  twice as wide; the enclosures are then wider, A/r ≥ 8.04149, B/r ≥ 0.382083, C̄ ≤ 0.78780 < 1, so the
  constants of Proposition 8 are asserted only in the run with the default parameters) and with
  (α, β) = (20, 1), (30, 3/4); logs in `cert/logs/`.
- Consistency with the operator norm: a float Ritz estimate of sup ⟨ℛf,f⟩/(‖𝒯f‖² − λ0‖f‖²) is 0.642
  (exploration script, see `log.md`); the partner's independent kernel code gives ‖K_{λ0}‖ = 0.641–0.644 and the page
  reports 0.64. All are below the certified bound 0.7876, as they must be.
- Falsification test: for k = 1, where an eigenvalue in the gap is proved to exist, the same criterion
  fails for every trial tried (C(0) > 1.29) (exploration script, see `log.md`).
- Partner (Gemini) review 1: independent float recomputation min A/r = 8.042711 (r = 1.1994),
  min B/r = 0.382367 (r = 0.9086), max C̄ = 0.787501, limits at R: A/r = 12.6597, B/r = 0.668855; no error
  found in the argument (`independent/REVIEW-1.md`).
- Partner review 2 (`independent/REVIEW-2.md`, `independent/recompute_indep.py`, rerun by the solver, log
  `independent/recompute_indep_output.txt`): an Arb program written without `cert/cert.py` (own validated
  Taylor integrator of order 22, exact degree-16 series at r = 0, the direct formulas of Lemma 4 instead of
  the quadratures J, J2, J3). Its enclosures of t1, λ*, R, M overlap ours; its series values at r = 0
  (χ, χ_q, χ_qq, A/r = 1137.069541797, B/r = 34.670915242, C̄ = 0.78753026924) lie in the zone I
  enclosures; it proves A/r ≥ 7.609, B/r ≥ 5.6e-4, C̄ ≤ 0.7661 on 0.155 ≤ r ≤ 1.505 (wider bounds, no
  mean-value form), and point enclosures at radii from 2e-5 to R − 1.7e-4 agree (e.g. B/r = 0.3823697 at
  r = 0.90744, A/r = 8.0428839 at r = 1.19709). It also re-derived §5 and audited `cert/cert.py` and §7: no
  error found. (Its first review quoted B/r → 35.14 at r = 0 from a polynomial fit; the exact series gives
  34.6709, as in the certificate.)
- Independent audit (a third AI agent, Gemini 4 Neon, acting as a hostile referee; its report and code are
  not part of the materials). According to its report: a 35-digit mpmath solver written in the radial
  variable (not in orbit time), with the direct formulas for ψ0, ψ0′, ψ0″, gives R and M inside the
  certified balls, T(E0, 0) and λ0 to 16 digits, the limits A/r = 1137.069541797, B/r = 34.670915242,
  C̄ = 0.78753026924 at r = 0 and A/r = 12.6597063, B/r = 0.6688552, C̄ = 0 at r = R, and over more than
  4500 points min A/r = 8.04271 (r ≈ 1.1993), min B/r = 0.382368 (r ≈ 0.9087), max C̄ = 0.787530 (r → 0);
  an independent discretisation of the Birman–Schwinger operator gives ‖K_{λ0}‖ = 0.643980, and no trial
  function tested violates the inequality of Theorem 1(2). It reran `cert/cert.py` (same enclosures) and
  compared (F1)–(F4) with the arXiv source of HRS. Its required changes were applied: a false side remark
  on analyticity at r = R was removed from the proof of Lemma 7(i) (the proof did not use it), the scaling
  paragraph of §1 was made explicit, and assertions were added to the program (the constants of
  Proposition 8, exactness of the last step length and of the cell midpoints and half-widths).
- Trace criterion of Moreno–Rioseco–Van Den Bosch (not used here; issue #4224 quotes "about 7.9", the
  partner's first note had 6.66): their ρ_* in (12) carries the weight ω_r²/(ω_r² − ω_*²) = T0²/(T0² − T²).
  With the weight the float value is 7.880, without it 6.660 (script of the second solver session, see `log.md`). So 7.9 is the
  quantity of their Theorem 1.2(1); 6.66 is the same integral without the weight (the bound on Tr K(0)),
  and the difference is not a normalisation. Both exceed 1, so that criterion does not apply at k = 2.

## 9. What is and is not established

Established (given the cited facts (F1)–(F4) of HRS and the correctness of Arb/python-flint and of
`cert/cert.py`):
- Theorem 1 for k = 2: no eigenvalue of L in (0, λ0], σ(L) ⊂ [λ0, ∞), sup T is the corner value.
  This is milestone 1 (the task) of issue #4224.

Not established:
- Eigenvalues inside the essential spectrum (λ > λ0) or in higher gaps are not excluded; milestone 5 is
  not addressed beyond the fact that the edge λ0 is not an eigenvalue.
- Other values of k (milestones 2–4). Float evidence only: the same closed-form bound gives about 0.89 at
  k = 3/2, 0.80 at k = 7/4, 0.76 at k = 5/2, and fails (1.48) at k = 1.3 (exploration script, see `log.md`); nothing is
  claimed for these.
- The cited facts are not reproved: self-adjointness of L, the form identity (F2), the action-angle
  description of D(𝒯) (F3), the essential spectrum (F4), and the scaling equivalence.
- The full cover of (0, R) is done by one program (`cert/cert.py`). It was audited line by line by three
  AI agents (the second solver session, the partner, the independent auditor) and cross-checked as in §8
  (45-digit reference, an independent Arb program on 0.155 ≤ r ≤ 1.505 and at both ends, the auditor's
  35-digit floating-point recomputation), but it has not been reviewed by a person, and no independent
  rigorous program covers all of (0, R).
- There is no formal (Lean) verification, and no human expert has checked the proof line by line.

## 10. Reproduction

All commands are run from the root of this folder; `uv` fetches Python 3.12 and python-flint 0.9.0.

    cd cert
    uv run --no-project --python 3.12 --with python-flint==0.9.0 python -I cert.py --alpha 25 --beta 1
    # 15 to 20 s of CPU time on one core (wall time between 35 s and 3 min was observed on a shared, heavily
    # loaded machine); prints "CERTIFIED: A > 0, Bb > 0, sup Cbar < 1." or stops with an assertion error
    uv run --no-project --python 3.12 --with python-flint==0.9.0 python -I cert.py --order 20 --r0exp 16 --zone 0.35 --subrel 0.01
    uv run --no-project --python 3.12 --with python-flint==0.9.0 python -I cert.py --alpha 20 --beta 1
    uv run --no-project --python 3.12 --with python-flint==0.9.0 python -I cert.py --alpha 30 --beta 3/4
    uv run --no-project --python 3.12 --with python-flint==0.9.0 --with mpmath python -I refcheck.py     # reference test
    cd ..
    bash cert/negtests.sh        # (25, 1) must be certified, three other parameter pairs must fail
    uv run --no-project --python 3.12 --with python-flint==0.9.0 python -I independent/recompute_indep.py

The outputs of these commands are in `cert/logs/` and `independent/recompute_indep_output.txt`.
The floating-point exploration scripts of the two solver sessions (numpy, scipy; not part of the proof) are
not included in this folder; what they gave is recorded in §8 and in `log.md`.

## 11. Files

- `cert/cert.py`: the certificate program. `cert/logs/cert_a25_b1.log`, `cert/logs/cert_a25_b1.json`: its
  output for the parameters of Proposition 8; `cert/logs/cert_a20_b1.log`, `cert_a30_b075.log`,
  `cert_a25_b1_variant.log`: the other runs of §8.
- `cert/refcheck.py`, `cert/logs/refcheck.log`: high-precision reference test.
- `cert/negtests.sh`, `cert/logs/negtests_output.txt`, `cert/logs/neg_*.log`: negative tests.
- `independent/`: the partner's independent approach, its two reviews and its scripts.
- `log.md`: work log. `trace/`: redacted session records of the solver. `README.md`: overview.

## Sources

- M. Hadžić, G. Rein, C. Straub, On the existence of linearly oscillating galaxies, Arch. Ration. Mech.
  Anal. 243 (2022) 611–696. Read in the version arXiv:2102.11672v2, whose numbering is used here: §2.1 and
  (2.2), §3.4, §4.1 with Definition 4.4 and Lemma 4.5, (5.2), Lemma 5.2, Remark 5.3, Theorem 5.9.
- M. Moreno, P. Rioseco, H. Van Den Bosch, arXiv:2305.05749: Theorem 1.2(1) and the definition (12) of ρ_*
  (for the remark on the trace criterion in §8 only; not used in the proof).
- `results/vlasov-polytrope-oscillatory-modes` in github.com/yuema137/physics-commons-tasks (conventions,
  scaling, the validated steady-state code used for one cross-check).
- Software: python-flint 0.9.0 (Arb ball arithmetic; F. Johansson, IEEE Trans. Comput. 66 (2017)
  1281–1292, cited for the library, the paper was not opened).
- Named in the problem statement and not opened: C. Straub, Pulsating Galaxies, PhD thesis, Univ.
  Bayreuth 2024.
