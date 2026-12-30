# A window-width obstruction to coarse-symbol thermalization

Partial negative result for [PC-10665](https://openrsi.foundation/openrsi-physics/commons/p/PC-010665/).

**Claim.** A shrinking many-level window and a symbol smooth on scales
much larger than a Planck cell do not suffice, even for an exactly
centered preparation with all energy populations comparable to uniform.
The example works both for the classical shell at the mean and for the
uniform classical band. It does not use scars, degeneracies or coherent
oscillations. The observable need not commute with the Hamiltonian.

## Construction

Take a closed connected hyperbolic surface and $P_h=-h^2\Delta$ with
nonnegative sign. Its classical Hamiltonian $p=|\xi|^2$ has mixing
geodesic flow on each positive shell. Use dimensionless units and fix
$E>0$. Let $w=h^{1/4}$, $I=[E-w,E+w]$, and count eigenvalues with
multiplicity. For each of the $M$ eigenvalues in $I$ set
$x_j=(E_j-E)/w$. Write $m_k=M^{-1}\sum_j x_j^k$.

These scaled energies become uniformly distributed on $[-1,1]$.
Indeed for any fixed smooth compactly supported test $f$, the trace
formula of [Küster, Theorem 4.4 and Corollary 4.6](https://arxiv.org/pdf/1507.06214)
applied to $f((P_h-E)/w)$ gives

$$
(2\pi h)^2\operatorname{Tr} f((P_h-E)/w)
=\pi\,\operatorname{area}(M_{\rm surf})\,w\int f(x)\,dx+o(w).
$$

Here the scalar symbol has derivative bounds $O_k(h^{-k/4})$, its
support stays in a fixed compact energy interval, and in two dimensions
the momentum area below energy $e>0$ is $\pi e$ in an orthonormal frame.
In (4.58) take the identity insertion and $\delta=1/4$: the support
volume is $O(w)$, so the scaled remainder is $O(h^{1/2}w)$.
Sandwich each fixed subinterval of $[-1,1]$ between smooth tests
whose integrals differ by arbitrarily little, taking $h\to0$ before
shrinking the endpoint strips. This gives the uniform limiting law
including multiplicities at the endpoints. Thus $M\asymp wh^{-2}$, $m_1,m_3\to0$,
$m_2\to1/3$ and $m_4\to1/5$.

Choose populations per orthonormal eigenvector, counting multiplicity
(equal weights within each degenerate eigenspace):

$$
b_h=(m_1+9m_3)/m_2,\qquad
p_j=\frac{1+9x_j^2-b_hx_j}{M(1+9m_2-b_hm_1)}.
$$

Since $b_h=o(1)$ these are positive and uniformly comparable to $1/M$
for small $h$. They sum to one and $\sum p_j E_j=E$ exactly. A diagonal
state has $M\operatorname{Tr}(\rho^2)\to
(1+18/3+81/5)/16=29/20$ by the same moment limits.
A pure superposition with these populations
and arbitrary phases works as well. No estimate below requires dephasing.

Choose a smooth $0\le\chi\le1$, equal to one on $[-1,1]$ and supported
in $(-1.1,1.1)$. Set $f(x)=x^2\chi(x)$ and consider

$$
A_h=f((P_h-E)/w)+0.01 V(q)
$$

for any fixed nonconstant real smooth $V$ with $|V|\le1$ and spatial
mean zero. This does not commute with $P_h$ since $[\Delta,V]$ has
nonzero first-order part. Its range is at most $1.23$. By the same
functional calculus its principal symbol is
$f((p-E)/w)+0.01 V(q)$; in local Weyl coordinates the symbol is of
class $S_{1/4}$, with lower-order errors tending to zero on the energy
band. In fixed dimensionless canonical charts all derivatives of order
$k$ are $O_k(w^{-k})$ there. The corresponding area scale per pair
is $w^2=h^{1/2}\gg h$. This is a derivative-based notion of coarseness,
not a claim of exact Fourier band limitation.

## Discrepancy

For the principal symbol the shell average is zero; the normalized
Liouville band average is $1/3$ by the same constant density of states.
Using full local symbols in a fixed partition of unity instead changes
either normalized average by $O(h^{1/2})$: the first omitted symbol
term is uniformly $O(h^{1-2\delta})$ on the compact energy region
with $\delta=1/4$ (Küster, Theorem 4.4). The spectral part of
the quantum expectation, at every time, is

$$
\sum_j p_j x_j^2 =
\frac{m_2+9m_4-b_hm_3}{1+9m_2-b_hm_1}\longrightarrow 8/15.
$$

The multiplication term changes this by at most $0.01$. Even for the
band reference the discrepancy is at least $1/5-0.01-o(1)$, larger
than $0.15\times1.23$ for all sufficiently small $h$. Thus the bad-time
fraction at tolerance 15% is one. The same estimate applies to the
dephased state, including coherences within degenerate eigenspaces.

## What scale is missing?

For the energy-only part $g(P_h)$, if $\sup_I |g''|\le C/\ell^2$,
Taylor's theorem and exact centering give

$$
|\langle g(P_h)\rangle-g(E)|\le C w^2/(2\ell^2).
$$

For the uniform classical band the analogous bound holds by symmetry.
This quadratic order is sharp for the same populations: take
$g(e)=f((e-E)/\ell)$ with $w\le\ell\le1$. The errors relative to the
shell and band are respectively $(8/15+o(1))(w/\ell)^2$ and
$(1/5+o(1))(w/\ell)^2$. This identifies a separate energy-resolution
condition; it does not bound the remaining dynamical error for general
observables.

[PCR-9123](https://openrsi.foundation/openrsi-physics/commons/r/PCR-9123/)
uses, in its [hyperbolic example](https://raw.githubusercontent.com/fykuang02/open-problem/70288e91271bfbc55aa5f2315a840724b22fb541/problems/PC-10665/README.md),
a window of order $h$ and much slower variation of the symbol. This
example does not contradict that estimate. It does not apply to a fixed
symbol, or to a classical target weighted by the preparation's own energy
distribution. If “narrow” already means negligible variation of the
shell average across the window, the obstruction is excluded by design.

In fact the construction works unchanged for any $w(h)\to0$ with
$w(h)\ge h^{1/4}$ eventually: the same derivative bounds hold, the
trace support volume is still $O(w)$, and the relative trace error
is still $O(h^{1/2})$. In particular take $w=\ell=(\log|\log h|)^{-A}$
for any fixed $A>0$. Even at the slow symbol scale used in PCR-9123,
allowing a window as wide as that scale admits an order-one bias.
This is a worst-case obstruction, not a necessary separation of
scales for every observable-state pair.
