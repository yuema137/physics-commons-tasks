# The continuum local-potential tangent and a strictly positive exchange penalty at closed shells

Consider the [molecular OEP problem](https://github.com/OpenRSI-Foundation/physics-commons/issues/2865) with one charge $Z$ at zero, any fixed finite list of other nuclei at fixed nonzero positions, and
$$N=2\sum_{j=1}^n j^2,\qquad n\ge2.$$
Write $I_{\rm HF}$ for the infimum with just orthonormality, with the same spin convention and no nuclear repulsion. Then
$$ I_{\rm OEP}(Z)-I_{\rm HF}(Z)=c_n+o(1),\qquad 0<c_n<\infty \quad(Z\to\infty). $$
We give a variational formula for $c_n$ and strong first-order compactness of **every** locally generated sequence within $o(1)$ of the physical infimum. The result does not assume bounds on the generating potentials or gaps of the competitors. The distinction from just showing that the HF determinant is not locally representable is that even arbitrarily ill-conditioned sequences cannot close this energy gap.

This is partial progress, not attainment at fixed $Z$. The [earlier large-charge attainment result](https://github.com/OpenRSI-Foundation/physics-commons/issues/3657) concerns three and four electrons. Here the first case is ten. We resolve the closure problem at first order, not nonlinear closure at nonzero coupling.

## Coordinates and energy

Scale positions to $x=Zr$, divide energy by $Z^2$, and put $\lambda=1/Z$. The one-body part is $h+\lambda U_Z$, where
$$ h=-\Delta/2-1/|x|,\qquad U_Z=-\sum_{\alpha\ne 1}Z_\alpha/|x-ZR_\alpha| . $$
The interaction is $\lambda$ times the usual direct-minus-exchange energy. Dilation preserves the admissible class. Let $\Phi=(\phi_i)$ be the real hydrogenic frame through shell $n$, including both pure spins, $D=\operatorname{diag}(\epsilon_i)$ its energies, $P$ its projector and $Q=1-P$. Frames are columns of orbitals (so occupied matrices multiply on the right). On tuples of complex $QH^1$ spinors use the real Hilbert norm
$$ \|u\|_A^2=\sum_i\langle u_i,(h-\epsilon_i)u_i\rangle . $$
This is equivalent to the product $H^1$ norm by the next-shell gap and infinitesimal form boundedness of Coulomb attraction. Denote the resulting isomorphism to the dual by $A$. Let $F=J_\Phi-K_\Phi$ be the direct potential minus exchange at $\Phi$, with $K_\Phi f(x)=\int P(x,y)f(y)/|x-y|\,dy$. Define
$$ u_*=-A^{-1}Q F\Phi,\quad
T=\overline{\{-A^{-1}Q(v\Phi):v\in C_c^\infty(\mathbb R^3;\mathbb R)\}}^{\,A},
\qquad c_n=\operatorname{dist}_A(u_*,T)^2 . $$
Here $Q$ on forces means restriction to the virtual space.

Write $e_Z$ for scaled energy. Every competitor with $e_Z(\Psi)\le e_Z(\Phi)+O(\lambda^2)$ can be unitarily aligned to have
$$ \Psi=\Phi (I-B^*B)^{1/2}+B,\qquad B=Q\Psi,\qquad \|B\|_{H^1}=O(\lambda). $$
Indeed the interaction is nonnegative and translated Hardy bounds are uniform, so first the kinetic energy is bounded. The excess of the $h$ trace is then $O(\lambda)$ and dominates $\sum_i\langle B_i,(h-\epsilon_{\rm top})B_i\rangle$ with $\epsilon_{\rm top}=-1/(2n^2)$, by charging the missing occupied mass at the highest occupied energy. Hence $B=O(\sqrt\lambda)$ and polar alignment applies. The perturbing functional before multiplication by $\lambda$ is uniformly Lipschitz on bounded $H^1$ sets, with bounded second derivative there (Hardy and Cauchy-Schwarz on the Coulomb integrals). Thus the same excess is at most $O(\lambda^2)+O(\lambda\|B\|_{H^1})$, proving the assertion.

For $u=B/\lambda$ the trace excess is exactly $\lambda^2\|u\|_A^2$ by cyclicity. Since $\|U_Z\phi_i\|_2=o(1)$ (approximate by compactly supported functions in $H^1$ and use translated Hardy), Taylor expansion gives uniformly on bounded sets
$$
\frac{e_Z(\Psi)-e_Z(\Phi)}{\lambda^2}
=\|u-u_*\|_A^2-\|u_*\|_A^2+o(1). \tag{1}
$$
Indeed the interaction derivative is $2\operatorname{Re}\sum_i\langle u_i,F\phi_i\rangle$. Arbitrary fixed $u$ is realizable without locality by the displayed frame formula. For the local upper bound, $h+\lambda v$ for each fixed smooth compactly supported real $v$ has an isolated lowest cluster of rank $N$ for small $\lambda$. Differentiating its contour projector on $\Phi$ gives the virtual derivative $-A^{-1}Q(v\Phi)$ in $H^1$ (the resolvent expansion holds even into $H^2$); polar normalization has no first-order virtual effect. This gives the upper bound by the entire closure $T$.

## No extra weak tangent directions

Suppose aligned locally generated frames satisfy $\Psi=\Phi+\lambda u_\lambda+O_{H^1}(\lambda^2)$, $u_\lambda=Q\Psi/\lambda\rightharpoonup u$. They obey
$$ h\Psi-\Psi D=\Psi C-w\Psi $$
for a Hermitian matrix $C$ and real scalar $w$, by invariance under the representing Hamiltonian and subtraction of the reference potential. Subtract the same scalar from $C,w$ to make $C$ traceless. Identify a frame pointwise with a real vector of length $4N$ by stacking spins, real and imaginary parts. Take the exterior product with $\Psi$:
$$ \Psi\wedge(h\Psi-\Psi D)=\Psi\wedge(\Psi C). \tag{2} $$
This is a distribution identity: each component pairs an $H^{-1}$ force with a frame component times a smooth test; the scalar terms cancel by the form integrability in the question.

The real linear map $C\mapsto\Phi\wedge(\Phi C)$ is injective on traceless Hermitian matrices. Vanishing implies $\Phi C=a(x)\Phi$ with a continuous real scalar since the $1s$ orbital never vanishes. The scalar belongs to the finite spectrum of $C$, hence is constant, and orbital orthonormality gives $C=aI$. Consequently $C=O(\lambda)$: otherwise divide (2) by its matrix norm along a subsequence with $\|C\|/\lambda\to\infty$ and use finite-dimensional compactness and strong $H^1$ convergence to contradict injectivity. Taking $C/\lambda\to C_0$ on a subsequence gives
$$ \Phi\wedge f=0,\qquad f_i=(h-\epsilon_i)u_i-(\Phi C_0)_i\in H^{-1}. \tag{3} $$
Here the weak force is tested against strongly converging frame components. In particular no estimate on $w$ was used.

For clarity, (3) really gives approximation by scalar potentials in the **global dual norm**. Set $d=\Phi/|\Phi|$ in the stacked real coordinates. Then $d\in W^{1,\infty}$: locally this follows from the positive $1s$ and the hydrogenic formulas; at infinity all components and first derivatives are $O(r^{n-1}e^{-r/n})$, while the $ns$ component alone has absolute value bounded below by a constant times that envelope for large $r$. Locally divide (3) by $|\Phi|$ and contract with $d$, permissible by local Lipschitz multiplication on $H^1$, to obtain $f=d(d\cdot f)$ globally as distributions. Approximate the real $H^{-1}$ scalar $d\cdot f$ by real smooth compactly supported $g_k$ in $H^{-1}$. Then $d g_k\to f$ in $H^{-1}$ by the global multiplier bound. Each $d g_k=\Phi(g_k/|\Phi|)$ can in turn be approximated in $L^2$ by $\Phi v$ with smooth compactly supported real $v$, by ordinary scalar $L^2$ approximation. Projecting by $Q$ kills $\Phi C_0$ and proves $u\in T$.

Together with the contour recovery directions (or a diagonal choice for any point of $T$), this identifies the weak and strong sequential tangents. Applying weak lower semicontinuity in (1) to approximate minimizers and using the upper bounds proves the formula for the physical energy difference, since $Z^2\lambda^2=1$. For local sequences with physical error $o(1)$, every weak limit is the unique $A$-projection of $u_*$ onto $T$ and the norms of $u_\lambda-u_*$ converge to its distance. Hence convergence of $u_\lambda$ is strong in $H^1$ after alignment.

## Why the constant cannot vanish

If $u_*\in T$, then $K_\Phi\Phi$ must equal a common scalar times $\Phi$ modulo occupied columns, locally in distributions. Indeed approximate $Q F\Phi$ by $Q(v_k\Phi)$ in the dual. Lift to full $H^{-1}$ by applying the bounded projection $Q$ to tests. The removed occupied matrices $\Phi^*v_k\Phi$ are Hermitian and, after subtracting their scalar parts from $v_k$ and the matrices, are bounded by the same wedge injectivity as in (2): wedge the convergent projected forces with $\Phi$. Pass to a matrix subsequence and absorb the direct potential into the scalar. Thus for some constant matrix $M$,
$$ K_\Phi\Phi=\Phi M+a(x)\Phi. \tag{4} $$
The scalar is an ordinary continuous function by contraction with the nowhere zero frame. It is bounded at infinity: the Coulomb potentials of orbital products are bounded by Hardy, so $|K_\Phi\Phi|\le C|\Phi|$ in stacked norm. Average (4) over spatial rotations, conjugating $M$ by their occupied representation. Closed shells make $K_\Phi$ rotation invariant, so we may take $a$ radial and $M$ rotation equivariant.

Apply (4) to a $1s$ spin-up orbital and take the spin-up component. The occupied part is a linear combination of $js$ functions, $1\le j\le n$. But the radial exchange output has the asymptotic
$$
(K_\Phi\phi_{1s,\uparrow})_\uparrow(r)
 \sim b_n r^{n-3}e^{-r/n},\qquad b_n\ne0. \tag{5}
$$
To see this, use real orthonormal spherical harmonics and normalized radial functions $R_{jl}$. Each filled spatial multiplet contributes
$$
\frac{R_{jl}(r)}{\sqrt{4\pi}}
\int_0^\infty R_{jl}(s)R_{10}(s)s^2
\frac{\min(r,s)^l}{\max(r,s)^{l+1}}\,ds
$$
by the Coulomb addition theorem and the sum of squared harmonics. Replacing the kernel by $s^l/r^{l+1}$ incurs exponentially smaller tail error. Lower shells are exponentially smaller; in the top shell the monopole vanishes by orthogonality, and $l\ge2$ gives at most $O(r^{n-4}e^{-r/n})$. The $p$ dipole is nonzero: up to nonzero normalization it is
$$ \int_0^\infty s^4 e^{-a_0s}L_{n-2}^{3}(b_0s)\,ds,\qquad
a_0=1+1/n,\quad b_0=2/n. $$
By Rodrigues' formula the integral with $s^3$ instead is $(k+3)!(a_0-b_0)^k/(k!a_0^{k+4})$, $k=n-2$. Negative differentiation in $a_0$ multiplies it by $[4a_0-(k+4)b_0]/[a_0(a_0-b_0)]$ with numerator $2$. The leading radial polynomial coefficient is nonzero, proving (5).

In (4) a nonzero $ns$ coefficient would instead give power $n-1$ at that exponential rate; with zero coefficient all remaining terms, including bounded $a$ times $1s$, decay exponentially faster. This contradiction proves strict positivity. In particular large finite $Z$ already gives a gap bounded away from zero, but the argument supplies no admissible potential realizing the nonlinear infimum.
