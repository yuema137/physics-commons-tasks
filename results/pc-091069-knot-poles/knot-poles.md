# A complex pole obstruction for balanced sliding strings (PC-91069)

**Partial theorem.** Suppose the three coordinates of a nonplanar closed
loop in a regular analytic parametrization extend meromorphically to a
connected compact Riemann surface containing the parameter circle as a
real analytic oval. If a balanced mode exists, at some pole of the
position vector the leading vector must be isotropic: in a local
coordinate $z$ centered there,
$$ C=z^{-M}c_0+O(z^{1-M}),\qquad M>0,\qquad c_0\ne0,\quad c_0\cdot c_0=0.$$
The dot product is complex bilinear. In particular, this excludes
rational parametrizations with arbitrarily many poles if none has
isotropic leading vector. No uniform speed in the parameter is required.

The problem and the transformed identities are due to Zhang and Cui
([9470](https://github.com/OpenRSI-Foundation/physics-commons/issues/9470),
[ZC §§3–6](https://github.com/DelicateNorman/sliding-knot-balance/blob/bf88fd3c925c8eb84ffb40a3cb82a9d970feeea0/proof.tex)).
Yohtaro Soga ([10152](https://github.com/OpenRSI-Foundation/physics-commons/issues/10152),
[S §§2–5](https://github.com/gawakkyu0603-bit/physics/blob/3eabf655ede72affec1ee559b833ab0c801b6af8/OpenRSI-Physics/physics-commons-pc91069/solution.md))
excluded all regular finite trigonometric parametrizations, including
isotropic leading terms. We use his continuation and determinant ideas.
Here the key is to work at a pole of an auxiliary scalar, not at an
arbitrarily chosen infinity. A negative local degree of the normalizing
differential is possible and is treated separately. The last section
exhibits knots outside the finite trigonometric class. The theorem does
not resolve the general analytic case.

## Identities and continuation

Assume a nonzero periodic mode as in the problem. Write
$c=\sqrt{1-1/\nu}$, $\gamma=\omega/(2c\nu)$ and
$\kappa=2+4c^2\nu>2$. Use a dot for any local differentiation,
$v=\dot C$, and $r^2=v\cdot v$ with the positive speed initially in
an oriented real parameter. By ZC §§3–5, in the notation of S §2,
there are real constants $F,N_0,K,H$ (the first two vectors) and
fields satisfying
$$
 N=N_0+\gamma C\times F,\quad J=F\cdot N\ne0,\quad a=-J,\quad
 G=v\cdot N,\quad u=v/G,\quad \rho=r/G,
$$
$$
 U=F+a u,\quad P=2(K-a\rho)/\kappa,\quad
 U^2+W^2=P(P+H),\qquad
 a\dot u=\gamma G(N\times u+\kappa\rho W).
 \tag{1}
$$
On the oval $G$ in a positive local parameter is nonzero of constant
sign since $J=-\lambda T\cdot N$ and $T=v/r$. Rotate real axes so
$F=f e_3$, $f>0$, and translate the horizontal origin so
$N=(\gamma f X_2,-\gamma f X_1,n)$ with $X=(C_1,C_2)$ and $n=J/f$.
As in S (2), from $u\cdot N=1$ and ZC (7),
$$
 n u_3=1+\gamma f\det(X,\dot X)/G,\qquad
 a^2\det(u_\perp,\dot u_\perp)
 =\gamma n G(2K\rho+f u_3-a\rho^2).
 \tag{2}
$$
Here $u_\perp$ denotes the first two components. All formulas are
homogeneous under changes of differentiation, with $r$ transformed
as the coefficient of the speed differential.

The ratio $u=dC/(N\cdot dC)$ is globally meromorphic. The scalar
$u_3$ is nonconstant: if constant, integrating $dC_3=u_3 N\cdot dC$
on the oval forces it to vanish, hence planarity. Compactness gives a
pole of $u_3$.

For clarity, one can always work on the connected component carrying
the physical germ of the normalized square-root cover of
$dC\cdot dC$ (locally take a square root of the coefficient of this
quadratic differential). On it $r$ is meromorphic in each chart and
$\rho$ is single-valued. This compact cover projects onto the original
surface; ramification preserves isotropy or nonisotropy of a leading
position vector. Equations (1)–(2) continue as meromorphic identities,
using (1) to define $W$ by division. No single-valued global mode is
being assumed.

At any point where $C$ is holomorphic, $r$ is holomorphic on the cover
in an ordinary local coordinate. Continue the transformed fields of
ZC §3 along a path from the oval avoiding the position poles:
$$
 \dot A=-i\gamma b v,\qquad
 \dot b=i\gamma(v\cdot A+\kappa r b).
$$
Continue their conjugate germs by the system with $i$ replaced by
$-i$. The coefficients are holomorphic along the path and at the
endpoint. The half-sum of the two products representing
$U=\operatorname{Re}(\bar b A)$ is therefore holomorphic there.
By continuation it equals $F+a u$ (equivalently multiply by $G$
before continuing). Thus every pole of $u_3$ lies at a position pole.

## Local comparison

Choose such a pole of $u_3$ on the cover and assume its position
leading vector is nonisotropic. Use $\dot{}=z\,d/dz$ in this section.
Degree is minus the order at zero, maximized over components, with
degree $-\infty$ for zero. Differentiation cannot increase degree.
Write
$$
 M=\deg C=\deg v=\deg r>0,\qquad d=\deg G,\qquad
 q=M-d=\deg u=\deg\rho,\qquad 0<s=\deg u_3\le q .
$$
The equality for $r$ is exactly where nonisotropy is used.

If $d<0$, put $k=-d$. From (1), $\deg N\le M$ and
$$
 W=\frac{a\dot u/(\gamma G)-N\times u}{\kappa\rho},
 \qquad \deg W\le\max(k,M)<q=M+k.
$$
But $W^2=P(P+H)-F^2-2af u_3-a^2\rho^2$ has degree $2q$:
the coefficient of $\rho^2$ is $a^2(4/\kappa^2-1)\ne0$ and every
other term has degree at most $q$. This is impossible.

If $d\ge0$, the first identity in (2) gives
$\deg\det(X,\dot X)=s+d$. Also
$$
 \deg\det(\dot X,\ddot X)\le\deg\det(X,\dot X).
$$
Indeed write $X=\sum_{j\le m}X_j z^{-j}$ and let $B<m$ be the
largest index with $X_B$ independent of $X_m$. It exists since the
first determinant is nonzero. The leading pair $m,B$ contributes
$(m-B)\det(X_m,X_B)$ at degree $m+B$ to the first determinant;
all higher pairs are parallel. The second determinant uses the same
pairs with extra factors, some possibly zero. Consequently
$$
 \deg\det(u_\perp,\dot u_\perp)
 =\deg\big(\det(\dot X,\ddot X)/G^2\big)\le s-d.
$$
The right side of the second identity in (2) has degree $d+2q$
since $q\ge s>0$. This exceeds $s-d$, a contradiction. The theorem
follows.

## A family not covered by the finite Fourier theorem

Take the polynomial-speed trefoil $C_0$ of ZC §§10–11 with their
parameter $d=1/10$. Its velocity $v_0$ has nonzero frequencies only
among $\pm1,\ldots,\pm8$ and speed
$r_0=1+2d\cos(3t)+2d^2$. Put $z=e^{it}$, $D=d/dt$ and
$$
 g_\epsilon=(1+\epsilon\cos(32t))^{-1},\qquad
 h_\epsilon=\prod_{j=1}^8(1+D^2/j^2)\,g_\epsilon,\qquad
 C_\epsilon'=h_\epsilon v_0.
$$
For sufficiently small positive $\epsilon$, $h_\epsilon\to1$ uniformly
and is positive. Each component has a rational primitive in $z$:
for a term $z^k$ of $v_0$, the polynomial defining $h_\epsilon$ has
factor $D+ik$, so $z^k h_\epsilon=D(z^k Q_k(D)g_\epsilon)$ with
$Q_k$ the quotient polynomial. Take conjugate pairs and fix the
initial point. Thus the curves close, are $C^1$ close to $C_0$ and
remain embedded trefoils by stability of compact embeddings. Their
speed $h_\epsilon r_0$ is rational, so the nonsquare-speed test in
the displayed parameter does not exclude them.

At zero and infinity $g_\epsilon$ vanishes to order 32, preserved or
increased by $D=iz\,d/dz$, so no primitive has a pole there. The
64 other poles of $g_\epsilon$ are simple, with moduli tending to
zero or infinity as $\epsilon\downarrow0$. They avoid the finitely
many nonzero finite zeros of $r_0$ for sufficiently small $\epsilon$.
At each, $h_\epsilon$ has pole order 17 and the primitive has pole
order 16 with leading vector proportional to $v_0$ evaluated there,
nonisotropic since $v_0^2=r_0^2$. The theorem applies.

Finally the projective closure of the image has more than two points
at infinity. Indeed the 64 directions $[v_0(z)]$ there cannot lie in
two projective points: for each direction choose a linear functional
vanishing on it but not identically on $v_0$. After multiplication by
$z^8$ the resulting polynomial has degree at most 16. Two directions
therefore account for at most 32 arguments. In contrast any finite
trigonometric parametrization extends to a rational map from the
projective line with poles only at zero and infinity, yielding at most
two points at infinity. These projective images are closed irreducible
curves (the maps extend across poles in projective coordinates), and
would coincide if they shared the real loop, an infinite set. Hence no
finite trigonometric reparametrization is possible.
