# A rational four-Michelson frame with sensitivity above 0.4069527916565

For PC-90036 in the normalization of [the proposal](https://github.com/OpenRSI-Foundation/physics-commons/issues/726), the explicit network below satisfies

$$
0.4069527916565 < m(\mathcal N) < 0.4069527916567 .
$$

Both endpoints are exact decimals. Only the lower endpoint bounds the global optimum from below. This is a partial result, not an optimality or classification claim. The global upper bound [839/2000](https://github.com/OpenRSI-Foundation/physics-commons/issues/1649) is unchanged.

The starting point is **not a new numerical optimum**. It is the `numerical_c2_candidate` in the [pinned certificate](https://github.com/xiaohuang-6/pc-90036-four-detector-maximin/blob/e406edb939eb7031239597d9db28e30fd7d2036e/submission/certificate.json) of [the earlier lower bound](https://github.com/OpenRSI-Foundation/physics-commons/issues/877). We converted its first and third arm frames to unit quaternions, scaled by $10^{15}$ and rounded. The integers below alone define our network. The earlier *rational* frame is different: [the independent verifier](https://github.com/OpenRSI-Foundation/physics-commons/issues/1486) reports an upper bound of 0.4069514 for it. We use the prior projected Gram and Bernstein ideas, but reduce this symmetric network to univariate cubic-discriminant tests.

## Construction

Use these scalar-first quaternions:

```
(700635101539822, -163131652683311, 169684851315312, -673576699134698)
(-302151945215811, 123109981284321, -290356706354061, 899578299863718)
```

For $q=(w,x,y,z)$ and $d=q\cdot q$, use arms

$$
a=(d-2y^2-2z^2,2xy+2wz,2xz-2wy)/d,\qquad
b=(2xy-2wz,d-2x^2-2z^2,2yz+2wx)/d.
$$

Take each pair and its image under $S=\mathrm{diag}(1,-1,-1)$. The script checks orthonormality before forming $D_i=(a_i a_i^T-b_i b_i^T)/2$. Write $E_i=L D_i$ with $L$ the common denominator including both endpoints.

## Full-sphere lower certificate

For a nonzero ray $n=(X,Y,Z)$ put $s=n^Tn$, $P=I-nn^T/s$, $v_i=E_i n$, $p_i=n^Tv_i$. Projection to transverse trace-free tensors is $E\mapsto PEP-\mathrm{tr}(PE)P/2$. Taking inner products and expanding gives the scaled response Gram matrix

$$
G_{ij}=2s^2\langle E_i,E_j\rangle-4s v_i^Tv_j+p_i p_j
=2s^2 L^2(AA^T)_{ij}.
$$

For the lower endpoint $\ell$ set $h=2s^2(L\ell)^2$, $T=\mathrm{tr}(G)$ and

$$
F=T^2-\mathrm{tr}(G^2)-2h(T-h)
=2(2s^2 L^2)^2(\sigma_1^2-\ell^2)(\sigma_2^2-\ell^2).
$$

It suffices to show $F>0$ everywhere and $T-2h>0$ at $(1,0,0)$ (checked directly). Indeed the ordered squared singular values are continuous, and neither can cross the threshold on the connected sphere. Compactness gives a strict minimum bound.

$F$ is homogeneous of degree eight, invariant under $S$ by detector permutation and under inversion. Hence it is even in $X$. Write $t=X^2$. Polynomial division by $t+Y^2+Z^2$ gives a cubic $at^3+bt^2+ct+d$ and a remainder independent of $t$. The weights of $a,b,c,d$ in $(Y,Z)$ are respectively $0,2,4,6$, and the remainder has degree at most eight.

Use $(Y,Z)=(6,u)$ or $(u,6)$ with $-6\le u\le6$. These cover all nonaxial rays by common rescaling; the axis is checked by $a=F(1,0,0)>0$. On each chart at each integer $u=-6,\dots,6$, `cubic` interpolates $F/s$ at $t=0,1,4,9$ and checks it at $16$. Multiplying back by $s$ gives agreement of two degree-at-most-four polynomials at five distinct points. Thus the remainder vanishes at all thirteen nodes and therefore identically. This also justifies the coefficient degree bounds used for interpolation.

For each interval we prove $d>0$ and either both $b,c>0$ or

$$
\Delta=b^2c^2-4ac^3-4b^3d-27a^2d^2+18abcd<0.
$$

In the second case there is exactly one real root, necessarily negative because $a,d>0$. Either test proves positivity for every $t\ge0$.

The four univariate polynomials $b,c,d,-\Delta$ have degree at most twelve. `transform` inverts the degree-twelve Bernstein evaluation matrix at $(u+6)/12=i/12$, scaled by $12^{12}$, clearing denominators by positive factors. `bisect` uses midpoint de Casteljau subdivision with each child scaled by $2^{12}$. Strict positivity of all coefficients proves strict positivity on the closed interval by the nonnegative partition of unity. Subdivision never accepts on depth alone.

## Fixed-network upper witness

Every unit linear combination of $(e_1e_j^T+e_je_1^T)/\sqrt2$, $j=2,3$, is transverse to a unit direction perpendicular to $e_1$ and the corresponding combination of $e_2,e_3$. With $U_i=(E_i)_{12}, V_i=(E_i)_{13}$, the scaled response quadratic form on this circle is twice the Gram matrix of $U,V$. Subtracting $(L\,0.4069527916567)^2 I$ gives a strictly negative determinant by exact arithmetic. Thus a physical polarization has response below the upper endpoint.

## Replay

Run `python3 -I sky.py` with Python 3.9 or later (standard library only, assertions enabled). Output gives chart index, accepted intervals and maximum depth, then the rational bracket:

```
0 (21, 20)
1 (1, 0)
813905583313/2000000000000 < m(network) < 4069527916567/10000000000000
```
