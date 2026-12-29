# A fixed-pair-mass infall criterion without a limiting flux

**Partial result for [PC-90863](https://github.com/OpenRSI-Foundation/physics-commons/issues/7208).** The two ordered envelopes need not be equal, finite or differentiable for the following reduction. It uses a mean streaming velocity only in the smooth regularized systems. Integrate along a moving separation **before** taking any regulator limit. In particular, no exchange of limiting pair flux with a derivative is needed.

The scaling and elementary bounds are from the problem. Pair conservation and its characteristics are classical (Davis and Peebles, [1977](https://doi.org/10.1086/190456); see also [arXiv:1707.01835](https://arxiv.org/abs/1707.01835) for the constant-infall exponent). Compare Haoyu Sun's [submission, Theorem 6](https://github.com/OpenRSI-Foundation/physics-commons/issues/8027), conditional on limiting flux hypotheses. The point here is a two-sided, four-envelope inversion for the specified ensemble and order of limits, not a new constant-infall law.

## Statement

Fix $n$ and write $\beta=2/(3+n)$. Use $D=(L,\ell,a_i,\sigma)$, and write $\mathcal L^\pm$ for exactly the nested upper or lower limits in the problem (first $\sigma$, then $a_i$, then $L$, finally $\ell$). At scale factor $a$ use the same definition of $C_D(r,a)$ as at 1 and put
$$
F_D(r,a)=r^3 C_D(r,a).
$$
Fix **any** $q>0$. For sufficiently large $L$ define $R_D(a)$ by $F_D(R_D(a),a)=q$. This is a quantile of the ensemble pair measure, not an average of sample quantiles. Let $h_D(r,a)$ be minus the pair-weighted mean radial relative velocity in comoving coordinates per unit $\log a$, divided by $r$, on the separation sphere. For $A>1$ set
$$
B^\pm(A)=\mathcal L^\pm\left[\frac{1}{\log A}
\int_{a_i}^{A} h_D(R_D(a),a)\,\frac{da}{a}\right].
$$
For either choice of sign, and independently for either $\operatorname{Lim}=\liminf$ or $\limsup$,
$$
\boxed{\displaystyle
\min\left\{3,\operatorname{Lim}_{r\downarrow0}\frac{\log C_n^\pm(r)}{\log(1/r)}\right\}
=\mathcal G\left(\operatorname{Lim}_{A\to\infty} B^\pm(A)\right),
\qquad \mathcal G(t)=\frac{3t}{\beta+t},\quad \mathcal G(+\infty)=3 .}
$$
The cap only affects an identically infinite envelope; a separate test for that case is given below. The arguments of $\mathcal G$ are nonnegative. Thus the task at this $n$ is equivalent to the two inequalities
$$
\limsup_{A\to\infty} B^+(A)\le1,\qquad
\liminf_{A\to\infty} B^-(A)\ge1 .
$$
If $r^3C_n^+(r)<q$ at some radius, the lower integration endpoint can also be replaced by 1, so only infall from time 1 onwards need be estimated. Such a fixed $q$ can always be chosen if $C_n^+$ is finite at one radius. Without that proviso the original formula includes early-time concentration. The denominator is always $\log A$.

## Regularized characteristics and expectation

Let $H=\dot a/a$ and $j(x)=\int p f(x,p)\,dp/(a^2 H)$. Then $\partial_{\log a}\rho=-\operatorname{div}j$. For $y=x+r\theta$, use
$$
h_D=-\frac{\mathbb E\int dx\,d\theta\ \theta\cdot
[\rho(x)j(y)-j(x)\rho(y)]}
{r\,\mathbb E\int dx\,d\theta\ \rho(x)\rho(y)} .
$$
All spatial integrals are periodic and $d\theta$ is sphere area. Differentiation of the ball pair count using continuity in both variables gives
$\partial_{\log a}F_D=h_D\,r\partial_r F_D$.
The denominator is positive: for each realization, the map taking initial position with initial momentum at the center of the prescribed velocity bump to final position is homotopic to the identity by the characteristic flow. It is onto by degree one. Thus at every position $f$ is positive at some momentum and $\rho>0$.

Here are details justifying ensemble differentiation rather than assuming a uniform bound on the random density. Work only on $[a_i,A]$ at fixed regulators. Put $P=\iint |p|^2 f$, $U=\|f\|_\infty$, $K=P/(2a^2)$, $W=\frac12\int\Phi(\rho-1)\le0$, using total energies. Momentum splitting at a variable radius gives
$$
\|\rho\|_{5/3}\lesssim U^{2/5}P^{3/5},\qquad
\left\|\int |p| f\,dp\right\|_{5/4}\lesssim U^{1/5}P^{4/5}
$$
by balancing the inner-ball estimate against the local second moment. Liouville preserves $U$. The periodic Sobolev inequality and interpolation with fixed mass give
$$
|W|\le C\|\rho\|_{6/5}^2\le C U^{1/3}P^{1/2}.
$$
Constants here can depend on all regulators and $A$. The Layzer-Irvine identity $(a(K+W))'=-K$ (prime in $a$) follows by integration by parts: in log time the kinetic derivative is $-2K-\int j\cdot\nabla\Phi$ and the potential derivative is $-W+\int j\cdot\nabla\Phi$. Thus $K\le K_i+|W|$ and $\sup P\le C(K_i+U^{2/3})$. These bounds have all finite moments: $K_i$ is bounded by a constant times $1+\|\psi\|_\infty^2$ by fixed mass, and $U\le C\exp(2a_i\|\delta_1\|_\infty)$, so use Gaussian exponential integrability at fixed cutoff and box.

For the actual sharp sphere, the classical Littman-Strichartz spherical averaging estimate in dimension three $L^{4/3}\to L^4$ (see the Euclidean theorem recalled in [arXiv:1804.09845](https://arxiv.org/abs/1804.09845)) interpolates with $L^1\to L^1$ at weight $4/5$ to give $L^{5/4}\to L^{5/2}$. It applies on the torus locally uniformly for $0<r<L/2$ by scaling and extending over neighboring copies of a fundamental box. Hence absolute shell flux is controlled by $C\|\rho\|_{5/3}\|j\|_{5/4}$ using absolute values, and the shell density by $C\|\rho\|_{5/3}\|\rho\|_{5/4}$. These are integrable dominating bounds on compact radius intervals, so the classical sample derivatives pass through expectation and are continuous.

The cube count of the problem gives $C_D\ge c>0$ uniformly in time: divide each side into $\lceil 2\sqrt3 L/r\rceil$ parts and count within-cell pairs by Cauchy-Schwarz. Thus for large $L$ the strictly increasing $F_D$ crosses $q$ at a unique radius $\le(q/c)^{1/3}<L/2$. Implicit differentiation now yields
$$
\int_{a_i}^A h_D(R_D(a),a)\,\frac{da}{a}
=\log R_D(a_i)-\log R_D(A). \tag{1}
$$
At fixed box and cutoff $R_D(a_i)\to q^{1/3}$ as $a_i\downarrow0$, independently of $\sigma$: the initial density converges uniformly samplewise to one, and the pair count is bounded by $3L^3/(4\pi)$. Bracket the root by two fixed radii to pass to the inverse. Hence the first term can be replaced by $(\log q)/3$ inside either nested limit.

## Inversion without assuming that a limiting quantile exists

Write $F^\pm(r)=r^3 C_n^\pm(r)$. The exact scaling from the question gives
$$
\mathcal L^\pm F_D(A^\beta r,A)=A^{3\beta}F^\pm(r).
$$
Indeed scale the time-one system by $a\mapsto Aa$, $x\mapsto A^\beta x$, $p\mapsto A^{1/2+\beta}p$, $\Phi\mapsto A^{2\beta-1}\Phi$, and divide $f$ by the momentum Jacobian. The Gaussian field scales in law by $A^{-1}$ and all four regulator changes are independent constant multiples at fixed $A$.

Define $Y^\pm(s)=\mathcal L^\pm[-\log R_D(A)]+\beta\log A$, where $A$ is fixed by $q A^{-3\beta}=e^{-s}$ (use sufficiently large $s$). Equivalently, by (1),
$$
Y^\pm(s)=s/3+B^\pm(A)\log A .
$$
For every fixed $x>0$ the following weak brackets hold **with the same sign on both sides**:
$$
F^\pm(e^{-x})>e^{-s}\ \Longrightarrow\ Y^\pm(s)\ge x,\qquad
F^\pm(e^{-x})<e^{-s}\ \Longrightarrow\ Y^\pm(s)\le x. \tag{2}
$$
Before limits this is just the root comparison at radius $A^\beta e^{-x}$. It survives nesting: for a limsup strictly above threshold take a subsequence above, and for a limsup strictly below use the eventual bound; for liminf interchange these two arguments. Repeat at each stage. Equality needs no rule. In particular one must not replace the envelope of an inverse by an exact inverse at a plateau.

Fix a sign and write $D(x)=-\log F^\pm(e^{-x})$. If $F^\pm$ stays bounded away from zero at small radius (including infinity), (2) gives $Y^\pm(s)=+\infty$ for large $s$ and the capped slope is 3. The uncapped slope is infinite exactly in the identically infinite case: this happens iff $\mathcal L^\pm[-\log R_D(1)]=+\infty$ for every positive integer $q$. Indeed the same root comparison at time one forces this divergence if all radii have infinite pair mass, and any finite value of $F^\pm(r)$ gives a finite upper bound $-\log r$ on that ordered limit for $q>F^\pm(r)$. Otherwise, when the small-radius pair mass tends to zero, $D(x)\uparrow\infty$ since $F^\pm$ is nondecreasing in radius, and $D(x)\le3x-\log c$. Put $d_-=\liminf D(x)/x$, $d_+=\limsup D(x)/x$. Then
$$
\liminf Y^\pm(s)/s=1/d_+,\qquad \limsup Y^\pm(s)/s=1/d_- ,
$$
with reciprocal zero interpreted as infinity. Indeed $D(x)\le(d_++\eta)x$ eventually gives $Y^\pm(s)\ge s/(d_++2\eta)$; the eventual lower bound gives the opposite estimate with $d_--2\eta$ when positive. For sharpness take subsequences approaching $d_+$ and $d_-$ and set respectively $s=D(x)-1$ and $s=D(x)+1$ in (2). Since $\log A/s\to1/(3\beta)$ and the slope at $e^{-x}$ is $3-D(x)/x$, this proves the formula for finite envelopes, including the case of a nonzero limiting pair atom.

If $C_n^+$ is finite, the elementary finiteness dichotomy in the statement makes it finite everywhere. Moreover (2) at time one, or direct comparison, bounds $\mathcal L^+[-\log R_D(1)]$ above whenever $F^+(r)<q$ for some $r$. Together with $R_D(1)\le(q/c)^{1/3}$ this permits changing the integration endpoint to 1 at cost $O(1/\log A)$ for such $q$.

For Milestone 3 one needs exactly a positive upper long-time infall average for some $n$. For Milestone 2 compare the upper and lower transformed values at the respective indices, restoring infinity by the integer test before making a strict comparison. None of this evaluates the infall integrals. In particular it does not prove stable clustering, memory, or even a strictly positive slope. It separates those dynamical questions from regularity of a putative limiting velocity field.
