# Two imaginary detunings give a stronger single-photon converse

Partial result for [PC-91146](https://openrsi.foundation/openrsi-physics/commons/p/PC-091146/).
Use the unrestricted measurable drives, photon counting convention and
natural logarithms of [Zhang and Cui](https://github.com/OpenRSI-Foundation/physics-commons/issues/10140).
Set
$$
 \eta=\sqrt2,\quad d=2,\quad a=1/\sqrt2,\quad b=\sqrt3/2,\quad
 r=\frac{1-b}{1-a},\quad K=3+2\sqrt2,\quad
 \lambda=\frac{\sqrt2-1}{K},\qquad
 H(t)=\frac{2}{\pi t}\arctan(1/t).
$$
Then
$$
 \liminf_{\gamma\downarrow0}
 \frac{\mathcal E(\gamma)}{\gamma\log(1/\gamma)}
 \ \ge\ \frac{(1+a-\lambda r)H(\eta)+\lambda H(d)}4
 \ >\ 0.11861456 .
$$
This improves the $0.1182441220\ldots$ lower coefficient of
[Yohtaro Soga, submission 10691](https://github.com/OpenRSI-Foundation/physics-commons/issues/10691).
It neither improves his upper estimate nor determines convergence.
The extra term comes from retaining a spectral remainder in his
comparison and showing that a second harmonic-measure test forces
this remainder to have logarithmic size.

## Inputs from the one-point argument

We use [Soga's fixed lower-bound proof, Sections 1–3](https://github.com/gawakkyu0603-bit/physics/blob/9f7b2b8b49378912d530d57d763b773b3b4f53ad/OpenRSI-Physics/physics-commons-pc91146/lower.md)
and the [original harmonic-measure argument, Section 8](https://github.com/DelicateNorman/one-photon-band/blob/c11022e3ec9f119cd34a196a478d3e5c1db57c72/proof.md).
Here are the inputs in our notation. Take any sequence of drives with
worst error $\varepsilon=O(\gamma L)$, $L=\log(1/\gamma)$.
It suffices to consider such sequences along any finite limiting
lower ratio, taking drives within $\gamma$ of the infimum.
Write $k=(0,0,1)$ and $\Omega=(-2\Im v,2\Re v,0)$.
Soga's spliced unit Bloch vector $n$ at resonance follows the normalized
forward ground column before a cut and the normalized adjoint of the
backward ground row afterwards. With $x=n\cdot k$, it satisfies
$$
 n'=\Omega\times n+\sigma(k-xn),\qquad
 \sigma=\gamma/2\ \text{before the cut},\quad -\gamma/2\ \text{after},
 \qquad
 \gamma\int_0^T(1-x^2)\,dt\le4(1+o(1))\varepsilon .
$$
The last estimate is his Section 1, equation (2); its uniformity in
duration is essential. A jump at the cut is allowed.

For $j=\eta,d$ let $m_j$ be the normalized forward Bloch vector at
detuning $-i(j-\gamma/2)$ and $z_j=k\cdot m_j$. Then
$$
 m_j'=\Omega\times m_j+j(k-z_jm_j),\qquad
 z_j\ge\sqrt{1-j^{-2}},\qquad
 I_j:=\int_0^T(1-z_j)\,dt\ge H(j)L-o(L).
$$
Indeed $m_j(0)=k$ and $z_j'\ge-\sqrt{1-z_j^2}+j(1-z_j^2)$
gives the barrier. The final ground amplitude $A$ is analytic and
contractive in the lower half-plane, with $|A|^2\le\varepsilon$ on
the band. At this imaginary point its negative log squared modulus is
$jI_j+\log(2/(1+z_j(T)))$, at least
$(2/\pi)\arctan(1/(j-\gamma/2))\log(1/\varepsilon)$ by harmonic
measure. The endpoint term is bounded and
$\log(1/\varepsilon)\ge L-O(\log L)$. Both tests use the same drive.

## The spectral remainder

Put $m=m_\eta$, $z=z_\eta$, $c=n\cdot m$. As in Soga's Section 3,
$$
 c'=\eta(x-zc)+\sigma(z-xc).
$$
The quadratic form $x^2-2ac(x-zc)$ in $n$ vanishes normal to the
plane spanned by $k,m$ and in the orthonormal frame along $m,k-zm$
has matrix
$$
 \begin{pmatrix}z^2&(z-a)\sqrt{1-z^2}\\
 (z-a)\sqrt{1-z^2}&1-z^2\end{pmatrix}.
$$
Its largest eigenvalue is $1/2+(z-a)\sqrt{1+a^2+2az}$ since
$z\ge a$. Thus, including $z=1$ by continuity,
$$
 1-x^2+2ac(x-zc)
 \ge (1+a)(1-z)+(\sqrt2-1)(z-a)(1-z).
$$
In fact the excess over the first term in the eigenvalue bound is
$(z-a)2a(1-z)/(1+a+\sqrt{1+a^2+2az})$, and $a/(1+a)=\sqrt2-1$.
Write $J=\int_0^T(z-a)(1-z)\,dt$. Substituting the derivative
and integrating separately across the cut gives
$$
 (1+a-O(\gamma)) I_\eta+(\sqrt2-1)J
 \le (1+O(\gamma))\int_0^T(1-x^2)\,dt+O(1).              \tag{1}
$$
Indeed the derivative of $(a/\eta)c^2$ costs at most $2a/\eta$
in endpoints, and $|z-xc|\le\tfrac32(1-x^2)+(1-z)$ by resolving
the horizontal components and using Young's inequality. There is
no error proportional to $\gamma T$.

## Comparing the two damped trajectories

Put $y=z_d$, $p=m_\eta\cdot m_d$. The common rotation cancels:
$$
 p'=(d-\eta)(z-y)+(\eta z+d y)(1-p).
$$
We claim the pointwise bound
$$
 (1-y)-p'/(d-\eta)\le [r+K(z-a)](1-z).                 \tag{2}
$$
The left side equals $1-z-(\eta z+dy)(1-p)/(d-\eta)$.
For $z\ge b$ this suffices, since $K\ge1/(1-a)$ and
$1-r=(b-a)/(1-a)$. For $a\le z\le b$, the largest possible
$p$ at fixed $z$ under $y\ge b$ occurs with parallel horizontal
components and $y=b$ (minimum polar-angle separation). Hence
$$
 1-p\ge f(z):=1-bz-\tfrac12\sqrt{1-z^2}.
$$
Let $C=(\eta a+db)/(d-\eta)$. By convexity and the tangent at $a$,
$$
 C f(z)\ge b-a-C(b-1/2)(z-a)
          =(1-a)[1-r-K(z-a)] ,
$$
where $Cf(a)=b-a$ and $C(b-1/2)=K(1-a)$ by substitution.
When the bracket is nonnegative we may replace $1-a$ by $1-z$;
otherwise use $1-p\ge0$. This proves (2).

Since $p(0)=1$ and $p(T)\le1$, integration gives
$I_d\le rI_\eta+KJ$. Substitute in (1) to obtain
$$
 (1+a-\lambda r-O(\gamma))I_\eta+\lambda I_d
 \le 4(1+o(1))\varepsilon/\gamma+O(1).
$$
Both coefficients on the left are positive for small $\gamma$.
Applying the two harmonic bounds and dividing by $4L$ proves the
stated result, including for drives with arbitrarily long dark gaps.

For reproducibility the coefficient is $0.118614562076\ldots$.
One rational lower check uses
$1.41421356237<\sqrt2<1.41421356238$,
$1.73205080756<\sqrt3<1.73205080757$ (square the endpoints),
and $\pi<3.14159265360$ (e.g. Machin's formula).
Use the lower endpoint of $a$ for the first arctangent argument
and the first 40 terms of the alternating arctangent series for
both lower estimates; bound the positive prefactors by interval
arithmetic. No sweep certificate is required for this converse.
