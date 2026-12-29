# Two strong dipole kicks approach the classical optimum from below on bounded scaled controls

**Partial result.** Write $F(a,b,c)$ for the signed classical integral and $C=\sup|F|$ in the [rotor question](https://github.com/OpenRSI-Foundation/physics-commons/issues/10701). Use $A=1/h$, $s=ha$, $t=h(b-a)$, $B=c/[h(b-a)]$, with $h>0$ and $b\ne a$. Waits may be taken modulo $2\pi$. Let $q_h$ denote the signed quantum mean. For every fixed compact $K\subset\mathbb R^3$, for all sufficiently small $h>0$,
$$
\sup_{(a,b,c)\in K,\ b\ne a}|q_h(a,b,c)|\le C-1.29h^2 .
$$
This allows the scaled controls to depend on $h$, even with $b-a$ arbitrarily small. The threshold may depend on $K$. At every positive-orientation classical optimizer the signed second-order coefficient lies in $(-1.29554,-1.29551)$ in this normalization. This does not bound unrestricted quantum controls or prove $Q=C$.

I build on [Zhang and Cui, §§5–8 and 16–18](https://github.com/DelicateNorman/two-kick-rotor-limit/blob/1ad670f7a8bbe442f4830be410e2926a570fce46/proof.md), taking their global classical localization and quadrature estimates as inputs, not rerunning their global scan. Their $O(h^2)$ comparison does not specify a sign. [Sun](https://github.com/OpenRSI-Foundation/physics-commons/issues/11404) treats the one-kick coefficient, small impulses and revival symmetries. Here the coefficient is computed for the joint two-kick problem without assuming a single-valued transported phase.

## Uniform expansion

Let $n=(x_1,x_2,z)$ be the coordinate vector on the sphere, $e$ the vertical unit vector, and $N$ multiplication by $n$. Set $\epsilon=-ih$, $L=\epsilon n\times\nabla$. Normalize each free segment to time $[0,1]$. The first transported coordinate $N_h^{(1)}$, applied to a scalar test function, is the endpoint of the vector equation with initial value $N$ on that function and generator $aD$, where
$$
D Y=(n\times e)\times Y+\epsilon\{\nabla(n\cdot Y)-n\,\mathrm{div}\,Y\}.
$$
The final transported coordinate starts at $N_h^{(1)}$ and has generator
$$ (b-a)D+c\,[(N_h^{(1)}\times e)\times\,\cdot\,]. $$
Indeed free transport for scaled time has generator $L\times-ih$ on coordinate columns, and conjugating $L$ by a kick of strength $\gamma/h$ adds $\gamma N\times e$. The derivative term uses $(n\times\nabla)\times Y+Y=\nabla(n\cdot Y)-n\,\mathrm{div}\,Y$ with any smooth ambient extension. In particular the second kick enters its generator **only through $c$**, so no bound on $c/(b-a)$ is needed.

In both equations expand formally through degree three in $\epsilon$, solving in increasing order by pointwise rotations with smooth forcing. These coefficients are real on real data and uniformly smooth on compact parameter sets and bounded smooth test families. For the first segment substitution leaves a residual of order $h^4$ in $L^2$. Skew symmetry of the exact generator bounds the endpoint error by the integrated residual. For the second segment use the first expansion on each smooth comparison coefficient, not on an unknown remainder. This gives the same order for both initial discrepancy and residual, uniformly on $K$. This is the residual argument of the cited §§5–7 iterated two more orders. The zeroth order rotates on a meridian by $-a\sin\theta$ then $-(b-a)\sin\theta-c\sin(\theta-a\sin\theta)$. The mean is real, so the imaginary odd powers drop out. Consequently
$$ q_h=F+h^2\kappa+O_K(h^4), $$
where $\kappa$ is the negative of the averaged vertical coefficient of $\epsilon^2$ on input one. The coefficients extend continuously across $b=a$ by the displayed generator formulas.

## Finite matrices for the coefficient

Write $R=1-z^2$. On columns $(x_1u,x_2u,v)$ the operator $D$ acts on $(u,v)$ by
$$ D_s=\begin{pmatrix}0&-1-\epsilon\partial_z\\
R+R\epsilon\partial_z-2z\epsilon&\epsilon\end{pmatrix}. $$
To apply $N_h^{(1)}$ to horizontal inputs $x_j u$, use the two columns with horizontal entries $\delta_{ij}A+x_i x_j B$ and vertical entry $x_j C$. The induced operator on $(A,B,C)$ is
$$ D_t=\begin{pmatrix}
\epsilon&R\epsilon&z\epsilon\\
0&-\epsilon&-1-\epsilon\partial_z\\
1+\epsilon\partial_z&R+R\epsilon\partial_z-3z\epsilon&\epsilon
\end{pmatrix}. $$
For example the divergence in column $j$ is $x_j(3B+C')$ and its dot product with $n$ is $x_j(A+(x_1^2+x_2^2)B+zC)$. Differentiating before restricting to the sphere gives the second row, including $-\epsilon B$.

At each quadrature point $z_0$ keep the six coefficients of $\epsilon^l(z-z_0)^j$ with $l+j\le2$. Higher total degrees cannot enter: multiplication does not lower degree, and $\epsilon\partial_z$ preserves it. Let $Z$ denote the resulting multiplication matrix for $z$. The symbols $R,D_s,D_t$ now denote the corresponding matrices, and define six-by-six blocks by
$$
\binom{U}{V}=\exp(aD_s)\binom{I}{Z},\qquad
\begin{pmatrix}A_1\\B_1\\C_1\end{pmatrix}
=\exp(aD_t)\begin{pmatrix}0\\I\\Z\end{pmatrix}.
$$
The horizontal coordinate acting on a scalar has radial multiplier operator $U$. The horizontal contraction on the two inputs $x_j u$ sums the diagonal entries of the tensor and gives $2A_1+RB_1$. Thus the final blocks are
$$
\exp\left((b-a)D_s+c\begin{pmatrix}0&-U\\2A_1+RB_1&0\end{pmatrix}\right)\binom{U}{V}.
$$
In the lower block take the entry from $(0,0)$ to $(2,0)$ and negate it. Denote the resulting entire function of $z_0$ by $k(z_0)$. The desired coefficient is $\kappa=\int_{-1}^1 k(z)\,dz/2$.

## Localization and rigorous integration

After reflection the cited classical certificate places every absolute maximizer within coordinate distance $1/4096$ of
$$ v_*=(2.80653525369248,2.88624664382383,1.39772668449221) $$
and the sign is positive there. In this box the earlier quadrature $G$ has $|F-G|<10^{-22}$ and along radial segments
$G(v)-G(v_*)\le10^{-11}r-0.01r^2$ for $r=\|v-v_*\|_2$. Thus every such maximizer has $r<2\cdot10^{-9}$, since for larger $r$ the loss exceeds twice the quadrature error. The checker uses the enclosing coordinate box of radius $2\cdot10^{-9}$.

Here is an explicit quadrature error budget for $k$. On the Bernstein ellipse of parameter $5/4$, write $z=\cos\theta$ with $|\Im\theta|\le\log(5/4)$. Then $|z|,|\sin\theta|\le1.025$ and $|\Im\sin\theta|\le0.225$. Use maximum row-sum norms after scaling each jet coefficient by $10^{-5l-2j}$. Then $\|Z\|\le1.035$, $\|R\|\le1.025^2+2(1.025)0.01+0.0001<1.073$, $\|\epsilon\|\le10^{-5}$ and $\|\epsilon\partial_z\|\le0.002$. The displayed rows give $\|D_s\|,\|D_t\|<2.1$; hence both first exponentials have norm below $e^{6.3}$ and each first output block has norm below $1.035e^{6.3}$.

Order jets by total degree and then by increasing $l$. All operators are block lower triangular in these six levels. The diagonal blocks of the final generator are
$$
\begin{pmatrix}0&-g\\(1-z^2)g&0\end{pmatrix},\quad
g=b-a+c\left(\cos(a\sin\theta)-az\,\mathrm{sinc}(a\sin\theta)\right),
$$
as follows by solving the zeroth-order two-component rotation ($\mathrm{sinc}(w)=\sin(w)/w$ by continuity). Using $|\cos w|,|\mathrm{sinc}(w)|\le e^{|\Im w|}$, $|a|<3$, $|b-a|<0.1$, $|c|<1.4$, their norms are below 13. The strict lower part has norm below $e^9$ by the first output bounds. The ordered integral expansion around the block diagonal stops after five strict lower factors. Hence the exponential has norm at most $e^{13}\sum_{j=0}^5 e^{9j}/j!$. Multiplying by the first output column and undoing the scale $10^{-10}$ gives $|k|<e^{100}$.

The degree-$j$ Chebyshev coefficient is therefore bounded by $2e^{100}(4/5)^j$ by Laurent estimation. The 384-point Gauss–Legendre average integrates through degree 767; both the rule and the exact average have norm one. The difference is at most $4e^{100}(4/5)^{768}/(1-4/5)$. Run `python3 -I -B rotor_jet.py` with `python-flint==0.9.0`. At 144-bit precision Arb encloses all nodes, weights and matrix exponentials on the parameter box. Including the tail, the checker verifies
$$ -1.29554<\kappa<-1.29551 . $$

## From the sign to a uniform exclusion

Reflection $(a,b,c)\mapsto(-a,-b,-c)$ reverses both waits with the strengths unchanged. Complex conjugation followed by spatial parity reverses the mean, so the correction to the **absolute** score has the same negative sign at the reflected optimizers. By continuity, near the compact set of all classical maximizers the signed correction multiplied by $\operatorname{sign} F$ is below $-1.292$, and $|F|$ is bounded away from zero. The uniform fourth-order remainder gives the claim there. On the rest of any fixed compact set there is a strict classical gap, and uniform convergence gives the same claim for sufficiently small $h$. This argument gives no uniform threshold on escaping scaled controls; arbitrary finite-strength or revival regimes are not excluded.
