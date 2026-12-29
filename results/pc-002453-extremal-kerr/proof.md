# PC-2453 · Extremal Kerr limit and cylinder diagnostic · v158

**Claim under review.** There is a sequence as in the [problem](https://openrsi.foundation/openrsi-physics/commons/p/PC-002453/); there is no uniform positive gap in the cylinder diagnostic. This is an author's argument, not an independently verified result. The proof below specifies the passage from the finite construction to both assertions. The attached sections give the estimates. Earlier scope notes in those sections describe individual lemmas, not additional hypotheses of the claim.

## Reading order and replacements

Use v153 §§I–III as a synopsis, v154 for the physical equations, v157 for the dependency order and the direct flux estimate (3). The auxiliary part uses v151, v139, v133 and v150 with F=x first. Then use v143 for the radial seed, only the fixed disk part of v142, v155 for the finite inverse and v156 for corrections. In particular the area test has height ε² cos θ/F_o, not zero. The weighted argument alone gives exp(−7S/4); v156 gives the extra transmission for homogeneous data. Use v141 for the raw nonlinear extension, v140 only on zeros, then v151 with a retained seam. Use the fixed-parameter normal estimates v122, v138 and the endpoint subtraction in v144, as ordered in v152. The raw preconditioned T⁻³ estimate is not substituted into the normal return. The degree calculation uses v157 (3), not a rate inferred from compactness. After matching apply v154, v145 and v149; only then use v146 and v147. The appendices are included in the fixed file. Old version references inside them refer to antecedents of these replacements; historical sharpness examples and evidence ledgers are not premises.

## Selection without interchanging limits

Fix χ and ψ once, and let M>0 be arbitrary. Use x,z for cylindrical coordinates, s=√(x²+z²), r=|(x,z)−(1,0)| in the unscaled meridian plane. Use the same 2π axial generator, sign of rotation and unit future rest mass throughout. For each integer j≥1 set I_j=[j²,(j+1)²], J_j=j². The finite statement is

    ∀ compact I ⊂ [1,∞)  ∃ T_I < ∞  ∀ T ≥ T_I  ∀ J ∈ I
       ∃ (q,α) in the corresponding open rectangle, with all matching rows zero.

For I_j choose the auxiliary margin and hence s₀,j>0 in S≥s₀,j T⁴. Before choosing the zero, increase the threshold in v157 to include the following tests of v146. Write Q≤C_j T⁻⁴ for the upper bound on the area charge, p≤P_j T⁻² for the terminal seed coefficient, b≤b₊=sinh(.35)/.35. Impose

    exp(−s₀,j T⁴)≤min(1/2,exp(1−T)),   b₊P_j/T≤1,
    C_j/T²≤1,   C_j/T³≤c₁,   C_j/T⁴≤c₂.

Here c₁,c₂ are the small absolute drift thresholds after fixing the reference cutoff and its radial multiplier in v146. They can be fixed before j: the seam height after dividing by j² lies between (4/π)T sin(.35)/.35 and (4/π)T b₊ sinh(1), the normalized period is −8, and the divided image kernel is estimated by actual Q with separation ratio ≤1/2. On 2≤s≤4 the normalized Kerr height divided by x² is (1/s+1/j)²D/G with bounded inverse. Thus neither the angular interpolation nor the barrier multiplier spends a factor log j or the reciprocal margin. In particular choose the cutoff first, its large multiplier next using QT²≤1, and only then the small drift thresholds. The lower bound on Q used for the winding is box dependent and has already been spent in T_I.

Choose T_j an integer above all these tails and T_{j−1}+1, starting with T₀=0. For this fixed T_j the physical external boundary problem is exhausted with its actual seam **retained**. The projected trace is unique on the small ball. Either select any simultaneous scalar zero or, to specify the selection, minimize q on the closed zero set and then α on that minimizing slice. Compactness and strict nonzero boundary signs justify the two minima. No continuity of that selection is required. No matter distribution is evaluated at T=∞.

At each such zero v154–145 give a filled reflected circular metric and a transported nonnegative distribution with an open forbidden band. The spatial end is unique. The finite-member timelike escape argument v149 applies to every event independently of j; it needs no sequence-uniform lower lapse. Normalize the time and shift at that end before comparing the twists. Read the individual ADM coefficient m_j>0 and angular momentum j² at infinity for this member. The absolute distance estimate in v146 gives

    s dist(U_j,K_j)≤A_*  (s≥4),      2|m_j−j|≤A_* .

Indeed log(X_j/X_K)=2(m_j−j)/s+O_j(s⁻²) at the equator, so the second inequality uses s→∞ with j fixed. A large j-dependent remainder is harmless in that limit. An arbitrary O_{I_j}(1) instead of A_* would not suffice. This is the only mass comparison needed; neither ADM continuity under local convergence nor a common asymptotic expansion is invoked.

For λ_j=M/m_j let D_j divide Cartesian space and time by λ_j, leaving the angle unchanged. Put g'_j=λ_j²D_j^*g_j. The unit shell identification is p↦λ_j D_{j*}p. It sends a unit geodesic to a unit geodesic after constant affine reparametrization. Set f'_j(p)=λ_j⁻² f_j(λ_j D_{j*}p) at corresponding points. The momentum components and the shell measure in the corresponding orthonormal frames are unchanged; all stress entries gain λ_j⁻², agreeing with curvature. This is one density adjustment, not a change in particle rest mass. Energy is unchanged, angular momentum labels multiply by λ_j. The map preserves the escape curves and symmetries. The end coefficients are exactly M and λ_j²j². In particular

    |J'_j|/M²=(j/m_j)² → 1,     |j/m_j−1|≤A_*/(2m_j).

The unbounded parameter is the *unscaled* angular momentum, not the physical one.

Now work in M units with a=1/m_j, q_K=ja. For each compact K in the open exterior choose an enlarged shell 0<d≤s≤D in these units containing its spatial projection in the interior. The identification is the same stationary time and same regular Cartesian quasi-isotropic chart, s=r_BL/M−1 for the limiting Kerr metric, not a co-rotating coordinate change. Eventually 4a<d and all matter lies within s≤a(1+R₀ exp(−S)). The comparison Kerr metric has mass q_K and radial coordinate r_BL/M=s+q_K. On the common shell the distance is ≤A_*a/d; the even divided image estimates give B−1=O_k(a²). The latter uses unscaled derivatives at s/a and the chain factor a^(−k), not estimates at a fixed unscaled radius.

In v147 the L∞ perturbation of the five-dimensional shift coefficient is absorbed at the three fixed exponents 3,6,12; the required smallness is eventual in j for each shell. The lapse then gains C^{1,1/4} from W²,6 in three dimensions. For order k choose finitely many nested shells between K and the enlarged shell and allow two spare Taylor derivatives at the axis. The integration constants are fixed by ω(∞)=0 and H_axis=log B separately. Kerr itself varies smoothly with q_K∈[1/2,2] on this shell including the poles, by its rational expressions and even division. Thus

    ∀ K ⋐ {s>0}  ∀ k<∞  ∃ C_{K,k,M}, j₀(K,k,M)
       ∀ j≥j₀ : ||g'_j−Kerr_M||_{C^k(K)} ≤ C_{K,k,M}/m_j .

This is the same sequence for every K,k. No choice of T_j depends on a later requested derivative order, and no diagonal claim at s=0 is made. A fixed coordinate rescaling restores M. The ergosurface is included; no step divides by the stationary Killing norm.

## Cylinder test independent of moving-shell regularity

Fix x>0 in M units **first**. Eventually the entire support is inside the cylinder of radius Mx, so its Komar mass equals M. To see this, truncate the volume at an enclosing sphere: the divergence of the stationary Killing two-form is the trace-reversed volume source, which vanishes outside matter. The filled smooth slice has no inner boundary and the end normalization gives the same Komar coefficient as ADM. There is no assumption that the local integrand is nonnegative. The circumference radius is √X, not 2π√X. Hence

    liminf_j Γ_j ≥ 2/√(4+x²(x+3)/(x+1)).

Take x↓0 only after this inequality for every fixed x. The right side tends to one, contradicting any single δ>0 bounding the full class by 1−δ. The moving-radius estimate of v153 is optional and uses the absolute distance bound rather than compact convergence. No upper bound on Γ or convergence to exactly one is claimed.


---

# Appendix 153 · PC2453-synthesis-v153.md

# PC-2453 — conditional synthesis

The implications below are ordered for checking, not a declaration that their analytic premises have been certified. The collection of appendices contains the local arguments, including earlier conditional statements. Later replacements below take precedence. A version number is not an external theorem.

## Statement and conventions

For every prescribed ADM mass M>0 the proposed answers are **yes** to existence and **no** to a uniform compactness gap, conditional on the finite construction below. No stability, approach from a specified spin side, membership in the numerical family or continuity of a selected root is required. The two conclusions have different quantifiers. In particular the second follows here from localization of the matter, not just from convergence of the spin ratio.

Use real stationary time, angle φ of period 2π, cylindrical radius x and axial coordinate z. Write s²=x²+z², r exp(iθ)=x−1+iz. The physical metric is

    −N²dt² + exp(2μ)(dx²+dz²) + X(dφ−ωdt)²,
    F=N√X, ν=log N, H=μ+ν, Λ=μ+log(X)/2.

The time generator has unit lapse and zero rotation at infinity. Reflection is z↦−z. The sign convention is *dx=dz, dY=(X²/F)*dω in vacuum; the positive circuit about the matter has period −8J. The covering coordinates in the core are not physical identifications. Where the seed uses the same letters, its shift is j and its radius R; F there is NR before multiplying by λ. Use flat two-dimensional derivatives unless a dimension is subscripted.

## I. Finite construction: obligations and deductions

1. **Choose the rectangle before choosing the finite scale.** Fix compact I⊂[1,∞) of angular momenta. For the auxiliary punctured half-plane use weight F=x and the hyperbolic target (dX²+dY²)/X². In L=log X and Y the equations are

       D_F L=−exp(−2L)|∇Y|²,  D_F Y=2∇L·∇Y,  D_F=F⁻¹div(F∇).

   The auxiliary solution required is the exhausted map with bounded discrepancy from (ct,−c(θ−π)) at the puncture, c=4J/π, t=1−log r (here t denotes depth, not physical time), and discrepancy O_I(1/s) from the flat reference with prescribed lifted pole constants at infinity. Use v151 continuation and uniqueness, v139 comparison, v145 local axis argument with B=F/x=1. No finite root is used. For α_* the limiting mean Λ_t, v150 gives l_I≤α_*≤1−u_I by the nonvanishing complex derivative of x/X+ω and the exterior optical index inequality respectively. The integrable O_I(t⁻²) angular energy tail gives continuity from fixed-circle convergence. Set δ=min(l_I,u_I,1/2)/2. Take α∈[δ,1−δ], q∈[−k²,k²], k=.35, b=s_q(1) where s_q''=q s_q with data (0,1). Then sin(k)/k≤b≤sinh(k)/k. No lower margin independent of I has been inferred.

2. **Prescribe the particles and the inner problem.** In seed orthonormal momenta use w²=1+|v|², L_s=Rvφ, E_s=Nw+jL_s and density τ⁻¹χ(L_s/τ)ψ((E_s−1)/ε), with ε=T⁻², τ=exp(−T⁴), χ nonnegative smooth even supported in (−1,1) of integral one, ψ nonzero nonnegative smooth supported in (0,1). All particles have unit rest mass and no charge. With e,P,pφ,Iφ denoting energy, summed transverse pressure, longitudinal pressure and current, y=N/R and W=F/y², solve

       ΔF=8πF exp(2μ)P,   div(W∇j)=−16π exp(2μ)R² Iφ,
       div(F∇ν)=W|∇j|²/2+4πF exp(2μ)(e+P+pφ),
       ΔH=−|∇ν|²+3|∇j|²/(4y²)+8π exp(2μ)pφ.

   The two missing trace-free components are imposed by the mixed disk row and vacuum quadrature, not discarded (step 5). v109 and v71 specify this reduction. At zero shift the limiting U=ν/ε satisfies ΔU=8π²∫_U^∞ψ(v)dv with zero central value and radial derivative. Its positive accumulated radial flux eventually makes U>1 on a fixed empty band before the disk edge r_b. v143 continues this seed; its edge constants F_e, B_seed=∂log r F and Cν=F∂log r ν satisfy B_seed∼c₀²ε², Cν∼c₀ε with c₀>0. Use a vacuum logarithmic strip of length S=(F_o−F_e)/B_seed, F_o=1/(1−α), so S≥s₀(I)T⁴. Embed the disk at (1,0) with scale d=R₀ exp(−S)/r_b, R₀=exp(1−T).

3. **Solve before taking normals.** Let X_j denote the pair of even mean-free and odd periodic C^{j,1/2} traces. At r=R₀ prescribe L=log X_b+ξ₁, Y=−c(θ−π)+X_b ξ₂, X_b=c sinh(pbT)/p, p=(2Cν−B_seed)/F_o. The disk/strip unknowns, entrance conditions, mean current, three logarithmic scales and physical exit are those of v71, v135 and v142. Weight the disk by exp(3S/4), the strip by exp(3(S−σ)/4) for strip coordinate σ∈[0,S], internal equations by T². v142 reduces the limiting kernel to the radial center conditions, the translation constraint and a positive-mode energy identity. Its finite inverse bounds are KT⁴ generally, KT³ for the projected trace alone. With v143 Hessian H₀T², v141 subtracts the terminal area multiple from the **raw** pressure integral. On radius (4KH₀T¹²)⁻¹ the iteration has Lipschitz bound

       KC₁[T exp(−3s₀T⁴/4)+T⁻³+exp(−s₀T⁴)] + 1/(4T⁶).

   This is ≤1/4 eventually and the origin displacement is ≤K(C₀T⁴R₀+2T³exp(−T/2)), less than a quarter radius. Hence, given these estimates, the inner solution exists for every ||ξ||≤2exp(−T/2). On these zeros the physical image formula uses the pushforward of λ4F exp(2μ)P d²ζ, with direct minus reflected logarithm and background x. Gauss and the affine strip mean give equality of both area jets. Its charge is comparable on I to T⁻⁴; the displacement is at most R₀exp(−S). Only fixed-parameter trace differences have the exponentially small variation bound of v140. A varying α changes d; continuity at fixed T suffices.

   Solve the finite exterior by v151 with this weight and the retained seam. Take both normals in increasing log r and divide the twist component by X_b. For Kθ=|Dθ|, W₀=exp(−3s₀T⁴/4), Z_T=C_I(T⁴R₀+2T³exp(−T/2)), the required X₆→X₅ estimates are

       Lip(N_i−Kθ) ≤ C_I[T⁻¹+T⁴W₀+(T⁹+T⁴)Z_T],
       Lip(N_o+Kθ) ≤ C_I/T,
       ||(N_i−N_o)(0)|| ≤ C_I[T⁴R₀+exp(−7T/8)].

   For the first use v138 and v144's subtraction of two solved endpoint identities, not the off-equation T⁻³ bound multiplied by T³. For the second and third use v122 with v139 and v152: the angular conjugated energy gap is 1−(7/8)², and only the angular derivative of the drift forces the zero-trace equation. No continuity statement supplies this bound. Apply (2Kθ)⁻¹ on the projected pair only. The error norm times its fixed inverse norm is eventually ≤1/4, and the displacement ≤exp(−T/2)/4. Thus ξ↦ξ−(2Kθ)⁻¹(N_i−N_o) has a unique fixed point in the exp(−T/2) ball of size O_I(exp(−7T/8)). Continuity follows by frozen-input continuity and the common contraction, not by differentiating the embedding.

4. **Two scalar conditions at one point.** On that graph let Φ be the mean of rΛ_r at a fixed small r_f where DF≠0, D=∂x−i∂z. Let E_o be the integral of (|∇L|²+|∇Y|²/X²)/(8π) from R₀ to r_f in the plane. Write a dot for increasing log r. Use v144 and v150:

       R₁=T mean(ḊL_i−ḊL_o)=(s_q'(1)−1)/b+o_I(1),
       R₂=Φ+E_o−mean ḊΛ_i=α−α_*+o_I(1).

   Here Ḋ denotes the dot derivative. The first comparison is to log[T s_q(t/T)] after subtracting log c from the exterior mean. The second splits at a fixed large depth before taking T large, using the integrable tail on both sides. Choose the same T for errors <.03 and <δ/2 respectively. The q faces give −k tan(k/2), k tanh(k/2) before errors, both of magnitude >.06; the α faces have margin ≥δ before errors. Poincaré–Miranda gives a common interior zero for each J. No primitive through a critical point is used to define the rows.

5. **Recover all fields.** v125 and v148: conservation and the four bulk equations make

       D²F−2DH DF+2F(Dν)²−W(Dj)²/2

   holomorphic in the seed disk. Multiplication by the centered coordinate squared kills the low modes, and reflection plus the high sine row kills its imaginary boundary trace. The remaining real constant vanishes at the center. The current integral recovers the omitted mean shift slope. At the outer seam, the matched period, tangential data, projected normals and R₁ match both derivatives of ω by duality. The image derivative has one simple zero by winding; the real logarithmic residue in Λ there equals R₂ by integrating ΔΛ=−(|∇L|²+|∇Y|²/X²)/4. Reflection kills the remaining periods. Thus there is no independent surface stress or conical source at the saddle provided the transmission identities hold.

   In v140 notation K=∂time+Ωη=a∂time,seed, η=h_a∂φ,seed−k_c K, a=√(λρ), h_a=√(λ/ρ); k_c is the core scale, not the face constant. The chart inequality 1+k_cρj>|k_cρy| gives X>0. Match Ω by the shift value. For physical conserved E,L_particle use E_s=(E−ΩL_particle)/a and L_s=(L_particle−k_c(E−ΩL_particle))/h_a. The density has an additional factor exp(−2C) for μ_phys=μ−log d+C. Its spatial cutoff changes only on the forbidden band where E_s>1+ε for |L_s|≤τ, so transport holds there and across the zero extension. The compensation cancels from the pressure measure. Neither Ω nor C changes the stationary frame at infinity.

## II. Fixed-member geometry and escape

v145 supplies the axis and end argument from the exhausted, filled equations. With u=log(X/x²), B=F/x, A=exp(2u)/B, the vacuum equations lift to div₅(A∇ω)=0 and div₃(B∇ν)=x²A|∇ω|²/2. The apparent 1/x growth of ω is locally square integrable in the five-dimensional lift; cutoff energy, weak removability and elliptic iteration give smooth even fields. The connected axis has H−log B constant, zero by the end normalization. Thus exp(2μ)−exp u vanishes quadratically, giving elementary flatness for the actual 2π period. The end multipoles are ν=−m/s+O_k(s⁻²), μ=m/s+O_k(s⁻²), ω=2J/s³+O_k(s⁻⁴); m is the ADM mass, positive by the integrated lapse equation. These bounds need not be uniform in I.

Given this smooth filled product and N>0, fix any event. Take a spatial segment c from it to a north-axis point of radius S beyond all matter. Traverse it in time D>2 max|c'|_h/min N, with h the spatial metric and extrema on c, adding the rotation ∫ω(c)dt. Axial symmetry makes the squared speed −N²+|c'|_h²/D²<0 even in matter, on joins, or across the axis. On the north axis continue with dt/ds=exp(μ−ν)+c₁/s², c₁>0. The outgoing time U=t−P, P_s=exp(μ−ν), P=s+2m log s+O(1/s), has a finite limit and U=U_∞−c₁/s. v149 constructs a nondegenerate C¹ null completion using the angular correction Q_s=ωP_s and a sphere flow removing the radial-angular term. Its boundary metric in ambient coordinates is 2dU d(1/s)+γ_round. Thus the tail reaches future null infinity, not timelike infinity. Every event is in its chronological past. This argument is per member; it does not infer absence of a horizon from any limit.

## III. One sequence, both questions

Choose I_j=[j²,(j+1)²], J_j=j², and T_j above the finite thresholds for that box and above T_{j−1}+1. Choose any simultaneous zero there. v146 normalizes both target coordinates by j², interpolates the inner reference to extremal Kerr of mass j on 2≤s≤4, and compares distance against a multiple of arctan(s)/s corrected near the cusp. The needed **absolute** conclusion is

    s dist(U_j,K_j)≤A_* for s≥4,   |m_j−j|≤A_*/2.

Here U_j denotes the target pair, not outgoing time. The mass bound follows from the equatorial log-height coefficient at infinity for each member separately. A bound with an uncontrolled box constant would not suffice. Put a_j=M/m_j. Pull back by dividing space and time by a_j and multiply the metric by a_j²; pull particle velocities back in orthonormal components and multiply the distribution by a_j⁻². This preserves the unit mass shell and transport and scales the stress in orthonormal components like curvature. Mass becomes M exactly and angular momentum a_j²j², giving ratio j²/m_j²→1.

Use the same nonrotating stationary frame and Cartesian quasi-isotropic coordinates for every member. In units M=1 put a=1/m_j and q_K=j/m_j. On any fixed enlarged shell bounded away from zero the matter is absent eventually, target distance to Kerr of mass q_K is O(a), and differentiated B−1 is O_k(a²). v147 fixes the missing shift constant by integrating the equatorial gradient difference from infinity, uses the five-dimensional divergence equation for δω with source −δA∇ω_K, then the three-dimensional lapse equation and the quadrature for H. Division of the transverse coefficient difference by x² costs two spare derivatives by even Taylor expansion. This yields O_{K,k}(a+|q_K−1|) for every Cartesian tensor norm on each compact K. Restoring M is a fixed scale change. The open exterior has s=r_BL−M>0; it includes the poles and ergosurface but not the degenerate horizon. The sequence does not depend on K or k.

**Direct quantitative diagnostic, independent of the tensor bootstrap.** In mass units choose the cylinder x=a^(1/3). Eventually x>4a and all matter lies inside s≤a(1+R₀exp(−S)). The Komar volume integral inside this cylinder equals the total mass, since the stationary Killing identity has no vacuum source or inner boundary and the ADM and Komar end coefficients agree. No sign assumption on the local Komar integrand is needed. On the equator of extremal Kerr,

    X_K=4q_K²+x²(x+3q_K)/(x+q_K).

The target metric dominates |d log X|, hence X≤exp(A_*a/x) X_K. As q_K>0 and q_K≤1+A_*a/2, the *same finite member* satisfies

    Γ ≥ exp(−A_*a^(2/3)/2) /
        sqrt((1+A_*a/2)²+3a^(2/3)/4).

Thus liminf Γ≥1, contradicting every proposed common positive gap. This is a lower bound only, not Γ≤1 or Γ→1. It uses the separate moving-radius distance estimate, not an extrapolation of compact convergence. Alternatively take fixed x>0 first and then x↓0. Rcirc=√X, not 2π√X.

---

# Appendix 157 · PC2453-finite-audit-v157.md

# Finite existence audit after the two corrections

Read with v153 and its frozen sources, replacing the reduction by v154, the finite inverse by v155, and the two source passages by v156. The result under audit is: for each compact I⊂[1,∞) there is a finite T_I such that for every J∈I and every T≥T_I at least one filled member exists at that J in unit-center coordinates. This quantifier does not assert a continuous choice of a root. The interior of the scalar rectangle, not its boundary, supplies the member.

## 1. Input order before any scalar zero

The following constants are upper bounds, enlarged finitely often before the corresponding tail test. A later increase of T never requires decreasing an earlier constant. A seed bound and a bound for a solved physical source are distinct inputs.

1. **Free data.** Take smooth nonnegative χ even of integral one supported in (−1,1), nonzero ψ supported in (0,1), as in v154. Choose the even angular bump of integral one near the outward ray separately. Fix J∈I, c=4J/π and the common lift with Y translated by −8J, odd about θ=π. Fix the reference interpolation and a small neck. No α, q or core measure yet.
2. **Auxiliary problem only.** Set F=x. On smooth rounded truncations solve v151's lifted Dirichlet continuation. The fixed-domain Jacobi kernel vanishes by the weighted index form, the distance-to-extension bound gives image diameter O(d) on balls of radius d/2 at boundary distance d, and local energy plus Bochner give bounded gradients. The continuation bounds may depend on the truncation. At full period replace them by v139's reference comparison with charge zero. The scaled estimates then hold away from the artificial boundaries. Use the axis logarithm and the Newton ring divided by cutoff depth for uniqueness after diagonal compactness, not artificial normal convergence. This defines P_J before any physical trial. The uniform axis and end controls needed below come from v133 with fixed paths avoiding the puncture, not from a filled body.
3. **Margin first.** v150 uses the auxiliary mean energy bounds between positive multiples of t⁻² to control the limiting mean Λ_t=α_*. The nonzero holomorphic factor of D(x/X+ω) after the Cauchy-potential correction gives the lower bound l_I; the negative initial trace curvature and the free-start optical index inequality give the upper bound 1−u_I. In the latter the positive cost is 2/∫N² along a minimizing segment; only the exterior of a fixed auxiliary torus is used. The depth of that torus is chosen from auxiliary constants. Fix δ=min(l_I,u_I,1/2)/2, then α∈[δ,1−δ], q∈[−k²,k²], k=.35, b=s_q(1) as in v144. Neither the finite cone sign nor the saddle position selects the rectangle.
4. **Exact seed and linear thresholds.** Independently solve v143's limiting radial problem and choose the empty band and edge r_b strictly inside a larger disk. The radial implicit-function inverse uses center values, not free boundary shooting. Its continued seed gives B_seed∼c₀²ε², Cν∼c₀ε, Cν²/B_seed=1+O(ε²), ε=T⁻², τ=exp(−T⁴). Now F_o=1/(1−α), S=(F_o−F_e)/B_seed lies in [s₀T⁴,s₁T⁴], s₀>0. Fix the limiting disk inverse bound L from v142 for both Hölder exponents. Its kernel calculation uses the positive radial derivative, the center translation row for n=1 and the high sine constraint for n≥2; it does not assume a finite collar inverse. Require S≥4, the projected strip perturbation ≤1/2 after the flat inverse, Lη_T≤1/2 for the entrance Schur error of v155, and the shifted K and shear feedback perturbations each ≤1/2. Here K=|Dθ|. Obtain K₀ for v155 (1), including T²-scaled internal loads, an unweighted T⁴ projected-area column and a T³ projected height/twist column. The strip mean estimate uses γ=3/4 throughout. Neither the incorrect zero height example nor the stronger return exponent of old v123 is needed.
5. **Solve the core, not the exterior.** Fix K₀,H₀,C₀,C₁≥1 for the inverse, off-equation Hessian H₀T², centered origin load C₀R₀ and raw feedback derivative, respectively. R₀=exp(1−T), W₀=exp(−3s₀T⁴/4), E=exp(−T/2). The trial disk integral in v141 is evaluated even off the field equations. The height factors have seed lower bounds c_I/T and 1, perturbed by O_I(T⁻¹²). The current factor y₀(s) is screened by γ>C_I ε. These bounds precede the graph. Set r_*=1/(4K₀H₀T¹²) and require

       K₀C₁(TW₀+T⁻³+exp(−s₀T⁴))≤1/8,   1/(4T⁶)≤1/8,
       K₀(C₀T⁴R₀+2T³E)<r_*/4.

   Hence the iteration is a contraction on the full ball for all ||ξ||₆≤2E. The solution has norm ≤Z_T=C_I(T⁴R₀+2T³E) and trace Lipschitz constant ≤4K₀T³/3. The seed itself is exact before the image load; there is no approximate bulk error multiplied by exp(3S/4).
6. **Physical source, then prescribed-weight exterior.** On these internal zeros v154 recovers the disk constraint, mean current and entrance jets. v140's empty band, spacelike generator, disk Gauss and affine strip mean give the physical area image with charge c_I T⁻⁴≤Q≤C_I T⁻⁴, displacement ≤R₀ exp(−S), and fixed-parameter TV Lipschitz coefficient η≤C_I T⁻¹W₀. The determinant and conformal compensation are fixed algebraically before any meridian primitive through the exterior saddle. Require exp(−s₀T⁴)≤min(1/2,R₀), CQT small, QT²≤1 and ηT²≤1. This gives 1/2≤F/x≤2. Reuse steps of v151 now with the physical seam retained and prescribed F, not an assumed exterior solution depending on its own normal. v139 gives compact normalized ranges and O_I(1/t) gradients even at that seam. The stronger displacement, not half-radius alone, bounds the angular drift derivative by O_I(exp(−t)).
7. **Projected pair.** Both derivatives point toward increasing log r; both twists use the same X_b. Use v122's mean-free angular energy gap 15/64, choosing the initial depth t₀ so lower terms cost ≤15/128. The off-neck C_I/x bound is v152's pre-root patch estimate. This gives ||N_o(0)||₅≤C_I exp(−7T/8), Lip(N_o+K)≤C_I/T. On the inside v156 gives at least exp(−7S/4) for the zero-terminal area transfer with the indicated polynomial factor. Subtract the Gauss identities at **two solved cores** as in v144: the image difference costs C_I ε²(TW₀+exp(−s₀T⁴)) times their field difference. Using the raw T⁻³ preconditioned bound instead would leave a T⁰ error. With B_* the fixed inverse norm of 2K on the projected pair, enlarge T so

       B_* C_I[2/T+T⁴W₀+(T⁹+T⁴)Z_T]≤1/4,
       B_* C_I[T⁴R₀+exp(−7T/8)]≤E/4.

   The fixed trace is O_I(exp(−7T/8)), not merely ≤E. At fixed T pull the strip to s/S, use v155's operator continuity, and integrate the separated kernel on the fixed disk. Then v151's compactness plus the spare derivative in the seam Schauder estimate gives continuity of the exterior normal at frozen trace. The uniform contraction implies continuity of the fixed trace. No small α derivative, continuous scalar root, or inverse for the scalar rows is used.

## 2. Direct pre-root transfer of the second scalar row

The earlier compactness and tail split in v144 suffices for an unspecified o_I(1). It does **not** itself give a rate for replacing the auxiliary flux and energy by those of a finite trial. The Newton ring comparison in the auxiliary uniqueness proof cannot just be reused: it is harmonic for x, not for F. Here is a direct estimate filling that quantitative step, without assuming any meridian matching. It works even before solving the projected pair.

Write s²=x²+z², R²=1+s², r=|(x,z)−(1,0)|, t=1−log r, B=F/x. Let U be any step-6 exhausted map at the same J as P_J. Since the periods agree, w=dist(U,P_J) descends. For D_F=Δ₃+∇log B·∇, product distance convexity, with smooth regularization at coincidence, gives

    D_F w ≥ −C_I Q/(r²t) in the deep neck,
    D_F w ≥ −C_I Q/(xR³) elsewhere.

Indeed the defect is dP_J(∇log B); use the auxiliary cylinder gradient estimate and the off-neck scaled disk estimate. Both maps have bounded discrepancy from the same reference up to the seam and discrepancy O_I(1/R) at infinity. The seam discrepancy is bounded, not small.

Put P equal to the angular average of (r²+2x(1−cos v))^(-1/2). This is the positive Newton potential of the unit ring, Δ₃P=0 off the ring. In the neck P is comparable to t and |∇P|≤C/r: the distance is comparable to √(r²+v²) for |v|≤π, and the differentiated kernel is bounded by the inverse squared distance. Elsewhere P≤C/R, |∇P|≤C/R² by separation. Thus |D_F(P/T)|≤CQ/(Tr²) in the neck and ≤CQ/(TR⁵) outside. The sign of this term is not prescribed.

Use H=64/(1+R)−x/R³ and V=A T²H−χ(t)t² with a fixed smooth deep-neck cutoff equal to one beyond t₀. Direct differentiation gives

    −Δ₃H=64(1+2R)/(R³(1+R)²)+1/(xR³)−15x/R⁷
          ≥17/R⁴+1/(xR³).

Here 64R(1+2R)/(1+R)²≥48 for R≥1 and x/R³≤1. Choose A for positivity and the compact transition, then T for the drift. Off the neck |∇log B·∇H|≤CQ/R⁵. Deep inside r²D_F t²=2+2t∂t log F≥1 and the adverse drift on A T²H costs at most C A T²Q r in cylinder units, ≤1/2 eventually. Hence −D_F V≥1/(2r²) deep and ≥cT²(1/R⁴+1/(xR³)) elsewhere, and 0≤V≤C T²/R.

Choose a fixed multiplier a₁ on P/T to dominate the seam, then a₂ on QV to absorb both the reference defect and a₁ times the drift of P/T. At fixed outer radius N remove the axis with a positive multiple of log(4N/F), which is D_F-harmonic since Δ₂F=0. Let the axial cutoff vanish, then that multiple vanish, then N→∞ with the O_I(1/N) outer error. Consequently

    w ≤ a₁P/T + a₂QV ≤ C_I[P/T+T⁻²/R].                           (2)

This uses neither a regular physical axis nor the physical residue. On a fixed annulus separated from the ring and axis, derivatives of F−x are O_I(Q); in bounded target charts the subtracted map equations and interior Schauder estimates give differences O_I(1/T) through any fixed order. In particular at the fixed circle r_f with |DF|≥1/2 the quadrature flux differs by O_I(1/T). It is a local differential there, not a primitive around the saddle.

For t₀ sufficiently large and t₀≤t≤T/2, take lifted cylinder disks of radius t/8 and normalize both targets by ct after a common constant twist translation. The charts are uniformly bounded by the reference estimates. On unit rescaling, (2) bounds the coordinate differences by C_I t/T. The difference of drifts is O_I(tQ) in C^{0,β}: the monopole has cylinder gradient O(Q) and its next derivative from the log denominator is O(Q²+Qr); the noncentral error on the enlarged disk costs O_I(Q exp(−S)) and the reflected derivatives O_I(Qr), with r evaluated there. Thus even the scaled first derivative costs O_I(tQ) since tQ and t exp(−7t/8) are bounded. The two individual normalized gradients and first Hölder norms are bounded by the local energy estimate and elliptic bootstrap. Subtracting the coordinate equations gives a linear system with bounded first and zero order coefficients and forcing O_I(tQ). Interior estimates give an O_I(t/T) scaled gradient difference. Undo scaling: the difference of cylinder energy densities

    e=|∇L|²+exp(−2L)|∇Y|²

is ≤C_I/(Tt), since each gradient in a normalized chart is O_I(1/t) and the coefficient differences are O_I(t/T). Integrating from t₀ to T/2 costs C_I log(T)/T. The finite segment [T/2,T] and auxiliary tail [T/2,∞) cost O_I(1/T) separately by v139. The fixed initial segment costs O_I(1/T) by the annular estimate. This proves, uniformly on the trial box,

    |Φ_o(r_f)+E_o(R₀,r_f)+α_*(J)| ≤ C_I(1+log T)/T.             (3)

The sign uses Φ_P+E_P=−α_* with r∂r=−∂t. This argument does not require rates for cofinal exhaustion or compare maps of different periods.

## 3. Final thresholds and the first use of the common zero

On the projected graph let Z_*=C_I(T⁴R₀+T³exp(−7T/8)). In the covering Cartesian chart write D_c=∂σ−i∂θ, σ increasing log radius. Since ζ²∂²=D_c²−2D_c, the exact vacuum constraint gives

    D_c H=−1+(D_c²F+2F(D_cν)²−W(D_c j)²/2)/(2D_cF).

The −1 is necessary. The denominator is bounded below by c_I ε²; numerator and denominator change from the seed by O_I(ε² Z_*) because Dj/y is O_I(ε Z_*) in cylinder units. The covering μ derivative is H_σ−ν_σ; the other contribution to Λ is half the **physical** log-height derivative. Constants from embedding, rotation and meridian normalization disappear. Therefore

    mean Λ_i,σ=−1+(B_seed−Cν)²/(B_seed F_o)−p/(exp(2pbT)−1)+O_I(Z_*)
               =−α+O_I(T⁻¹+Z_*).

Together with (3) this gives |R₂−(α−α_*)|≤C_I[(1+log T)/T+Z_*]. Require the latter <δ/2. No inner normal of a putative exterior H at the seam has been substituted.

For R₁ the right lift has bounded exp(7T/8) norm by step 7. The v122 angular estimate and v144 mean equation yield the comparison with log[T s_q(t/T)]. The linear difference has potential between a/t² and A'/t², a>0, by comparability of heights, and forcing O_I(exp(−t/2)+T⁻⁴/t). Choose β₀∈(0,1/2] with β₀(β₀+1)<a. A multiple of t^−β₀ dominates both endpoint errors and this forcing; on [T/2,T] the resulting second derivative bound gives T times the terminal slope error O_I(T^−β₀). Require C_I(T^−β₀+TZ_*)<.03. The leading value (s_q'(1)−1)/b has face values −k tan(k/2), k tanh(k/2), of magnitudes >.06. These requirements and the previous ones all hold on tails, so they hold simultaneously, without choosing roots while setting constants.

The two rows are continuous on the same closed rectangle and have strictly opposite signs on their respective faces. Poincaré–Miranda gives an interior zero. **Only here** use R₁ to remove the remaining height layer and identify complete Killing jets. The image winding yields one simple saddle; only after the jets match is R₂ its real logarithmic residue. Apply v154 and v156 for the two joins, constraint, transport and absence of a residual period. v145 then fixes the axis and AF constants; the positive lapse and complete filled product give v149's finite-member escape. None of these post-root conclusions are inputs to (2) or to the contraction.

---

# Appendix 154 · PC2453-equivalence-v154.md

# Core equivalence, replacing the first obligation of v153 §IV

This supplement and v153 §§I–III are read together. The assertion is an equivalence of **zero sets** for the specified circular, reflected, centered disk with a vacuum collar, not an existence theorem, an equivalence of arbitrary inhomogeneous residuals, or a classification of all rotating Vlasov bodies. All lengths and weights here are finite. Assume a filled regular disk, N,R positive, the stated label cutoff with an open empty band, nonvanishing area gradient in the collar, and a spacelike physical axial generator. The exterior matching conditions enter only at the last step.

## 1. Unreduced equations to six real components

Signature −+++, Einstein constant 8π. In isothermal base coordinates x,z write h=M²δ, M=exp μ, and orbit matrix G for −N²dt²+R²(dφ−jdt)². Put ν=log N, F=NR, H=μ+ν, y=N/R, W=F/y². Indices A,B are orbit indices and i,k are base indices. In the orthonormal frame n=(∂t+j∂φ)/N, m=∂φ/R use p=wn+lm+v with transverse v, w²=1+l²+|v|². For the unit future mass shell, L=Rl, E=Nw+jL, and the measure after transverse angular integration is 2π dE dL/F because |v|d|v|=w dw. For f of the two labels, possibly times a base selector, integrate (w²,|v|²,l²,wl) against f times this measure to obtain (e,P,tφ,I). Thus T(n,m)=−I, transverse stresses are P/2 each, T_Ai=0 and tr T=−e+P+tφ. The selector must satisfy transport separately.

For an independent derivation freeze the orbit basis at one point by subtracting the value of j, not its derivatives. At that point G is diagonal, and A_i=G⁻¹G_i has rows (2ν_i,j_i/y²), (−j_i,2(log R)_i). Consequently tr(A_i A_k)/4=ν_iν_k+(log R)_i(log R)_k−j_i j_k/(2y²). In the original basis the top row is (2ν_i−j j_i/y²,j_i/y²). The base connection is δ^i_k μ_l+δ^i_l μ_k−δ_kl μ_i. The remaining nonzero types are Γ^A_iB=A_i/2 and Γ^i_AB=−G_AB,i/(2M²), with symmetry below. Contracting ∂cΓ^c_ab−∂bΓ^c_ac+Γ^c_cdΓ^d_ab−Γ^c_bdΓ^d_ac gives

    Ric_Ai=0,
    −2M² Ric_AB=ΔG_AB+∂i log F ∂iG_AB−(G_i G⁻¹ G_i)_AB,
    Ric_ik=−δ_ik Δμ−Hess_h(log F)_ik−tr(A_i A_k)/4.

In the orbit row the base connection trace cancels the derivative of M⁻²; the two cross products give the last matrix term. Raising the first index converts the right side to F⁻¹∂i(F A_i). In the base row the orbit connection trace is ∂i log F. Define

    A=ΔF/F,   B=div(F∇ν)/F−|∇j|²/(2y²),
    C=div(W∇j)/F,   D=ΔH+|∇ν|²−3|∇j|²/(4y²),
    ∂=∂x−i∂z,   Q=∂²F−2∂H ∂F+2F(∂ν)²−W(∂j)²/2.

The orbit trace, upper right, and time diagonal plus j times upper right, multiplied by M², are −A, −C/2, −B. The last combination differentiates the coefficient −j in the top row before canceling it. The base coordinate trace is −2D−A+2B by Δlog F=A−|∇log F|² and log R=log F−ν. The difference xx−zz minus 2i times xz is −Q/F. The five corresponding trace-reversed source combinations divided by 8π are

    −M²P,  M²I/y,  −M²(e+P+tφ)/2,  M²(e−tφ),  0.

Therefore the disk rows, in unscaled form, are

    ΔF=8πFM²P,                   div(F∇ν)=W|∇j|²/2+4πFM²(e+P+tφ),
    div(W∇j)=−16πM²R²I,         ΔH=−|∇ν|²+3|∇j|²/(4y²)+8πM²tφ.

In reverse, these imply the orbit and transverse trace equations by the same identities. If the raised orbit residual has just its lower left entry left, symmetry after lowering forces R² times that entry to vanish; no division by g_tt occurs. Four base-orbit components vanish identically. Q supplies exactly the remaining two real equations. The calculation is off shell; `ricci154.py` independently contracts coordinate two-jets including g_tt=0 (j=9/10).

## 2. Disk constraint and support

Take F=1+ε²f_D, ν=εU, j=εZ, and H as independent fourth variable, μ=H−ν. Divide the four rows in displayed order by ε², ε, ε, 1. Use the center values of the seed and U_x(0)=0. These are imposed normalizations or restrictions of this construction, not consequences of Einstein's equations for all solutions. The remaining disk row is the projection onto sine modes n≥2 of Im(ζ²Q)/(2ε²) on the edge, ζ centered complex Cartesian coordinate. Multiplying the bulk and entrance rows by T² and using the positive exponential weights does not alter their zeros. At orders (6,6,6,5) the disk bulk orders are (4,4,4,3) and the mixed trace has order 4, including the derivative of H.

Use τ⁻¹χ(L/τ)ψ((E−1)/ε) as in v153, with a smooth selector equal to one inside and zero before the edge. On its transition require N−τ|j|>1+ε, ensured by the strict v140 band estimate. Thus the geodesic derivative of the selector multiplies zero on the entire mass shell. On the inner region the Killing labels are conserved, and on the outer region f vanishes. The momentum integrals have locally bounded support since |L|≤τ, N>0, R>0 and Nw≤1+ε+τ|j|. Smooth bump cutoffs allow differentiation in unconstrained orthonormal momentum coordinates. No moving energy endpoint term or spatial sheet is needed. Integration of the transported distribution gives ∇^a T_ab=0.

Let E_ab now denote the trace-reversed Einstein residual. After the four disk equations, its trace is zero and only a trace-free transverse block remains. Contracted Bianchi and stress conservation yield ∇^a E_ab=0. For b transverse the metric-derivative term E^{ac}∂b g_ac/2 vanishes by transverse conformality, leaving ∂i(F E_ib)=0. Hence (∂x+i∂z)[F(E_xx−iE_xz)]=0 and Q=−2F(E_xx−iE_xz) is holomorphic. Reflection makes the Taylor coefficients of ζ²Q real; regularity at the filled center makes its constant and linear coefficients zero. The projected row therefore kills the entire imaginary boundary trace. Harmonic uniqueness and the central zero give Q=0. Conversely Q=0 implies the row. This implication would fail for a punctured disk or for untransported matter.

## 3. Vacuum collar, including the omitted mean

Let s=log(r/r_b) in covering coordinates. The two-dimensional divergence and quadratic gradient equations acquire the same r⁻² factor. Put F₀=F_e+B₀s, ν₀'=Cν/F₀, y₀=exp(2ν₀)/F₀, p=y₀'/y₀. Use

    F=F₀+ε²a,   ν=ν₀+(Cν/B₀)log(F/F₀)+εh,   j=εy₀w,
    d=log(y/y₀), V=∇w+p w e_s,  b=F exp(−2d)/y₀.

Here h is a strip scalar, not the earlier base metric. Exactly F∇ν=(Cν/B₀)∇F+εF∇h and W∇j=εbV. Thus, with Δa=0 imposed, the lapse row is Δh+∇log F·∇h=ε exp(−2d)|V|²/2. Off shell there is also (Cν/B₀)ΔF in the unconverted divergence; its removal is a triangular row operation, not an identity at arbitrary inputs. The shift rows are

    Π[div V+(∇log F−2∇d−p e_s)·V]=0,
    mean(F exp(−2d)V·e_s)=y₀ I_D/ε,
    I_D=−8∫disk M²R²I dx dz.

Π deletes the mean. The first bracket equals b⁻¹div(bV). If it equals c(s), differentiate the second row **after dividing by y₀**: 0=mean div(bV)=c(s) mean b. Positivity forces c=0. Conversely the full vacuum equation makes the mean flux constant; integration of the disk equation fixes that constant to I_D because dl=r_b dθ cancels the normal derivative factor and 16π/(2π)=8.

At entry use the inverse of the displayed transformation for the three values and differentiate it on the disk with ∂s=r∂r, extending the reference functions to the edge. In particular εh_s=ν_s−(Cν/B₀)F_s/F and εy₀w_s=j_s−p j. Mean and projected slopes of a,h recover all of F_s,ν_s. The projected w_s jump leaves a constant d₀; the true mean flux jump is ε mean(b)d₀, hence d₀=0. All three Killing fields thus have matching first jets through a vacuum band. Weak elliptic continuation and bootstrap apply locally with F,W positive. The first-order mean row requires order 5, not a second mean Neumann datum.

For the missing H use **Cartesian** derivatives, not the conformal factor of the cylinder. On each small vacuum patch solve the fourth Poisson row for a temporary H₀. The preceding divergence proof makes Q(H₀) holomorphic; ∂F is holomorphic since ΔF=0. Thus ∂H=∂H₀+Q(H₀)/(2∂F) is locally the derivative of a real primitive, differs by a harmonic correction, and gives both Q=0 and the trace row. This is independent of H₀. The annulus period is zero by reflection reversing its generator and preserving the real differential. Matching the constant at one point suffices since the common Killing jets determine the same derivative on the edge. If using cylinder coordinates instead, μ_cyl=μ+log r: omitting the added derivative would corrupt the scalar flux.

## 4. Physical exit and reverse transmission

Use K=∂time+Ωη=√(λρ)∂t, η=√(λ/ρ)∂φ−kK on the cover, with physical angle period 2π and real time. This constant change acts on tensors, not as a periodic seed time coordinate. Put u=ρj, v=ρy, b₁=1+ku, D₁=b₁²−k²v², A_p=λF. Contracting the orbit block gives X=A_pD₁/v, ω=Ω+(ub₁−kv²)/D₁ and physical lapse A_p/√X. Require b₁>|kv|. For any spatial derivative ∂a,

    (X²/A_p)∂aω=(A_p/v)[(b₁²+k²v²)∂a u/v−2kv b₁ ∂a v/v].

This follows by multiplying the quotient derivative by D₁²; no derivative of Ω is allowed. With increasing s take this expression as Zθ for a=s, and its negative as Y_s for a=θ. These are exactly the dual traces with *ds=dθ. Prescribe log(−∫Zθ dθ/(8J))=0, mean log(X/X_b)=0, Πlog X=ξ₁ and the odd zero-mean primitive of ΠZθ divided by X_b equal to ξ₂. This fixes the mean twist slope, not an additional twist value. The corresponding normals are Π(F_s/F−v_s/v+D₁,s/D₁) and Y_s/X_b. At the seed ku=0 and kv=exp(−Z₀), let H₁=coth Z₀, Q₁=csch Z₀. For nonconstant variations f=δA_p/A_p, l=δlog v, w₁=δu/v, differentiation yields

    δlog X=f−H₁l+Q₁w₁,
    δZθ/X_b=H₁∂s w₁−Q₁∂s l+p w₁−pQ₁f.

Here ∂sδu/v=∂s w₁+p w₁, and H₁−exp(−Z₀)Q₁=1. For log increments of λ,k,ρy₀(S) at fixed covering fields, mean relative area, log period and mean height have rows (1,0,0),(1,1,0),(1,1−H₁,−H₁). These reproduce v135 without assuming its inverse bounds.

For physical energy and momentum use E_s=(E−ΩL)/√(λρ), L_s=(L−k(E−ΩL))/√(λ/ρ). Their absolute Jacobian 1/λ cancels the determinant factor in the label measure. On embedding by scale d_phys, add −log d_phys+C₀ to μ and multiply the distribution by exp(−2C₀). The orthonormal shell measure is Lorentz invariant; the transverse stresses scale by that same density factor. In the area equation the coordinate Jacobian cancels d_phys⁻². The physical logarithmic source is exactly the pushforward of λ4FM²P dx dz. Its reflected image potential plus background x has the correct Poisson equation. Undoing the v141 area row is legitimate since Id−(B₀/F_o)ℓ mean has scalar pivot 1−(B₀/F_o)mean ℓ>0, ℓ=log(R₀/|2+R₀ exp(iθ)|). Boundary equality and harmonic uniqueness in the filled disk then recover the full area normal.

At a common root, the projected normals plus R₁ give the full height normal, and oddness fixes the twist normal mean. Duality fixes both shift derivatives, leaving Ω to align the value after the exterior frame has been fixed. As at entry, the vacuum Killing fields bootstrap across the join. For the exterior simple zero of ∂F the quotient above has at most a simple pole with real residue by reflection. Integrating ΔΛ=−(|∇log X|²+|∇Y|²/X²)/4 on the punctured annulus gives residue Φ+E_o−mean Λ_i,s=R₂; zero removes the pole. This last implication needs the v148 winding and location hypotheses, not just the core equations. With the exterior constant set at infinity C₀ aligns μ without changing the source. No sheet or additional boundary condition remains. Conversely a smooth filled solution satisfying the chosen chart, labels, center restrictions, exterior image normalization and prescribed traces gives every zero row by reversing these operations. The image normalization follows for the stated decay and zero axis trace by half-plane harmonic uniqueness.

---

# Appendix 151 · PC2453-exhausted-map-v151.md

# continuity of the exhausted return before the scalar zeros

15:02:41 UTC. Two distinct limits are needed. For a finite trial the physical seam t=T is retained while the axis and far boundaries disappear. For the auxiliary F=x problem the cusp boundary also disappears. Neither limit is a continuation of a truncated solution across a Dirichlet face.

## Existence on a fixed truncation

Work on the rounded annulus x>ε, s<N, r>exp(1−T), s²=x²+z², r=|(x,z)−(1,0)|, t=1−log r, rounding only at s>N/2. The actual weight F=xB is harmonic and positive on the closure, with B between 1/2 and 2 (auxiliary B=1). Its possible critical point does not enter the denominator of D=F^−1 div₂(F∇). In coordinates L=log X and Y the target metric is dL²+exp(−2L)dY². The equations are

    DL+exp(−2L)|∇Y|²=0,     DY−2∇L·∇Y=0.

The boundary lifts of v139 have one translation −8J under the same positive turn and their relative constant is fixed. Subtract −4Jθ/π before extending the periodic parts in collars; restore it afterwards. Write H=(L_e,Y_e) for this extension. Continue with H_λ=(L_e,λY_e), including the period in this scaling, plus a single-valued zero-boundary correction in C^{2,β}, β=1/4 or 1/2. At zero solve DL=0 and Y=0.

15:02:54 UTC. For these particular weights openness follows from the weighted index form. The linearization at a zero has Laplacian principal part and compact lower terms into C^{0,β}, hence index zero. For a kernel section V, integration by parts gives

    0=∫F [|∇^U V|²−Σ⟨R(V,U_i)U_i,V⟩].

The cut terms cancel by translation and the true boundary term vanishes. Curvature −1 forces a parallel section with zero trace, hence zero. The implicit function theorem applies.

For closedness, the extension tension is bounded by M for all λ on this fixed domain. Product-distance convexity gives dist(U,H_λ)≤Mφ, −Dφ=1, φ|∂=0, by smooth distance regularization. Thus the images stay in bounded local charts on a finite atlas of lifts. At boundary distance d small the image diameter on a ball of radius d/2 is O(d) by φ≤C d and the extension derivative bound. On any interior ball of radius ρ and image diameter b the squared-distance test against a cutoff gives ∫_{half ball}|dU|²≤C b²; use a target point in the image and integrate D onto the cutoff. The Bochner inequality D|dU|²≥−2||∇²log F||∞ |dU|² and interior mean value then give |dU|≤C b/ρ at its center. This controls the gradient uniformly up to the boundary, by using the O(d) diameter there. Global scalar W²,8 then Schauder on the corrections give C^{2,5/8} bounds, compact in C^{2,β}. This closes continuation. Repetition at exponent β reaches C^{6,β} with the actual traces. Distance comparison gives uniqueness and hence reflection. No claim of uniform torsion or global drift constants during exhaustion.

## Compactness and uniqueness after cutoff removal

At λ=1 use the prescribed reference R_J of v139, not the extension used for continuation. Its seam distance is uniformly bounded by X_b/(cT) bounded above and away from zero, c=4J/π; it vanishes on every artificial piece. With Q the image variation, Q≤C_I T^−4, radius ≤exp(1−T)/2, the tension costs C_I(r+Q)/t in cylinder units and C_I/(1+s²)² elsewhere. Indeed the flat cusp cancels, |∂log F|_cyl≤C(r+Q), while off the neck D(2log x)=2B_x/(xB) and the divided reflected kernel gives |B_x|/x≤C Q/(1+s²)². For Q=0 the same bounds hold on the auxiliary exhaustion. The barrier

    A arctan(s)/s−χ(t)(√r+Qt²)

has radial surplus 2A/(1+s²)² before drift, and deep-neck surplus ≥√r/16+Q after drift in cylinder units: choose the neck first, then A for the transition, then T so A Q is small and QT²≤1. This yields dist(U,R_J)≤C_I/(1+s) independently of both artificial cutoffs and their relative rates.

On any fixed interior patch this controls the image in a lift. The preceding energy and Bochner estimates are local there. At a retained seam extend its data on a fixed collar and solve a local scalar barrier with bounded source and boundary values zero on the central seam arc, large on the outer edge, transitioning where the discrepancy is zero. Its linear growth gives the same diameter argument. Local boundary W²,8 and Schauder now give compactness through order six in every smaller Hölder exponent, and smooth interior compactness. Pass to a diagonal limit; the translation and reference bound pass on fixed patches. The constants near a fixed seam may depend on T.

For two putative limits of identical data their distance w satisfies Dw≥0, is bounded near the axis and O(1/s) at infinity. On s<L, x>ε, the axis discrepancy is bounded by a constant times log(4L/F)/log(4L/(2ε)), since D log F=0. The outer error costs C/L. The retained seam contributes zero. In the puncture case only, add C P_ring/t_cut where P_ring is the mean Newton potential of the unit circle, Δ₃-harmonic off it and ≥c t_cut at the inner circle by integrating (r²+2x(1−cos v))^−1/2 for r≤v≤1/4. First let ε↓0 and t_cut→∞ with L fixed, then L→∞. Thus w=0. This argument is on the limiting maps; subsequential compactness plus uniqueness proves convergence for every cofinal exhaustion without imposing any relative speed. It does not require regularity of the artificial Neumann data.

## Parameter continuity without a top-norm compactness claim

15:03:06 UTC. For changing J, divide X,Y by J to fix the deck translation at −8. The normalized reference has end height x²/J: two such normalized maps need not approach one another at infinity for distinct J. Instead, pass each map's own reference bound on fixed patches to the limiting parameter. The limit has the correct bound for that parameter, so the preceding uniqueness applies. In the auxiliary problem this proves local smooth continuity in J. The fixed-circle quadrature is continuous and the cusp energy beyond depth L is ≤C_I/L by the normalized interior estimates on lifted disks of radius t/4. Thus α_* is continuous before any finite graph is chosen.

Now use v150 to fix a rectangle, and fix finite T on its common tail. Write p=(J,q,α) for v144's parameters. For the core identify the strip by s=S(p)u, 0≤u≤1, **before** varying p. On this fixed domain derivatives have factors 1/S(p), the coefficients and endpoint evaluations depend continuously on p, and the weights are locally equivalent for fixed T. The separated kernel is smooth in the positive embedding scale and observation angle. The v141 residual is continuous with continuous field derivative in these fixed spaces. Its derivative is invertible by the v143 contraction bound. Local implicit functions agree by uniqueness and strict inclusion in the core ball. Equivalently one can use both Hölder exponents and the smaller-exponent contraction. This does not assume that translating an arbitrary big Hölder function is continuous in its top norm.

For fixed ξ in the projected ball the resulting disk densities converge in L¹. On each compact exterior patch including the seam all derivatives of F converge by separation and continuity of the embedding, or by strong L¹ continuity of positive dilations. There is no small-derivative assertion for α. The physical trace is continuous in C^{6,β} since its only other factors are X_b,c and the chosen affine lift. Compactness and uniqueness above identify the limit of the exhausted exterior.

For the normal return one can recover convergence even in the original exponent. On a slightly larger fixed seam patch take differences of the coordinate equations. The right sides of the Laplacians converge in C^{4,β}: gradients converge in C^{4,β} by lower-exponent C^{6,β'} compactness with a spare derivative, 0<β'<β, and the drift coefficients converge smoothly. Boundary differences tend to zero in C^{6,β} by the prescribed traces. Local Dirichlet Schauder on a smaller patch gives C^{6,β} convergence, hence C^{5,β} normal convergence. The argument works for strongly converging ξ as well. It is not a compact embedding at equal exponents.

## Composition with the projected branch

Let K=|Dθ| on the even mean-free and odd pair, and Ψ_p(ξ)=ξ−(2K)⁻¹(N_i−N_o)(p,ξ). The periodic primitive and Hilbert transform give the bounded inverse from order five to six. The preceding argument gives continuity in p at every frozen ξ. With v144's uniform self-map and contraction bound 1/4 on the common ball, the unique fixed traces obey

    ||ξ_*(p')−ξ_*(p)||≤(4/3)||Ψ_{p'}(ξ_*(p))−Ψ_p(ξ_*(p))||.

Thus both actual normal traces, the inner quadrature and the annular energy vary continuously. In particular R₁=T mean(L_i,σ−L_o,σ) and R₂=Φ_o(r_f)+E_o(R₀,r_f)−mean Λ_i,σ are continuous on the **whole** closed rectangle. For the latter use the fixed test circle with |DF|≥1/2 and the finite annulus with retained seam, not a primitive through a critical point. When T→∞ for the separate uniform face argument, the finite reference bound identifies every off-ring subsequential limit with the auxiliary map; the C_I/L tail then requires the scaled retained-seam gradient estimate of v139, not fixed-T continuity. No continuous selection of scalar zeros is asserted.

**Dependency verdict.** No continuity cycle found. The fixed-domain and exhaustion steps require prescribed separated data only. For finite use the first independent construction input is the internal core graph of v141–143, before any exterior solve. Given that graph, the first estimate not implied by this continuity proof is the quantitative projected normal return: in particular ||N_o(0)||≤C_I exp(−7T/8) and Lip(N_o+K)≤C_I/T from v122,138, together with the on-equation inner estimate of v144. Continuity alone cannot supply the self-map or uniqueness. With these separate inputs v150's face signs apply to one continuous map. This is not independent certification of the full construction or review readiness.

---

# Appendix 139 · PC2453-cusp-v139.md

# cusp comparison and its derivative threshold

14:33:51 UTC. v132 already proves the full distance assertion of v96, not just a bound at a fixed truncation. Here is a different supersolution and a separate derivation of the normalized window estimates used in v122. No AF coefficient, cone sign or normal matching is assumed.

## Data and comparison

Set s²=x²+z², R²=1+s², x−1+iz=r exp(iθ), t=1−log r, a=exp(1−T), c=4J/π. Fix J in a compact positive interval I, b in a compact positive interval and the v137 nondegenerate α rectangle. Use the v131 endpoint equations with D=Δ₂+∇log F·∇=Δ₃+∇log B·∇, B=F/x. The bounded domains have x>ε, s<N, r>a, with ε<1/4, N>4, rounding only near the artificial intersections in s>N/2. The reference on all artificial pieces is X=x², Y=−8J times the integral from π to θ of a smooth periodic unit-mass bump in the outward cone. Interpolate log X and lifted Y on a fixed ring annulus inside r<1/2 to X=ct, Y=−c(θ−π) deep inside. Both translations equal −8J, so distance descends without a cut boundary.

For the seam X=X_b exp ξ₁, Y=−c(θ−π)+X_b ξ₂ with ||ξ||_{6,β}≤exp(−T/2), β=1/4 or 1/2, put u=X_b/(cT)=b sinh(pbT)/(pbT). For |p|≤C_I T^−2 this lies in [min b,2 max b] eventually, including the continuous value at zero. The hyperbolic cosine of the distance there is (u²exp(2ξ₁)+1+u²ξ₂²)/(2u exp ξ₁), bounded, not necessarily near one. The artificial discrepancy is zero. For the auxiliary problem use F=x and zero seam discrepancy.

Let F−x be the direct-minus-reflected log potential of a measure of total variation q≤C_I T^−4 supported in r≤a/2. In the neck each direct log is log r plus Re log(1−w exp(−iθ)/r), |w|≤a/2. The series remainder and every fixed positive cylinder derivative are bounded by C_j |w|/r; positive derivatives of the reflected log cost C_j r. Hence |B−1|≤Cqt, |∇plane log B|≤Cq/r and |∂t log F|≤C(r+q). Off the neck divide the kernel by x using

    −(2x') ∫₀¹ [|P−P'|²+4vxx']^−1 dv

for P=(x,z), source P'. This gives |∂^j(B−1)|≤C_j q R^(-2−j); evenness gives |B_x|/x≤Cq/R⁴ near the poles by integrating the second derivative at comparable R, and elsewhere by separation or x comparable to R. Thus B lies in [1/2,2] on the common tail. No estimate depends on a density norm.

Convexity on the product hyperbolic plane applied to sqrt(distance²+δ²)−δ gives Dd_δ≥−|tension(reference)|. In the neck the flat height terms −1/t² and +1/t² cancel and the twist gradient is transverse to the height gradient. Hence r² times the tension norm is ≤C(r+q)/t. Elsewhere it is ≤C_I/R⁴: D(2 log x)=2B_x/(xB), the twist derivatives at infinity cost O_I(1/s), O_I(1/s²) only where x is comparable to s, and the target twist factor is x^−2. The transition is compact off-axis.

14:34:48 UTC. Use f=arctan(s)/s, f(0)=1. Exactly Δ₃f=(sf)''/s=−2/R⁴; f is comparable to 1/R and |f'|≤C/R². The first two scratch checks missed the 1/s in 2f'/s, corrected in the log. With χ fixed in the cusp and one for t≥t₀ put

    H=A f−χ(√r+q t²).

In cylinder units r²D√r=(1/4−∂t log F/2)√r≥√r/8 and r²Dt²=2+2t∂t log F≥1 by first increasing t₀ then T (qT small). Outside the cutoff −Df≥1/R⁴ by the off-neck bound. Fix A large to absorb the bounded cutoff errors on the compact transition and make H≥Af/2 everywhere, using qT²≤1. Then enlarge T so the adverse radial drift C A q r in cylinder units is ≤√r/16. Thus −r²DH≥√r/16+q deep inside and −DH≥c₀/R⁴ elsewhere. A fixed multiplier dominates the seam discrepancy and tension. Comparison and δ↓0 give

    d ≤ C_I/R,    exp(−C_I) ≤ X/(ct) ≤ exp(C_I),
    |Y+c(θ−π)|/(ct) ≤ [2 exp(C_I)(cosh C_I−1)]^(1/2)

with the last two assertions only in the cusp. This is uniform in ε,N, rounding shape, T and trace on the specified box, not as J escapes or b tends to zero.

## What survives cutoff removal

For the same finite trial, two solutions have subharmonic mutual distance. Intersect at s<L=min(min N_i/3, log(1/max ε_i)), x>ε_* = max ε_i. The bound is C_I/L on the sphere, C_I at the axial cut, zero on the retained seam. Since D log F=0, add to C_I/L the barrier C_I log(4L/F)/log(4L/(2ε_*)). It vanishes on fixed compacta in the limit because log L=o(log(1/ε_*)). For F=x with distinct hole sizes add C_I times the averaged Newton kernel of the unit circle divided by min T_i: integrating over angles from r to a fixed small constant gives the needed lower bound proportional to min T_i on the common hole. These are precisely v132's cofinal estimates. In the finite case hold F and T fixed during removal. They do not compare different physical trials. No moving artificial Neumann estimates follow.

## From bounded distance to the v122 windows

14:34:11 UTC observation: half-radius separation suffices for scaled first derivatives of the drift, not arbitrary scaled orders. At depth h large take a lifted disk of radius h/8 if T−h≥h/4, otherwise use a seam-centered half-disk of radius T/2 and its smaller concentric region (T−h<T/5). Normalize X and Y by ch after subtracting the central affine twist from Y as a constant. The reference and hence the map have compact normalized range since t/h stays comparable to one and the lifted angle varies by O(h). On rescaling by h, the drift and its first derivative are bounded by C(h+h²)(exp(1−h/2)+q), using h≤T. The normalized trace has bounded scaled C^{6,β} norm by T^{6+β} exp(−T/2)≤C and the affine slope. All these patches avoid the artificial faces.

On an interior scaled ball of radius ρ with image diameter M, the squared distance to a central image point satisfies Dd²≥2|dΦ|². Testing against a squared cutoff and absorbing the gradient cross term gives ∫_{half ball}|dΦ|²≤CM² in dimension two. Bochner with nonpositive target curvature gives D|dΦ|²≥−C|dΦ|² by the scaled drift derivative bound. Local mean value gives |dΦ|≤CM/ρ at the center. Near the seam compare to the constant-normal extension of the trace, of bounded tension. On a fixed smaller half-disk solve a scalar supersolution with constant negative D-source, smooth boundary cutoff zero on the central flat edge and dominating the bounded distance on the arc. Scalar boundary estimates give distance ≤C times edge distance on the central patch. Consequently M≤Cρ on balls of radius half the edge distance; the interior estimate now stays bounded up to that edge.

Back in cylinder coordinates the gradient is O_I(1/h). On fixed nested windows subtract a constant value in normalized (log height, twist) coordinates. Oscillation and first derivatives are O_I(1/h); boundary data after subtraction have that same order through 6,β. The equations have right sides consisting of drift times gradients and smooth bounded multiples of gradient products. Fixed-window drift derivatives of every required order are bounded by the log series. Local W²,p with p>4 then Schauder iteration gives ||∇log X||_{5,β}+||∇Y/(ct)||_{5,β}≤C_I/h. This avoids demanding high scaled drift derivatives. It applies to the retained finite seam and, on interior patches, the auxiliary limit.

## Strictly stronger input for angular decay

Half-radius support does not imply ∂θ∇cyl log F=O(r). A mass T^−4 displaced by a/2 along the outward ray produces first cosine coefficient −T^−4/2 in the direct log on r=a; the smooth reflected contribution is O(qa), the background O(a), and division by the angularly constant part of F changes the leading coefficient by relative O(qT). Thus even the angular second derivative of log F fails that bound. This tests a comparison hypothesis, not a physical counterexample. On the v137 graph |w|≤a exp(−S), S≥s₀T⁴, so q|w|/r≤q exp(−S)≤r everywhere in the neck. This is exactly the extra input needed in v122, not a consequence of distance comparison.

The first upstream input not established by this argument is actual core realization of the separated image measure with the stated total variation and seam normalization for every prescribed trace (v135–137, including the physical source identification); fixed-domain existence for prescribed weights is v131. The first distinct downstream issue within v96 is the polar lift and differentiated AF expansion, not another cusp distance estimate. No conclusion on global existence or Grade A readiness.

---

# Appendix 133 · PC2453-cone-audit-v133.md

# both strict signs on the actual exhausted map

14:17:03 UTC. Fix a compact interval I in J>0. Use only the v131–132 auxiliary branch F=x, not an arbitrary finite F=xB solution. Write P=(1,0), r exp(iθ)=x−1+iz, t=1−log r, s²=x²+z², c=4J/π, L=log X. All constants below except those explicitly attached to one test segment may depend on I and the fixed interpolation. No rectangle, positive cone margin, filled seed, common zero or Kerr comparison is used.

## What survives the three cutoffs

The same-lift Cauchy estimate of v132 gives a unique limit with distance ≤C_I/√(1+s²) from the reference. The reference has (X,Y)=(ct,−c(θ−π)) deep in the neck and X=x² away, with twist constant near the axis. Local v131 interior estimates on common lifts give smooth convergence on each fixed compact patch off P and the axis. Integrate dY on a fixed circle to retain −8J, not on a moving inner boundary. Reflection gives L even and Y(t,2π−θ)=−Y(t,θ) in the left-ray gauge. With these conventions

    Δ₂L+L_x/x=−|∇Y|²/X²,   Δ₂Y+Y_x/x=2∇L·∇Y.

The one-form −x *dY/X² is closed, invariant under reflection (both star and dY change sign), and has zero period since the generator reverses. Its primitive ω is fixed at infinity below. Put ν=log x−L/2, y=x/X, D=∂x−i∂z. The quadrature

    DH=x[(Dν)²−(Dω)²/(4y²)],   μ=H−ν,   Λ=H−log y

does not divide by an unknown area gradient. Applying the conjugate derivative gives the real quantity −|∇ν|²+3|∇ω|²/(4y²) using Δ₂ν=−ν_x/x+|∇ω|²/(2y²) and Δ₂ω=2∇log y·∇ω−ω_x/x. Thus the real form is closed; reflection again kills the period. Neither primitive presupposes regularity at P.

## Axis and infinity before invoking geometry

On far shells s comparable to S, u=L−2log x=−2ν is O_I(1/S). In the polar sectors |Y−Y_axis|≤C_I x²/S by the hyperbolic distance formula. On the nonpolar sectors the reference oscillation is O_I(1) and x comparable to S. On disks of radius κx divide target coordinates by the central x² after translating the twist. The resulting height and reciprocal are bounded and the twist oscillation is O_I(1/S). The scaled drift is smooth bounded. The interior estimate of v131 bounds the coefficients in the scalar twist equation after scaling; scalar interior estimates on its oscillation give |∇Y|≤C_I x/S and hence |∇ω|≤C_I/(S x²). On the equator this is integrable to infinity, defining the zero anchor. Integration on arcs gives |S²ω|≤C_I/ρ for ρ=x/S. On compact axis patches the same bounds hold with S=1, using a fixed off-axis connecting path avoiding P.

In scaled variables w=S²ω solves div₅(exp(2u)∇'w)=0, lifting the radial coordinate to four horizontal dimensions. The cutoff error in Caccioppoli is bounded by Cδ^-2∫_δ^{2δ}ρ³ρ^-2 dρ, hence the local energy is finite uniformly. The cutoff gradient has L² norm O(δ), giving weak extension. Interior scalar Hölder regularity and the scaled disk estimates yield |∇'w|≤C_I ρ^(η−1), η>0. Then Δ'₃u=−S^-2 ρ² exp(2u)|∇'w|² has bounded source of order S^-2. Subtract a local zero-trace Poisson solution. The bounded harmonic remainder extends by an axial logarithmic cutoff of energy O(1/|log δ|), first testing against the cutoff squared times the remainder. Interior W²,p for p>3 gives scaled C^{1,β} control O_I(1/S) for some β>0. Even radial lifting and divergence Schauder for w alternate to give smoothness, with

    |ν|≤C_I/S,    |∇ν|≤C_I/S²,    |∇ω|≤C_I/S³

on far shells and bounded values and derivatives near the compact axis. Thus DH=O_I(S^-3); choose H→0 since angular oscillation is O_I(S^-2) and radial derivatives are integrable. On the connected axis DH vanishes, H=0, and H extends evenly by the quadrature. The spatial metric h=exp(2μ)(dx²+dz²)+X dφ² is smooth there because exp(2μ)−exp(u) vanishes quadratically. The lapse N=exp ν is positive, tends to one, and h and g=N^-2 h are Euclidean-comparable at infinity. No auxiliary ADM mass or assertion about the deleted end is needed.

## Common neck estimates

14:17:21 UTC. On a disk of radius t/4 on the cylinder cover, translate Y by the central reference value and dilate the target by 1/(ct) with the central t. The reference stays in a compact target set even over many turns. The scaled drift and its derivatives are bounded since the smallest cylinder coordinate is 3t/4. Interior estimates give |∂^j L|≤C_I t^-j, |∂^j Y|≤C_I c t^(1−j) for j=1,2 in cylinder variables. This is on the exhausted limit, so the disk need not fit inside any prescribed finite truncation. For e=|∂L|²+|∂Y|²/X² we have

    X≤C_X ct,    C_X^-2/t² ≤ mean e ≤ sup e ≤ C_I/t².

The lower bound uses mean Y_θ=−c and Cauchy; the period without the height bound would not suffice. Direct substitution into the quadrature yields

    Δ_cyl Λ=−e/4,   |∂Λ|≤C_I(r+1/t+1/(rt²))=o_I(exp t).

Set α=lim mean Λ_t. It exists by integration, and is bounded by the fixed-circle quadrature plus the integrable tail. The sign is not assumed. For W=Λ−mean Λ the angular derivative bound implies W=o_I(exp t), excluding all growing modes, including n=1. For n≥1 the absolute half-line Dirichlet Green kernel is at most exp(−n|t−v|)/(2n). Splitting at v=t/2 bounds each forced mode by C_I(t^-2+exp(−nt/2))/n²; the fixed left trace adds C_I exp(−n(t−t₀)). Sum values, then apply interior W²,p on fixed windows, p>2, to get |W|+|∂W|≤C_I/t². Thus

    Λ_t=α+(1/4)∫_t^∞ mean e(v) dv+O_I(t^-2),   Λ_θ=O_I(t^-2).

The integral has a plus sign. In particular choose t_* on this common tail with the error ≤1/(8 C_X² t_*) and r_*<1/2.

## Upper face: no wavefront assumption

If α≥1−1/(16 C_X² t_*), then 1+r_*Λ_r=1−Λ_t≤−1/(16 C_X² t_*) everywhere on the torus Σ. Its h-area density is r exp Λ, so the trace curvature H_h=exp(−μ)(1+rΛ_r)/r with normal toward increasing r is strictly negative. On the exterior of this fixed solid torus set m=inf N>0, δ=min_Σ(−H_h/N)>0. These constants may depend on J. The exterior including the regular axis is proper in the intrinsic optical metric g by the end bounds and compact smooth boundary. Choose a point at distance l>2/(m²δ) from Σ. A minimizing unit segment exists by compactness, starts normally by the tubular collar and never returns to Σ since each initial subarc realizes distance to Σ. It is meridional by zero conserved axial momentum. Through an axis contact the curvature inequality below persists by continuity; a geodesic coinciding with the totally geodesic axis on an interval cannot start off it.

For tangent T of g-length one set n=T/N. For clarity the meridian components of Ric_h−Hess_h N/N before substitution are

    −Δ₂μ+(μ_x+2ν_x)/x−2ν_x²,  (μ_z+ν_z)/x−2ν_xν_z,  −Δ₂μ−μ_x/x−2ν_z².

They follow from the one-dimensional warped fiber exp(log x−ν). Using Δ₂μ=−|∇ν|²+|∇ω|²/(4y²)+ν_x/x and DH reduces them to −ω_i ω_j/(2y²). Also Δ_h N/N=|∇_hω|²/(2y²). Conformal change h=N²g then gives Ric_g(T,T)=2ν''−2(ν')²+Q with Q=N²(|∇_hω|²−n(ω)²)/(2y²)≥0. This is not a null-geodesic identification for a general stationary metric.

Sum the free-start index form on the two parallel unit normals to T times f=(1−s_arc/l)/N. The initial endpoint term is +H_g f(0)² since the starting acceleration has normal component minus the second form. The fields are admissible: move the initial point inside Σ as a surface variation, keeping the terminal point fixed; transversality keeps the short initial arc on the exterior side and the remaining compact arc is separated from Σ. Integration by parts and H_g+2ν'(0)=N H_h give

    0≤N(0) H_h(0) f(0)² + ∫[2(f'+ν'f)²−Q f²] ≤ −δ+2/(m²l)<0.

Thus α<1−1/(16 C_X² t_*). This finite-segment argument requires neither a differentiable distance function nor completeness through P. In particular the v116 stronger shifted-cusp input is replaced, not assumed.

## Lower face: remove the puncture before counting zeros

The second derivative bounds, reflection and period give L_θ,L_t−mean L_t=O_I(t^-2), Y_θ=−c+O_I(c/t), Y_t=O_I(c/t). Write ℓ=mean L−log c. Averaging gives ℓ''+exp(−2ℓ)=O_I(t^-3), exp ℓ comparable to t. The derivative of ℓ'²−exp(−2ℓ) is O_I(t^-4) and the quantity vanishes at infinity, so ((exp ℓ)')²=1+O_I(1/t). The derivative cannot change sign on a common tail and unbounded growth selects the positive sign. Hence X_t=c+O_I(c/t), X_θ=O_I(c/t).

Set q=y+ω, Z=Dq, B₀=r exp(iθ). Then B₀D=−∂t−i∂θ and duality gives

    B₀ x Dy/y²=B₀X/x+X_t+iX_θ,     B₀ x Dω/y²=Y_θ−iY_t.

The difference tends to 2c. Since 2ν=log(xy), the exact identity

    B₀(DΛ−1/(4x)+Dy/(2y))=Z B₀ x(Dy−Dω)/(4y²)

has left side −α+O_I(1/t) and multiplier c/2+O_I(1/t). Thus Z extends continuously to P with Z(P)=−2α/c, even if α=0. Neither nonvanishing nor an assumed Hölder estimate was used.

On a fixed rectangle [a,M]×[−M,M] surrounding P,

    x² Re Z=−exp(2ν)+2x exp(2ν)ν_x+x²ω_x.

Choose M large for a bound ≤−1/2 on the three far sides. Next choose a>0 small using the compact axis estimates on |z|≤M and a positive lower bound for exp(2ν) there. Then Re Z≤−m₀<0 on the whole contour, uniformly on I. This is a fixed physical contour, not the inner cutoff.

The vacuum equations give Δ₂q=|∇q|²/y−q_x/x (use Δ₃ log y=|∇ω|²/y²). With ∂bar=(∂x+i∂z)/2 put G=conj Z/(2y)−Re Z/(2xZ) at Z≠0 and zero otherwise. Then ∂bar Z=GZ off P, including at zeros. On a slightly larger rectangle |G|≤C_I(1+t) near P by bounded Z and y^-1=O_I(t), and G is bounded elsewhere. Its zero extension has bounded L³ norm. The Cauchy transform V=G*(1/(πζ)) is continuous with sup ≤V_I by local L^(3/2) integrability and translation continuity of the kernel. Distributionally ∂bar V=G, so exp(−V)Z is holomorphic off P (mollify V locally and pass to the limit) and bounded, hence removable at P. Its boundary index is zero by the left half-plane and the continuous logarithm −V. The argument principle excludes every zero; applying maximum modulus to the reciprocal gives |Z|≥m₀ exp(−2V_I). Along the equator Z is real by reflection and starts negative. Therefore

    0 < (min_I c) m₀ exp(−2V_I)/2 ≤ α < 1−1/(16 C_X² t_*) < 1.

## Dependency verdict

For varying J in I, compactness on fixed patches and v132 uniqueness identify each subsequential limit with the correct period. The fixed-circle flux is continuous and the energy tail costs C_I/t, so α is continuous. Fixed-contour convergence also preserves its zero winding; no moving contour statement is needed. The two explicit margins already suffice for a rectangle. Neither is uniform as I leaves compact positive intervals. The order is prescribed auxiliary traces → bounded-domain continuation → shared reference estimate and exhaustion → local lift and quadrature → both signs → rectangle. No feedback from finite matching or additional cone hypothesis was found. The proof does not establish the same signs for finite F=xB, nor certify all upstream and downstream finite-body steps, literature or trajectory clearance. No review.

---

# Appendix 150 · PC2453-margin-v150.md

# strict auxiliary margins and simultaneous error budget

14:59:37 UTC. Fix compact I⊂[1,∞). Start only with the exhausted auxiliary F=x maps of v131–132, not the finite bodies or a limiting sequence of their roots. Put c=4J/π, P=(1,0), ζ=x−1+iz=r exp(iθ), t=1−log r, D=∂x−i∂z, L=log X, y=x/X, ν=log x−L/2, N=exp ν. The dual form dω=−x *dY/X² and the vacuum H=μ+ν quadrature have zero periods by reflection. The latter has DF=1 and needs no saddle assumption. Normalize at infinity. The axis lift and end bounds of v133 use only the reference estimate and the vacuum equations away from P (equivalently the local v145 lift with B=1, no filled interior needed). In particular the axis is regular, N>0 on compact patches away from P, and ν=O_I(1/s), ∇ν=O_I(1/s²), ∇ω=O_I(1/s³) at infinity. Here s²=x²+z².

## Common input to both signs

Write Λ=μ+L/2=H−log y. On the lifted cylinder, comparison to (ct,−c(θ−π)) gives C_X⁻¹ct≤X≤C_X ct. On disks of radius t/4 the normalized images, after a constant twist translation and division by central ct, stay in a compact chart. The drift from log x and its scaled derivatives are exponentially small there. Interior gradient and second derivative estimates as in v139 give |∂^j L|≤C_I t^−j, |∂^j Y|≤C_I c t^(1−j), j=1,2. These are estimates on the limit, not at a moving seam. Let e=|∂L|²+|∂Y|²/X² in flat cylinder coordinates. By mean Y_θ=−c,

    C_X^−2 t^−2 ≤ mean e ≤ sup e ≤ C_I t^−2.

The vacuum equations give Δ_cyl Λ=−e/4 and DH=x[(Dν)²−(Dω)²/(4y²)]. Thus |∂Λ|≤C_I(r+1/t+1/(rt²)). The mean-free part is o(exp t) by its angular derivative, so no growing Fourier mode survives, including frequency one. For mode n≥1 the half-line Dirichlet kernel is bounded by exp(−n|t−v|)/(2n). Splitting at v=t/2 and summing gives an O_I(t^-2) oscillation plus an exponentially decaying fixed initial trace. Local W²,p for p>2 gives the same first derivative bound. Consequently

    Λ_t=α_*+(1/4)∫_t^∞ mean e(v)dv+O_I(t^-2),   Λ_θ=O_I(t^-2).

The sign is plus because the mean derivative decreases to its limit. Its limit is bounded uniformly by a fixed-circle flux and the tail integral. Neither sign of α_* has been used.

## Lower margin without assuming the exact shifted cusp

14:59:53 UTC. One does not need X_t→c to divide the constraint. Average Δ_cyl L=−|∂Y|²/X²−∂log x·∂L and integrate to infinity, using mean L_t→0. The twist term is at least C_X^−2/t² on average and the drift error is O_I(r/t). Therefore mean L_t≥1/(2C_X²t) eventually. The mixed second derivative estimate gives L_t−mean L_t=O_I(t^-2), so X_t≥c/(4C_X³) pointwise on a common tail. Also X_θ=O_I(c/t), Y_θ=−c+O_I(c/t), Y_t=O_I(c/t) by periodicity, reflection and the second derivatives.

Set q₀=y+ω, Z=Dq₀. Since ζD=−∂t−i∂θ, the exact factors are

    ζ x Dy/y²=ζX/x+X_t+iX_θ,    ζ x Dω/y²=Y_θ−iY_t,
    ζ(DΛ−1/(4x)+Dy/(2y)) = Z M,   M=ζ x(Dy−Dω)/(4y²).

The last identity follows by expanding 2Dν=1/x+Dy/y in the quadrature. Thus Re M≥c/8 eventually, |M|≤C_I, and the left side is −α_*+O_I(1/t). This proves Z bounded without presupposing its value at the puncture.

The scalar equation Δ₂q₀=|∇q₀|²/y−(q₀)_x/x follows by adding the y and ω equations. Thus ∂bar Z=GZ with G=conj Z/(2y)−Re Z/(2xZ) when Z≠0, zero otherwise. On a fixed rectangle a≤x≤M₀, |z|≤M₀ surrounding P, |G|≤C_I(1+t) near P, bounded elsewhere. The contour can be fixed before any finite construction: x² Re Z=−exp(2ν)+2x exp(2ν)ν_x+x²ω_x, negative uniformly on the three far sides for M₀ large, then on x=a for a small by regularity and positivity on the compact axis. Let Re Z≤−m₀<0 there.

Extend G by zero from a slightly larger rectangle. Its Cauchy potential V has ∂bar V=G and ||V||∞≤V_I by the uniform L³ bound and local L^(3/2) kernel integrability. It is continuous by translation continuity; local mollification proves ∂bar(exp(−V)Z)=0 off P. The bounded holomorphic product extends through P. Its index is zero since Z lies in the left half-plane on the contour and −V is a continuous logarithm of the other factor. Thus no zero exists, and the reciprocal maximum principle gives |Z|≥m₀ exp(−2V_I). On the equator from the left edge to P, Z is real and negative by reflection and nonvanishing. Taking real parts of Z M and passing to the endpoint yields

    α_* ≥ l_I := (min_I c) m₀ exp(−2V_I)/8 >0.

This route uses neither a chosen phase of Z at P nor a limit for M.

## Upper margin by the stationary slice equations

15:00:08 UTC. Choose a common t_* with the angular derivative error in Λ_t at most 1/(8C_X²t_*). Put u_I=1/(16C_X²t_*). If α_*≥1−u_I, then 1−Λ_t≤−u_I on the torus Σ at t_*. Its outward trace curvature in the spatial metric h is H_h=exp(−μ)(1−Λ_t)/r<0, since its area density is r exp Λ. Only the closed exterior of this torus is used.

Independently check the rotating curvature term via the vacuum stationary ADM equations. For shift β=−ωη with η the axial Killing vector and K=−(dω⊗η_flat+η_flat⊗dω)/(2N), tr K=0. The stationary evolution gives

    Ric_h−Hess_h N/N=2K²−(Lie_β K)/N,   Δ_h N/N=|K|².

On a meridional h-unit vector n, 2K²(n,n)=X n(ω)²/(2N²) but (Lie_β K)(n,n)=X n(ω)²/N by axial invariance. Their difference after division of the latter by N is negative. Also |K|²=X|∇_hω|²/(2N²). For g=N^−2 h and a g-unit geodesic tangent T=Nn the three-dimensional conformal Ricci formula therefore gives

    Ric_g(T,T)=2ν''−2(ν')²+Q,
    Q=X(|∇_hω|²−n(ω)²)/2 ≥0.

Here primes are g-arclength derivatives. A minimizing segment from Σ starts normally, hence has zero axial momentum throughout; the formula extends at axis contacts by continuity. The argument does not identify optical geodesics with general stationary light rays.

The exterior with boundary is proper for g by the AF estimates and positive lapse on compact sets. Take an arbitrarily distant endpoint and a minimizing segment of length L₀. It cannot revisit Σ since the remaining segment would be shorter. Sum the two free-start index forms for parallel perpendicular unit vectors times f=w/N, w(0)=1,w(L₀)=0. The starting term is +H_g f(0)² for the outward normal; the initial acceleration of a surface variation has normal component minus the second form. Such variations stay in the exterior near the start by transversality and away from it by compact separation. Integrating the ν'' term and using H_g+2ν'(0)=NH_h gives

    0 ≤ H_h(0)/N(0)+2∫(w')²/N²−∫Q f².

Choose w=1−∫₀^s N²/∫₀^{L₀}N². The positive cost is exactly 2/∫₀^{L₀}N²→0 since inf N>0 on this fixed exterior. The first term is bounded above by a strictly negative number on Σ. Contradiction. Hence α_*<1−u_I. The length needed for the contradiction may depend on J; the resulting margin does not vary within I.

## Same-box simultaneous test

Take δ=min(l_I,u_I,1/2)/2 and only now choose the product J∈I, δ≤α≤1−δ, −k²≤q≤k², k=7/20, b=s_q(1) with s_q''=q s_q, s_q(0)=0,s_q'(0)=1. The auxiliary flux is continuous by fixed-circle convergence and the uniform C_I/t energy tail. It lies in [2δ,1−2δ]. v143 and v144 apply on this possibly smaller-margin box after recomputing all thresholds, not by importing estimates at a previously selected root.

First take the common tail for core and projected contractions, both Hölder exponents, including the on-equation v144 correction. Write Z_*=C_I(T⁴exp(1−T)+T³exp(−7T/8)). For the second face choose a fixed cut depth L large enough that the sum of auxiliary and finite energy tails beyond L is <δ/8 (the v139 gradient bound applies up to the physical seam). Then take T>2L large enough that the fixed annulus energy and fixed-circle flux differences together are <δ/8. This is uniform: any bad sequence has parameters converging in the product, weights converging to x on fixed patches, and an exhausted limit with the same period and bounded cusp discrepancy, identified by v132 uniqueness. No primitive through the finite saddle is used. Finally require C_I(T^-1+Z_*)<δ/4 for the interior slope error, using Cν²/B_seed=1+O(T^-4) and 0<p/(exp(2pbT)−1)≤1/(2bT). Since σ=T−t increases outward,

    Φ_P+E_P=−α_*,    mean Λ_i,σ=−α+O_I(T^-1+Z_*),
    |R₂−(α−α_*)|<δ/2.

Thus R₂≤−δ/2 on the lower α face and ≥δ/2 on the upper face. Independently increase the same T so the v144 first-row error C_I(T^−β₀+TZ_*)<.03. Its leading face values are −k tan(k/2), +k tanh(k/2), both of magnitude >.06. The angular lift estimate here requires the projected fixed point O_I(exp(−7T/8)), not just the initial trace ball. All bounds hold on tails, so increasing T keeps the earlier requirements. Continuity at fixed T and the two opposite face signs give an interior simultaneous zero by Poincaré–Miranda. Every such root has |α−α_*|<δ/2. This is a parameter margin, not a conical defect of the physical solution.

No sign incompatibility found under the auxiliary exhaustion and finite projected-branch inputs. No global positive δ over unbounded J was used. This checks the margin and its use in the two-dimensional step, not a certification of all cited existence and reconstruction arguments or a review request.

---

# Appendix 143 · PC2453-seed-ball-v143.md

# radial implicit construction and a uniform local contraction

14:44:08 UTC. Work with the reduced v71 equations and fixed smooth nonnegative bumps as in v101. On a compact positive J interval and closed b,α rectangle with b>0 and 0<δ≤α≤1−δ, put ε=T^-2 and τ=exp(−1/ε²). Constants may depend on that box, the bumps and disk but not on its point, T or trace. The estimates concern the inner graph before exterior matching.

## A radial inverse on the fixed disk

Set F=1+ε²f, ν=εU, H=μ+ν, j=εZ_D, R=F exp(−ν). In the momentum integral put v_mer=√ε V, L=τl and w²=1+ε|V|²+τ²l²/R². The common measure is ε χ(l)ψ(A)d²Vdl/(Rw), with

    A=U∫₀¹ exp(tεU)dt + exp(εU)(|V|²+(τ²/ε)l²/R²)/(w+1)+τ Z_D l.

The multipliers for e,P,tφ,I are w², ε|V|², τ²l²/R², wτl/R. On a fixed bounded field neighborhood with F≥1/2 the support lies in |l|≤1, |V|≤C by w≤exp(−εU)(1+ε+ετ|Z_D|). Integrate on a larger fixed compact set. For smooth dependence across ε=0 use the displayed rationalized argument there, extending τ and τ²/ε flatly and keeping w positive on this compact set. Negative ε is only a local extension of coefficients. In I subtract the zero-shift integrand by parity and use the integral difference formula for ψ, extracting another τ even after differentiation. Thus through any fixed number of field derivatives

    e/ε=C(U)+O(ε),   P/ε²=P₀(U)+O(ε),   tφ,I=O(ετ²),
    C(U)=2π∫_U^∞ψ(v)dv,   P₀(U)=4π∫_U^∞(v−U)ψ(v)dv.

At Z_D=0 the current vanishes exactly. In particular derivatives of the energy density at moving support edges are included.

14:44:27 UTC. Instead of v101's finite-ε Volterra continuation, apply a radial Banach inverse on a disk slightly larger than the matching disk. The limit has H=0, ΔU=4πC(U), Δf=8πP₀(U), with zero center data. The regular radial solution starts by integrating (rU')'=4πrC(U) twice (local Lipschitz constant O(r²)). Bounded C gives continuation, and rU' becomes strictly positive and nondecreasing, giving at least logarithmic growth. Choose fixed r_a<r_b<r_c with U(r_a)>1+4κ. On that band rU'=c>0. The f equation is now a direct integral.

On the closed r_c disk use radial C^{8,1/2} triples (f,U,H) with C^{6,1/2} bulk rows and three center values. The exact rows at zero shift are

    Δf−8πF exp(2μ)P/ε²,
    div(F∇U)−4πF exp(2μ)(e+P+tφ)/ε,
    ΔH+ε²|∇U|²−8π exp(2μ)tφ.

The moment calculation makes this a smooth parameter map at zero. Each diagonal Laplacian with center value has bounded inverse: solve zero-boundary Poisson and add the unique constant giving that center value. Radiality makes the boundary trace constant, and uniqueness follows from regular radial harmonicity. At ε=0 the other derivative terms are zero-order multiplications (including the variations of exp(2H)), hence compact into the bulk orders. The index is zero. In the kernel first H is zero, then Δu=4πC'(U)u with u(0)=0. Integrating radially gives sup_{[0,r]}|u|≤π||C'||∞ r² sup_{[0,r]}|u|, hence zero near zero and then everywhere by ordinary uniqueness. Finally the area variation is harmonic and zero. The implicit function theorem gives an exact branch O(ε) from the limit in the stated norm. The third equation improves H to O(ε²). These bounds imply the lower Cartesian orders for both β=1/4,1/2, including coefficient convergence of the linearized disk rows; no rescaling of an approximate residual by exp(3S/4) is permissible.

## Exact slopes and placement of the seed

14:44:19 UTC algebra check. Write dots for r∂r, A_r=4πr² exp(2μ), B=dot F at r_b, Cν=F dot ν there. At fixed E,L, w=(E/N), q=L/R in the zero-shift frame. Differentiating the pressure multiplier w²−1−q² with measure proportional to 1/F gives

    dot P=(2tφ−P)dot F/F−2(e+tφ)dot ν

because the endpoint integrand is zero. With ddot F=2A_r F P, (F dot ν)˙=A_r F(e+P+tφ), ddot H=−(dot ν)²+2A_r tφ, the derivative of ddot F/2−(1+dot H)dot F+F(dot ν)² vanishes by this identity. Regularity fixes the constant to zero. On the band U_ε>1+3κ, so all moments vanish. Consequently

    B(1+dot H_e)=Cν²/F_e,  Cν/ε=c+O(ε),  B/ε²=c²+O(ε),
    F_e=1+O(ε²),   Cν²/B=1+O(ε²).

Continue exactly by F₀=F_e+Bs, ν₀'=Cν/F₀, y₀=exp(2ν₀)/F₀, p=y₀'/y₀. With F_o=1/(1−α), S=(F_o−F_e)/B, fixed s₀,s₁>0 give s₀T⁴≤S≤s₁T⁴. Now p is comparable to ε, B/F₀=O(ε²), p(S)bT=:Z comparable to T^-1. Only the disk and entrance use dot H_e=O(ε²). The conversion εCν/(BF_e)=1/c+O(ε), y₀(0)=1+O(ε), and the smooth moment bounds make the v142 disk operator error O_I(ε+exp(−2s₀T⁴)). The exact radial seed solves the internal rows, including the mixed sine projection and mean current.

## Off-equation Hessian in the actual product

Write C^j=C^{j,β}. On the preliminary ball ||z||≤T^-12/4 take independent disk increments of orders (6,6,6,5), strip triple of order 6 and three scalar log increments. The disk norm has factor E₀=exp(3S/4), the strip uses suprema of length-two window norms after multiplication by E_s=exp(3(S−s)/4). The internal residual carries T² in addition to the corresponding weights. Let G₀ be v141's seed-subtracted residual without the image feedback. The following are bilinear estimates for arbitrary unit increments, not derivatives along solutions. A window increment costs C/E_s including derivatives since the logarithmic slope of the weight is constant. Products and composition are on fixed domains, not a sum over windows.

* Disk bulk orders (4,4,4,3): after divisions ε²,ε,ε,1 all moment derivatives are bounded by the calculation above. The differential coefficients are smooth functions of F,ν,H and the scaled gradients; the mixed order-4 trace contains D²f, DH Df, F(DU)² and F³exp(−4ν)(DZ_D)² with bounded coefficients. A derivative of H has exactly order 4. The weighted Hessian costs C T²/E₀. Center evaluations are linear. At entry the nonlinear conversion (Cν/(εB))log(1+ε²g/F_e) has second derivative O(ε²), also into the order-5 normal trace after spatial differentiation. Entrance orders are 6 for values and 5 for slopes; mean and projected parts are bounded projections.
* On the strip put F=F₀+ε²a, d_y=(2Cν/B−1)log(F/F₀)+2εl, V=∇w_s+p w_s e_s, where w_s denotes the shift field, not its derivative. First variations of log F,d_y,V cost respectively C(ε²,ε,1)/E_s in orders 6,6,5; second variations cost C(ε⁴,ε³,0)/E_s². The lapse products ∇log F·∇l and ε exp(−2d_y)|V|²/2 and the projected shift product (∇log F−2∇d_y)·V thus cost ≤Cε/E_s² at second order in order 4. The area is linear. The radial component of mean(F exp(−2d_y)V) has the same bound in order 5. The disk current term after both weights and T² costs at most C T²τ² E₀^-1 exp[−(3/4−C_I ε)s], including five s derivatives, by y₀(s)≤C exp(C_I εs). Take C_I ε≤3/8. Restoring T²E_s leaves bounded Hessians since T²ε=1.
* At exit put y=ρy₀ exp d_y, u=ρεy₀w_s, h₁=1+ku, h₂=ky, A=λF. The scale variables are log increments in λ,k,ρy₀(S). Here y is comparable to ε. The ratios u'/y=ε exp(−d_y)(w_s'+p w_s), y'/y=p+d_y' cost O(ε) through two variations in C⁵. Thus (A/y)[(h₁²+h₂²)u'/y−2h₁h₂y'/y] has bounded C⁵ derivatives through order two. The log period stays regular since the seed period gives J≥min I>0. The projected primitive gains one angular derivative into odd C⁶ and normalization by X_b costs O(1/T). The full area trace has bounded Hessian in C⁶.
* Write σ for the sum of the last two log increments. The factors h₁±h₂=1+exp(σ−Z)(εw_s±exp d_y) have bounded C⁶ derivatives through order three. The minus factor is a C⁶ perturbation O(T^-12) of 1−exp(−Z)≥c_I/T; inversion by a geometric series gives norm C_I T, not T raised to the spatial derivative order. The plus inverse is bounded. For log X=log A−log y+log(h₁−h₂)+log(h₁+h₂), field-field and mixed Hessians cost C T²ε² and C T²ε. The pure σ part is −csch² Z at the seed and changes by ≤C T³||z||. This constant angular term belongs to the mean, not the projected height.

Consequently ||G₀''||≤H₀T² and G₀''=−csch² Z σ⊗σ e_mean+O_I(1) in the full range. Here σ in the tensor denotes the linear functional on increments. For L=G₀'(0), varying only log(ρy₀(S)) changes just the mean height by −coth Z: the radial period is independent of this scale. Therefore ||L⁻¹G₀''||≤C_I(T+T⁴) using v142, without applying a projected inverse to a mean load.

## Uniform contraction and precise quantifiers

The raw image feedback M of v141 has first and second derivatives bounded by m_T=C₁[T(ε²/E₀+ε⁴)+ε² exp(−S)]. Indeed the disk pressure and its first two weighted derivatives cost C ε² times 1,E₀^-1,E₀^-2. The seed mass B cancels in λ[∫p_D−B−(B/F_o)ε² mean a(S)], and the remaining noncentral kernel costs C exp(−S) through seven angular derivatives. No trial Gauss identity enters. Thus the same coarse Hessian estimate holds for G₀−M after increasing H₀.

Take maxima K,H₀,C₀,C₁≥1 before choosing r=1/(4KH₀T¹²), where ||L⁻¹||≤KT⁴, ||L⁻¹P||≤KT³ and ||f₀||≤C₀ exp(1−T). Use the map z↦L⁻¹[f₀+Pξ+M(z)−(G₀(z)−Lz)]. Since M(0)=0 by radial averaging, its origin displacement for ||ξ||≤2 exp(−T/2) is ≤K[C₀T⁴ exp(1−T)+2T³ exp(−T/2)]. Its Lipschitz constant throughout the r ball satisfies

    q_T ≤ K C₁[T exp(−3s₀T⁴/4)+T^-3+exp(−s₀T⁴)] + 1/(4T⁶).

For T≥2 the last term is <1/8. Since exp(−x)≤1/x, taking T³≥8 K C₁[1+7/(3s₀)] bounds the bracket with its prefactor by 1/8. Finally choose T≥32 so

    16 K² H₀ [C₀ T¹⁶ exp(1−T)+2 T¹⁵ exp(−T/2)] < 1.

Both terms decrease thereafter. Together with the earlier seed, chart and v142 inverse thresholds this yields q_T≤1/4 and displacement <r/4, hence strict inclusion into the half ball uniformly on the box. There is no bound here on the threshold as the box degenerates. The trace response is ≤(4/3)KT³; using the exact mean column the second response is O_I(T¹⁰), giving the disk factor E₀^-1 before the on-shell v137 computation. This is not a contraction in α or a proof of the exterior normal or scalar crossing equations.

The v101 and full-ball nonlinear inputs to v142–141 are thus compatible at the level of the stated reduced equations. Global reconstruction and the independent significance/trajectory requirements are not consequences of this local result. No review request.

---

# Appendix 142 · PC2453-fredholm-v142.md

# full Hölder range by a triangular comparison operator

14:42:01 UTC. Recheck v130 without shooting for inhomogeneous data or approximating the range by finite angular sums. All constants below are for one nondegenerate v141 box and both β=1/4,1/2. Write C^j for C^{j,β}, K=|Dθ|, Π for removal of the mean, Π₂ for the odd projection deleting sin θ. Dots are r∂r at the disk edge R=r_b, and ∂s on the strip in the same direction.

## Disk after eliminating the limiting collar

Use the even Cartesian disk product X of orders (6,6,6,5) in (g,u,z,h). The independent range Y consists of even bulk orders (4,4,4,3), three mean-free even C⁵ Robin traces, a Π₂ odd C⁴ trace, four center values and the scalar u_x(0). For the v101 limit denote the density and summed pressure by C(U),P(U), P'=−2C. Set a=dot U, b=dot f, c=a(R)>0. Then ΔU=4πC, Δf=8πP, dot b−2b+2a²=0 (differentiate and use regularity at zero). In the vacuum band b=c². The limiting map has rows

    Δg−8π(P'u+2Ph),  Δu−4π(C'u+2Ch),  Δz,  Δh,
    Π(dot+K)(g,u−g/c,z),
    Π₂ ∂θ(−dot g+g+c²h−2cu)

and the five scalar rows. Indeed the flat decaying strip has slope −K. In the mixed row ζ²D²=(dot−i∂θ)²−2(dot−i∂θ); the product terms −2Dh Df and 4DU Du supply c² and −2c after taking half the imaginary part. No normal derivative of h is required here.

14:42:14 UTC. Compare with the operator obtained by deleting all bulk potentials and replacing **only** u_x(0) by the first cosine coefficient of the boundary h. This comparison operator is an isomorphism onto Y:

1. Undo the constant conversion of Robin rows. For g,u,z solve zero-Dirichlet Poisson with the given bulk forces. Subtract their projected normal traces from the three data. A harmonic remainder has dot=K on the circle, so its nonconstant boundary value is (2K)⁻¹ times the residual. This sends C⁵ to C⁶ by the periodic Hilbert transform and primitive. The additive constants are fixed by the three center values. Equivalently the harmonic Neumann data have zero mean by construction.
2. The order-5 high cosine trace of h is c^−2 times the sum of the high-mode primitive of the mixed load and the high projection of dot g−g+2cu. The new scalar fixes the first mode. Solve Δh with these Dirichlet values and zero boundary mean, then add a constant to obtain h(0). Schauder bounds give a bounded inverse including the complete dot g term.

The deleted terms factor through compact inclusions from C⁶ or C⁵ to C⁴ on the disk, followed by multiplication by fixed smooth coefficients. The scalar replacement is finite rank. Thus the actual map has index zero by the compact perturbation theorem on these very Banach spaces. This avoids any top-norm density assumption and does not claim compactness of the mixed normal trace.

## Kernel

The radial homogeneous mode is zero: center values fix the regular radial IVP, using twice-integrated radial Laplacians with running-supremum kernel O(r). Positive modes of z vanish by the Robin multiplier 2n. For n≥1 write t=log(r/R). The regular harmonic h mode is (n+1)A exp(nt). Subtract from (g,u,h) the triple A exp(nt)(b,a,n+1). Differentiating the seed equations gives b''=2b'−4a'a and a''=2a'+Va, V=4πr²C'(U), primes now in t. These identities verify both bulk rows of the triple. It contributes 2nc²A to the first Robin row, zero to the converted second and mixed rows, and no center slope since a=O(r²).

For the remaining modes G,W of g,u one has G''−n²G=−4a'W and W''−n²W=VW. Direct differentiation shows

    exp(nt)[G'−nG+2((a'+na)W−aW')/(n+1)]

is constant and its central limit is zero. With U_±=(nU±U')/(2n) for either mode at t=0 this gives (n+1)G_−=2cW_−. The converted row gives G_+=cW_+. Thus the mixed bracket becomes −(n+1)cW_+, forcing W'=-nW for n≥2. For v=U_r of the seed, v>0 since C is nonnegative and positive near the center, v''=(1+V)v and v'/v=−1 on the band. Integrating

    (WW'−(v'/v)W²)'=(W'−(v'/v)W)²+(n²−1)W²

from −∞ to zero gives a nonpositive left side (1−n)W(0)², so W vanishes. At n=1 instead the scalar u_x(0) kills the leading coefficient of W. In r coordinates W=rV₁ and (r³V₁')'=4πr³ C'(U)V₁; zero initial value implies zero by integration and uniqueness. The regularity at the center used here follows by interior bootstrap and Taylor projection for each mode. Now G is regular harmonic with G_+=0, so G=0 and the first Robin row kills A. Without u_x(0) the translation would survive. Hence the kernel is zero, index zero gives surjectivity, and the bounded inverse theorem gives a finite L for both exponents.

---

# Appendix 155 · PC2453-strip-inverse-v155.md

# Finite strip inverse and the limits it permits

Replacement for the finite part of v142, using the actual v154 zero-set formulation. Use the limiting disk isomorphism of v142, not the conclusion about finite inverses. Constants are for one closed positive J interval, δ≤α≤1−δ and sin(.35)/.35≤b≤sinh(.35)/.35. Take maxima over β=1/4,1/2. Write C^j=C^{j,β}, K=|Dθ|, Π=mean deletion. The disk is fixed. No norm comparison with an infinite cylinder is assumed.

## Result and spaces

Let ε=T⁻², F=F_e+B s, p=(2Cν−B)/F, y₀'/y₀=p, d=B/F, 0≤s≤S=(F_o−F_e)/B. The radial seed gives F comparable to one, B comparable to ε², p comparable to ε, d=O(ε²), p'=−dp, S≥s₀T⁴, y₀(0)→1. Here F denotes the **seed**. Use γ=3/4, E(s)=exp(γ(S−s)). Use the supremum of length-two C^j window norms of E times each strip field, including one-sided end windows; disk and entrance norms have factor E(0). The physical traces and the three log scales are unweighted. All disk and strip functions are reflection even; the twist primitive is odd.

For the seed linearization before v141's image perturbation, let G denote *all* internal loads in the actual T²-scaled rows, m the three scalar loads (relative mean area, log period, mean log height), D the projected physical area, and ξ the even mean-free height and odd normalized twist pair. Then the unique field and log-scale increment Z satisfies

    ||Z|| ≤ C_I ( ||G|| + |m| + T⁴||D||₆ + T³||ξ||₆ ).               (1)

Thus the general T⁴ and projected T³ estimates of v142 hold; the internal column is better than obtained by charging it the entire general inverse. This is not a uniform inverse on the two scalar crossing rows or on the infinite strip.

## 1. The two ends have different data

First use artificial terminal q=Π(a,h,w)(S) of order six and **unscaled** internal rows. For a specified disk increment, take the three converted entrance values of order six and the two mean entrance slopes of order five, with the given jumps. Leave the three projected slope jumps for the disk solve. The linearization of v154 on nonconstant modes is

    Δa,   Δh+d h_s,   Δw+d w_s−p²w.

In the last operator the two p w_s terms cancel and p'+dp=0. Linearizing the mean rows gives a'', F⁻¹(Fh')', F(w'+pw) with the disk-current forcing y₀ I'_D/ε added on the right. The first two means have initial value and initial slope; the third has only its initial value. No endpoint mean is prescribed. The ordered bulk regularities are 4,4,4 for the first two full and third projected equations, 5 for the mean current.

For a,h the forward force kernels are s−t and F(t)∫_t^s F(u)⁻¹du; for w it is y₀(t)/(F(t)y₀(s)). After weighting they are bounded by C(1+s−t)exp(−γ(s−t)). Initial terms satisfy the analogous bound relative to E(0). Oddness of the seed longitudinal bump removes the zero-shift current; differentiating the energy argument supplies the additional τ, so |I'_D|≤Cετ²||disk||_unweighted with τ=exp(−T⁴). Thus the weighted current forcing through five derivatives costs Cτ² exp[−(γ−Cε)s] times the weighted disk norm. Differentiate the integral once for each second-order mean and then use the differential equations to order six. This proves the uniform mean bound. **At γ=0 it is false for general loads:** unit a'' with zero initial data gives S²/2 at exit. The γ=0 use in v142 is restricted to projected homogeneous data; the following argument avoids it entirely.

For the projected flat Dirichlet problem lift each end by a fixed cutoff supported within distance one of that end. The lift costs C(E(0)||left||₆+||q||₆). For zero traces the n-th absolute Green kernel is bounded by exp(−n|s−t|)/(2n), n≥1, by comparison with the full line. After weighting its integral is at most

    [1/(n−γ)+1/(n+γ)]/(2n)=1/(n²−γ²)≤16/(7n²).

Apply this to Fourier coefficients of the ordinary finite Dirichlet solution, whose mean vanishes by its ODE. Absolute summation controls its weighted supremum, not its Hölder seminorm. Local flat-boundary and interior Schauder estimates on enlarged fixed windows give the latter through order six because E varies there by a bounded factor with bounded logarithmic derivatives. There are no corners on the periodic cylinder. This uses neither convergence of Fourier partial sums in the full Hölder norm nor a length-dependent global Schauder constant. The perturbation d∂s−p² or d∂s costs C_I ε² from order six to four, so a Neumann inverse applies once its composition norm is ≤1/2.

## 2. Entrance elimination and terminal derivative

For disk perturbations (g,u,z,H₁) of orders (6,6,6,5), the left value conversion is

    C_T=(g, u−εCν g/(BF_e), z/y₀(0)).

The slope conversion is C_T on the slopes plus (0, εCν g/F_e², −p(0)z/y₀(0)). These terms follow by differentiating **before** setting s=0. With homogeneous jumps and q=0 the projected strip derivative at entry is −K coth(SK)ΠC_T plus an error of norm C_I ε² from order six to five: subtract the flat solution and use the zero-end inverse with the perturbation as force. E(0) cancels at this end. The symbol K(coth(SK)−1) costs O(exp(−2S)) even after finitely many derivatives by summation for S≥2. The disk operator therefore converges in norm to v142's fixed disk operator: its Robin rows are Π(dot+K)(g,u−g/c,z), dot=r∂r, c=lim Cν/ε. The other rows are the four bulk equations of orders (4,4,4,3), high sine constraint of order four, four center values and u_x(0). The first derivative of H₁ in the finite constraint is permitted at order four. v143's seed convergence supplies coefficient convergence including the scaled moments; the entrance conversion error is O_I(ε).

If L bounds the limiting disk inverse, require L[o_seed(1)+C_I(ε+exp(−2s₀T⁴))]≤1/2. For arbitrary data first set the disk to zero in the strip solve, moving its resulting projected entrance derivatives to the disk right side. Their weighted norm is bounded by C times the sum of prescribed loads including q. Solve the perturbed disk operator and reinsert the disk. This gives the weighted reduced bound C_I(||unscaled internal loads||+||q||₆) in both directions. In particular no compatibility condition relates the independently supplied entrance derivatives to the source at either endpoint.

With q alone, the means vanish by radial separation: the center x derivative belongs only to n=1, and the linear disk current is an angular integral with radial coefficients. The unweighted left trace l is O_I(exp(−γS)||q||₆). The flat right derivative is

    K coth(SK)q − K csch(SK)l.

The second multiplier costs O(exp(−S)); the first differs from K by O(exp(−2S)). For the perturbed solution subtract its flat counterpart with the **same two traces**. The weighted zero-end estimate bounds the derivative difference at S by C_I ε²||q||₆ since E(S)=1. Thus the terminal slope error is O_I(ε²)||q||₆ in C⁵. This proves a statement about a finite endpoint, not a Neumann trace at a limiting boundary at infinity.

## 3. Replace q by the physical data

For homogeneous internal equations the scale block on the means has rows (1,0,0),(1,1,0),(1,1−H,−H), H=coth Z₀, Z₀=p(S)bT. Its inverse is bounded because H≥1. It does not inject nonconstant modes. Write Q=csch Z₀; H,Q are comparable to T on this box. At S let f=D/A₀, L=ξ₁, Y=ξ₂ and

    v=2εq_h+ε²p q_a/B,   w=εq_w,   z=−Qv+Hw,   L−f=−Hv+Qw.

Since p'=−Bp/F, the terminal slope estimate gives e_v=v_s−Kv, e_w=w_s−Kw bounded in order five by C_I ε³||q||₆. In v154's exact physical variation ∂θY=Hw_s−Qv_s+pw−pQf. Inverting the two-by-two involution yields

    (K+pH)z=∂θY+pQ L−H e_w+Q e_v,
    v=−H(L−f)+Qz,   w=−Q(L−f)+Hz,
    q_a=D/(λε²),   q_h=v/(2ε)−εp q_a/(2B),   q_w=w/ε.

K⁻¹ maps even mean-free C⁵ to C⁶ by Hilbert transform and primitive. Since pH=O_I(1/T), the same bound holds for the shifted inverse on this subspace. The odd primitive has no free mean. Reconstruction costs C_I[T⁴||D||₆+T³(||L||₆+||z||₆)]. Hence the slope-error feedback costs C_I[T⁻¹||D||₆+T⁻²(||L||₆+||z||₆)]. Take the coefficient of ||z||₆ below 1/2 to solve uniquely. This supplies the physical columns without any exterior operator.

For G alone first take q=0 and scales zero. The reduced solution has norm ≤C_I T⁻²||G||. Its projected area and height are **exactly zero** because all three endpoint values are constant. The projected twist need not vanish: v_s and w_s in the nonconstant sector cost C_I ε T⁻²||G||, giving ≤C_I T⁻³||G|| for its normalized primitive after H,Q. The mean relative area costs O_I(ε²T⁻²), mean log height O_I(TεT⁻²), and log period O_I(T⁻²) per unit G: the unnormalized mean flux restores X_b=O_I(T) and J is bounded below. Remove those means by the scale block and the projected twist by the T³ column. The resulting cost is O_I(1)||G||, proving (1). Dropping the T² internal row convention would lose this improvement.

The two large powers cannot in general be interchanged. For D=cos θ, q_a already costs order T⁴. For L=cos θ, Y=D=0 the shear equation gives ||z||₆=O_I(T⁻¹), hence v=−H cos θ+O_I(1) and q_h has size at least c_I T³. These lower tests concern the uncorrected physical derivative. The raw v141 feedback has preconditioned norm O_I(T exp(−3s₀T⁴/4)+T⁻³+exp(−s₀T⁴)); the v143 Hessian on radius O_I(T⁻¹²) adds O_I(T⁻⁶). A Neumann factor of norm ≤2 on the left preserves each upper column separately on that ball. This does not turn the raw feedback into an exponentially small normal error.

## 4. Parameters and limits

For fixed finite T identify all intervals by u=s/S∈[0,1], replacing ∂s by S⁻¹∂u and weights by exp(γS(1−u)). On any fixed neighborhood of parameters these norms are equivalent to the fixed cylinder norm with constants allowed to depend on T. All coefficients, entrance evaluations in the pulled-back variables, and integral current functionals vary in operator norm by smooth coefficient dependence; the endpoints are u=0,1. No translation of an arbitrary C^{6,β} datum in its top norm is required. Inverse continuity follows from the resolvent identity. For the nonlinear core use the fixed-parameter contractions in locally equivalent norms: absorb the norm-equivalence factor by using the new parameter's own norm in the fixed-point difference inequality, then convert back. Frozen-data continuity follows from smooth pointwise compositions and integration over the fixed covering disk. The separated image kernel is evaluated there, not by differentiating a moving physical cutoff.

As T→∞ the only linear norm limit needed here is the entrance Schur operator on the **fixed disk**, plus the separately controlled terminal derivative after subtracting K. There is no asserted compactness in equal Hölder norms on expanding strips, no uniform inverse in J→∞, and no passage of a finite root through T=∞. For the scalar crossing one still needs the exterior normal and zero-load estimates of v122, on-solution cancellation of v144, continuity of the exhausted solution at fixed T (v151), and the auxiliary margins and uniform energy tails of v150. Neither (1) nor continuity alone proves those. Select T beyond their common thresholds per box, then a finite root; only the exterior comparison and tensor estimates are used across boxes.

---

# Appendix 156 · PC2453-crosscheck-v156.md

# Corrections to the frozen v153 sources

This addendum supersedes the indicated passages in the preceding arguments. It uses v153 and v154–155.

## Forward calculation

**Line 858, v135.** In the artificial homogeneous internal solution take q_a=cos θ, q_h=−εp q_a/(2B), q_w=0 and zero scale variations. Then v=w=0, but L=f−Hv+Qw=ε² cos θ/F_o, **not zero**. The physical area variation is λε² cos θ. The twist derivative is H e_w−Q e_v−pQ f, of order O_I(Tε³+pQε²) in C^{5,β}, so its odd primitive is O_I(ε²) in C^{6,β}. No mean is induced by this mode. The field norm is bounded below by the terminal area input norm and above by v155's reduced estimate. Thus the ratio is still of order T⁴. The v135 centered image derivative is exponentially small here; even v141's raw derivative costs O_I(Tε⁴+Tε² exp(−3S/4)+ε² exp(−S))=o(ε²). The v155 prescribed-output lower test does not use zero height for this artificial input.

**Line 410, v123.** At projected physical input only, before image feedback, the area has zero terminal value. Its terminal slope is −K csch(SK) times its entrance trace. The v155 disk bound with weight 3/4 gives only

    ||f_s(S)||₅ ≤ C_I ε² T³ exp(−7S/4)||ξ||₆.

This already suffices for v138 and v144. The exp(−2S) estimate for coth(SK)−1 in v155 is a different term, unaffected by this correction.

**Independent stronger proof.** For homogeneous internal equations split off the solution with zero left values and prescribed terminal projected triple q. The normalized shift and lapse modes u satisfy u''+d u'−(n²+V)u=0 with d=B/F, V=p² or 0. For b=√F u, d'=−d² gives b''=(n²+V−d²/4)b. The area mode has no drift or potential. Write κ_n=√(n²−||d||∞²/4). The positive initial solution b(0)=0,b'(0)=1 dominates sinh(κ_n s)/κ_n by variation of constants with nonnegative potential difference (positivity follows first by convexity). Hence the left derivative produced by a unit right value costs at most

    √(F_o/F_e) κ_n / sinh(κ_n S) ≤ C_I n exp(−nS).

Indeed (n−κ_n)S≤C_I ε⁴S/n≤C_I ε²/n, since S≤C_I ε⁻². The area obeys the same bound directly. Summing with six angular derivatives controls the C^{5,β} left slope by C_I exp(−S)||q||₆, including n=1. The mean is absent. This is a bound for the particular solution's contribution to the disk jump, not an estimate with critical weight γ=1.

The remaining disk Schur inverse in v155 §2 has identical constant E(0) on its domain and range; cancel it on both sides. Consequently the disk and the converted left value cost C_I exp(−S)||q||₆ in unweighted norms. Applying the area multiplier once more and using ||q||₆≤C_I T³||ξ||₆ proves the stronger v123 bound. The two transmissions require homogeneous internal rows; neither proof asserts such decay for arbitrary forcing or a varying physical embedding.

## Reverse calculation

The conditional scope agrees with v154. A core solution is not a filled spacetime. With the normal pointing outward and brackets inside minus outside, the divergence sheet is minus the flux jump. Thus after the other area and trace rows but before R₁, div(F∇L) has interface measure −F R₁/(T R₀) times arclength. R₂ is defined before solving by a fixed-circle expression, but identifies a real logarithmic residue only after the complete Killing jets agree. At the axis a five-dimensional cutoff at distance δ applied to a potential O(1/x) costs O(δ⁻²∫_δ^{2δ}x dx)=O(1), not o(1). First obtain finite energy by exhaustion; then use ||∇χδ||₂=O(δ) against that energy to extend the weak equation. No additional equation was found. The empty band, physical chart, separated source, same-lift exterior comparison and regular filled center remain necessary inputs.

---

# Appendix 141 · PC2453-raw-branch-v141.md

# local graph with the raw pressure integral at every iterate

14:39:43 UTC. Test v136 without using its corrected inverse, its extension of the monopole by an entrance flux, or any v137 estimate on a solution. The raw disk pressure can be evaluated on arbitrary disk fields. The useful smallness is obtained by subtracting a multiple of the *terminal value*, not by differentiating a hypothetical family of physical solutions.

## Fixed inputs

Take one nondegenerate compact box as in v137, β=1/4 or 1/2, ε=T^-2, τ=exp(−T⁴), R₀=exp(1−T), F_o=1/(1−α), S=(F_o−F_e)/B≥s₀T⁴, W=exp(−3S/4). Here B is the seed area slope, d=B/F_o=O_I(ε²); the embedding scale is separately h=R₀ exp(−S)/r_b. Both are fixed throughout the iteration. Use v130's full product: disk orders (6,6,6,5) weighted by 1/W, strip triple of order 6 with supremum of length-two window norms weighted by exp(3(S−s)/4), and three absolute log-scale increments. Use v135's range with internal rows multiplied by T² and physical rows unweighted. The projected pair ξ has order 6, even mean-free and odd respectively. All orders include β. At fixed finite T these are Banach spaces, with no nonlinear restrictions on jets.

Write G₀ for the seed-subtracted operator with first exit row A=λ(F_o+ε²a(S)), **without** any image terms. Its derivative L uses no trial exterior. The linear input needed from v130 and the first part of v135 is

    ||L⁻¹||≤K T⁴,   ||L⁻¹P||≤K T³,

where P injects the projected pair. To track its independence: first solve internal loads with artificial terminal projection zero at cost C T^-2 times their norm. Their raw exit costs at most C T times this. For homogeneous internal rows the scale block has diagonal 1,1,−coth Z after triangular elimination, Z=p(S)bT comparable to 1/T. The projected area fixes a(S) up to its mean at cost C T⁴; with zero area data that term vanishes. The shear equation of v135 has principal part |Dθ|+p coth Z on mean-free data and feedback ≤C T^-2 on the shear unknown. Inverting it and reconstructing the other traces costs C(T⁴||area||+T³||projected pair||). This explains both bounds and which reduced isomorphism is needed; only the radial seed enters.

## The raw, off-equation feedback

14:39:54 UTC. Let p(z)=4F exp(2μ)P_mer on the covering disk, H(z)=∫p(z), with no factor λ yet. Evaluate P_mer by the v71 velocity integral at the input fields, whether or not their PDE residual vanishes. With v_mer=√ε V and L_particle=τl, the integrand is ε²|V|² χ(l)ψ((exp(εU)w−1)/ε+τZ_D l)/(Rw), w²=1+ε|V|²+τ²l²/R². On the ball ||z||≤T^-12/4, R stays bounded away from zero, |l|≤1 and the bump forces |V|≤C. Rewrite (w−1)/ε=(|V|²+τ²l²/(εR²))/(w+1); likewise (exp(εU)−1)/ε is smooth uniformly. Thus the first two unweighted field derivatives cost C ε² in L¹, and in the input norm

    ||p||₁≤C ε²,   ||p'||₁≤C ε² W,   ||p''||₁≤C ε² W².

The seed alone satisfies H(0)=B by integration of its radial area equation. This uses no Gauss identity at any other iterate.

Let l₀=log(R₀/|2+R₀ exp(iθ)|), D₀=−mean l₀, U₀=Id−d l₀ mean. Its inverse is Id+d l₀ mean/(1+dD₀), uniformly bounded. Write K_h for the direct minus reflected log kernel of the source at 1+hζ on the seam. Its difference from l₀ has order-6 norm ≤C exp(−S), by absolute summation with seven angular derivatives. Put

    n(z)=λ∫(K_h−l₀)p(z),   Q(z)=λH(z),
    e(z)=Q(z)−d mean A(z)
        =λ[H(z)−B−d ε² mean a(S)],
    M(z)=U₀⁻¹[l₀ e(z)+n(z)]

in the area row only. The exact identity U₀(A−M)=A−λ∫K_h p holds even for incompatible disk and strip data. Radial averaging of the harmonic kernel in the source variable gives n(0)=0, so M(0)=0. The seed area is A₀=1/(1+dD₀); the physical area load f₀=U₀⁻¹(1+R₀ cos θ)−A₀ has norm ≤C₀R₀ because l₀+D₀ has norm O(R₀).

14:40:10 UTC. The cancellation inside e is essential. A bare variation of λH would cost O(ε²) and give O(T) after multiplication by l₀ and the general inverse. Instead H−B costs C ε² W||z|| and d ε²=O(ε⁴). The first and second derivatives, including arbitrary log λ variations, satisfy

    ||M'||+||M''|| ≤ m_T = C₁[T(ε² W+ε⁴)+ε² exp(−S)].

Thus K T⁴ m_T ≤ K C₁[T W+T^-3+exp(−S)]. The polynomial T^-3 term is real in this extension; it is not the exponentially small correction claimed for the different v135 extension. No physical-source derivative is needed to make this a contraction.

## Verifiable load domain

Take K,H₀,C₀,C₁≥1 uniform on the box and both exponents. Use ||G₀''||≤H₀ T² on the preliminary ball. This bound uses only the off-equation rows of v136: disk moment powers (ε,ε²,ετ²,ετ²) survive the row divisions; two disk variations retain W after restoring one weight. The strip current factor y₀(s) is compensated by exp(−3s/4) for C_I ε<3/8. Other nonlinear strip products cost O(T²ε). At exit the two log-height factors have inverses O(T), O(1), all derivatives of their arguments are bounded; the twist ratios are O(ε) against the O(1/ε) prefactor. No image row is included in H₀.

Set r=1/(4KH₀T¹²). Beyond the seed and linear thresholds require

    K C₁[T exp(−3s₀T⁴/4)+T^-3+exp(−s₀T⁴)] ≤ 1/8,
    1/(4T⁶) ≤ 1/8,
    K[T⁴ C₀ exp(1−T)+2 T³ exp(−T/2)] < r/4.

These are sufficient inequalities, not numerical thresholds independent of the box. The following open load region contains the entire requested trace ball with room on both sides:

    K(T⁴||g||+T³||ξ||)<r/4,     G₀(z)−M(z)=g+Pξ.

Indeed iterate L⁻¹[g+Pξ+M(z)−(G₀(z)−Lz)]. The derivative norm is ≤K T⁴(m_T+H₀T²r)≤1/4 and the origin displacement is <r/4. The closed r ball maps into the r/2 ball. Completeness and geometric convergence give a unique zero there, with ||z||≤(4K/3)(T⁴||g||+T³||ξ||). Neumann inversion of the derivative gives a C² branch with ||Dξ z||≤(4K/3)T³. For the second derivative note that only the pure log-scale pair σ=δlog k+δlog ρ produces the constant angle term −csch² Z σ⊗σ in the mean height; its variation is O(T³r), mixed terms O(T²ε), other terms O(1). Since L⁻¹e_height=−tanh Z e_ρ, the preconditioned second derivative costs O(T⁴), including M''. Hence ||Dξ² z||≤C T¹⁰. This refinement is not required for existence.

## Return to v137

Only now set g=f₀ with no internal loads. Gauss and the affine strip mean imply H=B+ε² mean a_s(0) and mean F(S)=F_o+ε² mean[a(0)+S a_s(0)]. Substitution makes e exactly the v135 entrance correction. Thus these zeros solve v136 and conversely on the common small ball. If its constants differ, the exponentially small solution bound puts both branches inside both radii on a further tail. This equivalence need not hold for general g.

The disk derivatives of the branch carry W, the embedding is fixed, and the area mean determines λ⁻¹=mean F(S)+D₀H−∫log(2/|2+conj(hζ)|)p. Since ε²(S+D₀+1) is bounded, differentiating yields O(T³W), O(T¹⁰W) for the two λ derivatives. Thus ||μ_src||_TV is comparable to T^-4, its first and second trace derivatives cost O(T^-1 W), O(T⁶W), and support lies in r_phys≤R₀ exp(−S). This recovers v137 before the exterior solve. No α derivative is used. v140 identifies this pushforward with the local physical shell source.

**Scope.** No source circularity or incompatible scale found. The first independent analytic premise not reproved in this alternative fixed-point proof is the reduced disk/strip isomorphism in v130 for the v101 seed, not a physical measure or an exterior estimate. No claim of global transmission, sequence existence or review readiness.

---

# Appendix 140 · PC2453-physical-source-v140.md

# realization of the area source before normal matching

14:36:50 UTC. Distinguish a physical local source on a prescribed core graph from a globally filled solution. Fix the positive compact J box, δ≤α≤1−δ, b bounded above and away from zero, T on the box tail, ε=T^-2, τ=exp(−T⁴). For each projected trace of norm ≤exp(−T/2) take the v136 internal zero with full centered area row. The following constructs its source without requiring either scalar zero, a global twist primitive, or a normalization of the exterior meridian metric. Existence of that graph is an input.

## Trace the field equation before changing coordinates

Let G be the two Killing components, F=√(−det G)=NR, h=exp(2μ)|dζ|² in the seed disk. For a block metric the mixed Christoffel symbols are Γ^i_AB=−h^{ij}∂_jG_AB/2 and Γ^A_iB=(G^−1∂_iG)^A_B/2. Contracting the Killing Ricci block gives

    Ric^A_A=−Δ_h log F−|∇log F|²_h=−Δ_h F/F.

Indeed the term quadratic in G^−1∂G cancels the derivative of G^−1 in tracing the second derivative; Γ^A_iA=∂_i log F supplies the remaining square. In four dimensions the trace reversal over exactly two Killing directions is 8π(T^A_A−tr T)=−8π(T^1_1+T^2_2) in transverse indices. Thus Δ₂F=8πF exp(2μ)P with P the **sum**, not one meridian pressure. Since Δ₂ log|ζ|=2πδ, the covering log charge density is p_D=4F exp(2μ)P. This is neither a proper rest mass nor a three-dimensional axisymmetric Poisson measure.

## Construct the shell and its physical frame

14:37:01 UTC. Set a=√(λρ), h_a=√(λ/ρ), K=ξ_time+Ωη=a∂t_seed, η=h_a∂φ_seed−kK. Use this constant change to specify the tensor on real time times the physical 2π circle, not as a single-valued seed time function. The change from (K,η) to (ξ_time,η) has determinant one. Hence A=√(−det G_phys)=λF. In the seed orthonormal frame (n,eφ), η=h_a R(−kρy n+B_c eφ), y=N/R, B_c=1+kρj. Its squared norm is h_a²R²D_c with D_c=B_c²−(kρy)².

The chart condition is needed for **every trace**. At the seed y₀ is increasing since (log y₀)'=(2Cν−B)/F₀>0 on the strip; on the bounded disk log y₀=O(ε), while the strip's total log growth is ≥c_I T². Thus kρy₀≤exp(−p(S)bT) on the strip and is exponentially small on the disk. Since p(S) is comparable to ε, the deficit is ≥c_I/T. The log scale perturbations and log y variation are O_I(r_*), r_*=O_I(T^-12); kρj is O_I(ε r_*) from j=ε y₀ w on the strip and the disk bound. Thus B_c>|kρy| and the physical normal (B_c n−kρy eφ)/√D_c is future. This uses the ball estimates, not v124's later improved root.

For a future unit particle with E=−p·ξ_time and L=p·η define E_s=(E−ΩL)/a, L_s=[L−k(E−ΩL)]/h_a. These are conserved even though the seed generators need not have closed orbits. In seed adapted orthonormal momenta E_s=Nw+jL_s, L_s=R vφ, w=√(1+|v_mer|²+vφ²). The longitudinal boost preserves d³v/w: at fixed v_mer, differentiating w gives dw/dvφ=vφ/w, hence dvφ'/dvφ=w'/w. Transverse momenta are unchanged. Equivalently the label Jacobian is 1/λ and dE_s dL_s/F=dE dL/A. There is no additional λ in the distribution.

For any finite C and Ω set

    d=exp(1−T−S)/r_b,   i_d(ζ)=(1,0)+dζ,
    μ_phys=μ−log d+C,
    f_phys=exp(−2C) χ_disk(ζ) τ^−1 χ(L_s/τ) ψ((E_s−1)/ε).

Choose χ_disk one up to r_a and zero before r_b, changing only on the v101 empty band. There ν≥ε(1+3κ)−O_I(ε r_*) and |j|≤C_I ε r_*. Therefore |L_s|≤τ implies E_s≥N−τ|j|>1+ε there. The sole nonconserved factor has derivative supported where the label factor vanishes identically on the shell. Zero extension gives transport without a surface term. This works on the disk alone; it does not assume the continuation of particle orbits into a yet unmatched exterior.

## Independent size and support check

In seed momenta substitute v_mer=√ε V, L_s=τ l. The transverse Jacobian is ε, the azimuthal one τ/R, and |v_mer|²=ε|V|². Removing the constant exp(−2C), the pressure is

    P=ε²/R ∫ |V|² χ(l) ψ((Nw−1)/ε+τ Z_D l) d²V dl / w,
    w²=1+ε|V|²+τ²l²/R²,   j=ε Z_D,

where 1/w is inside the integral. The argument converges uniformly on bounded sets to U+|V|²/2 (ν=εU); support forces |l|≤1, w≤(1+ε+τε|Z_D|)/N, hence bounded V. This gives P≤C_I ε². For a lower bound choose interior intervals of positivity of both bumps. By U(0)=0 and the uniform disk C¹ bound, on a fixed central subdisk |U| is smaller than one quarter the width of the ψ interval. Restrict |V|²/2 to a closed subinterval about its midpoint away from zero and l to the positive χ interval. For large T the argument stays strictly inside the ψ interval since τ²/ε→0. This yields P≥c_I ε² there. Neither the disk nor this velocity annulus shrinks in the rescaled variables.

At corresponding physical points P_phys=exp(−2C)P. Consequently for any test function g,

    ∫ g 4A exp(2μ_phys) P_phys d²x
       = ∫ g(i_d(ζ)) λ 4F exp(2μ)P d²ζ.

The coordinate density carries d^−2 but the measure does not. The cutoff, conformal shift and boost introduce no hidden factor. The support is inside r≤(r_a/r_b)R₀ exp(−S), R₀=exp(1−T), and contains a disk of radius c d. In particular no assertion that the support fills the entire embedding disk is needed. With S≥s₀T⁴ this is the stronger displacement bound of v139, not just half-radius separation.

## Check against the actual centered row

14:37:13 UTC. Write F_o=1/(1−α), S=(F_o−F_e)/B, W=exp(−3S/4). Let u,v be the means of the strip area perturbation and its s derivative at entry, in F=F₀+ε²a_strip. The disk equation, matching of both mean and projected area slopes and the harmonic strip give

    H=∫p_D=B+ε²v,     G=mean F(S)=F_o+ε²(u+Sv).

The 2π in Gauss cancels the conversion from integral to mean; r_b cancels the radial derivative conversion. Thus H−BG/F_o=ε²[(1−BS/F_o)v−Bu/F_o] exactly, the correction used by v135. Undoing its invertible full area row gives boundary A=x+λ∫K p_D, K the direct minus reflected log. Its angular mean is −D₀+log(2/|2+conj(dζ)|), D₀=log(2/R₀), by the circle mean formula. Therefore

    λ^−1=G+D₀H−∫log(2/|2+conj(dζ)|)p_D d²ζ.

The integral is O_I(ε²R₀ exp(−S)), u,v=O_I(W r_*), ε²S bounded. Thus λ^−1=F_o+D₀B+O_I(W), δ/2≤λ≤2 eventually. Using c₀²ε²/2≤B≤2c₀²ε² and |ε²v|≤B/2 recovers exactly δ c₀²T^−4/8≤||μ_src||_TV=λH≤6c₀²T^−4. This agrees with the direct pressure lower bound. On the entire filled disk the image potential and A have identical distributional Laplacians and boundary values, with no internal layer by the area slope rows, so their difference vanishes. This does not require a matched exterior normal for the other fields.

For fixed box parameters d is fixed. The disk response O_I(T³W) from v136, bounded derivatives of the rescaled integrand and the denominator above give Dξ p_D=O_I(ε²T³W) in L¹, Dξ λ=O_I(T³W), hence TV derivative O_I(T^−1 W). Varying α instead retains −(∂α log d)div(ζλp_D) in covering coordinates as in v137; the construction has not made it vanish.

**Boundary.** No incompatibility in the physical area source was found. This constructs it on each v136 local graph, not on an arbitrary Newton iterate. The first upstream existence input taken here is solvability of the centered internal graph with the weighted entrance estimates (v130, v135–136); the trace calculation alone does not establish all other Einstein equations. In particular global meridian normalization, the independent scalar crossings and the polar lift are not proved by this construction. No review request.

---

# Appendix 122 · PC2453-normal-v122.md

# exterior normal estimate by angular energy

13:49:46 UTC. Fix the whole v112 rectangle over a compact I⊂(0,∞), after choosing the two cone margins. Constants below can depend on that box and the two Hölder exponents β=1/4,1/2, never on T, the trial ξ or a selected root. Set m=6, E=exp(−T/2), σ=log(r/R₀), t=T−σ, c=4J/π, K=|Dθ|. Use the actual v98 trial source and v97,96 exterior. The assertion for the projected increasing-σ normal

    N_o(ξ)=−(Π L_t,Y_t/X_b)|_{t=T},   L=log X

is, in C^{5,β} with the trace in C^{6,β},

    ||N_o(0)||≤C exp(−7T/8),    Lip_{||ξ||≤E}(N_o+K)≤C/T.

This proof differentiates the angular equations, uses a coercive integral estimate at zero trace and a separate localized estimate for differences. The exponent 7/8 is not a claim at the resonant endpoint 1. The projected space is even mean-free in the first component and odd in the second.

## Uniform coefficients on the trial neck

Write ∇ and Δ for flat cylinder derivatives, b=∇log F. Let S≥s₀T⁴ be the strip length. In the neck, F is x plus the central log monopole of charge Q=O_I(T^−4), a smooth image term and a displacement error from the source radius ≤R₀ exp(−S). For a point displacement w the difference of direct logs is Re log(1−w exp(−iθ)/r). Its fixed cylinder derivatives cost C_j exp(−S). Derivatives of the reflected log of positive order cost C_j r. Thus F is bounded above and below, b=O_I(r+T^−4), and ∂θ b=O_I(r) with fixed window derivatives. For the latter, differentiation of the reciprocal also has an angular factor. The estimate exp(−S)≤R₀ is imposed on the common box tail. On rescaling a lifted disk of radius comparable to t, drift derivatives remain bounded: a pure radial log in F is affine in t, so its jth log-F derivative costs C_j Q^j for j≥1, while t^j exp(−3t/4) and T^j exp(−S) are bounded. A crude bound T^j Q would not suffice here.

By v96, X/(ct) and its reciprocal are bounded. On a disk of radius t/4 in the angular cover, translating Y by its reference center and dividing the target by the central ct gives a compact normalized image by bounded cusp distance. Near the seam take scaled half-disks centered at T with radius a small fixed fraction of T, and interior disks elsewhere. The boundary data L=log X_b+ξ₁, Y=−c(θ−π)+X_b ξ₂ have bounded normalized C^{6,β} norms there since X_b/(cT) lies in the fixed v98 interval and T^{6+β}E is bounded. To see uniform boundary gradients before Schauder, extend the normalized data constantly in the inward coordinate. Its bounded tension and the bounded image distance on a half-disk give distance to this extension ≤C times boundary distance on the central half of the flat edge: solve the scalar drift problem with bounded constant source, boundary zero there and a smooth cutoff dominating the distance on the outer arc, transitioning on the flat edge. Local boundary gradient estimates for the scalar barrier give this linear bound. On interior balls of radius half the boundary distance the image diameter is then O(radius). The squared-distance test and Bochner mean value give a bounded scaled gradient. Interior disks away from the boundary use just the compact image. Scalar W²,p followed by Schauder now gives

    ||∇L||_{5,β}+||G||_{5,β}≤C/t,      G=∇Y/(ct)

on fixed windows, including the seam. These estimates concern the limiting exterior after exhaustion, not artificial cutoff gradients.

## Zero trace without a projected Fourier inverse

13:50:01 UTC. At ξ=0 put U=L_θ, V=(Y_θ+c)/(ct), W=(U,V), A=ct exp(−L). Both entries have zero angular mean by the period, and vanish at T. Differentiate the original equations, not a projected equation for the mean. Since ∂θG=∇V+V e_t/t, the exact pair is

    ΔU = 2A²|G|²U−2A²G·(∇V+V e_t/t)−b·∇U−b_θ·∇L,
    ΔV = (2∇L−b)·(∇V+V e_t/t)+(2∇U−b_θ)·G−2V_t/t.

Here b_θ denotes the derivative of the vector b. In particular the only independent forcing is −(b_θ·∇L,b_θ·G), bounded by C exp(−t)/t through order 3,β. The radial monopole does not enter this forcing. The remaining matrices of first and zero order have norms ≤C/t and C/t². No smallness of the mean normal is being asserted.

Fix t₀ large independently of T. Subtract a unit-width cutoff lift of W(t₀) on the left to obtain w with zero ends on [t₀,T]. The lift is bounded in order 5,β and mean-free; its extra forcing is bounded and supported in the first unit window. With γ=7/8 and P=exp(γ(t−t₀))w the conjugated Laplacian is ΔP−2γP_t+γ²P. Pair its negative with P. The middle term integrates to zero at the two ends. The energy

    ∫(|∇P|²−γ²|P|²) ≥ (1−γ²)∫|∇P|²

uses mean-free Poincaré on every circle, including n=1. Since 1−γ²=15/64, choose t₀ so the C/t₀ terms, including the γ correction, cost less than half this gap. The weighted forcing has uniformly bounded L² integral since γ<1. Cauchy gives ||P||_{H¹}≤C independent of T. On nested fixed windows, including flat zero-Dirichlet end windows, the equation gives W²,2, then W²,p for finite p by two-dimensional embedding of the first derivatives. Schauder bootstrap gives C^{5,β} on the final window from the order 3,β forcing. The lift vanishes there. Thus ||W_t(T)||_{4,β}≤C exp(−γT).

No derivative is lost: ∂θΠ L_t=U_t and ∂θ(Y_t/X_b)=(cT/X_b)(V_t+V/T). At T, V=0 and the second normal is odd, so both primitives have fixed zero mean and gain one angular derivative. This proves the stated C^{5,β} zero-load estimate. It would fail to follow from a mere O(1/T) bound on each unprojected gradient.

## Difference estimate on the entire trace ball

Take two trials at identical box parameters, d=||ξ−ξ'||. By the v121 inverse and v115 derivative perturbation the local field difference costs CT⁴d in the weighted norm. On the internal zero the exact mean area denominator of v98 gives a source total variation difference ≤C ε²(1+T²)T⁴ exp(−3S/4)d with ε=T^−2. The disk embedding is fixed. Use the weaker ηd with η=CT⁴ exp(−3s₀T⁴/4). The difference of plane drifts is bounded by Cηd/r on the neck and Cηd/R³ elsewhere, R²=1+x²+z². The same coefficient controls fixed cylinder derivatives of the drift difference on the neck by the separated kernel; differentiating log F introduces at most the extra bounded product QT. This is where the source dependence of the exterior is paid.

For the hyperbolic distance D of the two maps, convexity gives L_F D≥−Cηd/(r²t) on the neck, ≥−Cηd/(xR³) elsewhere, with L_F=Δ₃+∇log(F/x)·∇ in plane variables. This uses the normalized gradient bound above and the corresponding interior scale x away from the ring. At the seam D≤Cd, and D→0 at infinity for each pair. For the comparison take H=64/(1+R)−x/R³ and B=C₁T²H−χ(t)t², with χ one deep and zero off the neck. Indeed

    −Δ₃ H = 64(1+2R)/(R³(1+R)²)+1/(xR³)−15x/R⁷

by differentiating xR^−3. The spare term dominates 17/R⁴. Away from the neck the extra drift is O_I(T^−4/R⁵). Deep inside r² L_F t²=2+2t b_t≥1 (b_t here is the t component), and the adverse drift on C₁T²H costs O_I(C₁T^−2 r) in cylinder units. Fix the cutoff, then C₁ for positivity and transition, then T. Comparison with Cd(1+ηB) yields sup D≤Cd since ηT²→0. The axis is removable for this bounded-above comparison by logarithmic cutoffs on the positive part; H is Lipschitz there and its 1/x source is locally integrable in three dimensions. Constants do not require a common AF remainder at infinity.

On the enlarged last half strip let Z be the periodic coordinate difference (δL,δY/X_b). Bounded distance gives ||Z||∞≤Cd because the two heights are comparable to X_b. The subtracted equations have first-order coefficients O(1/T), zeroth-order O(1/T²) and inhomogeneity O(ηd/T) through order 4,β. For the height term use the difference of exp(−2(L−log X_b)) times two O(1/T) gradients. Local boundary and interior estimates give ||Z||_{6,β}≤Cd on [T/2,T] in window norms. Thus ||ΠΔZ||_{4,β}≤Cd/T there.

To recover the normal, put τ=T−t and subtract the half-cylinder harmonic extension exp(−τK)(ξ−ξ') from ΠZ. The difference B₀ has zero trace at τ=0, zero angular mean and bounded C^{6,β} windows of size Cd; the extension has these bounds by the Poisson kernel and boundary Schauder. Cut B₀ off to zero over the last unit of [0,T/2]. Its Laplacian costs Cd/T except for a cutoff error Cd supported at τ≥T/2−1. Apply the preceding energy test with weight exp(−γτ), i.e. opposite sign. The weighted L² forcing costs C(d/T+d exp(−γT/2)), and the same local estimates now through order 6,β give the derivative error ≤Cd/T at τ=0. Since ∂σ=∂τ, the extension contributes −K(ξ−ξ'). The odd second component has no mean. This proves the Lipschitz estimate without differentiating a family of exterior solutions in the parameters.

## Composition and scope

The zero-load part remains negligible even after one T⁴ loss: T⁴ exp(−7T/8)/E=T⁴ exp(−3T/8)→0. But **T⁴ times the Lipschitz remainder 1/T is not small**. The correct order is to solve the local physical Dirichlet rows first. Their T⁴ loss has already entered η and the v104 interior bound via the v115 Hessian. With R₀=exp(1−T), W₀=exp(−3s₀T⁴/4), the combined mismatch D_N=N_i−N_o satisfies

    ||D_N(0)||≤C(T⁷R₀+exp(−7T/8)),
    Lip(D_N−2K)≤C(T^−1+T¹²W₀+T¹⁷(R₀+E)).

Here the interior part is the separate v104 estimate, not inferred from exterior coercivity. The inverse on the projected pair is (2K)^−1 with fixed norm B_*; no T⁴ acts on this last remainder. Choose the common tail so B_* times the first bound divided by E and B_* times the second bound are each ≤1/4. The map ξ↦−(2K)^−1(D_N−2Kξ) then contracts on the E ball and yields ||ξ_*||≤C exp(−7T/8), sufficient for the v105 right lift with exponent 3/4. The same weighted argument at nonzero ξ_* uses a terminal cutoff lift of that size. These constants are uniform on one fixed nondegenerate rectangle only. The remaining independent normal input is the interior physical linearization and its composition estimate in v104. This is not certification of the entire construction or a review request.

---

# Appendix 138 · PC2453-dilation-return-v138.md

# moving support versus the projected return

14:30:12 UTC. The parameter distinction is already present in v122 “Difference estimate on the entire trace ball” (identical box parameters), v124 §2 (continuity at fixed T,J), and v137 “What a moving embedding would change”. The following checks the nonzero dilation contribution *after* the image kernel, then checks the next interior normal block against the v135–136 inverse. There is no joint contraction in (ξ,b,α).

## Retain the moving density

At fixed T,J let p=(b,α), ε=T^-2, R₀=exp(1−T), S=(1/(1−α)−F_e)/B, d=R₀ exp(−S)/r_b, i_d(ζ)=(1,0)+dζ. Write f=λp_D in covering disk coordinates. By v137 its zero extension is C¹, supported strictly inside the disk, ||f||_{C¹}≤C_I ε². The measure is (i_d)_#(f d²ζ). Along any differentiable path the pulled-back derivative density is

    dot f − (dot d/d) div_ζ(ζ f),      ∂α log d=−1/[B(1−α)²].

The second term is generally not small in TV: the bound is C_I T⁴ ε²=O_I(1). For finite differences use an exact split: first vary f at fixed embedding and then vary the embedding with f frozen. This requires no derivative of f or the projected root in α. Only the second part is estimated by the following dilation calculation.

For observation point w outside r=|w−1|≥R₀ use the direct-minus-reflected log kernel K(w,u)=log|w−u|−log|w+conj u|. Pairing the geometric term with K gives exactly

    (∂α log d) ∫ f(ζ) dζ_vec · ∇_u K(w,1+dζ) d²ζ,

where dζ_vec means the vector d times ζ. The plus sign follows by parts, with no boundary term by the empty band. Equivalently subtract K(w,1) before pairing since the geometric derivative has zero mass. In a fixed neck the direct remainder is Re log(1−dζ/(w−1)); its dilation derivative has absolute series bounded by Σ_{n≥1}(d r_b/r)^n. Any fixed number j of cylinder derivatives costs an additional n^j inside the sum. Since d r_b/r≤exp(−S)≤1/2, the result is ≤C_j exp(−S)R₀/r. The reflected term costs C_j d r_b. Multiplication by |∂α log d| ||f||₁≤C_I gives the same estimates for the geometric potential derivative. Away from the neck the divided kernel K/x and its first source derivative are smooth at the axis by odd reflection and have observation derivatives ≤C_j R^(-2−j), R²=1+x²+z², by the divided integral in v98. Thus the geometric derivative of F/x there costs C_{I,j} R₀ exp(−S) R^(-2−j).

Integrate the frozen-density derivative between α values using S≥s₀T⁴ throughout. All intermediate image weights stay positive by the v132 separated-mass bound. With h=exp(−s₀T⁴)|Δα| the resulting drift difference is ≤C_I h/r in the neck and ≤C_I h/R³ outside; the cylinder drift difference has fixed window derivatives ≤C_{I,j} h. Division by F introduces no loss since F is comparable to one in the neck and F/x is bounded below globally. This is screening by separation **only for geometric motion**, not an exponential estimate for the complete α derivative.

## Return through the exterior

For the isolated geometric comparison hold both Dirichlet traces fixed, including the same X_b and lifted period. The intermediate maps need not be matched cores: v131–132 apply to prescribed positive separated weights. The v122 product-distance inequality has right-hand side bounded below by −C_I h/(r²t) in the neck and −C_I h/(xR³) elsewhere. Seam distance is zero. Its barrier C_I h[C₁T²(64/(1+R)−x/R³)−χt²] gives sup distance ≤C_I T²h. The solution difference on the final half-cylinder in coordinates (ΔL,ΔY/X_b) therefore has sup norm ≤C_I T²h. On slightly enlarged windows the subtracted equations have bounded coefficients, the drift forcing is O_I(h/T), and the right trace vanishes. Interior and boundary Schauder after W²,p bootstrap give the same C^{6,β} bound on smaller windows. This alone bounds the isolated normal difference by C_I T²h. No division by |Δα| or by a trace difference is needed.

For the **actual** change of p the other two effects are changes in f and the seam data. At fixed T, pulling strips back by s=S(p)u on 0≤u≤1 gives continuous coefficients and equivalent norms locally in p; all weights and their derivatives are finite at that fixed T. The v136 local inverse and strict ball inclusion give continuous core fields for fixed trace. Alternatively use the higher-to-lower Hölder compactness of v124 §2. The disk moment formula gives L¹ continuity of f. The direct source difference at fixed d is then small in TV without a T-uniform modulus. At fixed T the kernel is separated, X_b varies continuously and the actual lifted trace varies continuously. The v132 reference bound and localized v131 estimates give compactness up to the fixed seam; uniqueness identifies the limit and its normal. This proves continuity, not a uniform Lipschitz constant in α.

For two traces at the **same** p the geometric term vanishes exactly, and the first part costs η||Δξ||, η=C_I T^-1 exp(−3s₀T⁴/4), by v137. The v122 barrier now gives C_I(1+ηT²)||Δξ||. In its final-half cylinder equation the projected Laplacian costs C_I[(1+ηT²)/T+η/T]||Δξ|| in C^{4,β}. Subtracting the harmonic extension and applying the opposite-weight end estimate of v122 gives

    Lip_ξ(N_o+K)≤C_I/T,    ||N_o(0)||≤C_I exp(−7T/8),   K=|Dθ|.

The second bound uses the separate zero-trace angular estimate of v122, not variation in α. Every individual displaced source has the same angular drift bound there, since exp(−S)≤R₀. No geometric error belongs in the fixed-p Lipschitz quotient.

## Next block: interior normal after the corrected inverse

14:30:29 UTC. Let H_i be the v123 projected inner normal, A₀ the v135 seed derivative without the centered image derivative, P the trace injection, and G the corrected residual. On the v136 ball of radius r_* the raw height slope is F_s/F−y_s/y+D_s/D with D=(1+ku)²−(ky)². The ratios u_s/y,y_s/y are O_I(ε) through two input derivatives, so D_s is too. D^-1 and its first two derivatives cost O_I(T), O_I(T²), O_I(T³). The twist normal is minus the angular version of the polynomial density divided by X_b. Hence ||H_i'||≤C_I and ||H_i''||≤C_I T. These are off-shell bounds.

For A₀^-1 P(l,η_y) the area trace variation f_a vanishes and scales are zero. In v135 notation let H=coth Z, Q=csch Z, z=−Qv+HW, p_slope=y₀'/y₀ at the end. Then

    (K+p_slope H)z=∂θ η_y+p_slope Q l−(H e_w−Q e_v).

The errors are O_I(T ε³ T³)=O_I(T^-2) per unit trace. Thus z=K^-1∂θ η_y+O_I(T^-1) in order 6. Differentiating the height before taking its terminal value, H_s=p_slope Q², Q_s=p_slope H Q, gives

    δL_s=K l+p_slope Q z+(f_a)_s−H e_v+Q e_w,
    δY_s/X_b=−∂θ z.

Here (f_a)_s costs at most C_I ε² T³ exp(−3S/4) by v130's zero-terminal area propagation. Since −∂θK^-1∂θ=K, the two normal errors are O_I(1/T) together. Restoring the image operator changes the projected inverse by ≤C_I T⁷ b_T with b_T from v135. The v136 preconditioned derivative perturbation on any chord costs C_I T⁴r_*, hence its effect on projected inputs is C_I T⁷r_*. Varying the raw normal derivative adds C_I T⁴r_*. Consequently

    Lip_ξ(H_i(z(ξ))−Kξ) ≤ C_I[T^-1+T⁷b_T+(T⁷+T⁴)r_*].

The only change from v123 is using the v136 mean-column improvement; the coarser v123 bound also suffices. For D_p=H_i−N_o the value at ξ=0 costs C_I(T⁴R₀+exp(−7T/8)) since the area load is nonzero. Precondition D_p by (2K)^−1 on the projected pair. For all sufficiently large finite T on the box, the iteration ξ−(2K)^−1D_p(ξ) has contraction constant ≤1/4 and center displacement ≤exp(−T/2)/4. Its unique fixed point varies continuously in p: the difference is bounded by 4/3 times the change of the iteration at the old fixed trace (use the lower exponent if passing by compactness). This is precisely what the scalar crossing needs.

## End estimate check, 14:31:54 UTC

For either sign of the exponential weight let P=exp(±γu)w, w zero at both ends and mean-free on every circle. If Δw=M∇w+Nw+g, the weighted first-order and potential terms paired with P cost at most [(1+γ)||M||∞+||N||∞]||∇P||₂² by angular Poincaré. The conjugation transport integrates to zero, so γ=7/8 leaves gap 15/64. For v122 zero trace take u=t−t₀ and the positive weight. Differentiating the twist equation uses Δ(tV)=tΔV+2V_t, so the additional first-order coefficient is −2/t, not independent forcing. Choose t₀ with the bracket ≤15/128. After the initial lift the weighted forcing is uniformly square integrable by ∫exp(−t/4)t^-2 dt<∞. For the difference take u=τ, negative weight and M=N=0 after moving the known projected Laplacian to g. Its weighted L² norm is bounded by C||Δξ||[(2γ)^(-1/2)/T+exp(−γ(T/2−1))]. Thus in each case ||∇P||₂≤(128/15)||exp(±γu)g||₂. On the end window remove the weight at a cost bounded by its inverse endpoint value times a fixed constant. Local Dirichlet W²,2 then W²,p (p>4) and Schauder with forcing of orders 3 and 4 respectively give orders 5 and 6; the angular primitive restores one order only in the first case. The argument needs the scaled gradient and coefficient estimates at the start of v122, not the desired normal bound.

**Scope.** No missing α smallness assumption was found. The first upstream analytic input not independently reconstructed here is the uniform normalized cusp comparison used for those scaled gradients (v96); the subsequent scalar faces remain separate. No joint Newton inverse in α or review request.

---

# Appendix 144 · PC2453-joint-degree-v144.md

# simultaneous finite matching on one parameter rectangle

14:46:41 UTC. The conclusion here is a finite matching theorem using the exterior and auxiliary estimates specified below. It is not a proof by continuing a selected scalar root from one box to the next.

## One rectangle, including the parameter paths

Take a compact interval I in J≥1. Use the auxiliary F=x map P_J from v131–133, with continuous α_*(J)=lim mean Λ_t strictly between zero and one. Set δ=half the minimum over I of min(α_*,1−α_*). Before choosing T fix the product

    J in I,   −k²≤q≤k²,   δ≤α≤1−δ,   k=7/20.

Let s_q''=q s_q, s_q(0)=0, s_q'(0)=1 and b=s_q(1). Its series is Σ q^n u^(2n+1)/(2n+1)! at u. The derivative of b in q is ∫₀¹ s_q(1−u)s_q(u)du>0 by variation of constants, since s_q is positive on (0,1]. Thus the exact b interval is [sin k/k,sinh k/k], including b=1 without a chart change. All interpolations in q,α or J in this product stay admissible. With F_o=1/(1−α), F_o−1≥δ/(1−δ) and F_o≤1/δ; v143 gives S=(F_o−F_e)/B between s₀T⁴ and s₁T⁴ with s₀>0. Here B is the seed slope. Neither the recovered log scales nor the eventual meridian normalization change S or the seam R₀=exp(1−T).

Take the maximum of the v142–143 thresholds for both exponents on the product. The core is defined for ||ξ||≤2E, E=exp(−T/2), and costs C_I(T⁴R₀+T³||ξ||) in the weighted product. At every such internal zero the raw image equation is physical by v140–141. In particular the source has variation norm comparable to T^-4, radius ≤R₀ exp(−s₀T⁴), and fixed-parameter trace derivative ≤C_I T^-1 exp(−3s₀T⁴/4). The area matches in both jets: the disk and strip area slopes agree, the strip mean is affine, and the filled difference with the image potential is harmonic with zero outer trace. No exterior normal equation is used for this.

## A potential loss when using the newer core proof

14:47:05 UTC. The v141 raw off-equation bound after preconditioning is O(T^-3). Multiplying that by the T³ projected response gives only O(1), not a small perturbation of the interior normal. One must not use that estimate unchanged in the projected equation.

For two actual core zeros at the same (J,q,α,T), write Δ for their difference, W=exp(−3S/4) and z for the fields and scales. Subtract the uncorrected equations with derivative L of v142. At either endpoint the exact monopole residual is

    e=λε²[(1−BS/F_o)mean a_s(0)−(B/F_o)mean a(0)],   ε=T^-2.

This follows separately at both endpoints from disk Gauss and the strip mean; no identity on their chord is needed. Since 1−BS/F_o=F_e/F_o, the difference of the entire image correction M is bounded by C ε²(TW+exp(−S))||Δz||, including the log λ variation. The noncentral term uses the separated kernel with its angular derivatives. Put Z_T=C_I(T⁴R₀+T³E). By v143 and ||Δz||≤C T³||Δξ||,

    ||Δz−L⁻¹PΔξ|| ≤ C[T⁷ε²(TW+exp(−S))+T⁹ Z_T] ||Δξ||.

Here P injects the projected trace pair. The raw inner normal has first derivative bounded and second derivative ≤CT by v123: its singular quotient has numerator D_s=O(ε) through two variations and inverse denominator O(T). Its seed derivative on L⁻¹P is K+O(1/T), K=|Dθ|, by the shear computation of v138 with zero area trace. Hence

    Lip(N_i−K) ≤ C[T^-1+T⁴W+(T⁹+T⁴)Z_T].

For the exterior use v131, v139 and the v122 angular estimate with the stronger support above, giving Lip(N_o+K)≤C/T and ||N_o(0)||≤C exp(−7T/8). Both normals use increasing σ=log(r/R₀) and the same X_b. The projected mismatch at zero costs C(T⁴R₀+exp(−7T/8)). Take T large so the two Lipschitz errors times ||(2K)⁻¹|| sum to ≤1/4 and the preconditioned zero value is ≤E/4. The trace iteration ξ−(2K)⁻¹(N_i−N_o) contracts on the E ball at every point of the product. Its solution satisfies

    ||ξ_*||≤C exp(−7T/8),   ||z_*||≤Z_*:=C(T⁴R₀+T³ exp(−7T/8)).

At fixed T the strip changes continuously after identifying s/S. Its weights have locally equivalent norms there. The core, embedded pressure and exterior data pass to limits by compactness from exponent 1/2 to 1/4, strong L¹ continuity of dilation at positive scale and v139 bounds. For varying J subtract the prescribed affine twist on the cover before taking limits; the limiting period is −8J. Uniqueness for the limiting exterior and both contractions identify the limit. The improved radii above absorb the fixed embedding constants. This gives continuity on the closed product, without a derivative in α or a uniform modulus as T grows.

## Uniform two-dimensional degree

14:46:50 UTC idea: control the entire first row, not just its faces. Write L_h=log X, Λ=μ+L_h/2, c=4J/π, t=1−log r=T−σ. On the projected branch define

    R₁=T mean(L_h,i,σ−L_h,o,σ),
    R₂=Φ_o(r_f)+E_o(R₀,r_f)−mean Λ_i,σ,

with Φ=mean rΛ_r and E=(8π)⁻¹∫(|∇L_h|²+|∇Y|²/X²) dx dz. Evaluate the exterior quadrature only at a fixed small r_f with |DF|≥1/2, not through the possible saddle. Thus both rows are continuous before their zeros are imposed.

For ℓ=mean L_h,o−log c the v122 angular energy estimate applies with a terminal lift of size exp(7T/8)||ξ_*||≤C. The mean-free differentiated fields have order exp(−7t/8) on fixed windows after normalization by ct in the twist component. The affine twist slope is −c, the mean periodic twist vanishes by reflection and the cylinder drift is O(exp(−t)+T^-4). Averaging therefore gives ℓ''+exp(−2ℓ)=O(exp(−t/2)+T^-4/t), exp ℓ comparable to t. Compare with m=log[T s_q(t/T)] uniformly in q: (s_q')²−q s_q²=1, so m solves the exact equation. At T the difference is log(sinh Z/Z)=O_I(T^-2), Z=p(S)bT; at a fixed large t₀ it is bounded. The difference equation is w''−Vw=f with a/t²≤V≤A/t² uniformly. Choose 0<β₀≤1/2 with β₀(β₀+1)<a. A multiple of t^−β₀ dominates the endpoints and forcing under −∂t²+V. On [T/2,T] this gives w''=O(T^(-2−β₀)), hence T|w'(T)|≤C T^−β₀ by the mean value theorem. The inner slope is B/F_o−p coth Z+O(Z_*), giving

    R₁=(s_q'(1)−1)/s_q(1)+O_I(T^−β₀+T Z_*).

The leading term is q times ∫₀¹s_q(u)du/s_q(1), a continuous strictly positive multiplier even at q=0. At the two faces its values are −k tan(k/2), +k tanh(k/2); their magnitudes exceed .06 since tan x≥x and tanh x≥x−x³/3 for x≥0.

For R₂, on compact off-ring patches the finite weights converge smoothly to x, and every sequence with J→J₀ has limiting map P_{J₀} by the common comparison and uniqueness of v132. Indeed the bounded discrepancy at the puncture is removed by the Newton ring barrier divided by the inner cutoff depth, not by asserting convergence of seam data there. Thus the fixed circle flux and every fixed subannulus energy converge. Both remaining energy tails from t=L to the seam or infinity cost ≤C_I/L by the v139 normalized gradient. This proves uniform convergence by subsequences on the product. The auxiliary sign is Φ_P+E_P=−α_* because r∂r=−∂t and ΔΛ=−energy density/4. The interior derivative is

    −1+Cν²/(BF_o)−Cν/F_o+(B/F_o−p coth Z)/2+O(Z_*)
    =−1+(B−Cν)²/(BF_o)−p/(exp(2Z)−1)+O(Z_*)=−α+O_I(T^-1+Z_*).

In the quadrature the seed denominator has order ε², but the numerator changes by O(ε² Z_*) since the area perturbation has factor ε² and the lapse and normalized shift derivatives are O(ε). Therefore R₂=α−α_*(J)+o_I(1) uniformly.

Take T large enough that the first error is <.03 and the second <δ/2. The straight homotopy of these **residuals** to (q,α−α_*(J)) has no boundary zero by the corresponding face signs. For each J the degree is +1, hence one interior simultaneous zero exists at least. Every zero has |α−α_*|<δ/2 and |q|≤C_I(T^−β₀+T Z_*). These are roots on the same projected branch, not two separately varied parameter choices. No path of exact roots is required for a sequence. Degree does not imply uniqueness or a continuous selection.

## What vanishes at that very point

The disk mixed constraint and mean current recovery of v125 give the first seam: the missing shift slope is a constant times the positive mean of F exp(−2d_y), so zero current jump kills it. At R₀ the area jets already agree. Height trace, normalized twist primitive and period fix L_h and Y_θ; the projected normal and R₁ fix L_h,σ and Y_σ (the latter odd). The dual relations Y_θ=(X²/F)ω_σ, Y_σ=−(X²/F)ω_θ then fix both shift derivatives. The remaining constant Ω aligns the shift and does not alter the seed labels used in the source.

Only now interpret R₂ as a residue. By the image expansion DF=Q/(ζ−1)+O(1+Q+Q exp(−S)/R₀) on the inner boundary, Q comparable to T^-4. The clockwise inner winding is +1; the positive real axis-normal derivative and far semicircle near 1 contribute zero jointly. Hence there is exactly one simple critical point, on the reflection line. The v125 exterior Λ differential minus a smooth local Poisson differential is holomorphic with at most a simple pole, real residue by reflection. The common Killing jets and nonzero DF on the seam identify its inner flux. The divergence theorem with the small circle removed gives residue Φ_o+E_o−mean Λ_i,σ=R₂. Its vanishing removes the pole. Reflection kills the remaining annular period. One additive meridian constant matches the values, while the undivided constraint gives both derivatives. The compensating density factor of v140 preserves the source and the vacuum band excludes a transport layer. No additional scalar condition is spent on a gauge constant.

**Scope.** This supplies simultaneous finite boundary matching under the cited auxiliary, exterior and reconstruction lemmas. The only apparent loss in the updated local-to-normal interface was the raw off-equation T^-3 bound; the on-equation subtraction above removes it. For unbounded J there is not a single demonstrated nondegenerate box: use I_j=[j²,(j+1)²], choose a separate finite T_j above all its thresholds and above T_{j−1}+1, then select a zero at J=j². This does not establish a continuous unbounded family. The next independent global input is smooth axis and differentiated AF control after exhaustion, needed for the exterior normalization and global member claims. No Grade A or review claim.

---

# Appendix 152 · PC2453-interface-v152.md

# dependency order for the physical normal return

15:04:58 UTC. This is an interface lemma, not another proof of the seed, disk inverse, Dirichlet continuation or angular energy estimates. The references below are to parts of drafts, not to whole files in version order.

## One domain for both contractions

First use only the prescribed-weight existence and exhaustion parts of v151 and the comparison part of v139 with F=x. Apply the two sign arguments of v150, **not** its final finite transfer. For compact I⊂[1,∞) take δ=min(l_I,u_I,1/2)/2 and

    p=(J,q,α)∈I×[−(.35)²,(.35)²]×[δ,1−δ],  b=s_q(1)

as in v144. Thus b ranges from sin(.35)/.35 to sinh(.35)/.35. Fix T on a common box tail, ε=T^-2, R₀=exp(1−T), E=exp(−T/2), S=(1/(1−α)−F_e)/B_seed≥s₀T⁴, W=exp(−3S/4)≤W₀=exp(−3s₀T⁴/4). In particular α and the embedding are fixed during any trace difference. No finite cone sign enters this choice.

Use β=1/2 throughout (v151 gives continuity at this exponent). Let X_j be the sum-norm pair of mean-free even and odd C^{j,β} functions on the circle. The input ξ∈X₆ is exactly (Πlog X, periodic twist divided by X_b); the affine twist is −(4J/π)(θ−π), and the mean log height is log X_b. Both normal outputs are in X₅, in increasing σ=log(r/R₀), with second component divided by the **same** X_b. Thus the outer normal is minus the t derivative, not the outward normal of the exterior domain. The inverse norm B_* of (2|Dθ|)⁻¹:X₅→X₆ is fixed. No mean is inverted.

## Core → source → exterior

1. v143 through the entrance slopes supplies the exact seed for v142. Its reduced disk orders (6,6,6,5), strip order 6 and weights W⁻¹ and exp(3(S−s)/4) are the v141 domain, with the three log scales appended. Internal rows are multiplied by T²; the unweighted physical exit uses full even area, log period, mean height and X₆. v142 therefore gives the uncorrected inverse L⁻¹ at K T⁴ and its restriction L⁻¹P at K T³ for the injection P of X₆ alone.
2. Use the v143 Hessian and v141 raw image iteration, **before** any physical measure is known. For r_*=1/(4KH₀T¹²) require

       K C₁(TW₀+T^-3+exp(−s₀T⁴))+1/(4T⁶) ≤ 1/4,
       K(T⁴ C₀ R₀+2T³ E)<r_*/4.

   This gives the unique core z(p,ξ) for ||ξ||≤2E and Lip_ξ z≤(4K/3)T³. The general area load remains O(R₀). Denote the full-graph bound by Z_T=C_I(T⁴R₀+2T³E).
3. Only on these internal zeros apply v141's terminal-to-entrance identity and v140's shell and pressure construction. This replaces the historical reference to v136 in v140. The charge is comparable to T^-4, support ≤R₀ exp(−S), TV trace Lipschitz coefficient η≤C_I T^-1 W₀. Neither the meridian constant nor Ω is a free source input. Require exp(−s₀T⁴)≤min(1/2,R₀), the v139 smallness bounds on Q,QT,QT² and ηT²≤1. The stronger radius, not just half-radius support, gives the angular forcing in v122.
4. At each ||ξ||≤E use the prescribed-weight part of v151 again, now with this actual F, retaining the finite seam. Use v139's scaled neck windows. v138's fixed-p estimate then uses η, not the TV derivative of a moving α embedding. The latter is not small and is not needed for contraction.

## Pre-root off-neck input

15:05:08 UTC. v122's distance comparison also uses |dU|≤C_I/x away from the neck. The far-shell case is already in v96. To make the intermediate and compact polar range uniform over **all trials before matching**, fix the neck boundary r=r_f<1/4 and take r≥r_f. Since x≤1+r, choose 2κ<min(1/2,r_f/[2(1+r_f)]). The doubled meridian disk of radius 2κx then has x' comparable to x and r'≥r/2, independent of T once R₀<r_f/4. On bounded s the reference is smooth on the compact transition off-axis, and exactly height x'² with constant twist on each sufficiently small polar patch. After subtracting the central reference twist and dividing both target coordinates by x², its height and reciprocal and its twist oscillation are uniformly bounded. The same follows for U by v139 distance comparison. The divided kernel bounds give uniform scaled drift and first derivative. The local energy/Bochner estimate of v151 therefore gives the required C_I/x after undoing the scaling. This uses neither the post-root v145 regular axis nor a normal bound at the artificial cut. Multiplication by C_I η||Δξ||/R³ gives the precise off-neck forcing of v122. No further independent exterior estimate was identified at this interface.

## Join the two returns, then take the scalar rows

15:05:19 UTC. Use only the seed shear and physical normal derivatives from v138. Its exponentially small **corrected** linear perturbation cannot be assigned to the raw v141 extension. The bridge already exists in v144: subtract the exact monopole identities at the two solved endpoints, so the correction costs C_I ε²(TW+exp(−S))||Δz|| rather than the raw bound containing Tε⁴. This is why no order-one T^-3·T³ loss remains. With Kθ=|Dθ| the resulting estimates on X₆→X₅ are

    Lip(N_i−Kθ) ≤ C_I[T^-1+T⁴W₀+(T⁹+T⁴)Z_T],
    Lip(N_o+Kθ) ≤ C_I/T,
    ||(N_i−N_o)(0)|| ≤ C_I[T⁴R₀+exp(−7T/8)].

Take a common majorant C_I and require B_* C_I[2/T+T⁴W₀+(T⁹+T⁴)Z_T]≤1/4 and B_* C_I[T⁴R₀+exp(−7T/8)]≤E/4. These are tail conditions since Z_T=O_I(T³E). No core inverse multiplies the outer error again. The trace iteration maps the E ball into its half ball and has a unique fixed point there with ||ξ_*||≤C_I exp(−7T/8). Thus the right lift in v144 is bounded; the unrefined bound E would not suffice.

Use v151's frozen-trace continuity **now**, not to infer the contraction. It gives the continuous projected branch and both scalar rows. Finally apply only the last part of v150: fix a tail depth with energy error <δ/8, increase T for fixed-annulus error <δ/8 and interior error <δ/4, and require first-row error <.03. The opposite faces hold simultaneously. No choice of a scalar zero is used in any preceding threshold. This orders the apparent v150/v151 and v138/v140 references without a cycle.

**Scope.** The local graph and normal return are not outstanding independent assumptions once the indicated manuscript lemmas are used. The only additional estimate supplied here is the explicit pre-root compact off-neck patch bound. This is a composition result, not independent validation of every cited lemma, the entire physical construction, current literature or trajectory eligibility. No review request.

---

# Appendix 145 · PC2453-axis-end-v145.md

# connected axis and the two asymptotic monopoles

14:48:52 UTC. Fix any one of the v144 finite simultaneous zeros, not a continuous selection. The proof starts with the exhausted off-axis solution, not a sequence of extended artificial Dirichlet traces. Write s²=x²+z², x the cylindrical radius, F=xB, X=x²exp u, ν=log B−u/2, A=exp(2u)/B, W=x³A. Use the physical 2π angle. In all differentiated orders below O_k(s^−p) means j derivatives cost O(s^(−p−j)) for 0≤j≤k, for each fixed k.

## What is needed before imposing an axis or AF condition

* The filled off-axis equations and both regular joins, with reflection, no additional boundary and no quadrature residue (v125,144). The vacuum exterior in the meridian half-plane has one removed disk strictly away from x=0. Its dual form dω=−F *dY/X² is closed. Reflection reverses the generator and preserves this form, so its period is zero. The same argument applies to the real H=μ+ν quadrature after the saddle has been removed. Constants are still free.
* The image potential (v140) has B positive, smooth even locally around the whole axis and B−1=O_k(s^-2). This follows by odd reflection of F and dividing the separated log kernel by x. The actual support lies away from the axis. No bound on derivatives of a receding artificial cap is used.
* The v139 reference distance is bounded on compact axis neighborhoods and ≤C_I/s at the end. The reference there has X=x², with twist constant near each pole and bounded variation away from the poles. Translation on the common lift is −8J. In particular u is bounded locally and O(1/s) at infinity. The hyperbolic distance formula gives |Y−Y_axis|≤C x² locally and ≤C_I x²/s in the far polar sectors. Values on different lifts must not be subtracted as if Y were globally real. These hypotheses do not include axial smoothness, a mass expansion or a prescribed normal derivative.

## Remove the axis before using exterior elliptic estimates

In the vacuum use the two equations

    div₅(A∇ω)=0,        div₃(B∇ν)=x² A |∇ω|²/2.

They follow from div₂(W∇ω)=0 and 2 div₂(F∇ν)=W|∇ω|². The subscripts lift x to four and two transverse dimensions respectively. Using ν avoids an apparent borderline B_x/x source. Begin only at x>0.

On enlarged shells s comparable to S≫1 use a disk of radius κx around each meridian point, small enough that its double stays off-axis. Subtract a constant from Y and divide X,Y by the central x². The normalized image has bounded diameter and the normalized twist oscillation is ≤C_I/S: use the constant reference near poles and x comparable to S elsewhere. The scaled drift is uniformly smooth. The squared-distance energy test and Bochner interior bound of v139 give a bounded scaled gradient; scalar interior estimates for div₂(F X^−2∇Y)=0 applied to the oscillation then give |∇Y|≤C_I x/S. Consequently |∇ω|≤C_I/(S x²). At the equator this is integrable along the outward ray, fixing ω(∞)=0. Integration along a semicircle at fixed s gives |S²ω|≤C_I/ρ, ρ=x/S, since the angular integral of csc² grows like 1/ρ. On a compact axis patch the same reasoning applies with S=1; start integration on a fixed off-axis segment with finite ω. This covers the origin as well.

Put w=S²ω in scaled coordinates. The coefficient A is bounded above and below on each enlarged patch by the value bounds. In five dimensions w is locally L². Cut off the axis at ρ=δ and use Caccioppoli also with a fixed outer cutoff. The extra cost from |w|² is ≤Cδ^−2∫_δ^{2δ}ρ dρ=O(1), not o(1). This suffices for finite Dirichlet energy by exhaustion. The L² norm of the cutoff gradient itself is O(δ); thus the distributional gradient has no surface part and the weak equation extends by Cauchy–Schwarz. Interior Hölder estimates give a bounded C^γ norm of w on smaller patches. On disks of radius comparable to ρ the scaled coefficient derivatives in disk units are bounded by the off-axis map estimates. Applying interior gradient estimates to w minus a local constant yields |∇'w|≤Cρ^(γ−1), where prime means shell scaling.

The scaled ν equation now has source S^−2 ρ² A|∇'w|²/2 bounded by C S^−2. Solve the local zero-boundary Poisson problem for div₃(B∇') with this extended bounded source in a ball. The difference is bounded and homogeneous off the axis. A logarithmic cutoff from δ² to δ has squared gradient integral O(1/|log δ|) in three dimensions. Caccioppoli followed by weak testing therefore removes the axis. Interior W²,p for p>3 gives ||ν||_{C^{1,γ'}}≤C/S for some γ'>0. For compact patches use the same proof with unit scale.

The radial derivative vanishes at zero. Lifting ν from two to four transverse variables preserves this C^{1,γ'} estimate: the change in radial unit vector for separation d<ρ/2 is O(d/ρ), multiplied by O(ρ^γ'); for larger separation use the vanishing directly. Thus A has C^{1,γ'} coefficients in five dimensions and w has C^{2,γ'} estimates. Restrict to a three-dimensional section for the ν equation; higher lifts follow by subtracting the even Taylor polynomial at the axis and using the same two-distance split for the differentiated remainder. Iterating on nested patches gives smooth even ν,ω and, on the end, ν=O_k(s^-1), ω=O_k(s^-2). In particular dY=W *dω gives Y−Y_axis=O(x⁴) locally on a polar lift. This is a consequence, not the assumed reference estimate.

## Determine the end without an assumed AF monopole

14:49:04–14:49:16 UTC. Since |∇log A|≤C/s², the five-dimensional supersolution h=s^−3−K s^−4 has Δ₅h=−4K s^−6 and drift at most C(3+4K/s)s^−6. Choose K>2(C+1) and s≥4K. Dominate ±ω on the inner sphere by a multiple of h and use the vanishing limit at infinity. Thus ω=O_k(s^-3) by comparison and scaled regularity. Now off a fixed ball,

    Δ₃ν=x² A|∇ω|²/(2B)−∇log B·∇ν=O_k(s^-5),
    Δ₅ω=−∇log A·∇ω=O_k(s^-6).

Cut each field off radially inside the vacuum end, extending by zero. Its Newton potential for the resulting full-space Laplacian equals the cutoff field by decay and Liouville. In dimension three the source has finite first absolute moment, giving ν=−m/s+O_k(s^-2). In dimension five the first absolute moment need not converge. Instead on |y|≤s/2 the vector first moment is exactly zero by transverse rotations and equatorial reflection of the cutoff solution. The quadratic Taylor remainder of the kernel costs C s^−5 times a truncated second absolute moment O(s), hence O(s^-4). On |y|>s/2 the omitted monopole is O(s^-4); integrate the singular kernel on |y−p|≤s/2 against O(s^-6) and elsewhere use the tail mass O(1/s). Thus ω=a/s³+O_k(s^-4). For both expansions apply scaled interior estimates to the remainder after subtracting the harmonic leading term. This argument does not presume an expansion at an artificial end.

On an outer semicircle oriented from south to north, with outward radial normal, ∫W∂sω dl=−8J by the seam period and divergence; the axial boundary contribution vanishes since W=O(x³) and ω is smooth. The asymptotic integral is −3a∫₀^π sin³θ dθ=−4a. Therefore a=2J. The pole-to-pole twist change on this outer lift does not imply different conical constants or different time gauges on the axis.

## Elementary flatness on every segment and Cartesian decay

Use D=∂x−i∂z. In the vacuum

    DH=(D²F+2F(Dν)²−W(Dω)²/2)/(2DF).

On x=0, DF=B>0, D²F=−2iB_z and DH=−iB_z/B. The quotient is smooth with odd real and even imaginary parts in x. Thus H extends evenly and H−log B is constant along each axis interval. In fact the entire line is connected: neither the torus nor either join meets x=0, the equatorial point z=0 has the same vacuum neighborhood as its neighbors, and a cut of the twist lift is not an axis boundary. Hence the north, central and south patches have one constant. At infinity D²F=O_k(s^-3), DF=1+O_k(s^-2), F|Dν|²=O_k(s^-3), W|Dω|²=O_k(s^-5). Consequently H has a single limit by radial integration and O(s^-2) angular oscillation. Set it to zero, obtaining H=O_k(s^-2). Since B→1 the axial constant vanishes on both ends and everywhere between. The interior constant and density rescaling in v140 match this choice without changing the area source.

In particular 2μ−u=2(H−log B) vanishes to second order at x=0. For Cartesian transverse coordinates X₁,X₂, x²dφ=X₁dX₂−X₂dX₁ and x dx=X₁dX₁+X₂dX₂. The only potentially singular spatial term is (exp(2μ)−exp u)dx²; division by x² is smooth even by Taylor's formula. This proves smoothness and circumference/proper-radius limit 2π with the prescribed angle. On rescaled shells the same division costs two spare derivatives available above. The metric has

    g_tt=−1+2m/s+O_k(s^-2),  g_ij=(1+2m/s)δ_ij+O_k(s^-2),
    g_ti dX_i=−(2J/s³)(X₁dX₂−X₂dX₁)+O_k(s^-3) in Cartesian components.

The spatial slice has one Euclidean end. The ADM surface integral gives m; integration of the filled lapse equation gives 2m=∫[W|∇ω|²/2+4πF exp(2μ)(e+P+tφ)]dx dz>0 using the nonempty matter disk, with zero axis and join contributions. Positive constant mass normalization preserves axial smoothness and the AF orders.

**Remaining input boundary.** This implication uses the physical vacuum block equations, the common-lift comparison after exhaustion, the even separated image weight, reflection and the actual zero-residue joins. No smoothness of an axis of truncated solutions or continuous selection of roots was used. The bounds are per member (or on a fixed box with common input constants). They do not imply a box-independent |m−√J| bound or a uniform target comparison to Kerr on s≥8. The next separate exterior input is the same-weight energy and distance comparison of v127, including its inner boundary terms and pole gauges. The tensor comparison of v128 requires that extra uniform estimate. No review request.

---

# Appendix 149 · PC2453-escape-v149.md

# a timelike path from every event to the future null end

14:57:41 UTC. Fix one finite member. No comparison with Kerr, uniform travel time, or limiting horizon enters. The black-hole region meant here is the complement of the causal past of the AF future null end. In fact the construction gives a timelike path to that boundary in a conformal completion.

## Inputs checked before drawing a path

Use the filled product with real t, spatial Cartesian coordinates (y₁,y₂,z), x=|y| and the physical rotation η=−y₂∂₁+y₁∂₂ of period 2π. The metric is

    g=−N²dt²+exp(2μ)(dx²+dz²)+X(dφ−ωdt)².

In the disk and strip the covering lapse and orbit radius are positive. The v140 strict inequality 1+kρj>|kρy_seed| gives X>0 after the physical change of generators. The positive determinant factor gives F>0, hence N=F/√X>0. In the exterior, B=F/x>0 and X>0 are the image and target conditions. The zero of DF is not a zero of F; the removable residue of v144,148 ensures finite smooth μ there. The two regular joins have matching physical fields in a single chart, with one additive rotation and one conformal constant already fixed. In particular the inner region is not an excised boundary. At the axis v145 gives u=log(X/x²), ν=log B−u/2, μ,ω smooth even, exp(2μ)−exp u divisible by x², and positive N=exp ν. This includes the origin. The rotation vector itself vanishes there. These properties give a smooth Riemannian spatial metric h and the exact Cartesian identity

    g((1,v),(1,v))=−N²+|v−ωη|_h².

The unit normal is (∂t+ωη)/N, so positive dt is future for causal vectors, also in an ergoregion. No requirement that ∂t be timelike is used. At infinity use only the differentiated individual estimates ν=−m/s+O(s^-2), μ=m/s+O(s^-2), u=2m/s+O(s^-2), ω=O(s^-3), s²=x²+z². These imply a complete spatial metric and bounded N and |ωη|_h. Causal speed in t is bounded by their sum. A finite terminal t on an inextendible causal curve would give a spatial limit by completeness and a local continuation, so these slices are Cauchy.

## A compact timelike leg, including the axis

14:57:54 UTC. From any p=(t₀,Y₀) choose a large S beyond the matter and both joins. Choose the straight Euclidean segment c:[0,1]→ℝ³ from Y₀ to the north-axis point (0,0,S). Set n₀=min_c N>0 and V=max |c'|_h<∞. Choose a finite duration D>2V/n₀, D>0. For t₀≤t≤t₀+D define

    u₀=(t−t₀)/D,   ψ(t)=∫_{t₀}^t ω(c((v−t₀)/D))dv,
    Y(t)=Rot_{ψ(t)} c(u₀).

Stationarity and axial symmetry imply Y'−ω(Y)η(Y)=Rot_{ψ*} c'/D, of norm ≤V/D. Thus the squared speed is ≤−3n₀²/4. This formula is regular for an axial start, an axial segment and an axial endpoint, and permits arbitrary crossings of matter, the joins or the former critical point. It uses the compact path minimum, not a minimum taken over a family of members. The endpoint is exactly the chosen pole, regardless of the angle swept out.

## Identifying the future null end with only the v145 orders

14:58:06 UTC. A curve with s→∞ alone might run to timelike infinity. To check its endpoint, write x=s sin θ,z=s cos θ, A=exp(μ−ν), ρ=1/s. Define on the end

    P=s+2m log s−∫_s^∞(A(v,θ)−1−2m/v)dv,
    Q=−∫_s^∞ ω(v,θ)A(v,θ)dv,   U=t−P,   Φ=φ−Q.

Thus P_s=A, Q_s=ωA, d_S P=O(ρ), d_S Q=O(ρ²) in sphere derivatives. The angle change is a latitude-dependent smooth rotation including at the poles. In these coordinates

    ρ²g = 2N²A(dU+d_S P)dρ − ρ²N²(dU+d_S P)²
           + exp(2μ)dθ² + sin²θ exp(u)[dΦ−ωdU+d_S Q−ω d_S P]².

All estimates here allow fixed angular derivatives and one ρ derivative costing one power. The sphere block is smooth in polar charts: sin²θ dΦ is regular, and the coefficient difference exp(2μ)−exp u vanishes quadratically at both poles, with the same scaled estimates by even division. Write the angular block as γ and the radial-angular coefficient as β=N²A d_S P. Then γ=(1+2mρ)γ_round+O(ρ²), β=O(ρ), ∂ρβ=O(1). The U-angular coefficient is O(ρ³), the Uρ coefficient N²A=1+O(ρ²), and the UU coefficient is −ρ²+O(ρ³). Merely β=O(ρ) does not prove C¹ extension of that coefficient.

To avoid assuming a second asymptotic coefficient for A, change angular variables by the sphere flow Θ(ρ,y) solving ∂ρΘ=−γ⁻¹β at Θ, Θ(0,y)=y, keeping U and ρ fixed. The vector field is O(ρ) with angular derivatives, continuous at zero and with bounded interior ρ derivative. Thus Θ−id=O(ρ²), ∂ρΘ=O(ρ) with angular derivatives, by the integral equation and its angular derivatives. It fixes the poles by axial symmetry. The radial-angular coefficient now vanishes identically; the new radial square is −|β|²_γ=O(ρ²) with derivative O(ρ). The Uρ correction is O(ρ⁴) with derivative O(ρ³). The remaining angular pullbacks have continuous first derivatives by the flow estimates. Hence the conformal metric extends C¹ and nondegenerately with boundary value

    2 dU dρ + γ_round.

In particular dρ≠0 and is null there, and the generators run along ∂U for all real U. This outgoing boundary is the AF future null end, with t=s+2m log s+O(1) at finite U. No claim of a smooth completion at spatial infinity is needed.

## Escape rather than merely unbounded radius

From the pole reached at time t₁=t₀+D, remain on the north axis for s≥S and set, for any c₁>0,

    t(s)=t₁+P(s,0)−P(S,0)+c₁(1/S−1/s).

Since η=0 the physical squared speed in parameter s is −N² c₁ s^−2(2A+c₁ s^−2)<0, and dt/ds>0. In the completion U=U_∞−c₁ρ with finite U_∞=t₁−P(S,0)+c₁/S. The tangent in increasing −ρ is transverse and has limiting conformal norm −2c₁. The pole is fixed by the angular flow. Thus the endpoint lies on future null infinity, not at i⁺. The joint is piecewise future timelike, allowed for chronological reachability; a local rounding within the open timelike cone is also possible. Setting c₁=0 instead gives an outgoing null tail on the axis, a totally geodesic fixed set of the rotations, with affine length ∫_S^∞ N exp(μ) ds for unit Killing energy, divergent.

Every event therefore belongs to I⁻(scri⁺) in this completion. The black-hole region and its event horizon in the physical spacetime are empty. This does not exclude ergoregions, trapped individual geodesics or arbitrarily long delays across the sequence. The proof is conditional only on the stated filled-product, positivity, regularity and AF inputs for each member, not their simultaneous construction. No review request.

---

# Appendix 146 · PC2453-direct-kerr-v146.md

# direct comparison with a Kerr-ended reference

14:51:04 UTC. Independent route to the v127 estimate. No reduced energy minimization, no boundary variation at a polar cap, no estimate of the full Kerr energy. Take any actual exhausted finite member from v144–145, J=h²≥1, in unit-center coordinates. Write s²=x²+z², R²=1+s², r exp(iθ)=x−1+iz, t=1−log r, a=exp(1−T). The comparison domain is x>0,r>a. Use the same sign dY=(X²/F)*dω with *dx=dz. Distance means hyperbolic distance in (X,Y), metric (dX²+dY²)/X².

## Constants allowed to enter

Let I be any compact positive box in J≥1, δ its v144 margin. The threshold for a member, including the scalar crossing, may depend arbitrarily on I and δ. For this comparison use only:

1. F=xB from the image logarithms, charge variation Q≤6c₀²T^-4, displacement ≤a exp(−S), S≥s₀(I,δ)T⁴≥log 2. On the neck |B−1|≤CQt, |∇log B|≤CQ/r; off a fixed neck |∂^j(B−1)|≤C_j Q/R^(2+j) through order two and |B_x|/x≤C Q/R⁴. The constants come from the separated series and divided reflected kernel of v139 with displacement ratio at most 1/2. Evenness gives the last bound for x≤R/2 by integration from the axis at comparable radii; for x≥R/2 use the first derivative. Take CQT≤1/2 and Q≤1. No box constant remains in these bounds.
2. The seam has c=4h²/π, X=X_b exp ξ₁, Y=−c(θ−π)+X_b ξ₂, |ξ_i|≤exp(−T/2). With p=(2Cν−B_seed)/F_o the seed v143 gives p≤C_seed T^-2 since F_o≥1. Thus Z=pbT≤1 on a fixed tail, and X_b/(cT)=b sinh Z/Z lies between sin(.35)/.35 and [sinh(.35)/.35]sinh(1). No lower bound for pT depending on δ is needed.
3. The map U solves the harmonic-map equations with drift ∇log F. Use the v145 regular axis, AF clock, common lifted pole values and twist translation −8J. Axis bounds and convergence to infinity in this item need only hold individually; we will not use their constants to set the comparison multiplier.

## Uniform comparator without a large logarithmic transition

14:51:17 UTC. Normalize **both** maps by the target isometry (X,Y)↦(X/h²,Y/h²). Denote normalized height logarithm by L. Inside s≤2 use the v139 reference in these normalized coordinates with J=1: height (4/π)t and twist −(4/π)(θ−π) deep near the ring. Away from a fixed band around it take height x² and twist −8∫_π^θ ψ with ψ an even periodic unit-integral bump about the outward ray supported in |θ|<π/4 modulo 2π. Interpolate log heights and lifted twist on a fixed annulus off-axis. In original coordinates the background height here is **h²x²**, not x². A transition from unscaled x² to Kerr at fixed s would introduce log h.

For s≥4 take normalized extremal Kerr. Set μ=z/s, l=1−μ², v=s/(s+h), w=h/(s+h), D=(1+w²)²−w²v²l, G=1+w²μ². Then

    X_K=(s+h)² l D/G,    ω_K=2w²/[(s+h)D],
    Y_K/h²=4+2(μ³−3μ)−2w² μ l²/G.

14:51:33–14:51:46 UTC. With A=(s+h)^4 D and Σ=(s+h)²G, differentiation gives Y_s=−A²l² ω_μ/(s²Σ²), Y_μ=A²l ω_s/Σ², verifying the dual convention. North has normalized value 0 and south 8 on the lift passing through the outward equator. For the bump primitive use the branch with θ decreasing through 0 toward negative angles on that path. On the separate axis-side lift both values are zero; a deck translation is not a new axis constant.

On 2≤s≤4 join the two normalized references by a fixed smooth radial cutoff in L,Y on the outer lift. Here 1≤D≤4, 1≤G≤2, and X_K/(h²x²)=(1/s+1/h)²D/G has bounded derivatives and bounded reciprocal independently of h. At either pole the normalized Kerr twist minus its pole constant is x⁴ times a uniformly smooth even function by the explicit formula. The bump is constant in a fixed polar neighborhood. Thus the interpolant has L=2log x+u with u uniformly smooth even, Y=Y_pole+x⁴g with g uniformly smooth even there. The lift agrees on overlaps by the same deck action. Write C for the resulting comparison map.

## Tension and barrier

Put L_F=Δ₃+∇log B·∇ on axisymmetric functions. In the orthonormal target frame the tension components are L_F L+exp(−2L)|∇Y|² and exp(−L)(L_F Y−2∇L·∇Y). The seam distance to C is bounded by an absolute constant by item 2, not necessarily small. In the cusp the two flat cylinder tension terms cancel, leaving

    r² |τ_F(C)|≤C₁(r+Q)/t.

Elsewhere through s=4 the tension is bounded absolutely: in particular L_F(2log x)=2B_x/(xB), and the polar twist has first and second derivatives O(x³), O(x²), canceling the singular target weights. The fixed transition near the ring stays away from the axis.

At s≥4 Kerr is harmonic for x, not for F. The defect is dK_h(∇log B). In L_K separate 2log x; the remaining gradient is bounded by C/s since |∇μ|≤1/s, |∇w|≤1/s and D,G are bounded away from zero. The singular term contributes only 2B_x/(xB). For the twist the explicit formula gives |∇(Y_K/h²)|≤C l/s, while X_K/h²≥l/2. Hence

    |τ_F(C)| ≤ C₂ Q/s⁴   (s≥4),

uniformly including both polar limits. This avoids estimating the full target gradient by C/x against the full drift. Altogether off the deep cusp the bound is C₃/R⁴, independent of h and δ.

Use f=arctan(s)/s, f(0)=1 and H=A₀ f−χ(t)(√r+Q t²), with χ supported deep in the cusp and one beyond a fixed t₀. Exactly −Δ₃ f=2/R⁴. Away from the cutoff the extra drift is ≤CQ/R⁵. Deep inside,

    r² L_F √r=(1/4−(∂t log F)/2)√r,    r² L_F t²=2+2t∂t log F.

Choose t₀ by |∂t log F|≤C(r+Q), then Q and QT small for lower bounds √r/8 and 1. Fix A₀ large to absorb transition errors and give H≥A₀f/2 using QT²≤1. Enlarge the tail so C A₀ Q≤1/16, absorbing the adverse drift C A₀ Q r on the radial term. Then −r²L_F H≥√r/16+Q deep and −L_F H≥c₁/R⁴ elsewhere. All choices use geometry and the preceding numerical bounds only. In particular if the charge estimate were Q≤C_I T^-4 instead, imposing C_I/T² and C_I/T³ sufficiently small on each box would still suffice.

By convexity L_F dist(U,C)≥−|τ_F(C)| using smooth distance regularization. A fixed multiplier M₀ of H dominates the source and seam discrepancy because f has a positive lower bound there. The regularized distance is single-valued and bounded near the axis on each finite truncated region by common polar gauges and v145. For a direct axis removal, at fixed outer radius N add η log(4N/F) to the barrier. It is nonnegative and L_F-harmonic by Δ₂F=0 and blows up on the cut x↓0. Remove the cut, then η↓0 at fixed N. On s=N add the individual supremum distance there. It tends to zero as N→∞: log-height difference is O_pair(1/N); integrating |∇Y|≤C_pair x³/N⁴ from the nearer pole bounds the twist mismatch by C_pair sin⁴ϑ, divided by heights comparable to N²sin²ϑ. No common N is required. Consequently for every eligible member

    sup_{s≥4} s dist(U,K_h) ≤ A_*:=π M₀ A₀/2,     |m−h|≤A_*/2.

The second inequality follows from log(X/X_K)=2(m−h)/s+O_pair(s^-2) on the equator, taking the limit for that member only. The proof has no term proportional to h, log h or δ^−1 in A_*.

## Which uniformity is necessary

Choose J_j=j² in I_j=[j²,(j+1)²]. Include the separation threshold T_j≥(log 2/s₀(I_j,δ_j))^(1/4) and the preceding smallness tests after all v144 thresholds. No continuous root or common T is needed. With a_j=M/m_j the physical Kerr comparator has mass a_j j and the distance on physical radius s≥4a_j is ≤A_* a_j/s. Thus m_j/j→1, the spin ratio tends to one, and the distance vanishes uniformly on fixed exterior shells. For these implications alone a bound A_j=o(j) would suffice. A bare O_{I_j}(1) with uncontrolled growth after taking T_j large would not suffice. At the particular moving radius x=(1/m_j)^(1/3) in mass units one needs A_j=o(m_j^(2/3)) for this height test; the absolute bound provides it. With only o(j) one could instead choose x_j=√((1+A_j)/m_j), so x_j→0, x_j m_j→∞ and A_j/(m_j x_j)→0.

The comparison is conditional on the actual finite members, their exterior equations and individual axis/AF estimates. It supplies the uniform target input, not Cartesian smooth convergence by itself: that requires the v128 polar derivative lift and AF anchoring of the shift. No submission or independent literature/trajectory clearance.

---

# Appendix 147 · PC2453-polar-lift-v147.md

# axis-crossing estimates after the direct Kerr comparison

14:53:39 UTC. Use any sequence of the finite members of v144–145 to which v146 applies. Work in units of the prescribed mass, a=1/m, q=√J/m. Then |q−1|≤A_* a/2 and eventually q∈[1/2,2]. Scale lengths by a, X,Y by a², F by a, ω by 1/a. Compare to extremal Kerr of mass q, positive spin q², in the same asymptotically nonrotating frame and radial coordinate s=r_BL−q. Write δ for member minus this Kerr. On each 0<d≤s≤D<∞ we prove a C_k a tensor error, not a bound at s=0. Use nested larger shells inside s>0 for interior estimates. Constants may depend on d,D,k but not on the box or root.

## Value data and the missing constant

For s≥4a, v146 gives target distance ≤A_* a/s. Independently the divided even image kernel, with unscaled charge ≤1 and sources near (1,0), gives |∂^j(B−1)|≤C_j a²/s^(2+j), B=F/x. This second estimate does not follow from target distance. Put u=log(X/x²), A=exp(2u)/B, ν=log B−u/2. The hyperbolic distance formula on matched lifts yields

    |δu|≤A_* a/s,    |δY|≤C(a/s) X_K.

In particular δν,δA are O(a) on fixed shells. There is no gradient bound in this deduction. A constant change of ω is invisible to dY=x³A *dω, so local twist data cannot fix the frame.

On a doubled meridian disk of radius κx₀ centered at x₀>0 rescale the independent variables by x₀ and both target coordinates by x₀², first subtracting the central Kerr twist. The Kerr height and reciprocal are bounded in this chart, and |∇Y_K|≤C x³ on the enlarged fixed shell. The same chart bounds hold on disks centered at (S,0) for all large S, x₀=S, by the explicit Kerr expressions with |∇Y_K|≤C/S. Let e=a on the fixed shells and e=a/S on the far equatorial disks. Both images are compactly bounded in their charts. The scaled drift difference is O(e²) with fixed derivatives.

The squared-distance inequality to a constant point integrated with a cutoff bounds local energy, since the scaled weight divided by its central value is uniformly smooth and elliptic. The nonpositive-curvature Bochner inequality with bounded drift derivative gives a gradient bound by the interior mean-value estimate. Scalar W²,p then Schauder gives individual uniform scaled derivatives. Only now subtract the map equations: their principal part is the Laplacian, the linear first and zero order coefficients are bounded in each fixed order by smooth composition, and the drift forcing is O(e²). Interior estimates from the O(e) chart difference give

    |∇δY|≤C e x₀,    |∇δω|≤C e/x₀²

using duality and |δ(1/A)|≤C e. Integrating from infinity along the equator costs ∫_S^∞ Ca/t³ dt=Ca/(2S²); the separate limits ω(∞)=ω_K(∞)=0 from v145 suffice. Continue on the bounded equatorial segment and then on each sphere, integrating C a/(s²sin²θ) against s dθ. This gives |δω|≤C a(1+1/x). In five-dimensional volume, proportional to x³ dx dz, this gives ||δω||₂≤C a. The gradient majorant itself would give a divergent ∫dx/x; it is not an energy estimate.

## A quantitative cutoff argument through the polar line

14:53:51 UTC. Lift x to four transverse coordinates for ω and two for ν. The actual smooth even extensions and vacuum equations of v145 apply on the enlarged shells once 4a is smaller than their inner radius. They supply weak equations across the line without any uniform high-order assumption. Write v=δω and G=−δA∇ω_K. Then

    div₅(A∇v)=div₅ G,      ||G||∞≤C a.

Testing with χ²v and absorbing gives ||v||_{W¹,²}≤C a on a smaller shell. To upgrade, use the following explicit localization rather than presuming uniform derivative bounds of A.

14:54:05 UTC. For (r,p)=(2,3),(3,6),(6,12), assume the W¹,r bound on the current shell and take a smooth cutoff χ supported there, one on the next shell. On a fixed enclosing five-dimensional annulus with positive inner radius, w=χv satisfies zero Dirichlet data and

    div(A_K∇w)=div[χG+Av∇χ−δA∇w]+(A∇v−G)·∇χ.

The smooth positive Kerr coefficient has a bounded Dirichlet inverse W^−1,p→W₀^{1,p}, uniformly on the compact q interval: local elliptic estimates and uniqueness at each q, then operator-norm perturbation and a finite subcover. The coefficient need only be defined on the annulus, not at its missing center. Sobolev gives v in L^p and by duality L^r embeds into W^−1,p since 1/r≤1/p+1/5 at each step. The scalar cutoff term thus needs only the previous gradient exponent. The term with δA costs C_p a ||w||_{W¹,p}, absorbed for all three steps by one threshold. Individual smoothness permits this a priori estimate before obtaining a uniform bound. Consequently

    ||δω||_{W¹,¹²(5)}≤C a.

In particular no Hölder seminorm of the unknown coefficient was spent in the first lift. The dimension change is important: for an axisymmetric scalar f on the shell,

    ||x² f||_{L⁶(3)}⁶ = const ∫ x¹³ |f|⁶ dx dz ≤ C_D ||f||_{L⁶(5)}⁶.

For f=A|∇ω|²−A_K|∇ω_K|² the L⁶(5) norm is O(a) by Hölder on the two gradients, the L∞ coefficient difference and smooth Kerr. Thus

    div₃(B∇δν)=x² f/2−div₃((B−1)∇ν_K)

has L⁶(3) right side O(a); the last term is O(a²) by the independent image bounds. The value bound and interior W²,6 give δν=O(a) in C^{1,β}(3) for β=1/4. The lifted equations have no singular forcing supported on the axis.

## Iteration and Cartesian reconstruction

An even radial C^{l,β} profile in two transverse variables lifts boundedly to four on smaller shells. Restrict to a signed radius and z. For each z derivative of order b subtract its even radial Taylor polynomial through degree l−b at zero. Radial remainder derivatives of order j are O(x^{l−b−j+β}); the chain-rule factors x^{j−(l−b)} leave O(x^β) at top order. For equal z and separation h<x/2, differences of angular factors cost O(h/x) and the top radial derivative has the original Hölder bound. For h≥x/2 compare with the polynomial. At equal horizontal position compare the two z profiles by integrating their top radial derivative difference O(|Δz|^β) down from the axis after Taylor subtraction. Away from the axis smooth coordinates suffice. Restriction to a lower-dimensional section is bounded directly.

Since A=B³exp(−4ν), δν=O(a) in C^{l,β}(3), l≥1, gives δA=O(a) in C^{l,β}(5). Divergence Schauder in the shift equation gives v=O(a) in C^{l+1,β}(5) using its already established sup bound. Restrict to three dimensions: for a radial function the squared gradient on the section equals the full squared gradient there, also on the axis by continuity. The lapse equation now yields δν=O(a) in C^{l+2,β}(3). Repeat finitely many times on nested shells for each k. Uniform ellipticity and coefficient norms at each step follow by adding back smooth Kerr. No diagonal choice of T depending on k is required for convergence on every fixed compact.

For H=μ+ν, D_c=∂x−i∂z,

    2 D_c F D_c H = D_c²F+2F(D_c ν)²−x³A(D_c ω)²/2.

Here D_c F=1+O(a²) with all fixed derivatives. Hence ∇δH=O(a) in every fixed meridian order. The integration constant is fixed on each sphere by H_axis=log B from elementary flatness, H_K,axis=0. Integrate along a bounded arc, then use even radial lifting to get δμ=O(a) in every fixed Cartesian order. This normalization is separate from the zero shift at infinity.

Use actual regular coordinates (t,y₁,y₂,z), x²=y₁²+y₂², P=y₁dy₁+y₂dy₂, Z=y₁dy₂−y₂dy₁. The tensor is

    exp u |dy|² + exp(2μ)dz² + [(exp(2μ)−exp u)/x²] P²
      −2 exp u ω Z dt + [−exp(2ν)+x² exp u ω²]dt².

For the difference of quotient numerators b, both b(0,z) and b_x(0,z) vanish. Near either pole b/x²=∫₀¹(1−t)b_xx(tx,z)dt; use the enlarged shell there and direct division away from the poles. This costs two spare orders, and even radial lifting handles Cartesian derivatives. Thus for every fixed k and compact K in the open exterior, including either axis,

    ||g−K_1||_{C^k(K)} ≤ C_{K,k}(a+|q−1|) ≤ C'_{K,k} a.

Stationarity removes all time derivative issues and restoring a fixed mass M is a fixed change of scale. There is no estimate at the degenerate horizon or on shrinking shells. The genuinely additional inputs beyond distance were the image-weight derivatives, the vacuum equations with a weak extension through the axis, elementary flatness and the nonrotating AF anchor. These are the v145–146 hypotheses and consequences for actual members; the estimate does not construct them. No review request.
