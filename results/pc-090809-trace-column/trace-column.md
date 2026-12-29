# A trace-zero column bound for the two lowest output eigenvalues

**Partial result.** For every positive trace-preserving map from $M_3$ to $M_n$, $n\ge2$, and every pure input with Schmidt coefficients $s_1\ge s_2\ge s_3\ge0$, the sum of the two smallest eigenvalues of the output of $\mathrm{id}\otimes\Phi$ satisfies
$$ w_1+w_2\ge -s_1(s_2+s_3)-\frac{47}{1000}s_2^2. $$
This improves the coefficient $287/5000$ in [Zhang and Cui](https://github.com/DelicateNorman/pc-90809/blob/2daefe8e1dcccf59fac87ec5bad75e3a2f319c8b/submission/proof.md). It does not prove the [conjecture](https://github.com/OpenRSI-Foundation/physics-commons/issues/6353) or exhibit a counterexample. The proof uses [Abylkairov's reduction](https://github.com/sultan11th/physics-commons-research/blob/866c7b014bd0b919222010fd57482be4a1fe3eff/pc-90809/proof.md), the [output phase estimate](https://github.com/JD-AI-Research-Labs/physics-commons-pc90809/blob/b7698dd8163476acf7b1d18281e7d840f9972301/phase.md) and the ordered compression of Zhang and Cui. The two changes are to keep the trace-zero constraint on a rotated column and to charge part of the first vector's compression weight against its own mixed term.

## Reduction and loss

In Schmidt bases put $C_{ij}=\Phi(|i\rangle\langle j|)$, $C=(C_{ij})$, $S=\operatorname{diag}(s)\otimes I$. Then the output is $SCS$. The matrix $C(f)=(f^*C_{ij}f)$ is positive by positivity of the map; over an orthonormal output basis these matrices sum to $I_3$, so $C(f)\le I_3$ for unit $f$. Every $C_{ij}$ has trace norm at most one: take an eigenbasis of a unitary polar factor, in which the sum of absolute diagonal entries equals the trace norm, then use $|C(f)_{ij}|\le\sqrt{C(f)_{ii}C(f)_{jj}}$ and Cauchy–Schwarz. This holds in any input basis.

For any rank-two orthogonal projection $P$, its off-diagonal blocks have norm at most $1/2$ by unitarity of $2P-I$. Thus each pair contributes at most $s_i s_j$ to $-\operatorname{Tr}PSCS$, and diagonal contributions are nonpositive. In the excess over $s_1(s_2+s_3)$, lowering $s_1$ to $s_2$ cannot decrease the expression. The case $s_2=0$ is immediate; divide by $s_2^2$ to work with $(1,1,b)$, $0\le b\le1$. For $b=0$ the pair bound suffices. Assume $b>0$.

We use $I+C\ge C(f)\otimes ff^*$ for each unit $f$. In an output basis containing $f$, let $z$ have independent uniform phase coordinates. The positive average of $C(z)\otimes zz^*$ is $I+C-\sum_g C(g)\otimes gg^*$ by matching phases; this proves the assertion.

Write $B$ for the first two input compression. Choose an orthonormal basis $v_i=x_i+e_3\otimes y_i$, $i=1,2$, of the range of $P$ diagonalizing its last-row Gram matrix. Thus the $x_i$ in the first two rows are orthogonal, as are the $y_i$, and we order $r_i=\|y_i\|^2$ decreasingly. Put
$$
d_i=-x_i^*Bx_i,\quad c_i=\max(0,d_i/(1-r_i)),\quad
J_i=-2\Re x_i^*C(e_3\otimes y_i),\quad T_i=y_i^* C_{33} y_i,
$$
with $c_i=0$ if $r_i=1$. Applying the pair bound to the projection onto the normalized $x_i$ with $d_i>0$ gives $c_1+c_2\le1$. Thus
$$\sigma=1-d_1-d_2\ge r_2+(r_1-r_2)c_1.$$
By $I+C\ge0$, $J_2-bT_2\le1-d_2+(1-b)r_2$. Therefore the excess of $\sum_i(d_i+bJ_i-b^2T_i)$ over $1+b$ is at most
$$ b(J_1-bT_1-1+d_1)-(1-b)(\sigma-br_2)
\le b(J_1-bT_1-1+d_1)-(1-b)r_1\min(c_1,1-b). \tag{1} $$
If $r_1=0$ the pair bound on $B$ suffices. Otherwise divide the first vector by $\sqrt{r_1}$ and write it as $x+e_3\otimes f$ with $\|f\|=1$. Set $X=\|x\|^2$, $D=-x^*Bx$, $c=f^*C_{33}f$, $t=0.047/b$. Thus $r_1=1/(1+X)$, $d_1=r_1D$. Dividing (1) by $br_1$ shows it suffices to prove
$$
-2\Re x^*C(e_3\otimes f)-bc-1-X+D-\frac{1-b}{b}\min(c_1,1-b)\le t(1+X). \tag{2}
$$

## A joint column constraint

Rotate the first two input coordinates so $x=\sqrt Q\,e_1\otimes f+x_\perp$, with both rows of $x_\perp$ perpendicular to $f$. Write $p=f^*C_{11}f$, $h=|f^*C_{13}f|$, $G=|x_\perp^*C(e_3\otimes f)|$. From $0\le C(f)\le I$,
$$h^2\le pc,\qquad h^2\le(1-p)(1-c),\qquad h^2\le c(1-c).$$
The positive matrix $I+C-C(f)\otimes ff^*$ compressed on $x,e_3\otimes f$ gives
$$G^2\le X-D-pQ.$$

Define $y=(1+\sqrt{1-4h^2})/2$. We claim
$$\|(I-ff^*)C_{13}f\|\le y,\qquad G^2\le (1+y^2)(X-Q). \tag{3}$$
Indeed $A=C_{13}$ is traceless and $\|A\|_1\le1$. Adjust a phase so $f^*Af=h$, and choose a unit $g\perp f$ in the direction of the perpendicular component of $Af$ (arbitrary if zero). For $a\ge0$ the test matrix $a(2ff^*-I)+gf^*$ has operator norm $(1+\sqrt{1+4a^2})/2$ by its two-dimensional block. Trace duality gives
$$2ah+\|(I-ff^*)Af\|\le (1+\sqrt{1+4a^2})/2.$$
Minimize the right side minus $2ah$ at $a=h/\sqrt{1-4h^2}$, using the limit at $h=1/2$. This gives the first inequality; the second follows by Cauchy–Schwarz using also $\|C_{23}f\|\le1$.

## Allocating the compression loss

For $0\le\lambda<1$ and $u>0$ we have
$$
\begin{aligned}
&-2\Re x^*C(e_3\otimes f)+(1-\lambda)D-(1+u)X\\
&\le 2G+2h\sqrt Q-(1-\lambda)(G^2+pQ)-(\lambda+u)X\\
&\le\frac{1+y^2}{(1-\lambda)(1+y^2)+\lambda+u}
+\frac{cP_0}{(1-\lambda)P_0+\lambda+u}=:H(\lambda,u).
\end{aligned}
$$
Here $P_0=h^2/c$ if $c>0$, otherwise zero. Use $X\ge Q+G^2/(1+y^2)$ and $p\ge P_0$, then maximize the two scalar quadratics separately. With $c=0$ the second term vanishes.

The following exact scalar checks give $H(\lambda,\rho t)\le1+bc+\omega t$:

| $b$ | $\lambda$ | $\rho$ | $\omega$ |
|---|---:|---:|---:|
| $(0,0.30]$ or $[0.64,1]$ | 0 | 1 | 1 |
| $[0.30,0.64]$ | 0.135 | 1 | 1 |
| $[0.30,0.64]$ | 0 | 0.7 | 2.2 |
| $[0.30,0.64]$ | 0 | 1 | 2 |

The first row immediately proves (2) on its range. In the middle range, when $X\ge4$, use the third row since $2.2+0.7X\le1+X$. When $c_1\ge1-b$, use the last row since $(1-b)^2/b\ge t$. Otherwise $X<4$ and $c_1<1-b$. The loss in (2) is at least $0.135 D$: this is immediate if $D\le0$, and otherwise follows from $c_1=D/X$ and $(1-b)/b\ge0.36/0.64>4(0.135)$. The second row now proves (2). Maximizing over $P$ proves the result.

## Reproducing the polynomial checks

Since $h^2=y(1-y)\le c(1-c)$ we have $1-y\le c\le y$. Write $z=(1-y)/c$ for $c>0$ and zero otherwise, and $v=c(1+z)$. Both are in $[0,1]$. Put $d=1+z$, $Y=d-zv$, $M=d^2+Y^2$, $p_0=zY$. Then $c=v/d$, $y=Y/d$, $P_0=p_0/d$. With $\epsilon=47/1000$ put
$$
G_0=(1-\lambda)bM+(\lambda b+\rho\epsilon)d^2,\qquad
H_0=(1-\lambda)bp_0+(\lambda b+\rho\epsilon)d.
$$
Clearing the positive denominators gives the polynomial
$$
((b+\omega\epsilon)d+b^2v)G_0H_0-b^2(MdH_0+vp_0G_0)\ge0.
$$
Run `python3 -I -B trace_certificate.py` beside this note. It maps each $b$ interval affinely from the unit interval and checks the product cube with $z,v$. After clearing rational denominators the degree-$n$ conversion in each variable replaces the monomial coefficient vector $a$ by $\sum_{j\le i}a_j\binom ij j!(n-j)!$ at index $i$, i.e. Bernstein coefficients scaled by $n!$. Midpoint de Casteljau subdivision likewise scales by $2^n$ to stay integral. Nonnegative coefficients suffice by nonnegativity of the Bernstein basis. The five boxes in table order (splitting the first row) terminate with $6,6,14,2,1$ leaves. No floating-point acceptance criterion is used.
