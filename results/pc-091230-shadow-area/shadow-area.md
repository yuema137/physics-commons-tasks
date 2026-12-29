# Sharp individual shadow areas for isotropic solids, and an unrestricted lightcurve bound

**Partial result for [PC-91230](https://openrsi.foundation/openrsi-physics/commons/p/PC-091230/).** Every planar shadow of a uniform three-dimensional convex body of identity covariance has area in
$$
 [6\sqrt3,\;20\pi/3].
$$
Both endpoints are sharp individually. It follows that the equatorial area ratio in the problem satisfies
$$
 R<\frac{10\pi}{9\sqrt3}=2.01533\ldots,\qquad R^2<\frac{100\pi^2}{243}.
$$
If even one dimmest equatorial shadow is centrally symmetric, then $R\le5\pi/9< B$. Symmetry of the solid is not required. The unrestricted estimate does not reach the proposed $B=1.91566\ldots$.

The key lower area bound is a planar determinant inequality for **arbitrary nonnegative concave densities**. The density need not have its centroid at the area centroid. We control the change of centroid in passing to a convex radial moment body.

## 1. Reduction

Write $C$ for the covariance of the uniform mass. In principal axes the inertia per unit mass is $(\operatorname{tr} C)I-C$. Thus $C=\operatorname{diag}(s,s,d)$ with $s>d>0$. Whitening by $C^{-1/2}$ multiplies each equatorial area by the same $1/\sqrt{sd}$ and preserves central symmetry of shadows: the map preserves both each view line and its perpendicular plane. In the whitened body the projected mass has identity covariance on every shadow $D$. Its density is proportional to the chord length, concave on $D$ since convex interpolation of two chords lies in the interpolated chord. Hence it suffices to prove for a random planar point with nonzero nonnegative concave density on $D$ and covariance $\Sigma$,
$$
 6\sqrt3\le |D|/\sqrt{\det\Sigma}\le20\pi/3. \tag{1}
$$
Here $D$ is compact convex with interior. Values on the boundary can be replaced by upper limits without affecting the result.

## 2. Upper area

Normalize the probability density $f$ to have mean zero in the sense $\int x f(x)\,dx=0$ and covariance $I$. Let $A=|D|$ and $a(t)=|\{f\ge t\}|/A$ for $0<t<\max f$. By planar Brunn–Minkowski $g=\sqrt a$ is concave and nonincreasing with $g(0+)=1$. Then
$$
 \int a^2\,dt\ \ge\ \tfrac35\int a\,dt .
$$
Indeed $L(u)=|\{t:g(t)>u\}|$ on $0<u<1$ is concave by interpolation of the hypograph, so $L(u)/(1-u)$ is nondecreasing. By layer cake the difference equals $\int_0^1(4u^3-6u/5)L(u)\,du$. The coefficient changes sign once from negative to positive and integrates to zero against $1-u$, proving the comparison.

Among sets of area $A a(t)$ the centered disk minimizes the integral of $|x|^2$ (compare inside and outside the equal-area disk). Thus
$$
 2=\int |x|^2 f(x)\,dx\ge \frac{A^2}{2\pi}\int a(t)^2\,dt
 \ge\frac{3A}{10\pi},
$$
using $A\int a=1$. A disk with radial tent density proportional to $(1-|x|/r)_+$ attains equality after normalization. It is realized by a double cone, scaling the axial coordinate to unit variance.

## 3. Lower area: radial moment body

By affine invariance now give $D$ area one and put its **uniform area centroid** at zero. Normalize $f$ to integral one. Write $Y$ for a boundary point chosen with cone probability, so for uniform $X$ in $D$ we have $X\overset d=TY$, with $T$ independent of $Y$ and density $2t$ on $[0,1]$. In particular $\mathbb E Y=0$. Below expectations are over $Y$. Define
$$
 p=2\int_0^1 t f(tY)\,dt,\quad
 m=3\int_0^1 t^2 f(tY)\,dt,\quad
 q=4\int_0^1 t^3 f(tY)\,dt .
$$
Write $f_0=f(0)\ge1$ by Jensen. Also $\sup f\le3$: the homothets of $D$ about a maximum with scale $1-t$ have density at least $t\max f$. Hence $1/5\le q\le3$, using $f(tY)\ge(1-t)f_0$.

Form the radial body $K$ with boundary radius $q^{1/4}Y$ on each ray (Ball's moment-body construction). For completeness, convexity needs no evenness assumption. Extend $f$ by zero, which is log-concave. For boundary points $x_1,x_2$ of $K$, each measure $4r^3 f(rx_i)\,dr$ on the positive ray has mass one. Write $r_i(u)$ for its quantile at $0<u<1$. For $x=\sum_i\lambda_i x_i$, $\lambda_i>0$, $\sum\lambda_i=1$, define $r^{-1}=\sum\lambda_i/r_i$ and $\theta_i=\lambda_i r/r_i$. Then $rx=\sum\theta_i r_i x_i$, $r=\sum\theta_i r_i$, and $r'/r=\sum\theta_i r_i'/r_i$. By log-concavity and weighted AM–GM,
$$
 4r^4 f(rx)\,r'/r
 \ \ge\ \prod_i [4r_i^4 f(r_i x_i)\,r_i'/r_i]^{\theta_i}=1 .
$$
Integrating in $u$ gives $\int_0^\infty 4r^3 f(rx)\,dr\ge1$, exactly membership in $K$ (the origin is automatic). The quantiles are differentiable in the open interval since the ray densities are continuous and positive inside their supports. This proves convexity by radial filling.

The area $s$ of $K$, the first moments $v,w$ of uniform area on $K$ (unnormalized) and of $f$ respectively, and their **common raw second-moment matrix** $M$ are
$$
 s=\mathbb E\sqrt q,\qquad v=\tfrac23\mathbb E[Yq^{3/4}],\qquad
 w=\tfrac23\mathbb E[Ym],\qquad M=\tfrac12\mathbb E[YY^\top q].
$$
Use $|z|_*^2=z^\top M^{-1}z$. The ordinary planar random-triangle inequality [1] gives
$$
 \det M\,(1-|v|_*^2/s)
 =s^2\det\operatorname{Cov}(\mathrm{Unif}(K))\le s^4/108 . \tag{2}
$$
Indeed the expected squared area of a triangle on three independent points is $3!\det\operatorname{Cov}/4$ by expansion, and a uniform triangle maximizes this divided by the squared area of the body. Since $\det\Sigma=\det M(1-|w|_*^2)$, it remains to show
$$
 |v|_*^2\le s(1-s^4)+s^5|w|_*^2 . \tag{3}
$$

## 4. Centroid correction

We record elementary ray inequalities:
$$
 P=p-\tfrac56 q-\tfrac16 f_0\ge0,\qquad
 0\le L=m-\tfrac{15}{16}q-\tfrac1{16}f_0\le\tfrac9{16}P,\qquad m\le\tfrac54 q .
$$
The first two functionals vanish on affine functions. On the negative hinge $-(t-a)_+$ they are $a(1-a)^2(1+a)^2/6$ and $a(1-a)^2(3a^2+2a+1)/16$, respectively. The ratio is at most $9/16$; interpolate concave functions piecewise linearly and pass to the limit. For the last inequality $f(tY)/(1-t)$ is nondecreasing by concavity, so the integral of $(3t^2-5t^3)f(tY)$ is nonpositive by its single sign change and equality for $f=1-t$.

Thus with $Q=\mathbb E q$,
$$
 s^2\le Q\le1,\quad \mathbb E L\le\tfrac{15}{32}(1-Q),\quad 0\le L\le\tfrac5{16}q,
$$
using $\mathbb E p=1$. For any real $a,b$, Cauchy–Schwarz and $\mathbb E Y=0$ give
$$
 |v-aw|_*^2\le \tfrac89\,\mathbb E\frac{(q^{3/4}-a m-b)^2}{q}. \tag{4}
$$
This follows by testing the vector against any linear functional and using the formula for $M$. For $a^2<s^5$ it suffices to bound the right side by
$$
 (1-s^4)(s-a^2/s^4). \tag{5}
$$
Indeed $|v|_*^2\le s^5|w|_*^2+|v-aw|_*^2/(1-a^2/s^5)$ by completing the square.

**Range $s\le 41/50$.** Take $a=0,b=13/25$. Throughout $1/5\le q\le3$,
$|q^{3/4}-b|\le(39/50)q^{3/4}$ by the two endpoints. Thus (4) is at most $(8/9)(39/50)^2s<s(1-s^4)$.

**Range $41/50\le s\le24/25$.** Take $a=1/2$, $b=1/4-f_0/32$. Then
$$
 |q^{3/4}-a m-b|\le q^{3/4}/3 .
$$
Indeed $15q/32+1/4\le a m+b\le5q/8+7/32$. With $z=q^{1/4}\in[2/3,4/3]$ the required inequalities are $45z^4-64z^3+24>0$ and $-60z^4+128z^3-21>0$, by checking the first at its minimum $16/15$ and the second at $2/3$. Thus (4) is at most $8s/81$. The function $(1-s^4)(1-1/(4s^5))$ exceeds $8/81$ at both endpoints and is concave there and in between (expand as $1-s^4-1/(4s^5)+1/(4s)$). This proves (5).

**Range $24/25\le s\le1$.** Take $a=4/5$, $b=1/4-f_0/20$. The residual is $-G-(4/5)L$, with $G=(1+3q)/4-q^{3/4}$. We have
$$
 0\le G\le \tfrac12\sqrt q\,|\sqrt q-1|.
$$
For $z=q^{1/4}$ the upper difference factors as $(1-z)(5z^3+z^2-z-1)/4$ below one and $(z-1)(-z^3+3z^2+z+1)/4$ above one, nonnegative on the stated range. Consequently
$$
 \mathbb E[G^2/q]\le (1-2s+Q)/4,\qquad
 \mathbb E[(4L/5)^2/q]\le 3(1-Q)/32 .
$$
The triangle inequality in $L^2$ followed by Cauchy–Schwarz bounds (4) by
$$
 \tfrac89(\tfrac14+\tfrac3{32})(2-2s)=\tfrac{11}{18}(1-s).
$$
This is at most (5): $(1+s+s^2+s^3)(s-16/(25s^4))$ is increasing and exceeds $11/18$ at $24/25$. This completes (3) with strict inequality unless $s=1$.

Equality in the lower bound requires $s=Q=1$ and $q=1$ almost surely. Then $f_0=1$ and $P=0$ almost surely; the hinge calculation forces affine radial profiles, hence constant density by $q=1$. More directly, equality in Jensen at the interior area centroid forces $f$ affine by its supporting plane, and $q=1$ forces zero slope. Equality in (2) then gives a triangular shadow. Triangle prisms realize this bound after whitening. If a shadow has constant chord length the two endpoints are affine, being both convex and concave after subtracting that constant. The solid is an affine prism. Its normalized spherical ratio is at most $\sqrt{11/3}$ by [2, section 8], excluding simultaneous attainment of the two area endpoints. This gives the strict ratio bound.

## 5. One centrally symmetric dimmest shadow

If $D$ is centrally symmetric, replace $f$ by $(f(x)+f(-x))/2$ about that center. This preserves concavity and increases covariance in the semidefinite order by removing the squared mean. The moment body is now centrally symmetric, $v=w=0$ and $s\le1$. In (2) replace $108$ by $144$ using the planar symmetric inequality below. This gives $|D|\ge12\sqrt{\det\Sigma}$ for the original law, proving the claimed $5\pi/9$ bound. For example $B^2>3.6$ by isolating the positive quintic root between $0.931$ and $0.932$ and bounding numerator and denominator separately.

For completeness, on any centrally symmetric planar polygon of area one with more than four vertices, move a vertex parallel to the line through its two neighbors, and move the opposite vertex oppositely. The two removed ear triangles have disjoint interiors. Keep the remaining polygon fixed and shear each ear affinely, fixing its base, so area stays fixed up to either loss of convexity. In coordinates with horizontal motion a uniform point is transported as $(X+tZ,Y)$ for fixed random variables $X,Y,Z$. The determinant $\operatorname{Var}(Y)\operatorname{Var}(X+tZ)-\operatorname{Cov}(Y,X+tZ)^2$ is convex in $t$ by Cauchy–Schwarz. Both endpoints of the convexity interval are finite since the supporting lines of the neighboring edges must retain the rest of the polygon on their inner side (equivalently the two adjacent angles at each base endpoint must sum to at most $\pi$). At an endpoint a collinearity removes an opposite pair of vertices. Iterate at the better endpoint to a parallelogram, whose area-one covariance determinant is $1/144$. Approximation extends the inequality to symmetric planar convex bodies.

## Sources and comparison

1. G. Ambrus and K. J. Böröczky, [Stability results for the volume of random simplices](https://arxiv.org/abs/1005.5024), Theorem 2, planar random triangle inequality.
2. X. Zhang and Z. Cui, [proposal 10996](https://github.com/OpenRSI-Foundation/physics-commons/issues/10996), [proof](https://github.com/DelicateNorman/asteroid-inertia-brightness/blob/a775f4c956c05083e41dfe9d5f1089627cdab597/proof.md), affine reduction and prism bound.
3. K. Ball, [Logarithmically concave functions and sections of convex sets in R^n](https://matwbn.icm.edu.pl/ksiazki/sm/sm88/sm8817.pdf), radial construction; the proof above includes the nonsymmetric case.
4. [12089](https://github.com/OpenRSI-Foundation/physics-commons/issues/12089), [12216](https://github.com/OpenRSI-Foundation/physics-commons/issues/12216), [12321](https://github.com/OpenRSI-Foundation/physics-commons/issues/12321): prior results on chord midpoints, affine tapers, separable directions and other special classes. Our unrestricted comparison uses the two projected mass laws separately, so it leaves open the stronger compatibility needed to attain or improve the proposed ratio.
