# A zero natural frequency obstructs attraction for four quaternionic Kuramoto oscillators

**Partial result for [PC-90257](https://openrsi.foundation/openrsi-physics/commons/p/PC-090257/).**
For four sites, a non-real lock with a zero mean-frame natural frequency cannot be strictly attracting modulo the stated symmetries. In particular this excludes the asymmetric lists
$(a+b,-a,-b,0)$ for all $a,b>0$, including $a\ne b$. No assumption on the positions or perturbations is imposed. The proof is computer-assisted (exact integers, `check.py`). It does not exclude four nonzero asymmetric frequencies or change the unrestricted bounds.

## Reduction

We use the collinearity argument of Zhang and Cui [1] and the necessary direction of their branch reduction [2]. For clarity, here are the details needed; neither transverse sufficiency nor an assumption of stability from numerical sampling is used.

Let $B$ be the Laplacian with weights $\cos(w_i-w_j)h(d_{ij})$. It kills constants and the imaginary coordinate columns. Affine dimension three forces $B=0$, impossible for four unit phase vectors in the plane. In dimension two, normal perturbations would require $B$ positive semidefinite of rank one. Writing $B=bb^\top$, the phase vectors signed by the nonzero $b_i$ have pairwise negative dot products. Four such planar directions cannot fit around a circle; a zero entry forces all remaining directions onto one line, where three cannot fit either (two zero entries would force mutually orthogonal phase directions both orthogonal to a third).

Thus write $z_i=w_i+\mathrm i s_i$ along a line. Differentiation gives negative Jacobian blocks: the complex Laplacian $L$ of $\cos(z_j-z_i)$, realified, and two copies of $B$. Attraction requires three positive-real-part eigenvalues of $L$ besides translation, and $B\succeq0$ with kernel exactly $\langle 1,s\rangle$. Equal-height antipodal phases are impossible since their two diagonal entries of $B$ sum to $-2$.

Write $c_i=(\cos w_i,\sin w_i)$ and $P,Q=\sum e^{\pm s_i}c_i$, respectively. The real trace of $L$ is $P\cdot Q-4>0$ and stationarity gives $e^{-s_i}c_i\cdot P=e^{s_i}c_i\cdot Q$. By translating heights and phases and reflecting heights, take $P,Q$ of equal norm at angles $\phi,-\phi$, $0\le\phi<\pi/4$. If $\phi=0$, then $\sum\sin z_i=0$ and $\sum\cos z_i$ is positive real. Each site has either $s_i=0$ or $\cos w_i=0$. A zero frequency forces $\sin z_i=0$ by equilibrium, hence the zero-height group is nonempty and uncoupled in $B$ from every other height. Its indicator belongs to the kernel and is not affine in heights unless there is only one other height. With two heights the relative planar eigenvalue is purely imaginary (each group is identical internally by antipodal exclusion).

Otherwise put $t=\tan\phi$, $r_i=\tan w_i=\tanh(s_i)/t$, $p_i=\cos w_i\cosh s_i$. These follow from stationarity, which excludes $\cos w_i=0$. The half sum and difference of $P,Q$ give $\sum p_i>0$, $\sum p_i r_i=0$, $\sum p_i r_i^2=\sum p_i$. Equal heights give identical states. Temporarily group equal heights, multiplying $p_i$ by the multiplicity. There must be $m\ge3$ heights since two groups have vanishing cross cosine. In increasing height order set
$v_i=p_i(1-r_i^2,2r_i)$, so $\sum v_i=0$. On group-constant displacements the energy matrix is $t/2$ times the Laplacian $M$ with weights $\det(v_i,v_j)/(s_j-s_i)$ by the hyperbolic subtraction formula. Thus $M$ has the same two-dimensional kernel on groups and is positive semidefinite.

For $b_i(z)=\prod_{k\ne i}(z-s_k)$ put $(A,C)=\sum b_i v_i$. Expanding differences gives
$$
b(z)^\top M b(w)=\frac{A(z)C(w)-C(z)A(w)}{z-w}.
$$
For finite $z$, $b(z)$ is not affine in the nodes (at nodes it is a coordinate vector up to scale; elsewhere a reciprocal cannot agree with an affine function at three points). Setting $w=\bar z$ shows
$|A+\mathrm i C|^2-|A-\mathrm i C|^2=4\operatorname{Im}(z)b^*Mb$.
On the real axis $CA'-AC'>0$ by the diagonal limit. Thus $A+\mathrm i C$ has only lower half-plane roots and its argument strictly decreases, dropping at most $(m-2)\pi$ by closure and the degree bound. At successive nodes the argument equals $2\arctan r_i$ plus the argument of $(-1)^{m-i}p_i$ modulo $2\pi$. If the successive base angles differ by $\Delta>0$, the drop is at least $\pi-\Delta$ for equal signs and $2\pi-\Delta$ otherwise. Even one sign change exceeds the total allowance since the base angles span less than $2\pi$. Hence all $p_i>0$.

Return to individual sites. Let $P_0=\sum p_i$, $x_i=\cos w_i/\cosh s_i$, $j=-\mathrm i t$. Direct substitution gives
$$
\sum\sin z_i=0,\quad \sum\cos z_i=P_0(1+j),\quad
(1+j)\cos z_i=x_i+j/x_i,\quad
(1+j)\sin z_i=\omega_i/P_0 .
$$
Here $\sum 1/x_i=2P_0$ and $\sum x_i=(1-t^2)P_0$. A zero frequency means $x_i=1$. Order $x=(rsu,su,u,1)$ with $0<r,s,u\le1$, set $\ell=rsu$, $y_i=\ell/x_i$, $H=\sum y_i$, $S=\sum x_i$, $K=H-2\ell S$. Then $T=t^2=K/H>0$.

## A cubic without square roots

Put $d_i=\ell x_i+j y_i$, $q_i=\ell\omega_i/P_0$, $D=\sum d_i=\ell S+jH$, $C=\ell^2(1+j)^2$. Now $W_i=C-d_i^2=q_i^2$, $q_4=0$, $\sum q_i=0$. In particular
$$
F=2\sum W_i^2-(\sum W_i)^2=0,\qquad
2q_iq_k=2W_n-\sum W_i\quad(\{i,k,n\}=\{1,2,3\}).
$$
This last identity eliminates all cross signs in $Z=(d^\top q)^2$ and is specific to this face.
The scaled matrix $\ell L/P_0=\operatorname{diag}(d)-(dd^\top+qq^\top)/D$ has quotient polynomial $p(\lambda)=\lambda^3-A\lambda^2+B\lambda-E$, with $e_k$ elementary symmetric in $d$:
$$
A=D-4C/D,\quad B=e_2-3C+\frac{\sum d_i^2\sum W_i-Z}{D^2},\quad
E=\frac4D(2e_4-Ce_3/D).
$$
The first two follow from the trace and trace of the square. For the last apply the determinant lemma to the scaled matrix minus $\lambda I$: the two-dimensional correction factor is $I-\sum_i(d_i,q_i)^\top(d_i,q_i)/(D(d_i-\lambda))$. At zero its first row and column vanish, its lower diagonal is $2-C\sum 1/d_i\,/D$, and its first diagonal derivative is $-4/D$. Also $C/D=2\ell^2/H$ and $|D|^2=(H-\ell S)^2$.

## Interlacing certificate

Write $B=B_r+j B_i$, $E=E_r+j E_i$ with real coefficients. At $\lambda=-\mathrm i t Y$ take $\operatorname{Re}p/(\ell T)$ and $\operatorname{Im}p/t$:
$$
(S-8\ell/H)Y^2-(B_i/\ell)Y-E_r/(\ell T),\qquad
T Y^3-KY^2-B_rY+E_i .
$$
In the script both are multiplied by the same **negative** factor after clearing denominators and taking out a common gcd, yielding $aY^2+bY+c$ and $G=eY^3+fY^2+gY+h$. Indeed the script checks $e=-HK(H-\ell S)^3$, so the factor is $-H^2(H-\ell S)^3$. Thus $a<0$ since $SH\ge16\ell$.

If all three roots have positive real part, the argument of $p(-\mathrm i t Y)$ increases strictly through $3\pi$ from $-\pi/2$ to $5\pi/2$ (each linear factor contributes a strictly increasing half-turn). Hence the quadratic has two simple real zeros $\alpha<\beta$ and $G(\alpha)<0<G(\beta)$ after the negative scaling. Reducing $a^2G$ modulo the quadratic gives $UY+V$. Necessarily $U>0$ and
$$
R=(aV^2-bUV+cU^2)/a^2=a^3G(\alpha)G(\beta)>0.
$$
Thus $U<0$ alone suffices as a second obstruction.

Run `python check.py` with Python 3.12, python-flint 0.9.0 and NumPy. `red` represents a polynomial as a real pair over a power of $H$ by $j^2=-K/H$. All divisions of polynomials are exact. Positive monomial contents are removed from $F,R$, and positive factors $H,H-\ell S,K$ from $R$ when divisible.

For a polynomial of degree $n$ in one coordinate the array stores coefficients in $x^k(1-x)^{n-k}$ (no binomial multiplier), tensorized over three coordinates. The initial transform follows from multiplying $x^k$ by $(x+1-x)^{n-k}$. Substitution $x\mapsto x/2$ and multiplication by $2^n$ sends entry $k$ to entries $j\ge k$ with factors $2^{n-j}\binom{n-k}{j-k}$; reversing both indices gives the right half. Strict uniform coefficient sign proves strict sign on the closed box. All arrays use Python integers, not floating point. The recursion bisects cyclically and fails if any box remains undecided at depth 20. Thus boundary points are covered as well.

Output `[7, 23, 23, 16]`: seven boxes excluded by $K<0$, 23 by $F\ne0$, 23 by the interlacing obstructions; maximum depth 16.

## References

1. X. Zhang and Z. Cui, [proposal 2514](https://github.com/OpenRSI-Foundation/physics-commons/issues/2514), [geometry](https://github.com/DelicateNorman/pc-open-questions-20261216/blob/19becc013aa67d973a20ff710e4da7d4505dde44/locks/geometry.md).
2. X. Zhang and Z. Cui, [submission 2611](https://github.com/OpenRSI-Foundation/physics-commons/issues/2611), [proof, sections 1–6](https://github.com/DelicateNorman/pc-90257/blob/fcb468cdc88a5d5072ba13a38f8c987787fae117/submission/proof.md). Their paired exclusion covers two or more zeros; the single-zero face was parametrized but not excluded.
3. T.-Y. Hsiao, Y.-F. Lo and W. Wang, [arXiv:2309.01893](https://arxiv.org/abs/2309.01893), model. M. Thümler et al., [arXiv:2404.19637](https://arxiv.org/abs/2404.19637), complex-plane dynamics.
