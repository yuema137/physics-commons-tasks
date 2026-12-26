*Report of an AI referee (Claude Opus 5.6) on an earlier draft of proofs/real-frequency-corollary.md. All repairs in Section 3 were applied afterwards; the revised text has not been refereed again. Line numbers refer to the draft. "R6" is this referee; "realfreq/corollary.md" is the draft; "referee_check.py" is checks/real_frequency_check.py.*

# Referee report (R6) on realfreq/corollary.md (25 December 2026)

Every step was re-derived by hand. The Main Theorem is taken as given (reports R6, R6-v2). I read the Main Theorem and Lemma 9.3 in public/pc-090877-schmid-transition/proofs/main-theorem.md. That file is not the byte-identical v2 I refereed, and I did not diff the two.

## 1. Verdict

**The Corollary is correct as stated: (a), (b) and formula (1).** No step of the two proofs fails. What needs repair:
- **E1 (error, citation).** Canli's theorem is **Theorem 3.5**, not "Theorem 4" (checked in the source and the PDF).
- **G1 (gap, short).** Formula (1) does not follow "by eps -> 0" alone. A compactness argument is needed, and it must exclude mass at infinity.
- **G2 (unproved as worded).** The zero-temperature sentence assumes a limit L -> infinity that nobody has shown to exist. It is true with limsup, or for every limit point.
- **G3 (reading).** "ds_L = Re Z dx/R" is an identification through the Kubo formula, not a theorem about the path measure. An atom at x = 0 is not excluded and must be mentioned.
- **G4 (credit).** The proof of (b) is Canli's proof of his part (iii) with a stronger input. The text credits him for (1) only.

**Recommendation: accept after these repairs.** Describe it as a corollary that extends Canli's Theorem 3.5, not as an independent result.

## 2. Verdict per step

| Step | Verdict |
|---|---|
| (1), factors | **correct.** P_eps(w) = int 2p sinh(pL/2)/(p^2+w^2) dnu_eps(p) has an integrand even in p and >= 0. Folding gives P_eps = int drho_eps(x)/(x^2+w^2) on [0,inf). With r = (alpha w/2pi)P one gets ds_L = (alpha/4) drho_L, as in Canli |
| (1), eps -> 0 | true, **proof missing (G1)** |
| mass at infinity | **excluded:** it would add a constant to P(w), but P <= 1/A -> 0 since M > 0 |
| mass at x = 0 | **not excluded.** None for eps > 0 (factor 2p sinh(pL/2)), but nu_eps grows near p = 0 as eps -> 0, so one can appear in the limit |
| w_c < infinity, r > 1 | **no problem.** (1) needs only positivity and P <= 1/A. Example g = 0: r = (1+w/w_c)/(1+tau w(1+w/w_c)) exceeds 1 if tau < 1/w_c, and s_L is still positive |
| (a), choice of w | **correct.** W >= 2pi/L gives w = 2pi k/L, k >= 1, and W < w(k+1)/k <= 2w |
| (a), constant | **correct.** x <= W < 2w gives w/(w^2+x^2) > 1/(5w), so s_L([0,W]) <= (5pi/2) w r(w), and m_L(W) <= (5pi/2) r(w) with w <= W_0. An atom at 0 is included |
| (b), negation | **correct:** take K = n, W_0 = 1/n |
| (b), scaling | **correct:** x = W_n y gives f_n(u) = r(W_n u) at Matsubara points |
| (b), density | **correct:** spacing 2pi/(L_nW_n) -> 0. f_n(u_n) -> 1 uses both bounds of the Main Theorem, 1-delta <= r <= 1+w/w_c |
| (b), inequality | **correct.** The kernel ratio u(u'^2+x^2)/(u'(u^2+x^2)) is <= u/u' for u >= u' and <= u'/u for u <= u'. It must be used in both directions, for the upper and the lower bound; say so |
| (b), local bound | **correct:** X/(X^2+x^2) >= 1/(2X) on [0,X] |
| (b), tail | **correct** for all x >= X; "X >= u" is not needed. The value (pi u/X) f_n(X) is right |
| (b), vague limit | **correct.** Use a continuous cut-off at X; the tail of s obeys the same bound by Fatou; then n -> inf, then X -> inf |
| (b), uniqueness | **correct.** The image of s under x -> x^2 has a Stieltjes transform known for all u^2 > 0, which determines it; int_0^inf u/(u^2+x^2)dx = pi/2 |
| (b), conclusion | **correct.** The boundary of [0,1] in [0,inf) is {1}, so an atom at 0 does no harm. This holds for the subsequence, which suffices for the contradiction |
| zero-temperature sentence | **not proved as worded (G2)** |
| "Not covered" | correct but incomplete (Section 3) |

(a) and (b) use only (1), not uniqueness of s_L. They hold for every measure satisfying (1).

## 3. Exact repairs

**E1, line 6.** Replace "Theorem 4 (real frequencies)" by "Theorem 3.5 and Lemma `lem:spectral`".

