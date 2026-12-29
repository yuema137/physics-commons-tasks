# A strict gain over scalar inversion for three acoustic amplitudes

**Partial result.** For the [three-amplitude problem](https://openrsi.foundation/openrsi-physics/commons/p/PC-091089/) there is an absolute $\epsilon>0$ such that
$$
                 1/4+\epsilon\le\alpha_*\le 4/13 .
$$
The upper endpoint is from Zhang and Cui's [proposal](https://github.com/OpenRSI-Foundation/physics-commons/issues/9598), [fixed note §§9–11](https://github.com/DelicateNorman/defect-triples/blob/659398fc0eb6dcf78f38590efdc74dd2555d846e/proof.md). The strict lower improvement below is nonoptimized and does not determine the sharp exponent. The two ingredients are a four-dimensional Kakeya estimate for the *joint* measurement and smoothing of the three unwanted sign terms. In particular we do not assume the three signed projections are measured.

## 1. Frequency formulation

Identify $V=\operatorname{Sym}_3(\mathbb R)$ isometrically with $\mathbb R^6$. Write $\lambda=\mu-\nu$, $\delta=D(\mu,\nu)$, and use the Fourier convention $e^{-2\pi i x\cdot\xi}$. We use the scalar synthesis of Zhang and Cui §§4–6 in the cited note:
$$
|\widehat\lambda(\xi)|\lesssim \delta|\xi|.
\tag{1}
$$
Indeed their signed combination of at most six postprocessed amplitude laws bounds the scalar projection transport norm by $75\delta$ for every unit direction. This is used only as a crude error bound. In contrast, put
$$
P=pp^T,\quad R=rr^T,\quad T=O\operatorname{diag}(1,-1,0)O^T/\sqrt2,
\quad X=aP+bR+cT.
$$
Here $p,r\in S^2$, $O\in SO(3)$ and $a,b,c$ are real; these are exactly the allowed strains. Write $Y_i$ for $X$ with one of the three summands negated. Evenness implies that
$$
\widehat\lambda(NX)+\sum_{i=1}^3\widehat\lambda(NY_i)
=4\int\cos(2\pi Na P:G)\cos(2\pi Nb R:G)\cos(2\pi Nc T:G)\,d\lambda(G).
\tag{2}
$$
The right side retains joint information as the coefficients vary.

For a Lipschitz test on the ball subtract its value at zero and extend with bounded Lipschitz norm to a fixed compact support. For each dyadic $N\ge2$ let $g$ be $N$ times its smooth Littlewood–Paley piece in $N/2\le|\xi|\le2N$. Then $|g(x)|\le C_M(1+|x|)^{-M}$ for every fixed $M$, uniformly in $N$, by the mean-zero convolution kernel. Put $F(X)=N^3\widehat g(NX)$. Thus $\|F\|_2\lesssim1$ and
$$
|\check F(y)|\lesssim_M N^{-3}(1+|y|/N)^{-M}.
\tag{3}
$$
The tested piece is $N^2\int F(X)\widehat\lambda(NX)\,dX$ by evenness. We show that the integral is $O(\delta N^{1-\gamma})$ for some $\gamma>0$. The scalar estimate alone would give $O(\delta N)$.

## 2. Regular parametrizations and losses

Below a loss $C\tau^{-C}$, for $0<\tau<1/10$, is called polynomial. Exponents can differ between occurrences but are independent of $N$. All estimates require only finitely many derivatives. We give details on controlling exceptional configurations since a merely qualitative genericity assertion would not yield a power.

Use product surface and Lebesgue measures $d\omega$ in the ten parameters above, with coefficients in $(-10,10)$. Write $w$ for a unit normal of the plane spanned by $p,r$, $n$ for the null direction of $T$, and
$$
E=\operatorname{span}(P,R,T),\qquad
H=\{B\in V:B w\in\mathbb R T w\}.
$$
When regular, $H$ is a four-plane containing the three-plane $E$. Its parameters are $w$ and the line $l=\mathbb R T w$. We use these conditions:

* All coefficients are nonzero, $p,r$ independent, $Tw\ne0$, $n,w$ not parallel, $Y_3=aP+bR-cT$ invertible. Both $p,r$ are neither perpendicular nor parallel to $n$.
* The map of the seven angular parameters to $(w,l,E\subset H)$ has rank seven (lines and directions are taken in local charts).

The first set implies that both maps to $X$ and to $Y_3$ are submersions. In fact the cone of nonzero scaled transverse tensors has normal space spanned by $I,nn^T$ (trace and determinant), and the tangent space to the rank-one cone at $R$ has orthogonal complement $\{B:Br=0\}$. Their normal spaces intersect trivially. The same argument applies with $P$. Also the pair of rank-one terms parametrizes the rank-two symmetric matrix $aP+bR$ submersively on its determinant hypersurface: the common normal is $ww^T$.

For the second condition take $p=e_1,r=e_2,w=e_3$, and $T=(ww^T-vv^T)/\sqrt2$ with $v$ a unit vector in the first two coordinates at angle $\pi/6$. Tilting the plane varies $w$ freely. At fixed $w$, tilting the simple positive eigenvector of $T$ varies $l$ in both directions (the other two eigenvalues differ from it). Holding both fixed, the two angles of $p,r$ in their plane vary $\operatorname{span}(P,R)$ with rank two inside $\operatorname{Sym}(w^\perp)$: at the diagonal pair the two independent variations add an off-diagonal entry to the respective generators. Rotating $v$ changes the remaining graph coordinate of $E$ over this two-plane, since the derivative of $v_1v_2$ is nonzero. Thus the full rank is attained. Generic coefficients here give invertible $Y_3$. These regular conditions hold on a dense open semialgebraic set: use the nonvanishing minors in projection-matrix coordinates, clearing denominators, and real analyticity of the connected angular parameter manifold. The image under $X$ is dense in the annulus since the unrestricted map covers it: in an eigenbasis use a transverse difference of the first two slots to supply the first eigenvalue and two longitudinal slots for the remaining diagonal entries.

We record explicitly a localization consequence. There is a smooth weight $W_\tau(\omega)$ supported in the regular set, with polynomial derivative bounds, for which
$$
X_\#(W_\tau d\omega)=\chi_\tau(X)dX,\quad 0\le\chi_\tau\le1,
\qquad |\{1/2\le|X|\le2:\chi_\tau\ne1\}|\lesssim\tau^\kappa
\tag{4}
$$
for some $\kappa>0$. Every required nonvanishing quantity on the support has an inverse bounded polynomially, including $|Xw|=|cTw|$. Here and below one may include any of the finitely many submersion minors in the regularity tests, using their sum of squares for a rank condition.

Here is a construction. Choose a nonnegative polynomial score on the compact parameter domain vanishing on its coefficient boundary and on the excluded sets, positive otherwise (use squared minors and clear denominators, using unnormalized cross products). Maximize it over each fiber of $X$. The maximum is semialgebraic by quantifier elimination; its zero set on the annulus has measure zero since the regular image is open dense and semialgebraic. The volume where the maximum is $\le2\tau$ is $O(\tau^\kappa)$: for example the graph of the maximum lies in the zero set of a nonzero polynomial in $(X,t)$ by semialgebraic cell decomposition. Divide out all factors of $t$ on the positive part. The resulting polynomial at $t=0$ is nonzero as a polynomial, and bounded in absolute value by $C\tau$ on the small positive part. The elementary polynomial sublevel bound on a compact box follows by slicing in a direction with nonzero top homogeneous coefficient and factoring the resulting univariate polynomial.

Cut off the score smoothly below $\tau$, retaining weight one above $3\tau/2$. Its pushforward density $m$ has polynomial derivative bounds and is at least $c\tau^C$ where the maximum exceeds $2\tau$: use a submersion chart of polynomial radius around a maximizer and integrate over an inner fiber ball. Divide the cutoff by $m(X)$ with an additional smooth cutoff equal to one for $m\ge c\tau^C$ and zero below half that value. This proves (4). Throughout, the chart assertion follows by choosing a minor bounded below by a power, adjoining the remaining input coordinates, and using the inverse function theorem on balls of radius a sufficiently small power of the cutoff (bound the derivative variation by half the inverse linear norm reciprocal). A polynomial number of balls and a smooth partition with polynomial derivatives suffice. This observation applies to other submersions below, also with two small parameters.

By (1), (3) and Cauchy–Schwarz the discarded integral costs $O(\delta N\tau^{\kappa/2})$. We apply (2) inside the integral with weight $W_\tau F(X)$.

## 3. Saving on the measured term

For fixed angular parameters integrate the right side of (2) in $a,b,c$ first. Its test on the amplitudes is a sum of eight Fourier inverses with signs. The change of variables $(a,b,c)\mapsto X\in E$ has a polynomially controlled inverse and Jacobian. Since $F=N^3\widehat g(NX)$, the three-dimensional scaling cancels exactly. The test has Lipschitz constant bounded by
$$
C\tau^{-C} N\,\|\operatorname{proj}_E g_H\|_\infty .
\tag{5}
$$
Here $\operatorname{proj}$ denotes integration along orthogonal fibers. On $H$ let $g_H$ be the projection of $g$ to $H$ filtered by a smooth multiplier on $\xi/N$ supported in the annulus enlarged by factor two and where $|(\xi/N)w|\ge c\tau^C$, equal to one wherever the weight and $F$ are nonzero. The radial and transverse cutoffs can be chosen independently of $E$ in the same $H$. To see (5), restrict $\widehat g$ to $E$, multiply by the weight in the linear coordinates and differentiate the inverse transform. The resulting smooth scaled multipliers have kernel $L^1$ norm at most $C\tau^{-C}N$ by integration by parts; the dual linear coordinate change has polynomial norm. The sign changes are isometries of amplitude space.

By §2 we can integrate (5) using bounded density up to polynomial losses in $dw\,dl$ and uniform hyperplane direction measure inside $H$. We have
$$
\|g_H\|_\infty\lesssim\tau^{-C},\qquad
\int\|g_H\|_2^2\,dw\,dl\lesssim\tau^{-C}N^{-2}.
\tag{6}
$$
The first estimate, also with any fixed spatial decay, follows by projection of the bound for $g$ and convolution. For the second use Plancherel. At fixed $w$ the map $B\mapsto Bw$ has a three-dimensional kernel and is uniformly invertible on its orthogonal complement onto $\mathbb R^3$. Integrating along all lines $l$ in that quotient introduces weight $C|Bw|^{-2}$ up to bounded Jacobians by polar coordinates. The cutoff gives (6).

Use Wolff's Kakeya maximal inequality in dimension four, in the weaker output $L^1(S^3)$ form
$$
\|K_{1/N}v\|_1\lesssim_\eta N^{1/3+\eta}\|v\|_3 ,
$$
where $K$ takes the supremum of **averages** over unit tubes of the given direction. See [Katz–Tao, New bounds on Kakeya problems, maximal estimate and discussion of the $p=(n+2)/2$ case](https://arxiv.org/abs/math/0102135), citing Wolff. It gives the same bound for the average supremum of line integrals of $|g_H|$, with input $\|(1+|x|)^2g_H\|_3$. Indeed reproduce the band-limited function by a Schwartz kernel at scale $1/N$, take absolute values and divide each line into unit pieces indexed by distance from the closest point to zero. The convolution is bounded by a summable sum of ball averages at scale $1/N$ translated by $j/N$, $j\in\mathbb Z^4$, with weights $C_M(1+|j|)^{-M}$. Integrating one such average on a unit piece costs a constant times a tube average, allowing a bounded number of tubes. The spatial weight supplies a summable inverse square in the piece index at cost $O((1+|j|)^2)$.

By (6) and the weighted supremum bound, the integral of the **cube** of this input norm over $w,l$ is $O(\tau^{-C}N^{-2})$. Therefore (5) integrated against the measurement discrepancy costs
$$
C\tau^{-C}\delta N^{1-1/3+\eta}.
\tag{7}
$$
We can fix $\eta=1/12$. The use of four-planes is essential here: the seven angular parameters do not give all three-planes of six-space.

## 4. The two longitudinal reflections

For each unwanted term it suffices, by (1) and boundedness of $Y_i$, to show that the pushforward of $W_\tau F(X)d\omega$ by $Y_i$ has $L^1$ norm $\lesssim \tau^{-C}N^{-\gamma_0}$ with some fixed $\gamma_0>0$.

For $Y_1$ the map to $(Y_1,a,p)$ is submersive by §2, so the density has form
$$
\int F(Y+2app^T)B(Y,a,p)\,da\,dp
$$
with smooth compact weight and polynomial norms. The unweighted translation average with separate bounded smooth weight in $(a,p)$ has Fourier multiplier $O((1+|y|)^{-1/2})$ times finitely many weight norms. Integrate first in $a$ and use $|\{p:|p^T y p|\le s|y|\}|\lesssim\sqrt{s}$ on the sphere, obtained by thickening to the unit annulus and slicing along a largest absolute eigenvalue. Expand $B$ in a Fourier series in $Y$ on a larger box; the multiplier estimates are summable by smoothness. Plancherel and (3) give a power saving in $L^2$ (split at $|y|=\sqrt N$), hence in $L^1$ on the bounded output. Interchanging $P,R$ gives the second case.

## 5. The transverse reflection

Write $Y=Y_3$. The joint pushforward in $(X,Y)$ has smooth density with polynomial bounds **on the incidence manifold**
$$
\operatorname{tr}(X-Y)=0,\qquad \det(X-Y)=\det(X+Y)=0.
\tag{8}
$$
Indeed $D=(X-Y)/2=cT$ and $B=(X+Y)/2=aP+bR$ vary independently on their regular cones by §2. The projections onto either endpoint are submersions because the three normals $I,nn^T,ww^T$ are independent. Denote the operator integrating $F(X)$ along the fiber at $Y$ with this density by $K$. We show power decay for $\|KF\|_2$.

On a fiber at $Y$, $n,w$ satisfy $n^TYw=0$. Conversely given such unit directions with $n,w$ nonparallel, $D$ is uniquely specified by
$$
Dn=0,\quad \operatorname{tr}D=0,\quad Dw=-Yw .
$$
In $n^\perp$ a traceless symmetric two-by-two matrix is determined by its action on the nonzero projection of $w$. Then $X=Y+2D$. This gives smooth charts up to finite sign choices, with polynomial losses, since the support also has $Y$ invertible and both matrices of rank two. In particular a fiber is parametrized by $n$ on the sphere and $w$ on the unit circle perpendicular to $Yn$.

Expand $\|KF\|_2^2$ with two points $X,X'$ on this fiber. Let $U(v)=vv^T-I/3$ and let $J$ be the squared four-volume of
$$
U(n),\ U(w),\ U(n'),\ U(w')
$$
in the five-dimensional traceless space. We give details of a uniform small-volume estimate. At fixed regular $Y,n,w$ the conditional measure in $n',w'$ where $J\le 2b$ is bounded by $C\tau^{-C}b^\theta$ for some $\theta>0$ and $0<b<1/10$.

First $J$ is not identically zero on the second fiber. Choose $n'$ generic so that $U(n')$ is outside the span of the first two (the rank-one traceless parts span the full traceless space), and $n$ is neither parallel nor orthogonal to $Yn'$. This is possible since $Y$ is invertible. For $L=(Yn')^\perp$ the $U(v)$ with $v$ unit in $L$ span a three-space, the traceless projection of $\operatorname{Sym}(L)$. It does not contain $U(n)$ because of the nonzero mixed block between $L$ and $L^\perp$. Hence it cannot be the span of the first three vectors, and some $w'\in L$ works.

