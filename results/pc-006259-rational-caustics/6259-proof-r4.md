# PC-6259 R4 — Simultaneous exact resonances accumulating on a set of positive measure

This is not the assertion that every prescribed finite set occurs. No result from R1–R3 is assumed.

**Claim.** In every open subinterval of (0,1/2) there is a positive-measure compact set K₀ and a smooth strictly positively curved nonelliptic planar billiard carrying a sequence of distinct integrable rational caustics with set of limit rotation numbers exactly K₀. One can arrange this arbitrarily close in the smooth topology to a sufficiently mildly eccentric fixed noncircular ellipse. In particular there is no finite bound on the number of simultaneously retained, genuinely interior rational rotations, even with arbitrarily many disjoint prescribed open frequency windows inside the interval (take the compact set to meet all those windows).

“Integrable rational” means an entire essential invariant graph of periodic points, not just a convex caustic with rational rotation on which some orbits are periodic. The ratios are selected during construction; their denominators may be arbitrarily lacunary. The proof uses the tame Fréchet inverse and submersion theorems of Hamilton, *The inverse function theorem of Nash and Moser*, Bull. AMS 7 (1982), Part III §1; for the surjection formulation see also [Theorem 3](https://arxiv.org/pdf/1012.2736). We detail the uniformity issues involved in applying those theorems.

## 1. A common chart for auxiliary irrational rotations

Use angles of period 2π; write d=2πρ. Restrict d to a compact interval J inside (0,π). Use as boundary label σ the unperturbed normal angle on the ellipse with Q=diag(1+κ,1−κ), h²=nᵀQn, n=(cos σ,sin σ), and work throughout with X(σ)=Qn/h+u(σ)n. Write S(x,y)=|X(y)−X(x)|, smoothly cut off away from the compact strip of chords under consideration, on the two-torus. The cutoff is identically one near the graphs used below. S₁₂>0 there, uniformly, by comparison with the unit circle. For an increasing lift φ close to id define

    E_d(S,φ)(x)= S₂(φ(x−d),φ(x)) + S₁(φ(x),φ(x+d)).

E=0 is precisely the reflection law. A small C³ perturbation of the circular configuration gives strictly interior convex caustics: the outward normal of the directed chord line is a degree-one diffeomorphism in x, its support value is C² close to cos(d/2)>0, and support plus second derivative is positive. The envelope is inside the table by the uniform gap. By convexity, consecutive endpoints are consecutive impacts. The graph is conjugate by φ to translation by d; reduced p/q gives exactly q impacts and p turns.

On the ellipse, |vᵀQ⁻¹X| is constant for the unit edge vector v, by the quadratic chord equation and reflection. Writing c for this constant, the positive branch has sine of tangent angle ch. Preservation of arc length times differential of cosine of tangent angle, from the chord generating function, gives at fixed c the density proportional to h⁻¹(1−c²h²)^(-1/2) in σ. Its normalized integral θ_d conjugates the map to a translation. At κ=0 the increment is 2 arcsin c, so c is smooth in κ,d on the chosen interval by the implicit function theorem. In particular

    θ_d(σ)=σ+κ (tan²(d/2)−1) sin(2σ)/4+O(κ²).

The expansion holds with derivatives in both variables. There is a closed arc U of positive length on which ∂_d∂_σ log θ_d' is strictly positive uniformly in J, for fixed sufficiently small κ>0. Indeed choose sin(2σ)<0. The phase origin can always be adjusted to make φ_d=θ_d⁻¹ have mean displacement zero.

Choose a compact set K⊂J satisfying |exp(ind)−1|≥γ |n|^{-3} for n≠0 and all d∈K. It can consist of a compact positive-measure set K₀ (here in angle units) and distinct isolated points d_i whose accumulation set is K₀. To see this, the excluded intervals have total length O(γ); use the support of Lebesgue measure restricted to the remaining compact set, a perfect nowhere dense set. In it choose a closed positive-measure subset of empty relative interior by removing small open neighborhoods of a countable dense set. Approximate successively finer finite nets of this subset by distinct points in its relative complement at distance tending to zero. With finitely many prescribed windows, start with γ small enough and retain positive measure in each. Divide by 2π when reporting rotation numbers.

For all tables in a sufficiently small smooth neighborhood, there are normalized conjugacies φ_d on K, continuous in d in C∞ and depending continuously on the table, uniformly close to the elliptic ones in any preassigned finite norm. Here is a proof to specify the regularity being used. On C(K,C∞(T²)) impose on B_d the linear condition E_d(B_d,id)=0. It is complemented: E has zero mean and subtracting its periodic primitive in the first variable enforces the condition. Consider

    (φ,B) ↦ B_d(φ_d⁻¹(·),φ_d⁻¹(·))

with mean-zero displacement for φ. These spaces are tame by Fourier blocks with coefficients in C(K), and the maps are smooth tame by ordinary composition and inversion estimates, uniform on the compact parameter set. At the elliptic conjugacies and throughout a neighborhood, B₁₂(x,x+d)=a(x)>0. For a desired differential pulled back by φ to H, write δφ=φ' v. The required δB is H+B₁v(x)+B₂v(y). Its stationarity condition is

    E_d(H,id)+a(x)[v(x+d)−v(x)]−a(x−d)[v(x)−v(x−d)]=0.

Indeed differentiation of E_d(B,id)=0 in x gives the diagonal coefficient, and the v' term vanishes. Solve the two difference equations in succession. The integration constant in the flux makes its quotient by a mean zero; the last constant fixes mean(φ'v)=0. Fourier division on zero means loses at most five C-derivatives per equation, uniformly by the displayed Diophantine condition, and gives continuous families by uniform summability. Thus the derivative has a smooth tame two-sided inverse. Hamilton's theorem applied at the ellipse proves the assertion for the constant family S.

