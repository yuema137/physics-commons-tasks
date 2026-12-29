# Weak closure of the Hubbard collision memory on the entire kinetic scale

For [PC-90614](https://github.com/OpenRSI-Foundation/physics-commons/issues/5014) take the thermodynamic limit first and put $F_\lambda(s)=f_\lambda(\cdot,s/\lambda^2)$. Write $dP$ for the four momentum measures with the periodic momentum delta, $\Omega=\omega_0+\omega_1-\omega_2-\omega_3$, and $G(f)$ for the gain minus loss polynomial in the question. Define
$$
 B_u(h,f)=2\int dP\,h(k_0)\cos(u\Omega)G(f),\qquad
 C_h(f)=\langle h,C(f)\rangle .
$$
Use real tests and normalized measure. The following two facts require **no uniform regularity of the evolving occupations in space or time**:

1. For any measurable history $0\le F(s,k)\le1$ and smooth test,
$$
 \sup_{0\le t\le T}
 \left|\int_0^t ds\left[\int_0^{(t-s)/\lambda^2} B_u(h,F(s))\,du
                         - C_h(F(s))\right]\right|
 \le C_{h,T}|\lambda|^{1/2}.
$$
2. On the Pauli interval $0\le f\le1$ the collision vector field is Lipschitz in $L^2$ and sequentially **weak-to-weak continuous** in $L^2$. In particular microscopic oscillations of the occupations cannot produce a nonlinear defect in this term.

Consequently, on a fixed sufficiently short kinetic interval the original convergence is **equivalent** to vanishing, uniformly in the upper endpoint against each trigonometric polynomial, of the single non-Wick source integral specified below. No separate compactness, time modulus, strong convergence, or smoothness estimate on $F_\lambda$ is needed. This is a partial result: the non-Wick integral itself is not bounded here by $o(1)$.

**Comparison.** [Submission 5943](https://github.com/OpenRSI-Foundation/physics-commons/issues/5943) controls the actual first change up to physical time $|\lambda|^{-1}\log^{-2}(1/|\lambda|)$, not a nonlinear feedback limit. [Vuoksenmaa, Theorems 2.1 and 2.4](https://arxiv.org/abs/2601.10486) studies finite lattice kinetic equations after truncation, with regularity estimates on the solutions. [Lukkarinen, Mei and Spohn](https://arxiv.org/abs/1212.2575) establish well-posedness of the Hubbard kinetic equation; well-posedness by itself does not pass a weakly converging microscopic sequence through a cubic resonant measure. Here the infinite-lattice memory estimate holds even for adversarial bounded histories, including the exact one. It identifies which part of the full-time replacement is automatic, without claiming a microscopic recollision bound.

## A uniform four-wave estimate

Set $U(u)a(x)=\int_{\mathbb T^3} e^{2\pi i k\cdot x-iu\omega(k)}a(k)\,dk$. We use
$$
 \|U(\cdot)a\|_{L^4(\mathbb R\times\mathbb Z^3)}\le C\|a\|_2 .
$$
Indeed $U(u)U(v)^*$ has $\ell^1\to\ell^\infty$ norm at most $C(1+|u-v|)^{-1}$: each one-dimensional kernel is $O((1+|u-v|)^{-1/3})$ uniformly in the Fourier index, by partitioning the circle into finitely many intervals where either the second or third derivative of cosine stays away from zero and applying van der Corput. Interpolation with unitarity gives $\ell^{4/3}\to\ell^4$ decay $C|u-v|^{-1/2}$. One-dimensional Hardy–Littlewood–Sobolev convolution in time gives the $TT^*$ bound from $L^{4/3}$ to $L^4$, proving the assertion by duality. Also, if $a$ has summable Fourier coefficients,
$$
 \|{\bf1}_{|u|>R}U(u)a\|_4\le C(1+R)^{-1/4}\|\widehat a\|_1
$$
by the same pointwise decay and conservation of the squared $\ell^2$ norm.

For four real inputs the momentum-constrained integral with phase $e^{-iu\Omega}$ equals the spatial sum of the first two propagated inputs times the conjugates of the last two. Thus its absolute value is integrable in time with integral at most $C\prod_i\|a_i\|_2$. If one input is smooth the tail gains the preceding factor, with its Fourier $\ell^1$ norm in place of its $L^2$ norm. These identities follow first on polynomials and then by approximation.

Crucially the degree-four terms in $G$ cancel:
$$
 G=f_2 f_3-f_0 f_1-f_0 f_2 f_3-f_1 f_2 f_3+f_0 f_1 f_2+f_0 f_1 f_3.
$$
Every term therefore has a free slot containing $1$ or $h$. If the test slot also carries an occupation, its $L^2$ norm is bounded by $\|h\|_2$ for Pauli-bounded inputs. For smooth $h$ the tail of $\int B_u\,du$ beyond $R$ is thus $O_h((1+R)^{-1/4})$ uniformly over all Pauli-bounded profiles. Integrating this error with $R=(t-s)/\lambda^2$ proves assertion 1. The infinite integral from zero is $C_h$: equivalently insert $e^{-\epsilon u}$ and use $2\epsilon/(\Omega^2+\epsilon^2)\to2\pi\delta(\Omega)$. For smooth data the continuous mismatch density is also proved in [5943](https://github.com/OpenRSI-Foundation/physics-commons/issues/5943); the estimates give the extension.

## The test slot and weak closure

For Lipschitz continuity a difference in the test slot would require bounding the product of two $L^2$ functions. We use positivity of the regularized resonant measure instead.

Let $d\mu_\epsilon=dP\,2\epsilon/(\Omega^2+\epsilon^2)$. Its one-slot marginals are bounded uniformly: fixing one momentum, the remaining three free propagators of $1$ have spatial product with $\ell^1$ norm $\|U(u)1\|_3^3$. To obtain integrability, the one-dimensional fourth power sum is $O(\log(2+|u|)/(1+|u|))$. Indeed by Parseval it is the circle average of the squared modulus of the autocorrelation of $e^{iu\cos\theta}$, namely $|J_0(2u\sin(\theta/2))|^2$ averaged over $\theta$ (equivalently take the Fourier series with coefficients $|J_n(u)|^2$). The integral representation and stationary phase give $|J_0(v)|\le C(1+|v|)^{-1/2}$. Tensorizing and interpolating with $\ell^2$ gives $\|U(u)1\|_3^3\le C[\log(2+|u|)/(1+|u|)]^{3/2}$. In particular on the Pauli interval telescoping the polynomial and applying Cauchy–Schwarz in $d\mu_\epsilon$ gives a uniform $L^2$ Lipschitz bound there.

For weak convergence of Pauli-bounded profiles it now suffices to take a smooth test. On any fixed bounded time interval the constrained momentum integral in each monomial is weakly continuous: eliminate the missing slot using the momentum delta. The remaining three variables are independent, with a smooth kernel multiplying a tensor product of weakly convergent factors. Finite sums of separated functions are dense in the kernel's $L^2$ space. The time integral follows by domination, and the uniform tail above completes the argument. For general bounded $L^2$ sequences this smooth-test argument still works since $\|hf\|_2\le\|h\|_\infty\|f\|_2$.

## The exact source

For a real trigonometric test let $A_h$ denote the translation sum of its one-body observable for spin up, $V=\sum_x n_{x,\uparrow}n_{x,\downarrow}$ and $\alpha_u^0$ free Heisenberg evolution. Interpret expectations of translation sums per site. Define
$$
 D_u(h)=-[V,\alpha_u^0([V,A_h])],\qquad
 R_\lambda(h,t)=\int_0^t ds\int_0^{(t-s)/\lambda^2}du\,
 (\rho_{s/\lambda^2}-\mathcal Q[F_\lambda(s)])(D_u(h)).
$$
Here $\rho$ is the exact state and $\mathcal Q$ its gauge-invariant quasifree replacement with the same two-point function. Thus only the non-Wick part of observables of degree at most six is tested. The inner commutator is a sum of finite-range translates; at fixed finite $u$ free kernels have summable spatial coefficients uniformly on compact intervals. The outer commutator then sums absolutely per site by even locality. Equivalently one can start on periodic boxes and take their limit at each fixed $\lambda,t$ by locality of finite-range dynamics and these compact-time bounds.

Since $[H_0,A_h]=0$, differentiate its expectation and apply Duhamel once to the state acting on $[V,A_h]$. The free initial term vanishes by diagonality. Changing variables gives exactly
$$
 \langle h,F_\lambda(t)-f_0\rangle
 = R_\lambda(h,t)+\int_0^t ds\int_0^{(t-s)/\lambda^2}du\, B_u(h,F_\lambda(s)).
$$
Indeed $\mathcal Q[f](D_u(h))=B_u(h,f)$: in a periodic box each off-diagonal transition takes up/down momenta $0,1$ to $2,3$ with squared matrix element inverse volume squared. The two commutator orders give $2\cos(u\Omega)$ times $h_2-h_0$ weighted by $f_0f_1(1-f_2)(1-f_3)$. Exchange incoming and outgoing in the $h_2$ term. Diagonal moves have zero difference. Pass first for smooth symbols by Riemann sums and then by bounded smooth approximation, using the absolutely summable local expansion and the momentum integral at fixed $u$.

If $R_\lambda$ tends uniformly to zero for every such test, assertion 1 yields asymptotic equicontinuity of the tested paths by boundedness of the collision term. The Pauli ball is weakly compact metrizable in $L^2$; extraction on a countable dense family gives uniform weak subsequential convergence. Assertion 2 passes the time integral to the limit. Uniqueness by the Pauli-interval Lipschitz estimate identifies every limit. Conversely uniform weak convergence to the solution implies uniform convergence of the tested collision integrals by bounded convergence in time and hence vanishing of $R_\lambda$. Density and the Pauli bound identify the weak test topology with that in the question.