**G1, after (1).** Insert:
> Let w_1 = 2pi/L. The measures drho_eps(x)/(x^2+w_1^2) have total mass P_eps(w_1), which is bounded. So along a sequence eps -> 0 they converge weakly on the compact interval [0,inf]. For each Matsubara w the function (x^2+w_1^2)/(x^2+w^2) is continuous there, so P(w) = c + int drho_L(x)/(x^2+w^2) with c >= 0 the mass at infinity. As w -> inf the integral tends to 0 and P(w) <= 1/A(w) -> 0, so c = 0. A mass at x = 0 is allowed. Put s_L = (alpha/4)rho_L. (This is Canli's argument.)

**G2, line 11.** Replace the sentence by:
> So for alpha > 1 limsup_{L->inf} m_L(W) -> 0, and for alpha < 1 limsup_{L->inf} |m_L(W)-1| -> 0, as W -> 0. The same holds for every vague limit point s_inf of (s_L) as L -> inf. We do not show that the limit L -> inf exists.

Reason for the second sentence: s_L([0,W]) is bounded for large L, so limit points exist. s_inf([0,W]) lies between limsup s_L([0,W'']) and liminf s_L([0,W']) for W'' < W < W'; let W', W'' -> W. In both cases s_inf([0,W]) = O(W), so s_inf has no atom at 0 and "(0,W)" is right in the limit.

**G3, line 6.** Replace "by the Kubo formula ds_L(x) = Re Z(x)dx/R" and the definition of m_L by:
> *Reading (not used in the proofs).* The action is that of a junction with capacitance M coupled to an ohmic (w_c < inf: Drude) oscillator bath with counterterm. If chi is the response of phi to a current in that Hamiltonian model, the Kubo formula gives P(w) = (2/pi)int x chi''(x)/(x^2+w^2)dx at w != 0 and Re Z(x)/R = (alpha/2pi) x chi''(x). So s_L(dx) = Re Z(x)dx/R as a measure, at temperature 1/L; by uniqueness of s_L this is the only possible reading. A point mass at x = 0 is not excluded for finite L. It is at most pi^2 r(2pi/L)/L, and it is counted in m_L(W) = s_L([0,W])/W.

I re-derived the factors. The atom bound is (1) at w = 2pi/L. Three things must be said with it:
- **Extended phase.** phi and phi+2pi are different states and paths close without winding. With a compact phase there is a sum over windings and s_L changes. The corollary says nothing about that case, nor about which case an experiment realises.
- **Zero mode.** The mean of phi is averaged over one period, and phi itself has no normalisable thermal state. Only 2pi-periodic quantities and phase differences (the voltage) have a meaning. (1) uses only w != 0 and is unaffected. The value at w = 0 carries no information on dc transport.
- **Status.** The passage from path measure to real-time dynamics, including the infinite bath, is standard but is not proved here.

**G4, before the proof of (b).** Add: "The proof is that of part (iii) of Canli's Theorem 3.5, where alpha <= 1/2, with the Main Theorem in place of his Theorem 3.2." Before (a): "The first inequality is his bound s([0,w]) <= pi w r(w), up to the choice of w."

**"Not covered", add:** alpha = 1; any rate; for alpha < 1 the range 2pi/L <= W < K 2pi/L (there only m_L(W) <= (5pi/2)(1+W/w_c)); existence of the limit L -> inf; a compact phase.

## 4. Canli's Theorem 3.5 and what is new

| | Canli | Corollary |
|---|---|---|
| formula (1), uniqueness (Blaschke), Kubo reading, atom at 0 allowed | **his** | taken over |
| alpha > 1 | alpha >= 2 only: s([0,W])/W <= K W for W >= 2pi/L | **all alpha > 1**, limit 0, no rate. For alpha >= 2 his result is stronger |
| alpha < 1 | s([0,W])/W >= c(alpha) > 0 | superseded by the limit 1 |
| mean -> 1 | alpha <= 1/2 | **all alpha < 1** |
| method | inequality s([0,w]) <= pi w r(w), tail bound, rescaling, uniqueness of the Stieltjes transform | the same |

**New:** the ranges 1 < alpha < 2 (mean -> 0) and 1/2 < alpha < 1 (mean -> 1 instead of >= c). The whole gain comes from the Main Theorem. Any novelty claim should be attached to that theorem; I made no literature search.

## 5. Numerical check (referee_check.py, NUMERICAL)

I continued known r(w) to x > 0, took the real part as density, and inserted it in (1). The alpha = 2 and 1/2 rows use the known solvable scaling formula, not the full model.

| Case | relative error of (1) | m_L(W) divided by the bound of (a) |
|---|---|---|
| g = 0, w_c = 2, tau = 0.1, where r reaches 1.44 | 9e-13 | <= 0.26 |
| alpha = 2, T = 0 | 2e-13 | <= 0.11 |
| alpha = 2, T = 0.05 | 2e-13 | <= 0.11 |
| alpha = 1/2, T = 0.05 | 3e-12 | <= 0.20 |

The density is positive at all sampled points in every case. For W = 3, 1, 0.32 (units of the crossover scale) the mean falls 0.317, 0.089, 0.019 at alpha = 2 and rises 0.68, 0.91, 0.98 at alpha = 1/2, both at T = 0.05. This checks the factors and the constant; it does not test the Main Theorem.