For quantitative uniformity sample $n'$ and an independent unit $v$ uniformly and put $w'=Yn'\times v/|Yn'\times v|$. This gives precisely the uniform conditional circle law. Clear the denominator in $J$ by multiplying by $|Yn'\times v|^4$; the result is a polynomial of bounded degree on the two spheres. Its supremum has a polynomial lower bound in $\tau$ on the support: it is positive by the preceding argument, and its minimum over the compact constraints $|Y|\le C$, $|\det Y|,|n\times w|\ge c\tau^C$ is a positive semialgebraic function of $\tau$, hence bounded below by a power (one-variable semialgebraic growth). In bounded stereographic charts clearing denominators again gives polynomials of bounded degree. Each chart norm controls the global norm up to a fixed factor by finite dimensionality and analytic continuation. The polynomial sublevel inequality on a box (equivalently the multivariate Remez inequality) now gives the stated estimate, including the polynomial chart densities. One elementary proof is to choose a maximum point and a ray from it with at least the given volume fraction up to constants in relative one-dimensional length by polar integration, then interpolate at degree plus one separated points of the small-value subset of the ray.

Use a smooth cutoff to discard $J\le b$, retaining all of $J\ge2b$. The removed contribution to the squared norm is $O(\tau^{-C}b^\theta)$ by $2|F(X)F(X')|\le |F(X)|^2+|F(X')|^2$, symmetry, the conditional estimate and the bounded marginal in $X$.

