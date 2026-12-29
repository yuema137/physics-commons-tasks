# Commensurate hole doping obstructs smooth gated Coulomb energies

Partial negative result for the [continuous Bloch version of PC-91300](https://github.com/OpenRSI-Foundation/physics-commons/issues/11282). Use its spin convention, cells, mean one and potential constraints. Write $\langle\cdot\rangle$ for cell average, and use normalized spatial norms. Set $G=2\pi/a_0$, $k_F=(3\pi^2)^{1/3}$. Consider
$$
T=T_{\rm reg}+\frac{k_F}{2}\int A[\rho](r)|E[\rho](r)|^2\,dr,\qquad
E=\nabla(-\Delta)^{-1}\chi(|\nabla|)(\rho-1),
$$
where the last multiplier means a bounded real radial cutoff equal to one below $k_F/2$ and zero above $k_F$. Only the mean-one slice matters. Even a **spatially varying, signed, nonanalytic** gate is allowed.

Here are precise regularity hypotheses, with no assumptions on metallic uniqueness sets. Put $\phi=\cos(qx)$, $q=G/m$. On the test families below require:

* The per-volume derivative of $T_{\rm reg}$ along $\phi$ is bounded, and tends to zero for the modulated undoped insulator.
* $A$ has bounded normalized $L^2$ derivative along $\phi$, and is uniformly continuous in normalized $L^2$ under $C^2$-small density changes on these families, including comparison with the corresponding unmodulated density. It respects primitive translations and replication. Its unmodulated primitive average tends to the undoped one as the primitive period tends to $a_0$ along the dopings below.

The conclusion is
$$
\limsup_m\sup_{v\in\mathcal V_m^\infty}\mathcal E_P^\infty(T;\rho_v^\infty)
\ \ge\ 1/(4\sqrt2)>1/16 .
$$
This applies regardless of the additive part of the full derivative and even without demanding its positivity. It includes the regular part of the question's Lemma 1 and gates formed by arbitrary smooth multivariate functions of finitely many averaged smooth local features of the three inputs, with or without additional pointwise smooth dependence on these inputs. Indeed all local inputs and their directional derivatives stay in compact sets. It also permits averaged features of finite scalar multiplier stacks with uniformly bounded symbols continuous at every nonzero frequency, fixed zero-mode values, and bounded Lipschitz nonlinearities with bounded first derivatives. Normalized Parseval gives the required continuity and derivative bounds on each cell. After identifying primitive cells, symbol continuity gives convergence at each fixed reciprocal index; uniform boundedness then gives strong convergence on fixed inputs by dominated convergence and on convergent inputs by the triangle inequality. Iterating gives continuity of the primitive averages. For Lemma 1's regular part the forward derivative estimate there uses the undoped perturbation's $C^2$ convergence and the uniformly smooth primitive Bloch envelopes of the unperturbed tangent. No identity theorem is involved.

In contrast, Lemma 2 in the question requires a scalar real-analytic gate nonconstant in its feature along a specified metal branch. We exclude switching on this pole at the insulating test even by flat bumps or by multivariate gates constant on that entire branch. The issue is **not** a finite-cell alias. The proof does not address nonlinear processing of the singular field itself or arbitrary cascades of poles.

## A strictly admissible reference

Take $v_0=-4\sum_{j=1}^3\cos(Gx_j)$, a translate of the proposed test. The attached `mathieu-strip-v2.py` uses only integer and rational arithmetic. Here are the details supporting its bounds, so numerical band or density assertions in the question are not needed.

In one dimension the Bloch Jacobi matrix has diagonal $\alpha(n+t)^2$, $\alpha=G^2/2$, off-diagonal $-2$, $0\le t\le1/2$ by symmetry. We use the standard one-dimensional Floquet band ordering (e.g. Eastham, *The Spectral Theory of Periodic Differential Equations*, Ch. 2): the first band increases from periodic to antiperiodic and the second has its minimum at the antiperiodic end. The code brackets $\alpha$ by Machin's formula and the alternating arctangent series. For a trial energy $e\le1.1$ the positive tail ratios outwards on either side of zero satisfy
$$
r_n=2/(\alpha(n\pm t)^2-e-2r_{n+1}),\qquad n\ge1 .
$$
They are twice the first diagonal entry of the corresponding outward half-line resolvent. From $n=4$ on they are between zero and $1/50$ by the diagonal lower bound minus four. The remaining denominators are positive by substitution at the smallest possible diagonal and largest energy and tail (the negative branch at $t=1/2$). Schur complementation thus tests the ground level by the sign of $\alpha t^2-e-2(r_1^-+r_1^+)$. Replacing the tail by its upper bound and $\alpha$ by its lower bound gives a lower root, and conversely for the upper root. Bisection with checked endpoint signs gives the first band inside $(-0.62,0.97)$. At $t=1/2$ retain the two central sites $-1,0$: eliminating the two exterior tails at $4.89$ subtracts at most $4/(9\alpha/4-4-4.89)$ from each diagonal, so the upper eigenvalue of this Schur complement is positive. Hence the second band starts above $4.89$. The three-dimensional gap exceeds $4.89-2(0.62)-3(0.97)=0.74$.

For each of 256 subintervals $[l,h]$ the code uses the upper first energy at $h$ and bounds the two outward ratio chains from above using $h$ on the negative side, $l$ on the positive. Set the central Fourier coefficient to one. With $M_\pm$ the resulting bounds on absolute tail sums (geometric after the third coefficient), the squared modulus after normalization to cell **mean** one lies between
$$
\frac{(1-M_+-M_-)_+^2}{1+M_+^2+M_-^2}
\quad\text{and}\quad (1+M_++M_-)^2 .
$$
The averaged bounds rounded outwards are $1688272359/6400000000$ and $29705661927/12800000000$. Their cubes strictly clear $1/64$ and $16$ respectively: the filled first product band gives the product of three one-dimensional averages since $2/a_0^3=1$. All potential bounds have strict slack, also after adding $\lambda\cos(qx)$ for $|\lambda|\le1/4$ and large $m$.

## Local convergence used below

For smooth bounded potentials with uniformly bounded derivatives of every order, convergence on compact sets with all derivatives and convergence of the energy cutoff imply local $C^2$ convergence of the spin-doubled projector diagonal when the limiting Hamiltonian has no atom at the limiting cutoff. Indeed bounded multiplication converges strongly, yielding strong resolvent convergence and then strong spectral projection convergence at continuity points. The projector ranges have uniform $L^2\to H^s$ bounds for every fixed integer $s$ by bounded energies and elliptic regularity. Applying Sobolev evaluation on both sides of $P=P^2$ bounds all fixed kernel derivatives uniformly; compactness and distributional convergence identify the limit. The diagonal is exactly the Bloch density by direct integral decomposition. The limiting potentials here are periodic up to a constant and have no atoms by the periodic Schrödinger absolute-continuity theorem used in the question.

For a fixed periodic crystal plus $\lambda\cos(qx)$, $q\to0$ through supercells, the density at a cutoff $\mu_m\to\mu$ therefore differs uniformly through second derivatives from the **frozen** periodic density evaluated at cutoff $\mu-\lambda\cos(qx)$ (derivatives taken before freezing the observation point). Otherwise translate failing points to the origin and extract convergent microscopic and slow phases. The same argument gives continuity for the frozen densities. In averaging against a fixed continuous function of $qx$, the limiting profile is the primitive mean, i.e. the periodic integrated density of states at that local cutoff, by Riemann sums over cells. Cutoffs at mean one stay bounded by comparison with the free operator. Consequently their limit points solve the corresponding averaged filling equation.

## A metal approaching the filled band

Replace $G$ in all three cosines by $G_n=G(n+1)/n$. The primitive period is $a_n=a_0 n/(n+1)$, and every $m$ divisible by $n$ gives an allowed supercell. The first product band now holds $(1+1/n)^3>1$ electrons per unit volume, so mean one lies strictly inside that band for large $n$. Let $\rho_n$ be this unmodulated density, $N_n$ its integrated density of states as a function of energy, and $\mu_n$ the filling level. By Floquet ordering the first product band is an interval and its integrated density is strictly increasing inside (every open energy subinterval has a nonempty open preimage). The gap persists by continuity of the one-dimensional fibers. The levels $\mu_n$ tend to the undoped valence top: they are no higher than the corresponding band tops, while any fixed level strictly below the limiting top has limiting filling less than one. This follows by rescaling the primitive cells and dominated convergence, or the preceding local argument. Thus $\rho_n$ on identified primitive cells tends in $C^2$ to the reference density $\rho_0$; admissibility has strict slack for large $n$.

Fix such an $n$, then fix $\lambda>0$ small enough that $[\mu_n-2\lambda,\mu_n+2\lambda]$ is interior to the first band. Add $\lambda\phi$ and send $m\to\infty$ through multiples of $n$. The cutoff lies within $\lambda$ of $\mu_n$ by spectral comparison and tends to the unique $\mu$ satisfying
$$
\int_0^{2\pi} N_n(\mu-\lambda\cos t)\,\frac{dt}{2\pi}=1 .
$$
Uniqueness follows from strict increase there. Denote $f(t)=N_n(\mu-\lambda\cos t)-1$ and $d=-\langle f\cos t\rangle_t>0$, using angular average. As $\lambda\downarrow0$ the modulated densities approach $\rho_n$ uniformly in $C^2$ in the successive-limit sense by freezing; in particular the tests are admissible for all sufficiently small fixed $\lambda$ and sufficiently large $m$. No density-of-states derivative or assumed metal response estimate is needed.

The field $q E$ has only an axial component because transverse reciprocal frequencies are zero or exceed the cutoff. In the slow variable $t=qx$ it converges uniformly to the zero-mean primitive $e$ with $e'=-f$: each fixed Fourier coefficient converges by freezing, and the absolute tail is $O(J^{-1/2})$ beyond index $J$ by Parseval and the $1/j$ multiplier. Moreover $\langle e\sin t\rangle_t=d$ by integration by parts. The bound $\|e\|_\infty\le C d$ is uniform: a monotone function of $\cos t$ is a superposition of step functions plus a constant. For a centered step on $|t|\le a$ its mean absolute value is $2(a/\pi)(1-a/\pi)$ and its cosine moment is $\sin(a)/\pi$. Their ratio is uniformly bounded, and the moments all have the same sign. Hence $\langle|f|\rangle_t\le C d$, proving the primitive bound. Also $d\to0$ with $\lambda$.

Assume the worst-case error stays bounded in the large-cell limit (otherwise we are done). Pair with $\phi$; the exact potential is bounded by the Bloch identity and the density bounds above. Multiply the per-volume derivative by $q^2/k_F$. Since $q E[\phi]$ in the linearized sense is $-\sin(qx)\mathbf e_x$, we get
$$
o_m(1)=-\langle A[\rho]\,q E_x\sin(qx)\rangle
+\tfrac12\langle DA[\rho][\phi]\,|qE|^2\rangle .
$$
The second term is $O(d^2)$ in the limit. In the first, replacing the gate by its unmodulated value costs at most $C d\,o_{\lambda\downarrow0}(1)$ after the large-cell limit. Primitive averaging gives $-d\langle A[\rho_n]\rangle$. Divide by $d$ and send $\lambda\downarrow0$: the primitive average is zero for every sufficiently large $n$. By continuity,
$$
\langle A[\rho_0]\rangle=0. \tag{1}
$$

## The undoped test

Use $v_0+\phi/4$. A common midgap cutoff stays in the gap throughout interpolation by the operator norm bound; the occupied count in each folded fiber is unchanged. Freezing gives $C^2$ convergence to $\rho_0$ and hence admissibility. We need the stronger field estimate $\|E\|_2=O(q)$, for which the following projection argument avoids a formal response expansion.

Along the interpolation let $P$ be the occupied projector, $P'$ its parameter derivative and $Q=1-P$. For periodic real smooth $g$, the off-diagonal identity $P'=QP'P+PP'Q$ gives
$$
|\partial_s\langle g\rho_s\rangle|
\le C\|[g,P]\|_{2,\mathrm{vol}}\|P'\|_{2,\mathrm{vol}}
\le C\|\nabla g\|_2\,q .
$$
Here the Hilbert–Schmidt norm per volume integrates the squared kernel over one cell in the first variable and all space in the second, divided by cell volume before taking the square root. The first bound is trace Cauchy–Schwarz in the periodic fibers. For the second, the uniformly gapped projector has uniformly exponentially decaying kernel by the contour resolvent estimate. Explicitly on a fixed enclosing contour at positive spectral distance, conjugation by small exponential weights gives the Combes–Thomas bound; the projector kernel bound follows by inserting two smoothing resolvents on each side, using $P=(H+C)^{-2}[(H+C)^4P](H+C)^{-2}$ with large fixed $C$. The middle factor has the weighted operator bound by contour integration, and the weighted outer resolvents map $L^2$ to $H^2$ uniformly by elliptic estimates, giving bounded point evaluations in dimension three. Integrating $|g(x+z)-g(x)|^2$ in $x$ costs at most $|z|^2\|\nabla g\|_2^2$ in normalized units. Finally $QP'P$ solves the off-diagonal differentiated commutation equation with forcing $-Q(\phi/4)P$; in the fiber eigenbasis divide by occupied–empty energy differences bounded below by the uniform gap. Thus $\|P'\|_{2,\mathrm{vol}}\le C\|[\phi,P]\|_{2,\mathrm{vol}}\le Cq$.

Integrate and dualize against $g$ to obtain the homogeneous inverse-gradient bound on $\rho-\rho_0$; the cutoff annihilates the reference oscillations. This proves the field estimate. Only axial frequencies survive, so the number of retained modes is $O(q^{-1})$ and $\|E\|_\infty=O(\sqrt q)$. The gate derivative term is now $o(1)$ even without multiplying by $q^2$. In the other derivative term replace $A[\rho]$ by $A[\rho_0]$ at cost $o(1)$ using $\|E\|_2/q=O(1)$. Its remaining pairing with $E_x\sin(qx)$ is exactly zero: the product has frequencies below $G$ for large $m$, and (1) removes the constant. The predicted cosine pairing therefore tends to zero. The Bloch identity gives the exact pairing $-1/8+o(1)$ by $C^2$ convergence and primitive periodicity. Dividing by $\|\phi\|_2=1/\sqrt2$ proves the asserted gauge-independent obstruction.
