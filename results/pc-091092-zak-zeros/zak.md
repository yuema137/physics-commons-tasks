# Opposite zero graphs obstruct Gaussian Chern frames, even with one unrestricted orbital

**Partial result for [the two-orbital projector question](https://openrsi.foundation/openrsi-physics/commons/p/PC-091092/).** In the normalized quadratic-growth Zak reduction, **no nonzero constant orbital combination of the window can be a finite sum of polynomial Gaussian packets**, even if the orthogonal component is completely unrestricted apart from the frame hypotheses. This includes arbitrary complex widths with positive real part, translations and modulations. We also exclude infinite families, including a single Gaussian times a nonzero positive compactly supported continuum mixture of real exponentials with a regular endpoint density, as detailed below. The general existence question remains open.

The prior [result of Feng-Yuan Kuang](https://github.com/OpenRSI-Foundation/physics-commons/issues/10394), [fixed proof §§1–4](https://github.com/fykuang02/open-problem/blob/a417e057060ea503d3fa66a6e9277c2ca0ac9e59/problems/PC-91092/README.md), rules out **both** components being finite packets by the zero-translation orthogonality equations. That argument cannot discard the Fourier contribution of an unknown second component. Here we instead use the complex zero set of just one component and the full normalization. The starting problem and the earlier stretched-exponential construction are due to [Zhang and Cui](https://github.com/OpenRSI-Foundation/physics-commons/issues/9606).

## 1. A geometric necessary condition

We use Kuang's quadratic-growth frame theorem as input. If the desired projector exists, it has an entire column $s=(a,b)^T$ on $\mathbb C^2$ with $Z=(z,\zeta)$, $s^\star(Z)=s(\bar Z)^\dagger$,
$$
s^\star s=1,\quad P=ss^\star,\quad
s(z+m,\zeta+n)=e^{2\pi i m\zeta}s(z,\zeta)\quad (m,n\in\mathbb Z),
$$
and $\log\|s(X+iY)\|\le C(1+|Y|^2)$ for real parts in the unit square. A constant unitary change of orbitals preserves these conditions. In particular $a$ can represent any unit row applied to the frame. It cannot vanish identically since that would make the range constant. The factors on translating real parts give a bound $C'(1+|Z|^2)$ on all of $\mathbb C^2$, and the same upper bound holds for $\log\|s(\bar Z)\|$.

**Opposite graph obstruction.** Let $D$ be a nonempty complex disk and $\tau$ a nonreal number. It is impossible that along any common sequence $R\to\infty$ the divisor $a=0$ contains both holomorphic graphs
$$
Z_R^\pm(t)=R(t,\tau t+e_R^\pm(t)),\qquad t\in\pm D,
\qquad e_R^\pm\longrightarrow0
$$
locally uniformly. The two errors need not be related.

Indeed the functions
$$
H(Z)=\log|b(Z)|+2\pi\Re z\,\Im\zeta
$$
are read wherever $b\ne0$. This expression is invariant under real integer translations. At a zero of $a$, the identity $b(Z)\overline{b(\bar Z)}=1$ holds; hence $H(Z)+H(\bar Z)=0$. Also $|\log|b(Z)||\le C'(1+|Z|^2)$ there by the two upper bounds. Thus
$$
L_R^\pm(t)=R^{-2}\log|b(Z_R^\pm(t))|
$$
are locally uniformly bounded harmonic functions, since the holomorphic restrictions have no zeros. Take a common subsequence converging locally uniformly to harmonic functions $L^\pm$ on the two disks.

For each fixed $t\in D$ there are $t_R\to t$ and $v_R\to-t$ such that
$$
Z_R^-(v_R)=\overline{Z_R^+(t_R)}+(m_R,n_R),\qquad m_R,n_R\in\mathbb Z .
$$
To see this, round $-2R\Re t$ and $-2R\Re(\tau t)$ to the nearest integers $m_R,n_R$. Substitute $v_R=\overline{t_R}+m_R/R$. The equation for $w=\overline{t_R}$ becomes
$$
(\tau-\bar\tau)w+\tau m_R/R-n_R/R+
e_R^-(w+m_R/R)-\overline{e_R^+(\bar w)}=0 .
$$
Near $\bar t$ these holomorphic left sides converge to $(\tau-\bar\tau)(w-\bar t)$. Rouché's theorem on a small fixed circle gives a root converging to $\bar t$. This step requires actual translated intersections, not merely close points at which the unscaled frame may change rapidly.

Now use periodicity and the normalization identity at these intersections, divide by $R^2$, and take the limit. For every $t\in D$,
$$
L^+(t)+L^-(-t)+4\pi\Re t\,\Im(\tau t)=0 .
$$
The first two terms are harmonic; the Laplacian of the last is $8\pi\Im\tau\ne0$. This proves the obstruction.

## 2. One arbitrary-width finite packet component

With the same sign convention as the fixed proof, take the first scalar component of the window to be
$$
f(z)=\sum_{A,B}p_{A,B}(z)e^{-Az^2+Bz},\qquad \Re A>0,
\qquad a(z,\zeta)=\sum_{j\in\mathbb Z}f(z+j)e^{-2\pi i j\zeta}.
$$
Combine coincident pairs and remove zero polynomials. Suppose the remaining finite list is nonempty. We construct the forbidden graphs by exposing a width and then a linear exponent. The Gaussian sums converge normally on compact sets.

Choose $A$ among widths with smallest real part, taking the one with largest imaginary part among ties. Set $\tau=iA/\pi$, so $\Im\tau>0$. At $z=Rt$, $\zeta=\tau z+w$ the factor $e^{-2Azj}$ from this width cancels the $zj$ part of the Zak phase. For another width $A'$ write $\Delta=A'-A$. After division by $e^{-Az^2}$, the real quadratic exponent from that width is bounded above, on optimizing the real index $j$, by $R^2 Q_\Delta(t)$ where
$$
Q_\Delta(t)=-\Re(\Delta t^2)+\frac{\Re(\Delta t)^2}{\Re A'} .
$$
If $\Re\Delta>0$, then $Q_\Delta(1)=-\Re\Delta\,\Re A/\Re A'<0$. In a tie $\Delta=i d$ with $d<0$,
$Q_\Delta(1+i\eta)=2d\eta+d^2\eta^2/\Re A'<0$ for sufficiently small $\eta>0$. Choose a small closed disk about a nearby direction on which all these inequalities are strict, avoiding also the finitely many lines $\Re((B-B')t)=0$ for distinct exponents of the chosen width. Let $D$ be its interior. The quadratic inequalities hold on the opposite disk as well. Let $B_\pm$ uniquely maximize $\Re(Bt)$ for width $A$ on the respective disks.

On each disk divide $a(Rt,\tau Rt+w)$ by
$e^{-A(Rt)^2+B_\pm Rt}p_{A,B_\pm}(Rt)$, nonzero there for large $R$. Uniformly on the closed disks and on compact $w$-sets, the result tends to
$$
\Theta_\pm(w)=\sum_{j\in\mathbb Z}e^{-Aj^2+B_\pm j-2\pi i j w}.
$$
Indeed for the selected term the polynomial ratio tends to one for fixed $j$ and is bounded by $C(1+|j|)^{\deg p}$. Other linear exponents at that width are suppressed by $e^{-cR}$ up to polynomial factors. For the other widths complete the square in $j$: the remaining linear terms in $j$ shift the Gaussian center by $O(1)$ from an $O(R)$ center, and change the maximum by $O(R+1)$. The total contribution is bounded by a polynomial in $R$ times $e^{-cR^2+O(R)}$.

Each limiting theta function has a simple zero. For example, as a function of $v=e^{B_\pm-2\pi i w}$ it is $\sum_j q^{j^2}v^j$, $q=e^{-A}$, and the Jacobi triple product has factors $(1-q^{2l})(1+v q^{2l-1})(1+v^{-1}q^{2l-1})$, $l\ge1$. At $v=-q$ exactly one simple factor vanishes. Choose a small circle around a simple $w$-zero. By Rouché there is exactly one zero inside for every $t$ on the disk at large $R$, counting multiplicity. It is simple and depends holomorphically on $t$ by local implicit functions and uniqueness. These bounded choices $w_R^\pm(t)$ give §1 with $e_R^\pm=w_R^\pm/R$. This contradiction uses no ansatz at all for the other orbital.

## 3. Infinite modulations

Here is a different sufficient condition for exclusion. Let $f(z)=e^{-Az^2}g(z)$, $\Re A>0$, with $g$ entire of growth $\log^+|g(z)|=o(|z|^2)$. Suppose that on two opposite open sectors outside a fixed circle it has holomorphic logarithms $l_\pm$ with $|l_\pm(z)|=o(|z|^2)$ uniformly on closed subsectors. The sectors may be narrowed and taken simply connected. Then this component too is impossible.

Choose a disk $D$ compactly inside the first sector of directions, away from zero, with $-D$ inside the other. On each disk use
$$
z=Rt,\qquad \zeta=\tau z+l_\pm'(z)/(2\pi i)+w,\quad \tau=iA/\pi .
$$
Cauchy estimates give $l_\pm'=o(R)$ and $l_\pm''=o(1)$ uniformly even on a slightly enlarged scaled disk. Divide the Zak sum by $f(z)$. For $|j|\le cR$ with small fixed $c$, the residual modulation is
$\exp(l_\pm(z+j)-l_\pm(z)-j l_\pm'(z))=\exp(o(1)j^2)$
in the sense of an exponent bounded in absolute value by $o(1)j^2$. For $|j|>cR$, the global upper bound for $g$ and the local bounds for $l_\pm,l_\pm'$ give modulus at most $\exp(o(1)j^2)$, since $R\le |j|/c$. Thus the normalized sum converges normally and uniformly on the disks for bounded $w$ to the same theta series with $B=0$. The simple-zero argument gives the opposite graphs, now with errors $(l_\pm'(Rt)/(2\pi i)+w_R^\pm(t))/R=o(1)$.

For example, take
$g(z)=\int_a^b e^{rz}\rho(r)\,dr$
with real $a<b$ and a positive $C^1$ density nonzero at both endpoints. Integration by parts gives $g(z)=e^{bz}(\rho(b)/z+O(|z|^{-2}))$ on a closed cone about the positive real axis and the analogous $e^{az}(-\rho(a)/z+O(|z|^{-2}))$ on the opposite cone. These furnish the required logarithms. Even the uniform density, giving $(e^{bz}-e^{az})/z$, is not a finite polynomial Gaussian sum: on a positive real ray after removing the displayed Gaussian it has a negative power prefactor. More explicitly, a hypothetical finite expansion can first be multiplied by $z$; distinct quadratic-linear exponentials are linearly independent over polynomials by selecting a generic complex ray with strictly ordered real quadratic and then linear parts, removing the dominant term and repeating. Its polynomial coefficients would all be divisible by $z$, unlike the constants on the two endpoint exponentials.

**Scope.** These are restrictions on any normalized frame supplied by the Gaussian reduction, not a nonexistence theorem for every window. In particular the graph argument does not force opposite macroscopic graphs for a general two-variable divisor. Neither an unrestricted obstruction nor a Gaussian example follows from the present result.