We need ordered slopes, not merely continuity. Put L_d=log (φ_d⁻¹)'. On U, for d<e in K we have

    ∂σ(L_e−L_d) ≥ c₀(e−d),                                      (1)

uniformly for the small neighborhood. To verify this, linearize E_d(S,φ) at a solution in normalized φ: multiply by φ', write δφ=φ'v and use precisely the divergence equation above. Its range is the functions with φ'-weighted mean zero; extend its inverse by removing that mean. Denote this left inverse by J_d; from the two divisions it is bounded C^{k+12}→C^k with locally uniform constants at fixed k. For the same table Δ=φ_e−φ_d, δ=e−d, Taylor expansion at fixed k≥4 gives

    |Δ+δ J_d ∂_d E_d(S,φ_d)|_k ≤ C (|δ|+|Δ|_{k+15})² .

Here ∂_d keeps φ fixed and the norms are C^k. Interpolate with a fixed uniformly bounded C^{k+60} norm. When |δ| is small, |Δ|_k is uniformly small by closeness to the elliptic family, so the |Δ|_k^{3/2} term is absorbed. Consequently |Δ|_k=O(|δ|), and the error is O(|δ|^{3/2}). The displayed linear coefficient varies continuously near the elliptic family, uniformly on K; at the ellipse it is the true d derivative with the indicated sign. Composition and inversion then give (1) for small gaps, and for larger gaps direct closeness suffices. All choices require only fixed finite smallness conditions.

## 2. Assigning disjoint arcs to the constraints

Choose an increasing affine function s:J→int U with range strictly inside U. There exist constants b_d, continuous in d on K and in the table, such that at σ=s(d) the value L_d(σ)+b_d is strictly **smaller** than L_e(σ)+b_e for every e≠d. In fact extend L linearly in d across gaps of K in its convex hull. This is Lipschitz into C¹ by the preceding estimate and (1) persists. Set

    b_d=−L_d(s(d))+∫_{min K}^d L_t'(s(t))s'(t)dt .

For e>d the difference at s(d) is ∫_d^e [L_t'(s(t))−L_e'(s(t))]s'(t)dt, which has the **opposite** sign. Thus use a **decreasing** affine s, not increasing: with s'<0 the difference is at least c₀|s'|(e−d)²/2. The same computation with reversed endpoints covers e<d. In all subsequent constructions s is decreasing.

For each isolated d_i choose a small fixed arc U_i about s(d_i), pairwise disjoint, and a nonnegative smooth bump χ_i supported inside, positive on a subarc. On U_i the strict inequality against all other indices has a positive margin depending on i. These choices can be uniform in the table: use (1), the upper Lipschitz bound in C¹, and isolation. Moreover choose the arcs so that for each fixed i there is a positive margin also on the union of U_j, j≠i, comparing L_j+b_j **below** L_i+b_i. This follows by taking the radius at j at most a sufficiently small constant times dist(d_j,K∖{d_j}); the remaining gap is ≥c|d_i−d_j|². These margins survive replacing each L_i by any profile uniformly within a sufficiently small fixed multiple of dist(d_i,K∖{d_i})². We shall maintain that tolerance for each already installed rational graph, comparing to the current table's auxiliary profile. The b_i may always be recomputed.

