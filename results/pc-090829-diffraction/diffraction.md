# A local frequency envelope for sharp horospherical diffraction

Partial result for [PC-90829](https://openrsi.foundation/openrsi-physics/commons/p/PC-090829/).
For the actual edge intersection set of the question and each compact
$K\subset\mathbb R^2\setminus\{0\}$, uniformly in the frame $x$ and $R\ge2$,
$$
 \sup_{k\in K}|A_{\Sigma_x}(R,k)|\ll_K R^{7/4}\log^{3/2}(2R).
 \tag{1}
$$
Also, with Haar probability on the compact frame quotient,
$$
 \sup_{k\in K}\int_X |A_{\Sigma_x}(R,k)|^2\,d\mu(x)
 \ll_K R^2\log^2(2R).                                      \tag{2}
$$
These improve the exponents $2-(4-2\sqrt3)/5$ (up to arbitrarily
small losses) and $8/3$ in [submission 7284](https://github.com/OpenRSI-Foundation/physics-commons/issues/7284).
In (2) the supremum is **outside** the integral. Neither the full
[question](https://github.com/OpenRSI-Foundation/physics-commons/issues/6415)
nor its typical-slice milestone follows.

## Inputs and notation

Use the [fixed proof of 7284](https://github.com/wwwbxy123/physics-commons-solutions/blob/72d0f1de643fa31863fe540b9f79e193992dae53/pc-90829/PROOF.md),
specifically Theorem 1, Lemmas 4.1, 4.2, 5.1 and 8.1, and the
adjoint differentiation in Section 7. We use these results as inputs,
not a rerun of their geometric certificate.
Write $X=\Gamma^+\backslash{\rm PSL}_2(\mathbb C)$ as there,
$n_w$ for translations, $a_s m_\theta$ for dilation and rotation,
$D$ for the infinitesimal dilation (called $H$ there), $J$ for
rotation, and $\mathcal K$ for the maximal compact group.
Define
$$
 U_h^\psi f(x)=\int \psi(v)e^{-ihk\cdot v} f(x n_{hv})\,dv .
$$
All estimates with smooth weights below are uniform in bounded
smooth families with common compact support: in Lemma 4.2 the
constants use only the $L^2$ norm and Fourier decay. Fixed enlargements
of the weight support are harmless by rescaling $h$.

Use the fixed radial bump $\phi$ from Section 8.1 with
$\widehat\phi(k)>1/2$ on $K$. Let $F$ be the sum of $\phi$ over the
slice points (vertices counted once), $F_e$ the regularized observable
of that section at width $e$, and superscript $0$ denote centering.
The functions are uniformly bounded and rotation invariant. The
inputs we need are
$$
 \|F-F_e\|_2\ll\sqrt e,\quad \|Y F_e\|_2\ll e^{-1/2},\quad
 \|Y Y' F_e\|_2\ll e^{-3/2},\quad \|Y F_e\|_\infty\ll e^{-1}
 \tag{3}
$$
for fixed Lie directions, and the bad-edge majorant $B_e$ in (8.3)
of that proof satisfies
$$
 R^{-2}\int_{|w|\le C R} B_e(x n_w)\,dw
 \ll_C e+R^{-1}\log^2(2R)e^{-2} .                         \tag{4}
$$
Here $C\ge1$ is fixed. The first estimate in (3) follows from the
$L^1$ approximation and boundedness; translation derivatives hit
only the bump. Using $F^0$ in the twisted disc integral reproduces
$\widehat\phi(k)A_{\Sigma_x}(R,k)$ up to $O_K(R)$ by the boundary
annulus and the zero mode, as in (8.2) there. Replacing it by $F_e^0$
costs additionally $O_K(R^2(e+R^{-1}\log^2(2R)e^{-2}))$ by (4).

## Summing the spectral estimate by scales

For smooth centered rotation-invariant $g$, Lemma 4.2 gives
$$
 \|U_h^\psi g\|_2\ll_K h^{-1}(\|g\|_2\|Dg\|_2)^{1/2}
                    +h^{-2}\|g\|_2 .
$$
For the unit disc indicator instead of $\psi$ the same bound holds
with $h^{-3/2}$ in the last term. Indeed the proof on frequencies
$|\xi|\ge |k|/2$ uses only Plancherel for the weight, and on the
remaining ball its multiplier is bounded by $O_K(h^{-3/2})$ by
the disc transform $2\pi J_1(|\zeta|)/|\zeta|$.

Telescope $F_e^0$ over widths $e,2e,4e,\ldots$ up to a fixed small
scale. Each difference at width $t$ has norm $O(\sqrt t)$ and
dilation derivative norm $O(t^{-1/2})$ by (3). Thus
$$
 \|U_h^\psi F_e^0\|_2\ll_K h^{-1}\log(2/e),                 \tag{5}
$$
also for the disc. With $e=R^{-2}$ the unsmoothed remainder costs
$O(R^{-1})$ in normalized $L^2$ by Minkowski, proving (2).

## Dilation errors in orbit average

For (1) take $h=R^{1/4}/\sqrt{\log(2R)}$, $e=1/h$ and $f=F_e^0$,
working at sufficiently large $R$. We claim
$$
 R^{-2}\int_{|w|\le C R}|Df(x n_w)|\,dw\ll_C 1 .            \tag{6}
$$
In the cutoff definition in Section 8.1, dilation changes endpoint
heights at unit speed. Differentiating either endpoint cutoff costs
$O(e^{-1})$ on its bad set; differentiating the angle cutoff costs
the same on the grazing bad set. The sum is dominated by $C e^{-1}B_e$
and has bounded average by (4). For the derivative of the horizontal
bump a surviving root of slope $u=|\dot h_g|\ge\sqrt e$ costs $O(1/u)$
by implicit differentiation, where $h_g$ is the log-height in that
proof. To avoid dividing by a vanishing bump, use a larger fixed
smooth radial probability bump supported inside the allowed radius
and bounded below on the original support (choose the original
support strictly smaller initially). For a dyadic band $d\le u<2d$
the derivative contribution is at most $C d^{-1}B_{d^2}$ with this
larger bump. Its average is $O(d)$ since $d^2\ge e$ and
$R^{-1}\log^2(2R)\ll e^3$. Sum the geometric series; slopes above
a fixed small constant cost $O(1)$ by local finiteness. Endpoint
or tangent roots do not require differentiation across jumps since
the cutoffs vanish in a neighborhood. This proves (6).

## Thickening a first absolute moment

Take a fixed smooth probability bump $\varphi$ on the unit disc and
put $u=U_h^\varphi f$. Averaging translations of the sharp disc by
$hv$ gives
$$
 R^{-2}\left|\int_{|w|\le R}e^{-ik\cdot w}f(x n_w)\,dw\right|
 \ll h/R+\int \rho(z)|u(x n_{Rz})|\,dz,                   \tag{7}
$$
where $\rho$ is a fixed smooth probability density supported in
$B_2$ and positive on the closed unit disc. The error is just the
area of a boundary annulus times the uniform bound on $f$.

We construct a smooth nonnegative envelope $G$ which works for
all small rotations and dilations at once. Write $b=a_s m_\theta$,
$p=h(s,\theta)\in[-1,1]^2$, and $b n_v b^{-1}=n_{L_b v}$.
The change of variables $v=L_b v'$ gives the exact identity
$$
 u(q)=U_h^{\psi_p}(f(\cdot b^{-1}))(qb),\qquad
 \psi_p(v')=|\det L_b|\,\varphi(L_b v')
       e^{-ih k\cdot(L_b-I)v'} .
$$
The weights and all fixed-order parameter derivatives form bounded
smooth families since $h(L_b-I)=O(1)$ with bounded derivatives.
Set
$$
 G(q)=C_0\left[h^{-2}+
 \sum_{|\alpha|\le2}\int_{[-1,1]^2}
 |U_h^{\partial_p^\alpha\psi_p} f(q)|^2\,dp\right]^{1/2}.
$$
Sobolev embedding on the parameter square bounds
$\sup_p|U_h^{\psi_p}f(q)|$ by $G(q)$ for absolute $C_0$ sufficiently
large. In the identity for $u$, replacing $f(\cdot b^{-1})$ by $f$
costs $O(h^{-1})$ **after averaging** $q=x n_{Rz}$ against $\rho$.
Indeed rotation acts trivially on $f$, and the fundamental theorem
of calculus integrates $|Df|$ over a dilation interval of length
$\le1/h$. For each intermediate dilation and each $v'$ the frame
$x n_{Rz} b n_{hv'} a_{-t}$ is a fixed base frame followed by a
translation affine in $Rz$, with linear part a similarity of scale
bounded above and below and offset $O(h)$. Thus (6) applies uniformly
by change of variables. Consequently
$$
 \int\rho(z)|u(x n_{Rz})|\,dz
 \le \int\rho(z)G(x n_{Rz} b)\,dz+O(1/h).                \tag{8}
$$

The envelope satisfies
$$
 \|G\|_2\ll h^{-1}\log(2h),\qquad
 \|G\|_{W_{\mathcal K}^1}\ll h\log(2h),\qquad
 \|\nabla G\|_\infty\ll h^2 .
$$
The first follows from (5). For first derivatives, differentiating
the regularized Hilbert norm costs at most the norm of the derivatives.
By the adjoint formulas and integration by parts (7.3) of 7284,
any Lie derivative of a convolution is a sum of bounded-family
convolutions of $f$ with coefficients $O(h^2)$, of $Df$ with
coefficients $O(h)$, and of opposite-root derivatives of $f$ with
coefficients $O(1)$; $Jf=0$. This gives the supremum estimate by
(3). In $L^2$ the first group costs $O(h\log(2h))$. The second
costs $O(h)$ since $Df$ is centered and rotation invariant and
Lemma 4.2 gives $O(h^{-1}(h^{1/2}h^{3/2})^{1/2}+h^{-2}h^{1/2})=O(1)$
before the coefficient. The last costs $O(\sqrt h)$ by Minkowski.
Second compact derivatives of $G$ have polynomial $L^2$ bounds:
differentiate twice under the integrals, using (3), the polynomial
adjoint coefficients, the first derivative supremum estimates and
the floor $h^{-1}$ in the norm.

Average (8) over the two width-$1/h$ probability bumps in Lemma 5.1
of 7284, general mode. Inserting its additional opposite unipotent
$\bar n_{c/R}$ immediately before $b$ costs $O(h^2/R)$ by the
supremum derivative bound and bounded conjugation by $b$.
The thickened integral is now precisely the matrix coefficient
in (5.2) there with time $\log R$ and horizontal weight $\rho$.
Its constant part is $O(h^{-1}\log(2h))$. The thickening density
has first compact Sobolev norm $O(h^2)$ and second order norm
$O(h^3)$, uniformly in the frame. Lemma 4.1 on the centered parts
therefore bounds the remaining coefficient by
$$
 O_K\big(R^{-1}\log^2(2R)\,h^3\log(2h)\big).
$$
Here the two logarithmic losses come from the time factor and
the polynomial Sobolev norm bounds. Combining with (7), (8) and
the regularization error after (4), the normalized amplitude is
$$
 \ll_K h/R+h^{-1}\log(2h)+R^{-1}h^2\log^2(2R)
       + R^{-1}h^3\log^2(2R)\log(2h)
 \ll_K R^{-1/4}\log^{3/2}(2R).
$$
This proves (1) for the sharp disc without any exceptional frames.
Bounded radii are covered by uniform local finiteness.
