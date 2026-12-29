# Antipodal rigidity within four nodes of the odd spherical cubature bound

Partial answer to [Huai-Ming Yu's eleven-qubit problem](https://github.com/OpenRSI-Foundation/physics-commons/issues/11978).

**Theorem.** Let $m\ge5$. Every positive cubature on the unit two-sphere of strength $2m+1$ with at most
$$
F_m+4=(m+1)(m+2)+4
$$
distinct nodes is antipodal, with equal weights within each pair. No symmetry or equality of weights is assumed.

At $m=5$ this excludes **45** and reduces the entire question at 46 or below to at most 23 real projective axes. [Cheng and Yu](https://arxiv.org/abs/2609.40210), Theorem 3.4 and Lemma 4.1, exclude $F_m+1$ and prove antipodality at $F_m$; the classical tight case is impossible at strength eleven. Together with the proposer's 48-node construction, the remaining counts are 44, 46, 47 and 48. In particular, the theorem does **not** exclude 22 or 23 axes or settle the conjecture of [Latorre, Pascual and Tarrach](https://arxiv.org/abs/quant-ph/9803066).

## 1. The odd moments force a small curve

On each occupied axis choose one unit representative. Let $Y$ be the set of axes with nonzero difference of the two weights, counting an absent weight as zero. Write $k$ for the number of remaining occupied axes. They cost two nodes each, so
$$
|Y|+2k\le F_m+4.
$$
Suppose $Y$ is nonempty. Put $T=2m+1$. For every homogeneous form $p$ of degree $T$ we have
$$
\sum_{y\in Y} c_y p(y)=0,\qquad c_y\ne0,
$$
by the odd moments, with $c_y$ the signed differences. Work over the complex numbers for polynomial arguments. Write $H_j$ for ternary homogeneous forms of degree $j$, $D_j=\binom{j+2}{2}$ for their dimension, both zero for negative indices. Let $h_j$ be the evaluation rank on $Y$. Pairing evaluation vectors with the nondegenerate diagonal form of coefficients $c_y$ yields
$$
h_j+h_{T-j}\le |Y|\quad(0\le j\le T).
$$
Also, removing all points on a form of degree $b$ leaves, if nonempty, a full-support relation of degree $T-b$, by multiplication by that form.

We use the elementary fact that distinct common projective zeros of coprime plane forms of positive degrees $u,v$ can be interpolated in degree $u+v-2$ and higher. Indeed choose a line avoiding the finite intersection. The restrictions to the line are coprime binary forms, so in each degree $j\ge u+v-1$ their multiples span the binary forms (the sole syzygy generator is the pair of the two forms interchanged with one sign reversed). Subtract multiples of the original forms to make a given form divisible by the line. Thus from degree $u+v-2$ onward evaluation rank stays constant, since the line is nonzero at every point. Eventually products of lines separate all points. This proof requires no transversality.

Let $g$ have minimal degree $d$ among nonzero forms vanishing on $Y$. It may be chosen real, by taking real or imaginary parts. If another vanishing form $f$ of degree $j$ is not divisible by $g$, remove their gcd of degree $b<d$. The residual set off the gcd is nonempty by minimality. It lies in the intersection of the coprime quotients, yet has a full-support relation in degree $T-b$. This is impossible whenever
$$
(d-b)+(j-b)-2\le T-b .
$$
Here the quotients must have positive degrees since they vanish on the nonempty residual set.

If $d\ge m+1$, then $h_m=D_m$ and $h_{m+1}\ge D_{m+1}-1$: for $d=m+1$ two independent minimal forms are forbidden by the preceding argument. Hence $|Y|\ge F_m+m+1>F_m+4$. Thus $d\le m$. In degree $j=T+2-d$ every vanishing form is divisible by $g$, so $h_j=D_j-D_{j-d}$. Pairing with degree $d-2$ gives
$$
|Y|\ge D_{T+2-d}-D_{T+2-2d}+D_{d-2}=d(2m+4-d).
$$
For $d=1$ use just the rank in degree $T+1$, with no pairing.

## 2. The even moments give a rank-one obstruction

Let $X$ be the occupied axes off $g=0$, and $\ell=|X|\le k$. Each lies outside $Y$. On $H_m$ use the real spherical inner product with probability measure, extended bilinearly when necessary. Denote its evaluation kernel at a real unit vector $x$ by $K_x$. With $W_x$ the sum of the two weights, exactness for products of degree $m$ gives
$$
p=\sum_x W_x p(x)K_x\qquad(p\in H_m).
$$
For $p\in gH_{m-d}$ only $X$ contributes. Consequently the span of the $\ell$ kernels contains $gH_{m-d}$ of dimension $r=D_{m-d}$, and their images modulo that subspace span at most $\ell-r$ dimensions. But
$$
d(2m+4-d)+2r=F_m+d,\qquad 0\le2(\ell-r)\le4-d .
$$
In particular $d\le4$. At $m=5$ the possibilities are

| $d$ | minimum $\#Y$ | $r$ | maximum $\ell$ |
|---|---:|---:|---:|
| 1 | 13 | 15 | 16 |
| 2 | 24 | 10 | 11 |
| 3 | 33 | 6 | 6 |
| 4 | 40 | 3 | 3 |

Write $Q(z)=z\cdot z$ with no conjugation. Up to a common nonzero factor the kernel is
$$
K_x(z)=(x\cdot z)^m-\beta Q(z)(x\cdot z)^{m-2}+\text{terms divisible by }Q^2,
\qquad \beta=\frac{m(m-1)}{2(2m+1)}>0 .
$$
Indeed the restrictions of $H_m$ split into spherical harmonics of degrees $m,m-2,\ldots$. By the addition formula their kernel on the sphere is the sum of $(2j+1)P_j(x\cdot z)$ over those degrees, namely $P'_{m+1}(x\cdot z)$ by telescoping the Legendre derivative identity. Homogenizing the leading two coefficients gives the display. For $m=5$ the full kernel on the sphere is $21t(33t^4-30t^2+5)/8$ with $t=x\cdot z$.

The curve $g=0$ meets $Q=0$ at a complex projective point $z_0$: restrict $g$ to the parametrized conic, obtaining a binary form of positive degree or the zero form. If $\ell=r$, all kernels are divisible by $g$, so every $x\in X$ satisfies $x\cdot z_0=0$. This allows only one real axis, since the real and imaginary parts of a nonzero null vector are orthogonal of equal nonzero length. Yet $r\ge3$. This eliminates $d=3,4$ and leaves only $d=1,2$ with $\ell=r+1$.

## 3. A first derivative on the complex null conic

Choose a line or smooth conic component of $g=0$ over the complex numbers, and take $z_0$ on its intersection with $Q=0$. Such a component exists since $d\le2$; $g$ cannot be proportional to $Q$ since $Y$ is real and nonempty. In real orthonormal coordinates and after rescaling, $z_0=(1,i,0)$. On the component take a local parameter with a lift $z(\tau)$ starting at $z_0$ and derivative $v=(v_1,v_2,v_3)$ not proportional to $z_0$. No assumption is made that the component meets the null conic transversely.

As the kernels are proportional modulo $gH_{m-d}$ over the **reals**, their restrictions to this component are real multiples of one fixed restriction. At most one real axis has $x\cdot z_0=0$, and all others give nonzero values there. For the latter axes choose unit representatives
$$
x=\rho(\cos\theta,\sin\theta,u),\qquad
\rho=(1+u^2)^{-1/2},\quad u\in\mathbb R .
$$
The values at $z_0$ are proportional to $\rho^m e^{im\theta}$, so real proportionality permits at most $m$ longitudes modulo $\pi$. Choose the sign of each representative to use a fixed lift of its longitude.

All nonzero restrictions at $z_0$ have the same logarithmic derivative there. By the kernel formula this is
$$
m e^{-i\theta}(v_1\cos\theta+v_2\sin\theta+v_3u)
-2\beta(v_1+i v_2)e^{-2i\theta}(1+u^2).
$$
For each longitude this is a nonconstant polynomial in $u$ of degree at most two: if $v_1+i v_2=0$, then $v_3\ne0$ by the choice of lift. Thus there are at most $2m$ nonexceptional axes.

Including the possible exceptional axis gives $\ell\le2m+1$. But $\ell=r+1\ge \binom m2+1$, greater than $2m+1$ for $m\ge6$. At $m=5$, degree one gives $\ell=16>11$. Only $m=5,d=2,\ell=11$ remains, and an exceptional axis is necessary.

That axis is the third coordinate axis. Its kernel has zero value at $z_0$, hence zero class modulo $gH_3$ because evaluation there is nonzero on the one-dimensional image. Thus $g$ divides
$$
z_3(33z_3^4-30z_3^2Q+5Q^2).
$$
The two quadratic factors $z_3^2-cQ$ correspond to the distinct roots of $33c^2-30c+5=0$, neither zero nor one. Both have rank three and are irreducible even over the complex numbers. Therefore $g$ must be one of them up to scale. Differentiating its equation at $z_0$ forces $v_1+i v_2=0$. Now the logarithmic derivative is **linear** with nonzero slope, allowing at most five nonexceptional axes instead of ten. This final contradiction proves $Y$ empty.