## 3. Rational charts and an old block invariant

For an installed rational graph write its angular parametrization as φ_i(a), so the impacts are φ_i(a+jd), d=2πp/q. In this section d is the rational step, not its irrational center. Use these coordinates as labels for the base polygon. On changing the table use vertices φ_i(a+jd+z_j), Σ z_j=0, solving the projected stationary equations. At an exact graph the perimeter Hessian in these variables is a negative weighted cycle Laplacian: row sums vanish by differentiation in a, and off-diagonal entries are S₁₂ times the two positive derivatives. We use q≥3. It is invertible on zero sums. Thus the nearby stationary offsets exist, smoothly, by finite dimensional implicit inversion. Cyclic uniqueness gives the labels Φ_i(a+jd), for a single diffeomorphism Φ_i. Define F_i to be perimeter divided by q with its phase mean removed, P_i the d-orbit average, Π the full mean, Q_i=P_i−Π. The envelope formula is

    DF_i v = Q_i [ w_i · (v∘Φ_i) ],

where w_i is the dot product of incoming minus outgoing unit vector with the fixed normal-graph direction n at the label. It stays positive. No derivative of the offset enters. F_i=0 supplies exactly the missing constant-vector stationary equation by differentiating in a. We use the same notation for the new approximate graph below.

Let X_i be the zero-mean functions of period 2π/q_i and Θ_i=Φ_i⁻¹. Define a lift to boundary displacements

    B_i f(σ)= χ_i(σ) f(Θ_i(σ)) /
              [w_i(Θ_i(σ)) (P_i(χ_i∘Φ_i))(Θ_i(σ))].

The denominator average is bounded below for all sufficiently large q_i at installation by uniform convergence of equally spaced sums for a fixed positive bump and uniformly controlled diffeomorphisms; this persists under small perturbations. DF_i B_i=I on X_i. Write M=(DF_j B_i)_{j,i}=I+E for the finite matrix of operators on the X_i. For i≠j it is a finite average followed by mean removal, with terms composing f_i by Θ_i∘Φ_j and a translation of the input phase, supported where σ∈U_i. In the row j, using the norm

    max_i e^{-k b_i} ||f_i^{(k)}||∞

at order k≥1, the coefficient of the highest derivative has size bounded by C_{ji} λ_{ji}^k, where λ_{ji}<1. Indeed the weighted derivative ratio is exp(b_i−b_j)Θ_i'/Θ_j' on U_i, by §2. This bound includes the sum over the orbit, since it is an average. Constants may depend on the finite list and bumps, never on the new denominator once its center is fixed. The mean disappears on differentiation.

Inductively require the old M to be invertible on the product of C^r∩X_i for some r≥2, with highest-order off-diagonal row sums <1/8 there and in higher orders. Empty lists have this property. It persists in a neighborhood and M⁻¹ is bounded in each higher order. Here and below the following details justify these statements.

* At order r the leading composition on r-th derivatives has norm <1/8. Differentiation identifies each X_i^r with zero-mean continuous periodic data. Projecting the leading operator onto zero means increases the norm by at most two. The lower derivatives form a compact operator. Thus M is Fredholm of index zero. If uniform invertibility failed under coefficient convergence in C^r, normalized approximate null vectors would converge along a subsequence in C^{r−1}; the leading operators converge strongly with inverse Neumann series uniformly bounded, so the r-th derivatives also converge, contradicting injectivity. These arguments use fixed old periods.
* For higher regularity, the r-th derivatives solve a contraction equation with C¹ remainder if the data have one more derivative. Iterate from zero: the iterates converge in C⁰ and their derivatives converge because the differentiated leading operators are again contractions in the next weighted norm and the lower terms converge. Repeat. In particular, at any fixed higher k,

      ||M_old⁻¹ d||_[k] ≤ (8/7)||d||_[k] + C_k |d|_{k−1},

  with [k] the displayed highest derivative norm and |·| usual product norms. Only the second constant need grow with k. At fixed k it is uniform in a sufficiently small neighborhood.

## 4. Installing a new graph near a Diophantine one

Fix the current smooth table and next unused isolated d_i. Take reduced convergents D=2πp/q→d_i with |D−d_i|=O(q⁻²). There exist diffeomorphisms φ_q→φ_{d_i} in C∞ with E_D(S,φ_q) rapidly decreasing in q in all C^k norms. Indeed solve its formal Taylor equation in D−d_i at the irrational graph: the linearized equation is the two divisions of §1. The weighted compatibility follows at each order from

    ∫ φ'(x) E_D(S,φ)(x)dx = 0,

