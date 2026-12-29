# Sub-Gaussian transverse sources in the simultaneous zero-flux sector

Partial result for [PC-90674](https://github.com/OpenRSI-Foundation/physics-commons/issues/5285). I prove the upper half of milestone 1 **under all three zero-flux constraints**, and a uniform exponential-moment estimate. Together with [the zero-sector lower bound](https://github.com/OpenRSI-Foundation/physics-commons/issues/5994) this gives the order of fluctuations. I do not identify a common stiffness or prove Gaussianity.

For smooth real vector fields, in the notation of the problem,
$$
\limsup_{L\to\infty}\operatorname{Var}_{0}X_L(f)\le15\|\Pi_0 f\|_2^2.
$$
For each fixed $f$, the family $X_L(f)$ is uniformly sub-Gaussian. In particular convergence in law in the question would imply convergence of covariances. The random vector distributions $L^{-3/2}\sum_x B(x)\delta_{x/L}$ are tight in $H^{-s}$ for every $s>3/2$.

**Inputs and distinction.** I use the Hermitian twisted transfer from [Damböck et al., sector.md §1](https://github.com/JD-AI-Research-Labs/physics-commons-pc90674/blob/35d1512e3b9fb630e30902726e02d5352a9d7485/sector.md) and the local insertion/adjoint idea of [Chen, NOTES, Upper bound](https://github.com/Schuture/physics-commons-solutions/blob/f62865401e7a4c23fa5919a6964ad010e942756a/PC-90674-cubic-dimers/NOTES.md) for the unconditioned model. Compare [Qian's zero-sector criterion](https://github.com/OpenRSI-Foundation/physics-commons/issues/5613). Here a real source is split into a cyclic difference **before** moving the insertions across the twisted transfer. The resulting seam product has a skew-adjoint first-order generator, controlling the full Laplace transform without dividing by a small sector probability.

## A finite torus inequality

Fix even $L\ge4$, choose a transfer coordinate called time $t$, and choose **one** edge direction $i$ perpendicular to time. Label its positive edges in a layer by $e=(x,x+e_i)$, with $x$ a two-dimensional site. For arbitrary real periodic arrays $a_{t,e}$ put
$$
h_{t,e}=a_{t,e}-a_{t+1,e},\qquad Y=\sum_{t,e}h_{t,e} n_i(t,x).
$$
Then $\mathbb E_0 Y=0$ by translation invariance and
$$
\log\mathbb E_0 e^Y\le (2+2e^2+3e^6)\sum_{t,e} a_{t,e}^2,\qquad
\operatorname{Var}_0 Y\le10\sum_{t,e}a_{t,e}^2. \tag{1}
$$
In constants, $e$ denotes Euler's number. We give the details since positivity of individual twisted matching weights cannot be assumed.

On the bit space of an axial seam let $b_x=|0\rangle\langle1|$ at $x$, $F$ flip every bit, and $E_e=b_x b_y$ for a horizontal edge $e=xy$. Write $\eta_x=(-1)^{x_1+x_2}$ in layer coordinates. For each of the two positive horizontal directions $j$ use phases $\alpha_e=\exp(i\eta_x\theta_j/L)$ at the positive start $x$, $\theta\in[-\pi,\pi]^2$. Define
$$
T_\alpha=\exp\left(\sum_{e\ {\rm horizontal}}\alpha_e E_e\right)F,\qquad
W=\begin{pmatrix}0&T_\alpha\\T_{\bar\alpha}&0\end{pmatrix}.
$$
The $E_e$ commute and square to zero. Flipping the incoming seam exposes the free sites; the exponential selects disjoint horizontal edges, leaving the outgoing seam. Also $F E_e^* F=E_e$, so $T_\alpha$ is symmetric and $W$ Hermitian. Restrict both copies to the zero eigenspace of $N=\sum_x\eta_x b_x^*b_x$. The flip reverses $N$ and every $E_e$ preserves it. This is exactly zero axial flux since the alternating background sums to zero on a seam. All traces below are on this restricted doubled space.

With normalized angular integration,
$$
\int\operatorname{tr}W^L\,d\theta=2Z_0,
$$
where $Z_0$ counts covers of zero flux. Indeed the two copies alternate, so a matching contributes phases $\exp(\pm i\theta\cdot\Phi_{\rm horizontal})$: the signed sum over all layers and sites in a direction is $L$ times its plane flux. Both starting copies give the same projection. Number the layers in cyclic product order (equivalently read seam transitions from row to column by symmetry). The same identity with each layer's horizontal weights multiplied by positive real factors counts the correspondingly weighted zero-sector covers.

For real coefficients $u$ on direction $i$ only, put
$$
A(u)=\operatorname{diag}\left(\sum_e u_e\alpha_e E_e,\sum_e u_e\bar\alpha_e E_e\right).
$$
Then $A(u)W=WA(u)^*$, by the flip identity and the **opposite** phase block in the adjoint. All $A(u)$ commute. Inserting $\exp A(u)$ just before $W$ replaces the relevant weights by $\alpha_e(1+u_e)$ and their conjugates.

First let $\max |a_{t,e}|\le b\le1$. Write $A_t=A(a_t)$ and $R_t=A(e^{h_t}-1-h_t)$ componentwise. The tilted layer is exactly
$$
e^{R_t}e^{A_t}e^{-A_{t+1}}W=e^{R_t}e^{A_t}W e^{-A_{t+1}^*}.
$$
By cyclicity the tilted trace is $\operatorname{tr}\prod_t (C_t W)$ with
$C_t=e^{-A_t^*}e^{A_t}e^{R_t}$.
Schatten Hölder and evenness of $L$ give, pointwise in the angles,
$$
\left|\operatorname{tr}\prod_t(C_t W)\right|
\le\prod_t\|C_t\|_{\rm op}\ \operatorname{tr}|W|^L
=\prod_t\|C_t\|_{\rm op}\ \operatorname{tr} W^L.
$$
In particular the right side has a nonnegative trace before integration.

Taylor's inequality gives $\sum_t\|R_t\|\le \tfrac12 e^{2b}\sum h_{t,e}^2\le 2e^{2b}\sum a_{t,e}^2$. To bound the other factors write $A=A_t$ and $D(s)=e^{-sA^*}e^{sA}$, $0\le s\le1$. Then
$$
D'D^{-1}=A-A^*+\big(e^{-sA^*}Ae^{sA^*}-A\big).
$$
For a single summand of $A$ only edges meeting that edge enter its conjugation, since all adjoint summands commute. There are at most three such edges, counting itself, because we use just one direction. In either block, writing $u=a_t$, the norm of the change of the summand is at most
$$
2s e^{6b}|u_e|\sum_{d:\,d\cap e\ne\varnothing}|u_d|.
$$
Indeed integrate the derivative of its conjugation using the local sum of adjoints, of norm at most $3b$. Summing and using $2|u_e u_d|\le u_e^2+u_d^2$ gives $6s e^{6b}\sum_e u_e^2$. The skew-adjoint term contributes zero to the real derivative of the squared norm of $D(s)v$. Integration therefore gives $\|D(1)\|\le\exp(3e^{6b}\sum_e u_e^2)$.

Combining, integrating and dividing by $2Z_0$ bounds the log transform by $(2e^{2b}+3e^{6b})\sum a^2$. Applying this to $\lambda a$ and sending $\lambda\to0$ proves the variance assertion. For arbitrary $a$, clip it to $[-1,1]$ before differencing. The resulting change of $Y$ on each matching has absolute value at most $2\sum_{|a|>1}|a|\le2\sum a^2$. This proves (1) for all real arrays.

## From differences to the continuum tests

For a real sampled scalar profile $g(t,x)$ whose discrete time frequencies have angles $|\omega|\le\pi/2$, set
$h_{t,e}=L^{-3/2}(-1)^t\eta_x g(t,x)$. The modulation shifts time frequencies by $\pi$, so $h$ has zero time sum and the inverse cyclic difference on its support has multiplier of modulus at most $1/\sqrt2$. There is a real solution with $\sum a^2\le L^{-3}\sum |g|^2/2$. The background $1/6$ cancels. Hence the component statistic has variance at most $5 L^{-3}\sum |g|^2$ and log transform at parameter $\lambda$ at most $\tfrac12(2+2e^2+3e^6)\lambda^2 L^{-3}\sum|g|^2$. No restriction was placed on the other frequencies. This includes the growing diagonal modes in Qian's criterion.

Use the continuum Fourier truncation $|k|_\infty\le L/4$ of each smooth test, sampled on the lattice, taking a perpendicular time direction separately for each component. Discrete Parseval gives the truncated continuum norm. The variance bound for the sum follows by Cauchy-Schwarz with factor three, and the analogous log transform bound by ordinary Hölder. For fixed smooth tests the discarded statistic is deterministically bounded by $O_{f,N}(L^{-N})$ for every $N$, by absolute Fourier decay times $O(L^{3/2})$. It is centered, so Hoeffding's lemma and Cauchy-Schwarz preserve uniform sub-Gaussianity.

To remove a smooth periodic gradient $\nabla u$, subtract the exact sampled forward gradient $L(u((x+e_i)/L)-u(x/L))$, which gives zero by lattice divergence. Its difference from $\partial_i u$ is $O(L^{-1})$ in every fixed smooth norm, so the same truncation bounds make the statistic vanish in $L^2$. Constants vanish by the sector constraint. Applying the previous variance estimate to the smooth Helmholtz remainder proves the stated projected bound.

Finally each low Fourier coefficient of the random distribution has bounded second moment by the real sine and cosine estimates. For the high frequencies, discrete Parseval bounds the sum of squared coefficients in **each** full block of $L^3$ residue representatives by $3L^3$, deterministically. Use the block centered at zero and its translates by $L j$, $j\in\mathbb Z^3$. Outside the low cube their total contribution to the squared $H^{-r}$ norm is at most $C_r L^{3-2r}\sum_j(1+|j|)^{-2r}$ for $r>3/2$. The low contribution has uniformly bounded expectation by summability. Compact embedding for $3/2<r<s$ gives the claimed tightness. Uniform exponential tails give uniform integrability of all fixed polynomial moments; neither tightness nor this integrability establishes the limiting law.
