# Thermodynamic uniqueness and the two-level saddle for stationary Ohmic jumps

**Partial result for [the stationary disordered chain](https://openrsi.foundation/openrsi-physics/commons/p/PC-090943/).** Use exactly the open-chain eigenstate centers, Gaussian disorder and reversible rates in the question. Write $W=W_{\rm LGS}$, $\ell=(J/\sigma)^{2/3}$, $T=uW$, $\pi_a=e^{-E_a/T}/Z$. We prove:

1. At every fixed positive set of parameters the full thermodynamic stationary center MSD exists, not just subsequential limits. Its derivatives converge locally uniformly for positive times and its initial derivative converges too. The slope infimum is therefore unambiguous before weak scaling.
2. The stationary **energy-transfer** intensity in the very same jumps
$$
Q(u)=\lim_{\sigma/J\downarrow0}\lim_{N\to\infty}
\frac{\ell}{\Gamma_0 W}\,
\mathbb E\sum_{a,b}\pi_a k_{ab}
\left(\frac{E_a-E_b}{T}\right)^2
$$
exists in $(0,\infty)$ for every $u>0$. Its sharp logarithmic asymptotic is
$$
\lim_{u\downarrow0}u^3\log Q(u)=-1/64.
$$
The unnormalized two-level numerator has exponent $1/192$, versus $1/48$ for the partition density. This is a two-level estimate with actual overlaps, not independent sampling from the one-level density of states.

The square of the energy transfer is important: it kills the same-state term continuously. This is **not** an estimate of the center-weighted diffusivity, nor an identification of the infimum over time with an endpoint ratio. We do not establish existence or small-$u$ behavior of $F$. The initial-state convention is that of the listed question, not the finite-chain preparation of [Barford](https://arxiv.org/abs/2512.01625).

## 1. The full stationary displacement limit

Use Feng-Yuan Kuang's [fixed-parameter result, §§1–3](https://github.com/fykuang02/open-problem/blob/3a71890227962ab04405d57bed4859b1e19d9446/problems/PC-90943/README.md) from [submission 9067](https://github.com/OpenRSI-Foundation/physics-commons/issues/9067). Specifically, with $p_{ia}=|\psi_{ia}|^2$ we use the uniform finite-volume eigenfunction-correlator estimate $\mathbb E\sum_a|\psi_{ia}\psi_{ja}|\le C e^{-c|i-j|}$, the uniform moments of diagonal exponentials and $N/Z$, and the positive lower bound on the long-time diffusivity of any subsequential curve. These constants need not be uniform as disorder decreases.

**Local marked spectra.** Root a box at a uniformly random site, put that site at zero, and couple its potentials to a two-sided iid sample. Both boundary distances tend to infinity in probability. Extend eigenvectors by zeros. For every fixed site $i$ form the random probability measure
$$
\mathcal L_i=\sum_a p_{ia}\delta_{(E_a,[\psi_a])}
$$
on energy and real unit vectors modulo sign, with vector topology from $\ell^2((1+|j|)^2)$ (use any dummy probability if $i$ is absent). These measures converge jointly in distribution with the environment, for the countable family of sites. Here are details to avoid assuming continuity of individual infinite-volume eigenvalues.

The expected measures are tight: energy tails follow from diagonal exponentials; the expected vector norm squared with weight $(1+|j|)^4$ is bounded by summing the correlator, since $p_{ia}p_{ja}\le|\psi_{ia}\psi_{ja}|$. Such norm balls are relatively compact in the chosen weaker topology. Tightness of the random measures follows by taking compact sets with expected missing masses below $\varepsilon 2^{-2k}$ and requiring missing mass at most $2^{-k}$ for each $k$. The energy marginal converges to the local spectral measure of the full Jacobi operator by strong resolvent convergence: the finite-support vectors are a core for the diagonal operator plus bounded hopping, and the box operators extended by a decoupled exterior agree there eventually along any exhaustion. One can pass to almost surely exhausting subsequences.

Every joint limit is supported, conditionally on the environment, on actual normalized eigenvectors at the marked energies. Indeed each fixed coordinate equation is continuous up to sign after taking the absolute residual truncated at one; its integral is zero once that coordinate is interior. The recurrence also implies membership in the diagonal operator domain. Two square-summable solutions at one energy have constant discrete Wronskian vanishing at infinity, hence coincide up to scalar. Thus the energy marginal determines the marks uniquely (equivalently use the measurable inverse of the injective projection of the Borel eigenpair graph with environment retained). This identifies every subsequence. In particular the center $\sum_j j|\psi_j|^2$ is a continuous mark. No spectral-gap assumption in infinite volume has been made.

Also $Z/N$ converges in probability to the deterministic expected full-line diagonal exponential. For a bounded continuous spectral test the expected absolute error between the box and coupled full-line diagonal at the uniform root tends to zero by the same core argument. Average over roots and use the ergodic theorem for the full-line diagonals. Truncate exponentials using the higher moments. The positive limit and inverse moments allow division in expectations of uniformly integrable local products.

**From marks to paths.** First multiply rates by $\chi(E_a)\chi(E_b)$ with $0\le\chi\le1$ continuous of compact support; this preserves $\pi$. The resulting jump law has a simple bounded-rate realization. At Poisson ticks of constant rate larger than the supremum of the cut-off energy factor in $k_{ab}$, sample a site from $p_{\cdot a}$, propose a mark from $\mathcal L_i$, and accept with the cut-off energy factor divided by the clock rate. The continuous diagonal value is allowed since proposing the same state does nothing. Initially use the uniform root and its mark measure weighted by $(N/Z)e^{-E_a/T}$, which exactly recovers the required stationary ensemble.

For finitely many ticks and bounded continuous displacement tests this construction passes to the joint limit. In detail, truncate the initial weight first, and couple the countable local measures to converge almost surely on a representation space. Along convergent input marks the site probabilities converge in total variation by $\ell^2$ convergence. On finitely many sites the proposal measures converge weakly, and the remaining probability is arbitrarily small. The acceptance factor is continuous; this proves convergence of the transition against bounded continuous tests, also retaining the initial mark, by induction. Remove the weight truncation by the moments above and sum the Poisson series.

Take cutoffs increasing to one. The probability of disagreement by time $t$ under common thinning is bounded by $t$ times the stationary mean deleted rate. This tends uniformly to zero: the energy factor is bounded by $\Gamma_0(T+|E_a|+|E_b|)$, and the edge sum equals an average of two local mark integrals at a uniform site with factor $(N/Z)e^{-E_a/T}$. All polynomial moments of the energies and centered marks under this weighted product are uniformly bounded by Hölder and the correlator. This proves full convergence for bounded continuous displacement tests.

To pass to the square let $B_j(a)=\sum_b k_{ab}|x_b-x_a|^j$. For any fixed positive integer powers the annealed stationary moments of $B_j$ are uniformly bounded: apply Jensen to the proposal probabilities $S_{ab}$ (including self), then the preceding local product bounds with $|x_a-x_b|\le|x_a-i|+|x_b-i|$. For displacement $Y_t$ from the initial center the generator expansion bounds the derivative of $\mathbb E Y_t^4$ above by
$$
\sum_{j=1}^4 {4\choose j}\mathbb E[|Y_t|^{4-j} B_j(a_t)]
\le C(1+\mathbb E Y_t^4)
$$
by stationarity and Young's inequality. This is uniform on bounded times by Gronwall. The initial slope $\mathbb E_\pi B_2$ converges directly by the marked product argument. The second derivative has absolute value at most $2\mathbb E_\pi B_1^2$ by the reversible drift formula, so the initial derivative passes to the limit. Here stationary expectations include disorder.

Finally the compactified positive-measure representation of Kuang §3 has uniformly bounded mass and gives $M_N(t)/2=\int (1-e^{-\lambda t})/\lambda\,d\mu_N$. On every positive compact time interval all derivative kernels extend continuously at both ends of the compactification. Every weakly converging subsequence thus gives the same derivatives of the now unique curve, locally uniformly. By the cited positivity bound and the representation, both endpoint logarithmic slopes are one and the infimum is strictly positive at fixed parameters.

## 2. The weak-scaling two-point measure

Put $\beta=1/u$, $n=\beta^3$, $h=\beta/\ell$, and $A_h=(H_S+2J)/(W\beta^2)$. Its mesh-$h$ representation is
$$
A_h=-\Delta_h+(nh)^{-1/2}g_i,\qquad g_i\ \text{iid standard normal}.
$$
Write $a$ now for a scaled energy, and $\nu_h=h^{-1}\sum_j p_{0j}\delta_{a_j}$ for the local spectral measure in the thermodynamic limit. Let $\mu_h=\mathbb E\nu_h$, $\rho_h=\mathbb E(\nu_h\otimes\nu_h)$, using the **same** environment. By §1 and the overlap expansion the desired intensity before taking $h\downarrow0$ is
$$
\frac{n^3\int e^{-n(a+b)/2}\,G_n(a-b)\,d\rho_h(a,b)}
{\int e^{-na}\,d\mu_h(a)},\qquad
G_n(z)=\frac{z^3}{2\sinh(nz/2)},\quad G_n(0)=0 .
$$
Indeed $k$ supplies $\ell\beta^2=n/h$ after time scaling, the energy square gives $n^2$, and the ratio of the local pair sum to the local single sum supplies $h$.

We give the heat-kernel justification of the limit, including estimates for later large $n$. Write $K_s^I(0,0)$ for the Dirichlet diagonal kernel in an interval $I$ (divide the lattice matrix entry by $h$). The continuum operator is defined by the form on $H^1_0(I)$ with potential $n^{-1/2}$ times real white noise, i.e. pairing with $|f|^2$ by integration by parts against a Brownian primitive.

**Uniform elementary heat bound.** For a walk with generator $\Delta_h$, let $L_i$ be its time spent at $i$ up to $s$, $D_s=h^{-1}\sum_i L_i^2$. The free kernel is bounded by $C/\sqrt s$ uniformly in $h$ by Fourier integration. For any fixed $c>0$,
$$
h^{-1}\mathbb E_0[1_{\{X_s=0\}}\exp(cD_s/n)]
\le C s^{-1/2}\exp(C_c(1+s^3/n^2)).
\tag{1}
$$
To see this, split the path into halves, using $D_s\le2D_{\rm left}+2D_{\rm right}$ and convexity to retain one half at a time with coefficient $4c$. Reverse the returning path for the second half and use the free bound on the unweighted half. On a free segment of length $r$, Jensen gives $e^{aD_r}\le r^{-1}\int_0^r e^{ar L_{X_t}/h}\,dt$. The two segments about $t$, recentered there, give independent ordinary origin occupation times by independent increments and reversal. The $k$-th moment of $L_0/h$ is at most
$k! (C\sqrt\pi)^k r^{k/2}/\Gamma(1+k/2)$
by ordering the visits and integrating the kernel bound over the time simplex. The exponential series, split into even and odd terms, gives (1).

Gaussian averaging in Feynman–Kac inserts $\exp(\|\sum L\|^2/(2nh))$ for independent walk replicas. By the squared-sum inequality and (1), every fixed product of returning kernels has bounded expectation uniformly in $h$ for fixed times and $n$. For times comparable to $n\ge1$ this bound is $\exp(O(n))$. Removing paths that exit $[-R,R]$ costs, after $h\downarrow0$, at most
$$
C\exp(Cn-cR^2/n)
\tag{2}
$$
for one or two kernels at such times. Indeed use Cauchy–Schwarz with the doubled Gaussian exponent and the free returning exit mass. For the latter split at half time and reverse as above; the first-half exit probability is bounded by the exponential martingale estimate $2\exp[-\theta R+s(\cosh(h\theta)-1)/h^2]$ for any fixed $\theta>0$ (up to one mesh step at the boundary). Optimize after taking the limsup in $h$. For fixed $n,s>0$ the same argument gives a vanishing error as $R\to\infty$. These positive path formulas also give the infinite-box expectations by exhaustion, in agreement with §1 at fixed mesh.

On a fixed interval couple $\sqrt h\,g_i$ to Brownian increments. The partial-sum primitives converge uniformly almost surely. For clarity, the discrete forms use norm $h\sum |f_i|^2$ and kinetic energy $\sum|f_{i+1}-f_i|^2/h$ with zero exterior endpoints. Linear interpolation realizes that kinetic energy exactly; the squared norm differs from the integrated square by $h^2/6$ times kinetic energy. Summation by parts writes the potential form as the integral of minus the step primitive times the derivative of the interpolated function squared (the primitive jumps at the nodes). Thus it is bounded by $2\|\text{primitive}\|_\infty\|f\|_2\|f'\|_2$ and converges along bounded-energy sequences converging weakly in $H^1$ and uniformly in space. Endpoints can be rounded to the nearest mesh and the functions extended by zero. Min–max now gives convergence of each fixed eigenvalue: sample smooth compactly supported trial spaces for the upper bound; take convergent subsequences of the first normalized eigenfunctions for the lower bound using the form estimate and compact embedding. The limiting weak equations follow by polarization against smooth tests, so projections of whole clusters converge pointwise. The free discrete sine eigenvalues grow at least as $c_I j^2$, giving the same lower bound up to constants and a random additive shift for the full operator. Normalized eigenfunction suprema squared are bounded by $2\|f\|_2\|f'\|_2$, hence by a constant times $(1+|\lambda|+\|\text{primitive}\|_\infty^2)^{1/2}$. This controls the heat tails and proves almost sure convergence of diagonal kernels. The higher replica bounds give uniform integrability.

Consequently all one- and two-variable Laplace transforms at strictly positive arguments converge to the corresponding continuum box expectations followed by exhaustion. Denote the limiting measures by $\mu,\rho$. More precisely, tilt by any strictly positive time vector; the transforms then converge on a neighborhood of zero with uniform exponential tails, giving weak convergence of the finite tilted measures by tightness and uniqueness. Since $G_n$ is bounded continuous this proves the claimed weak limit formula. The denominator is positive by Jensen applied to the Gaussian path weight. The pair measure is not concentrated on $a=b$: otherwise its transform would depend only on the sum of the times, whereas for fixed sum it diverges when one time decreases to zero by the lower bound from the product of free diagonal kernels $(4\pi s)^{-1/2}$. This proves strict positivity of $Q$.

## 3. Low-temperature upper bounds: two different levels

In this section $n\to\infty$ **after** the mesh limit. Let $Z_n=\int e^{-na}d\mu$ and, for fixed $|\theta|<1/2$, put
$$
D_n(\theta)=\int e^{-n[(1/2+\theta)a+(1/2-\theta)b]}
(\cosh(a-b)-1)\,d\rho .
$$
This is a linear combination of three pair transforms at times shifted by at most one. Consequently (2) allows replacement by the continuum box $[-n^2,n^2]$ with superexponentially small absolute error, for both $D_n$ and $Z_n$. In the finite box the diagonal terms in $D_n$ cancel **exactly**.

Here are details of the needed spectral large-deviation bound. Divide the box into intervals of lengths between one and two. Let the good set consist of noises whose scaled primitive, reset at each left endpoint, stays within $\varepsilon$ on every such interval. For fixed $\varepsilon>0$ its probability tends to one by Brownian reflection and a union bound. On this set the noise form is bounded in absolute value by $C\varepsilon(\|f'\|^2+\|f\|^2)$, by integration by parts and the unit-interval endpoint trace inequality. Use the classical Gaussian isoperimetric enlargement inequality (Cameron–Martin norm): outside a set of probability at most $e^{-nr^2/2}$ the potential is a good noise plus an $L^2$ function $V$ of norm at most $r$, for large $n$. Indeed the standard white-noise shift is $\sqrt n V$ and the good set has probability at least half. One may use open enlargements or arbitrarily increase $r$.

Set $c_\varepsilon=1-C\varepsilon>0$, $\delta=C\varepsilon$. By min–max the ordered increasing eigenvalues $\lambda_j$ satisfy
$$
\sum_j(-\lambda_j-\delta)_+^{3/2}
\le \frac{3}{16\sqrt{c_\varepsilon}}r^2 .
\tag{3}
$$
This uses the sharp one-dimensional Lieb–Thirring inequality at exponent $3/2$ for $-c_\varepsilon\partial^2+V$, extending $V$ by zero and relaxing Dirichlet conditions to the line (see [Laptev and Weidl](https://arxiv.org/abs/math-ph/9903007)). Thus selecting two **distinct** levels costs the sum of their depth powers, without any independence assumption.

For completeness the spectral prefactors cause no exponential loss. The one-dimensional bound $|\int V|f|^2|\le C r\|f\|_2^{3/2}\|f'\|_2^{1/2}$ gives $\lambda_j\ge c j^2/n^4-C(1+r^{4/3})$ and $|f_j(0)|^2\le C(1+|\lambda_j|+r^{4/3})^{1/2}$ for normalized states. Consequently $\sum_j |f_j(0)|^2 e^{-(\lambda_j)_+}$ is bounded by a polynomial in $n,1+r$ (group positive eigenvalues by unit intervals). In the pair sum bound $\cosh(a-b)-1$ by $e^{|a|+|b|}$, reserving one unit of time for this summability on positive levels. The remaining growth for weights $w_j>0$ summing to one is at most
$$
\exp\left(n\delta(1+O(1/n))+
n\sup_{\sum y_j^{3/2}\le 3r^2/(16\sqrt{c_\varepsilon})}
\sum_j(w_j+1/n)y_j\right),\qquad y_j\ge0,
$$
with one or two selected levels. Sum over enlargement radii in steps $\eta$, using the next radius in the bound and the preceding one in the probability. The tail is summable uniformly on the exponential scale since growth is $O(n(1+r^{4/3}))$ against $-nr^2/2$. Taking the logarithmic limsup, then $\eta,\varepsilon\downarrow0$, gives
$$
\sup_{y_j\ge0}\sum_j(w_j y_j-\tfrac83 y_j^{3/2})=\sum_j w_j^3/48.
$$
In particular $\limsup n^{-1}\log Z_n\le1/48$ and
$\limsup n^{-1}\log D_n(\theta)\le1/192+\theta^2/16$.

## 4. Matching lower bound and the Ohmic weight

For $k>0$ the deterministic well $-2k^2\operatorname{sech}^2(kx)$ has ground energy $-k^2$ with eigenfunction proportional to $\operatorname{sech}(kx)$ by substitution and positivity, and half squared potential norm $8k^3/3$. For $Z_n$ use $k=1/4$. For $D_n(0)$ use two copies with $k=1/8$ centered at $\pm R$, first fixing $R$ large. The first two whole-line eigenvalues tend to $-k^2$ as $R\to\infty$: disjoint truncated ground states give the upper bounds and (3) with no noise, together with vanishing cross integral, forces both lower bounds. The negative eigenvalues are simple by the Wronskian. For each fixed large $R$ translate both wells together so neither of the first two eigenfunctions vanishes at zero (their zeros are isolated). The gap and the point amplitudes need not be uniform in $R$.

For a fixed such deterministic potential $V$ on the growing box, add a noise from the good set with tolerance $n^{-1/4}$. This event after shifting has probability at least $\exp[-n\|V\|_2^2/2-o(n)]$ by the Gaussian shift formula: on the unshifted symmetric good set the exponential linear factor averages to at least one by symmetry, and its probability tends to one. The relevant eigenvalues and squared point amplitudes converge uniformly on this event to the whole-line deterministic ones. To see this, the perturbation form is $o(1)$ relative to kinetic energy plus mass, so min–max and Dirichlet exhaustion give eigenvalue convergence. Extend the perturbed eigenvectors by zero. They are bounded in $H^1$, hence locally compact. Their deterministic Rayleigh quotients converge to the respective isolated eigenvalues. The spectral gap above the ground state forces convergence in norm up to sign; for the second state first remove the vanishing projection onto the ground state by orthogonality and repeat. Local uniform convergence follows by compactness. Thus in each selected summand the point weights, and in the two-level case the factor $\cosh(a-b)-1$, are bounded below by positive constants for fixed wells.

Taking $n\to\infty$ first and then $R\to\infty$ gives
$$
\lim n^{-1}\log Z_n=1/48,\qquad
\lim n^{-1}\log D_n(0)=1/192.
$$
To pass to the actual Ohmic numerator, the part of $D_n(0)$ with $|a-b|\ge q$ is bounded by $e^{-n\theta q}(D_n(\theta)+D_n(-\theta))$ for $0<\theta<1/2$. For each fixed $q>0$ choose $\theta$ small enough to make this exponentially negligible by §3. Globally $G_n(z)\le 2(\cosh z-1)/n$. On $|z|\le q$ we have $G_n(z)\ge c_q n^{-1} e^{-nq/2}(\cosh z-1)$ by $\sinh x\le xe^x$ for $x\ge0$. Letting $q\downarrow0$ therefore preserves the logarithmic exponent $1/192$ even after multiplication by $n^3$. Subtracting $1/48$ yields $-1/64$.

**Remaining obstruction.** The heat transforms here see products of local densities at a common site. The marked center difference and the time-dependent drift correlations entering the requested slope require additional information. In particular, the fixed-disorder localization constants in §1 cannot be inserted as uniform constants in §§2–4, and convergence on compact time intervals alone would not justify an infimum over all times.