the integral of a derivative of chord length, since earlier coefficients vanish. Normalize the mean displacement. Realize the jets by smooth Borel extension (multiply the j-th term by a cutoff equal to one near zero with support so small that its first j−1 joint derivatives are ≤2^{-j}). Taylor's theorem now gives the claim. The same is true of the mean-removed perimeter per vertex: its phase derivative is the orbit average of φ_q' E_D.

We use rapidly decreasing arrays indexed by these q, to avoid assuming a uniform implicit-function radius for a growing period. For arrays of circle functions take grading

    ||u||_k = sup_q q^k |u_q|_{C^k}.

This is a tame space: equivalently use weighted Fourier blocks q(1+|n|) between e^l and e^{l+1}, with sup norm per block; Fourier summation and passage from sup to sum over blocks lose a fixed number of indices. Embed each block by zero extension into a common ℓ∞ space and project coordinatewise. Periodic zero-mean conditions are complemented by the averages. Finite products and old components repeated per q use the same construction. Uniformly smooth arrays not required to decrease may serve as fixed coefficients. Multiplication by q^c costs a fixed shift. Ordinary tame calculus in an angle applies uniformly: in each product estimate the factor carrying the high norm receives q^k; all other low factors are bounded. For maps into the rapid space subtract the value at zero if necessary, using the integral of the differential along the segment. Smoothness follows from the same estimates for each differential.

Here are details of the growing polygon inversion. Encode offsets by one periodic function z_q(a) with P_q z_q=0, taking its translates at the other vertices. The gradient at vertex zero in the **shifted phase label**, before division by q, uses three consecutive vertices. Project it by I−P_q. Call the resulting map G_q(u,z). It is smooth tame on rapid arrays, with rapid value at zero. Its differential in z at zero is the projected Hessian, a negative weighted Laplacian plus multiplication by a rapid row sum, since the unprojected row sum is the phase derivative of φ_q' E_D. At small rapid (u,z), the weights a are uniformly positive and the row sums e have q²|e|₀ small, by restricting low norms and discarding finitely many q. All weights involve only smooth local expressions in u through two derivatives and in z without derivatives; shifts are isometries.

On P_q f=0 the inverse of the pure Laplacian is obtained by two cyclic differences: solve for the flux by cyclic summation, add a constant on each orbit to make flux divided by a have zero orbit mean, then sum again with zero mean. Each summation is a linear combination of translates of norm ≤2q in every C^k. Thus the pure inverse has C⁰ norm ≤Cq² and depends algebraically on a, 1/a and the inverse of P_q(1/a). In particular after division by q² all its elementary operations have uniform bounds. The row-sum perturbation is inverted by a contraction of norm <1/2 on C⁰. More explicitly the equation reads

    f = R_a [ q² d − (I−P_q)((q² e) f) ],

where R_a is the normalized pure inverse. Differentiating k times leaves the same contraction on f^(k); all lower products have total derivative order ≤k. The coefficients a and q²e have bounded low norms and higher norms bounded by C_k(1+q²(|u_q|_{k+2}+|z_q|_{k+2})). Consequently

    |f|_k ≤ C_k q² [ |d|_k + (1+|a|_k+|q²e|_k) |d|₀ ].

For example, expand R_a into its two normalized summations, means and multiplications. Derivatives commute with summation, and each product with l<k derivatives on f uses interpolation between orders 0 and k for f and the coefficients. Young's inequality absorbs an arbitrarily small multiple of |f|_k, leaving the displayed bound using |f|₀≤Cq²|d|₀. Regularity follows by differentiating the convergent iteration as in §3. These estimates give a fixed loss on arrays, also for the differential of the solution by the inverse identity. Thus (u,z)↦(u,G(u,z)−G(0,0)) has a smooth tame invertible differential in a neighborhood of zero. Apply the inverse theorem and prescribe the second target −G(0,0) **only on a sufficiently far tail**, zero on earlier entries. Tail cutoffs of any rapid array tend to zero. This gives the exact projected stationary offsets smoothly and tamely on the tail as functions of u. The unused initial entries are discarded (or extended by zeros before restriction). For the old graphs use the ordinary fixed-period version. All Φ_i,w_i and lifts are uniformly smooth at u=0, and their differences from those values depend smoothly tamely in rapid norms. The new Φ_q tends to the auxiliary conjugacy in C∞. The mean-removed actions F at u=0 are rapid by the approximation and the rapid offsets.

