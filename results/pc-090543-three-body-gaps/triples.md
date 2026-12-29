# A scattering-corrected single-excitation upper bound for the three-body gas

For [PC-90543](https://openrsi.foundation/openrsi-physics/commons/p/PC-090543/)
let \(E_N\) be the actual ground energy and \(\lambda_N(p)\) the
bottom of \(H_N-E_N\) in total momentum \(p\). For the full potential
class in the question, for each fixed nonzero \(p\in2\pi\mathbb Z^3\),
\[
 \limsup_N\lambda_N(p)\le \sqrt{|p|^4+2b|p|^2}.                 \tag{1}
\]
Thus the ordered gaps at indices 1 through 6 have limsup at most
the first predicted frequency. More generally each finite list of
distinct momenta gives simultaneous orthogonal trial sectors. This
is not a lower bound or a construction of arbitrary occupations.

The inputs from [Brooks, Theorems 1 and 2](https://arxiv.org/abs/2406.19886)
are just \(E_N/N\to b/6\) and complete condensation in the constant.
The energy expansion with remainder \(O(N^{1/4})\) and the depletion
estimate in the [published work](https://doi.org/10.1017/fms.2025.10113)
do not resolve individual order-one gaps. We work on the exact
ground state and correct a coordinate deformation on the collision
scale; an uncorrected affine strain need not give the GP coefficient.

## Notation and a uniform collision estimate

Write \(\Psi\) for the positive normalized ground state (unique by
positivity improvement, hence translation invariant). For each
unordered triple \(I=(i,j,k)\) use
\(r_I=\sqrt N(x_i-x_j,x_i-x_k)\), periodizing compactly supported
functions of this variable. Write \(Df\) for the three-vector array
\((\partial_1 f+\partial_2 f,-\partial_1 f,-\partial_2 f)\) of
relative gradients, so \(|Df|^2=2|\mathcal M\nabla f|^2\).
Let \(f=1-\varphi\) be the scattering solution,
\[
 D^*Df+Vf=0,\qquad \int(|Df|^2+Vf^2)=b .
\]
It is symmetric, smooth and bounded below by a positive constant;
\(\nabla^j(1-f)=O(|r|^{-4-j})\) at infinity by the six-dimensional
Newton kernel applied to \(Vf\), and positivity follows from the
maximum principle.

For any fixed number \(k\) of labelled particles write \(X\) for
their positions, \(Y\) for the rest. Uniformly in \(X\),
\[
                     \|\Psi(X,\cdot)\|_{L^2_Y}\le C_k .         \tag{2}
\]
Indeed the spectator Hamiltonian \(H_Y\) retains the original
scaling. Its bottom is at least \(E_N-C_k\): extend its ground
state by constants one particle at a time, as follows.
For \(n\le N\) denote the bottom at the fixed scaling by \(e_n\)
and let \(d_n=e_n-e_{n-1}\ge0\). The constant trial gives
\(e_n\le Cn^3/N^2\), so each labelled particle has bounded
kinetic energy by symmetry. The square root of the two-particle
position density depends only on their difference and has bounded
\(H^1\) norm there by differentiating the spectator norm. Thus it
has bounded \(L^6\) norm. Dropping all interactions touching these
two particles in the positive heat semigroup, and taking the
spectator norm, bounds this square root by its free heat convolution
at time \(2t\) times \(e^{t(d_n+d_{n-1})}\). Taking
\(t=(1+d_n+d_{n-1})^{-1}\) and using \(L^6\to L^\infty\) in
dimension three gives a **density** bound
\(C(1+d_n+d_{n-1})^{1/2}\). Adding a constant particle now costs
at most \(C(n/N)^2(1+d_n+d_{n-1})^{1/2}\), by the integral of
the scaled potential and the pair bound. Product trials need not
be symmetrized since the unrestricted ground state is bosonic.
As \(d_1=d_2=0\), induction bounds all increments uniformly.
The same semigroup domination at time one for \(k\) labels,
with free \(L^2\to L^\infty\) smoothing, proves (2).

We will use the following stronger statement. At one scaled triple,
or at two disjoint scaled triples with distinct fixed macroscopic
centres, the labelled density tends to the product of the factors
\(f(r_I)^2\). Additional single labels at distinct fixed centres
give factors one. Relative coordinates are fixed in this limit.

To prove it, let \(H_X\) retain the interactions internal to the
labels, \(W\) the mixed interactions and
\[
 u_t=e^{-t(H_X+H_Y-E_N)}\Psi,\qquad 0<t\le1 .
\]
Uniformly in \(X\), \(\|u_t(X)-\Psi(X)\|_2^2\le C_k(t+N^{-1/2})\).
Indeed \(u_t-\Psi=\int_0^t e^{-s(H_X+H_Y-E_N)}W\Psi\,ds\ge0\).
Bound its squared norm by the inner product with \(u_t(X)\).
Dominate the label kernels by free heat kernels and move the
spectator semigroup to the test side. The resulting test vectors
are \(e^{-(t+s)(H_Y-E_N)}\Psi(X',\cdot)\) averaged over \(X'\).
Their spectator norms with any one or two additional spectator
positions fixed are uniformly bounded: apply the same heat
domination, leaving \(N-k-1\) or \(N-k-2\) particles, and (2)
at the input. Hence Cauchy–Schwarz in the remaining variables
bounds the pairing with \(W\Psi\) by a constant times the mixed
potential integrated over its spectator coordinates. Terms with
one label cost \(O(N^2 N N^{-3})\), but terms with two labels
cost \(O(N N N^{-3/2})\) pointwise. For the latter retain the
heat convolution in the two labels at time \(s\): their initial
separation must be within \(C/\sqrt N\) in the integrated kernel,
so their bound becomes
\[
 C N^{1/2}\min(1,(Ns)^{-3/2}).
\]
Its time integral is \(O(N^{-1/2})\), proving the stated bound.

Let \(\Phi=\int\Psi(X,\cdot)\,dX\). By condensation
\(\|\Psi-1\otimes\Phi\|_2=o(1)\), \(\|\Phi\|_2\to1\). For fixed
\(t>0\) heat smoothing in \(X\) therefore gives uniformly
\[
 u_t(X)= (e^{-tH_X}1)(X)\,e^{-t(H_Y-E_N)}\Phi+o_{L^2_Y}(1).
\]
The spectator factor differs from \(\Phi\) by \(O(\sqrt t)+o(1)\)
in norm in the limit: average this formula in \(X\), using the
preceding estimate and \(1-\int e^{-tH_X}1\le t\int V_X=O_k(tN^{-2})\)
where \(V_X\) denotes the internal interaction.
For the specified centres let \(N\to\infty\) then \(t\downarrow0\).
By Feynman–Kac the scalar factor tends in this iterated sense to
\(\prod_I f(r_I)\): restrict all Brownian displacements up to time
\(t\) to less than a fixed small fraction of the centre separation
and injectivity radius, losing \(O_k(e^{-c/t})\). There are then
only independent within-triple potentials, on Euclidean lifts.
Brownian scaling changes time to \(Nt\) with relative generator
\(-D^*D\). The infinite-time survival factor is \(f\), by applying
Feynman–Kac to the bounded solution \(f\) and using transience and
\(f\to1\). This proves the density statement. Bound (2) permits
dominated convergence in all fixed compact relative-coordinate
integrals below.

## Gradient saturation

Use expectation under \(\Psi^2\). A bounded triple test supported
on \(|r_I|\le R\), summed over triples, has bounded moments of
every fixed order for fixed \(R\): in a product, each connected
group of overlapping triples on \(l\) labels costs at most
\(C_R N^{l-3(l-1)/2}\) after summation, by (2) and relative
volume. This is bounded for \(l\ge3\) and vanishes for \(l>3\).
Consequently only repeats and disjoint triples contribute in
the limit. A single summed test has limiting integral
\(\frac16\int dx\,dr\, f^2\) against the test, and disjoint
ordered pairs give the product integral. Here the centre \(x\)
may be any one coordinate of the triple, or its local centroid.

Choose a smooth permutation-invariant compact cutoff \(\chi_R\)
tending to one, equal to one on the radius \(R\) ball and supported
in a fixed multiple thereof, with gradient \(O(1/R)\). Define the
full configuration vector
\[
 U_R=\sqrt N\sum_I \chi_R(r_I)D\log f(r_I),
\]
each array placed in its own three slots. Then
\[
 \lim_{R\to\infty}\limsup_N N^{-1}\|\nabla\Psi-U_R\Psi\|_2^2=0.
                                                               \tag{2a}
\]
Indeed the kinetic energy divided by \(N\) tends to
\(\frac16\int|Df|^2\) by subtracting the potential limit from
Brooks' leading energy. The squared approximant divided by \(N\)
tends to \(\frac16\int\chi_R^2|Df|^2\) by the overlap count.
The cross inner product divided by \(N\) tends to
\(\frac16\int\chi_R|Df|^2\) by integrating the divergence against
\(-\Psi^2/2\), then integrating by parts in relative coordinates.

## Corrected deformation

Let \(v\) be a real smooth periodic vector field, \(F_t(x)=x+tv(x)\),
\(L(x)=\nabla v(x)\), \(J_t=\det(I+tL)\). Push each particle by
\(F_t\) unitarily (divide the transported wave by the square root
of the product Jacobian), denoting this operation by \(P_t\).
Write \(q_t\) for the form of \(P_t^*(H_N-E_N)P_t\), and use
brackets \([t^j]\) for Taylor coefficients. Let \(g(x,r)\) be
smooth, real, permutation symmetric and compactly supported in
\(r\), and \(G=\sum_I g(x_I,r_I)\) with \(x_I\) the lifted
centroid modulo the torus. Set
\[
 Y=P'_0\Psi+G\Psi,\qquad
 q_0[Y]=[t^2]q_t[\Psi]+2[t]q_t(\Psi,G\Psi)+q_0[G\Psi].
                                                               \tag{3}
\]
This is exact by ground-state stationarity along \(P_t(\Psi+tG\Psi)\).
For a matrix \(M\) acting on each spatial vector put
\[
 \mathcal E_M(w)=\int_{\mathbb R^6}
       \bigl(|M^{-T}Dw|^2+V(Mr)w^2\bigr)\,dr .
\]
We claim
\[
 \lim_N N^{-1}q_0[Y]
 =\tfrac14\int|\nabla\operatorname{div}v|^2
   +\tfrac16\int dx\,[t^2]\mathcal E_{I+tL(x)}(f+tfg(x,\cdot)).
                                                               \tag{4}
\]

Here are the coefficient details. In the pulled-back kinetic form
each slot has gradient tensor \(C_t=(I+tL)^{-1}(I+tL)^{-T}\)
and, after integration by parts, scalar
\[
 \tfrac12\operatorname{div}(C_t\nabla\log J_t)
       +\tfrac14\nabla\log J_t\cdot C_t\nabla\log J_t .
\]
Its second coefficient averaged on the uniform single particle
gives the first term of (4). The first coefficient paired with
\(G\) gives zero in the limit after division by \(N\): a disjoint
single label factors and the divergence has mean zero, and the
three coincident labels per triple lose a factor \(1/N\).
For the interaction the first two coefficients are \(N\) times
those of \(V((I+tL(x_I))r_I)\) up to \(O(\sqrt N)\) per supported
triple by Taylor expansion of \(v\); their supports are uniformly
bounded in relative coordinates. In the first coefficient paired
with \(G\), disjoint triples factor and vanish since \(\int L=0\);
partial overlaps vanish by the volume count, leaving only repeats.

For the gradient terms replace \(\nabla\Psi\) by \(U_R\Psi\)
using (2a), first taking \(N\to\infty\), then \(R\to\infty\)
with \(g\) fixed. In the mixed form the necessary uniform bounds
are \(\|\Psi\nabla G\|_2+\|G\nabla\Psi\|_2=O_g(\sqrt N)\).
The first is the overlap count; the second follows from
\(q_0[G\Psi]=\int\Psi^2|\nabla G|^2\), positivity of the potential,
\(E_N=O(N)\) and \(\|G\Psi\|_2=O_g(1)\). For replacing the second
gradient in the \(G\)-weighted term one also needs
\(\limsup_N\|G U_R\Psi\|_2/\sqrt N\) bounded independently of
large \(R\). Indeed in its square, the two vector triples must
intersect in a slot and hence coincide in the limit. The other
two scalar tests either repeat or factor; the vector integral
is bounded by a constant times \(\int |Df|^2\), uniformly in
\(R\). This proves the replacement by Cauchy–Schwarz.
Thus the second tensor coefficient acts on \(Df,Df\) in the
single integral, and the mixed first tensor coefficient acts on
\(Df,D(fg)\): the \(G Df\) piece with a disjoint scalar triple
vanishes by \(\int L=0\), and derivatives of the centroid cost
only \(O(1)\) instead of \(\sqrt N\) per test. Finally the last
term in (3) divided by \(N\) tends to
\(\frac16\int dx\,dr\, f^2|Dg|^2\), equal to the integral of
\(\mathcal E_I(fg)/6\) by the scattering equation. These are
exactly the terms of (4).

Choose \(g=g_R=\chi_R\,\nabla_r f\cdot (L(x)r)/f\), with \(L\)
acting on both relative vectors. The corrected tangent \(fg_R\)
converges in homogeneous \(H^1\) to the derivative of
\(f((I+tL)r)\), by the decay above. The second coefficient in
(4) therefore tends to that along the latter exact path: the
acceleration term pairs to zero by stationarity of \(f\) at
\(I\) (the acceleration also decays as \(O(|r|^{-4})\)).
Changing both relative variables gives
\(\mathcal E_M(f(M\cdot))=(\det M)^{-2}b\).
Its second coefficient is \(b(2(\operatorname{tr}L)^2+
\operatorname{tr}(L^2))\), and periodic integration gives
\(\int\operatorname{tr}(L^2)=\int(\operatorname{div}v)^2\).
Consequently
\[
 \lim_{R\to\infty}\lim_N q_0[Y_R]/N
 =\tfrac14\int|\nabla\operatorname{div}v|^2+
                    \tfrac b2\int(\operatorname{div}v)^2 .      \tag{5}
\]

## Spectral test

Take \(h=\sqrt2\cos(p\cdot x)\), \(v=\nabla h/|p|^2\), and
\(X=\sum_i h(x_i)\). Both \(X\Psi\) and \(Y_R\) lie in the
sum of sectors \(p,-p\) by translation covariance and linearity
in the wave. These sectors have the same bottom by complex
conjugation. The ground-state transform gives
\(q_0[X\Psi]=N|p|^2\). Differentiating the transported expectation
of \(X\) gives
\[
 2\langle X\Psi,P'_0\Psi\rangle=N\int v\cdot\nabla h=N .
\]
The correction changes this by \(o_R(N)\) for each fixed cutoff,
since \(\|G\Psi\|_2=O_R(1)\) and \(\|X\Psi\|_2=o(N)\) by
condensation. Hence
\[
 \lambda_N(p)|\langle X\Psi,Y_R\rangle|
 \le \sqrt{q_0[X\Psi]q_0[Y_R]} .
\]
Using (5) gives (1). The six shortest momenta are distinct,
so min–max with the ground state gives the claimed multiplicity
upper bound. Additional low levels and multiparticle energies
remain uncontrolled.
