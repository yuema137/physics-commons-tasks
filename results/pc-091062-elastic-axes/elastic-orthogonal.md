# Orthogonal-axis iteration at the minimum bulk modulus

**Partial result for [PC-91062](https://github.com/OpenRSI-Foundation/physics-commons/issues/9414).**
For the equal mixture of the phases $(K,\mu)=(1,1),(2,2)$ there is an
isotropic tensor in the prescribed closure at $K=24/17$ whose shear
modulus satisfies
$$
 1.3999008064651205\ \le \mu_\infty\le\ 1.399900806465139 .
$$
In particular $M\ge 1.3999008064651205$, improving the proposal's
$56925/40672$. The upper endpoint here bounds **only the construction**,
not $M$. There is no matching universal estimate in this argument.

We use the seed and the periodic lamination principle of Xinglang Zhang
and Zhiqing Cui, [proposal proof, §§10–11](https://github.com/DelicateNorman/elastic-corner/blob/12de8caf7360aa2420027d231cb4bee00e56cc3a/proof.md).
Instead of the compliance-trace bound of their §12, we iterate a pair of
laminations and certify the actual isotropic limit.

## Seed and notation

Use the Frobenius metric on symmetric matrices. Write $q_u=(3uu^T-I)/\sqrt6$
for a unit vector $u$. Let $T_u(a,b,c)$ act by $3K=72/17$ on the scalar
line, by $a$ on $q_u$, by $b$ on the two planar trace-free modes in
$u^\perp$, and by $c$ on the two shear modes joining $u$ to its plane.
These are stiffness eigenvalues, so in the isotropic case $a=b=c=2\mu$.

For clarity, the proposal starts with hard material and laminates with
soft along the three coordinate axes, retaining fractions $5/6,4/5,3/4$
of the previous material. The product is $1/2$. By the inverse laminate
formula in §10 the resulting cubic tensor has eigenvalues $72/17$,
$23/8$, $11/4$ on scalar, diagonal deviatoric and off-diagonal modes.
Mixing equally with its rotation by $\pi/4$ about the layer normal $z$
averages the two planar trace-free eigenvalues without traction loss,
giving the seed
$$
 T_z(23/8,45/16,11/4).
$$
Every subsequent ingredient is an equal-fraction composite. We use
§11's separation-of-scales argument (including the complementary stress
bound and exact volume adjustment) for each finite laminate. Thus all
iterates lie in the specified closure, without any common lattice or
intermediate isotropy requirement.

## Two laminations per step

Take orthonormal coordinate vectors $x,y,z$. Laminate $A=T_x(a,b,c)$
and $B=T_y(a,b,c)$ equally with normal $z$. Denote the result by $D$.
Then laminate $D$ equally with its rotation by $\pi/4$ around $z$, again
with normal $z$. The result is $T_z(a',b',c')$, where
$$
 p=a'=(a+3b)/4,\qquad
 b'=(3a+b+4c)/8-\frac{(a-b)^2}{16(K+2p/3)},\qquad
 c'=\frac{2bc}{b+c}.
$$

Indeed set $H=(A+B)/2$, $J=(A-B)/2$ and $Vw=\mathrm{sym}(w\otimes z)$.
Minimizing over layer strains $E\pm Vw$ gives
$D=H-JV(V^*HV)^{-1}V^*J$. On diagonal deviators use the basis
$q_z,h=(xx^T-yy^T)/\sqrt2$. There $A,B$ equal $b$ times the identity
plus $(a-b)$ times projection on $q_x,q_y$ respectively. Their directions
have coordinates $(-1/2,\pm\sqrt3/2)$. Thus $H$ is diagonal with entries
$p,(3a+b)/4$, and $J$ only has off-diagonal entries of magnitude
$\sqrt3|a-b|/4$. Both phases agree on the scalar line.
Since $Vz=zz^T=I/3+\sqrt{2/3}\,q_z$, the normal correction subtracts
$(a-b)^2/[8(K+2p/3)]$ on $h$ only.

Each off-diagonal mode is separate in both ingredients. The $xz,yz$
modes receive the harmonic mean of $b,c$ by the same minimization,
while $xy$ keeps $c$. Hence the rotation in step two simply interchanges
the corrected $h$ eigenvalue and the $xy$ eigenvalue, leaving the action
on $\operatorname{ran}V$ unchanged. The second correction is zero.
This proves the recurrence including all cross terms.

## Convergence and certification

On the initial interval $[11/4,23/8]$ all three outputs are convex
combinations of the inputs. In the middle row the weights are
$(3/8-t,1/8+t,1/2)$ with $t=(a-b)/[16(K+2p/3)]$, so $|t|<1/16$.
In the last row the weights are $(0,c/(b+c),b/(b+c))$.
Each row, including the first, places at least $1/16$ on $b$.
Removing this common mass shows that the spread shrinks by a factor
at most $15/16$ and the intervals between the smallest and largest
entries are nested. Thus the limiting triple is constant. Closedness
gives the claimed isotropic tensor at exactly the original bulk response.

The map is also coordinatewise monotone: increasing any eigenvalues
increases both layer tensors in quadratic-form order, which is preserved
by minimization over the same strain jumps, rotation and the second
lamination. This applies to all positive triples. Therefore rounding
every step down or up bounds the exact triple componentwise. Here is
the full rational certificate (Python 3):

```python
from fractions import Fraction as Q

scale = 10**15
for sign, expected in [(1, 2799801612930241), (-1, 2799801612930278)]:
    a, b, c = Q(23, 8), Q(45, 16), Q(11, 4)
    for _ in range(40):
        p = (a + 3*b)/4
        v = (3*a + b + 4*c)/8 - (a-b)**2/(16*(Q(24, 17) + 2*p/3))
        w = 2*b*c/(b+c)
        a, b, c = [Q(sign*((sign*x*scale)//1), scale) for x in (p, v, w)]
    assert a == b == c == Q(expected, scale)
```

The exact limit lies between these two rounded triples by nesting of
the exact intervals. Dividing by two gives the stated shear interval.