## 5. Uniform right inverse on the tail

For the fixed added center the §2 inequalities persist for all sufficiently large q and sufficiently small u. Choose k>r+1 so large that all leading row sums at order k and higher in the enlarged matrix are <1/16, uniformly in q; b_i here can be frozen at the current table. The old inverse in §3 is available at k and k−1. Write the enlarged system as

    M_old x + B y = d,        C x + y = e,

where y has zero mean and period 2π/q. For such y, |y|_{k−1}≤C_k q⁻¹ ||y||_[k] by repeated integration. All coefficients through order k are uniformly bounded in a fixed low neighborhood. Hence

    |M_old⁻¹ B y|_{k−1} ≤ C_k q⁻¹ ||y||_[k],
    ||M_old⁻¹ B y||_[k] ≤ ((8/7)/16+C_k/q) ||y||_[k],
    ||C M_old⁻¹ B y||_[k] ≤ ((8/7)/256+C'_k/q) ||y||_[k].

This proves invertibility by a Schur complement with a uniform C^k bound. In the empty-old case M=I. Higher regularity follows as in §3 since the leading row sums remain small. For clarity, at order l>k, the leading terms are absorbed in the weighted l norm. All other terms differentiate a coefficient or a higher jet of a phase. With coefficients and phase maps collectively denoted c, the bound in ordinary norms is

    |M⁻¹ d|_l ≤ C_l [ |d|_l + (1+|c|_l)|d|_k ].

Indeed every term has the form of an average of a product of a coefficient differentiated e times, f^(h) composed with a phase and h phase factors differentiated j_s≥1 times, with e+Σj_s=l. For h<l interpolate f between 1 and l and coefficients and phases between 1 and l. The high exponent numerator is at most max(e−1,0)+Σ(j_s−1)+max(h−1,0)≤l−1 (for h=0 use e=l). Absorb by Young and the C^k bound. Equivalence of norms at each fixed l is uniform in q. Averaging does not differentiate its translation, and the mean subtraction vanishes under differentiation. This proves tame estimates on the arrays; the inverse identity, applied successively to each differential, proves smooth tameness, since the coefficients depend smoothly tamely and all operations are componentwise. Thus Σ B_i (M⁻¹ d)_i is a smooth tame right inverse for DF on the tail.

Apply the surjective Nash–Moser theorem to u↦F(u)−F(0), prescribing −F(0) on a further tail and zero elsewhere. Again these targets tend to zero in the rapid topology. Each sufficiently far output component gives **one table** carrying every old graph and the new graph. The changes tend to zero in C∞. No assertion is made that different output components give identical tables. Each resulting finite list satisfies the invariant of §3 with r replaced by k: at the new exact solution use its actual phase parametrizations as the next charts, so the weights, self lifts, and derivative matrix at that point are unchanged. Strict leading inequalities and bounded inverse survive small changes by §3. The new phase profile can meet its reserved tolerance because its center is fixed before letting q grow.

## 6. Passing to infinitely many distinct labels on one table

Start with a nonellipse inside the open neighborhood in §1, for instance a tiny odd higher support harmonic added to the ellipse. Reserve a closed neighborhood excluding ellipses (the support coefficient remains nonzero), retaining curvature and all auxiliary estimates. At each step apply §§4–5 at the next isolated center, avoiding the finitely many previous rational rotations and requiring |D_i−d_i|<1/i. The new graph is initially inside half its profile tolerance. All earlier parametrizations change by arbitrarily little in any finite norm; the auxiliary profiles vary continuously. Require successive changes in table and old graph functions through order i+4 to be at most 2^{-i} times the minimum of 1 and all previously reserved positive margins, reduced if necessary to keep previous graphs a fixed distance from degeneracy. More explicitly, for each index j choose a small C⁴ ball about its newly installed parametrization and table on which the comparison tolerance, graph diffeomorphism and strict convex envelope inequalities hold, then bound every later change for that index and table by 2^{j−i−2} times its radius. These are finitely many requirements at each step. Also keep the new denominator larger than any prescribed finite threshold depending on past steps.

The table and each fixed graph converge smoothly, and each rational reflection equation passes to the limit with its own fixed shift. The positive margins ensure full invariant graphs and strictly convex internal caustics. Distinct irrational centers have accumulation set K₀ and rational approximation errors tend to zero, so the selected sequence has exactly that accumulation set in angle units. This completes the claimed construction, not a construction for arbitrary prescribed small denominators.