On the retained part the projection $(X,Y,X')\mapsto(X,X')$ is submersive onto $\operatorname{tr}X=\operatorname{tr}X'$. In fact for prescribed endpoint variations with equal trace, the trace of the variation of $Y$ is fixed. The four linearized determinant equations in its traceless part have the four independent normals in $J$, up to signs and nonzero rank-two cofactor factors. Consequently the retained integral has a smooth compact kernel on the common-trace pair space with derivative bounds $C(\tau b)^{-C}$ by the chart argument of §2 (the nonzero cofactor factors are polynomially bounded below).

In orthonormal trace and traceless coordinates $(t,x)\in\mathbb R\times\mathbb R^5$, the latter kernel pairs $F(t,x)$ with $\overline{F(t,x')}$ and is smoothing in $x,x'$ alone. Its contribution is at most
$$
C(\tau b)^{-C}\|F\|_{L^2_t H^{-1}_x}\|F\|_2
\lesssim C(\tau b)^{-C}N^{-1}.
$$
The first inequality follows by duality using one kernel derivative in $x$ and compact support. The second follows by integrating (3) squared against $(1+|y_{\rm traceless}|^2)^{-1}$; the five-dimensional singularity after scaling is integrable. Taking $b=N^{-\epsilon_1}$ with sufficiently small fixed $\epsilon_1>0$ gives the required power gain in the squared norm and then in $L^1$ by bounded support. All constants here may lose a fixed power of $\tau$.

## 6. Conclusion

Sections 3–5 and (4) bound the integral of §1 by
$$
C\delta N\big(\tau^{\kappa/2}+\tau^{-C}N^{-\gamma_0}\big)
$$
with some $\gamma_0>0$, decreasing it to cover (7). Choose $\tau=N^{-\epsilon_2}$ for a sufficiently small fixed $\epsilon_2>0$ to obtain $\gamma>0$, say $\gamma<1$. The low-frequency test costs $O(\delta)$ by (1). Summing dyadic pieces through $N$ and bounding the omitted Lipschitz tail in supremum norm gives
$$
W_1(\mu,\nu)\lesssim \delta N^{3-\gamma}+N^{-1}.
$$
Optimizing yields $\alpha_*\ge1/(4-\gamma)>1/4$. The proof uses a power margin, not an explicit numerical improvement. It does not show that the known sparse-disk exponent is attainable as an inverse estimate.
