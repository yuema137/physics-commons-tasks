# A fourth height moment for the nearly equal-mass Toda problem

**Partial result for [PC-91093](https://github.com/OpenRSI-Foundation/physics-commons/issues/9617).**
Every sequence in the question satisfies
$$
 \mu/\kappa^\alpha\longrightarrow\infty\qquad
 \text{for every }\alpha>\alpha_*=
 \frac{\sqrt{5+4\sqrt{2305}}-7}{8}=0.8796441\ldots .
$$
In particular even $\mu=O(\kappa^{0.88})$ is excluded. This does not
decide existence at more slowly vanishing contrasts.

The inputs are Zhang and Cui's [proposal, ZC](https://github.com/DelicateNorman/toda-optical-overlap/blob/7323f38cb1346e24cadf0790d21be2bb3664a435/proof.tex)
and Feng-Yuan Kuang's [power-law exclusion, K](https://github.com/fykuang02/open-problem/blob/a417e057060ea503d3fa66a6e9277c2ca0ac9e59/problems/PC-91093/README.md)
([10395](https://github.com/OpenRSI-Foundation/physics-commons/issues/10395)).
K obtains the threshold $(\sqrt{12}-1)/2$. We use his weighted
optical inverse estimates and frequency split. The changes are a larger
optical bootstrap, a differentiated optical estimate, and propagation
by the fourth derivative of the **squared** acoustic norm instead of
first-order Gronwall on its square root.

## Equations and bootstrap

Suppose along a subsequence $\mu=O(h^\alpha)$, $h=\kappa$, with
$\alpha>\alpha_*$. In particular $\mu^2/h=o(1)$. Use K's notation
$c=\sinh(h)/h$, $Tf(y)=f(y+h)$, $A_\pm f=\int_0^1 f(y\pm rh)\,dr$,
$$
 V=\frac{\tanh(y+h/2)-\tanh(y-h/2)}h,\quad w=v-V,\quad
 R=(1+T)s,\quad a=e^{h^2 A_+v},\quad a_*=e^{h^2 A_+V},
$$
$$
 O=a\sinh(h^3R)/h^3,\quad M=(c^2-A_-A_+)/h^2,\quad
 L_0=c^2h^2\partial_y^2+(1+T^{-1})(1+T).
$$
By K (1), primes denoting spatial derivatives,
$$
 Mw=\mu c^2 s'+A_-B,\qquad
 L_0s=\mu c^2(V'+w')-(1+T^{-1})(O-R),
$$
$$
 B=U A_+w+B_1,\quad
 U=\int_0^1\frac{a_*e^{\theta h^2 A_+w}-1}{h^2}\,d\theta,\quad
 B_1=a(\cosh(h^3 R)-1)/h^4 .
$$
Continue by imaginary translation $it$ as in ZC §8; all fields below
are on the translated line. Set $d=\pi/2-t$, $0\le t\le\pi/2-Ah$
with fixed large $A$. Use K's norms $\|\cdot\|_p^\#$ combining the
two $L^p$ norms weighted by $e^{\pm y/2}$ by Euclidean sum for $p=2$
and ordinary sum otherwise. Write
$$
 W=\|w\|_2^\#,\quad D=\|w'\|_2^\#,\quad E=\|w''\|_2^\#,\qquad
 Y_j=\|s^{(j)}\|_2^\#+\|s^{(j)}\|_\infty^\#,\quad Y=Y_0 .
$$
For each fixed parameter pair spatial derivatives on the continued
lines exist to all orders by the analytic translation ODE of ZC §8.
Bootstrap only
$$
 W\le d^{-1},\qquad D\le d^{-2},\qquad Y\le h^{-9/4}. \tag{1}
$$
These start strictly by the prescribed weighted $H^1$ convergence and
the convergence of $V$ to $\operatorname{sech}^2$. Constants below are
uniform for small $h$; $d$ is bounded above, and $h/d\le1/A$.

## Optical derivatives

We use K (2) for $V$ and K (3): for $L_0 f=G$ the output norm
$\|f\|_2^\#+\|f\|_\infty^\#$ is bounded by $C/h$ times either
$\|G\|_1^\#$ or $\|G\|_2^\#$, term by term on each weighted line.
No two-sided inverse for arbitrary forcing is needed. K (5)–(6) give
$$
 Y\le C\mu h^{-1}d^{-2},\quad Y\le C\mu(d^{-3}+h^{-1}D),\quad
 h^2\|s''\|_2^\#\le C[Y+\mu(d^{-5/2}+D)]. \tag{2}
$$
Indeed their absorption costs $C(h/d+h^5Y^2)$, still small by (1)
since $h^5Y^2\le h^{1/2}$. Here $\|a-1\|_1\le Ch^2/d$ and
$h^3\|R\|_\infty=o(1)$. The second bound uses subtraction of
$\mu c^2 V'/4$ before applying the inverse, as in K.

We also have
$$
 Y_1\le C\mu(d^{-4}+h^{-1}E),\qquad
 h^2\|s'''\|_2^\#\le C[Y_1+\mu(d^{-7/2}+E)+h^2d^{-5/2}Y]. \tag{3}
$$
In fact differentiate the optical equation. The derivative of $O-R$
is
$$
 (a\cosh(h^3R)-1)R'+a'\sinh(h^3R)/h^3 .
$$
Its weighted $L^1$ norm is at most
$C[(h^2/d+h^6Y^2)Y_1+h^2 d^{-2}Y]$, since
$\|a'\|_1\le Ch^2(\|V'\|_1+\|w'\|_1)\le Ch^2d^{-2}$.
After the inverse the last term costs $Ch d^{-2}Y\le C\mu d^{-4}$.
For $V''$ subtract $\mu c^2 V''/4$ from $s'$; the remaining pulse
forcing costs $C\mu h\|V^{(4)}\|_1^\#\le C\mu d^{-4}$ by the
centered difference formula. The subtracted term itself costs at most
$C\mu d^{-4}$. The $w''$ term costs $C\mu E/h$. Absorb the $Y_1$
term as before. The second estimate follows directly by taking weighted
$L^2$ in the differentiated equation, using
$\|a'\|_2^\#\le Ch^2d^{-5/2}$.

## Two acoustic derivatives

For any fixed $\delta>0$, taking $A$ sufficiently large and then $h$
sufficiently small, we claim
$$
 D\le C(d^{-1}W+\mu^2d^{-3}),\qquad
 E\le [(12+\delta)d^{-2}+C_\delta]W+C_\delta\mu^2d^{-4}. \tag{4}
$$
The first is the estimate in K §3 before height integration, with no
sharp constant required. To exhibit its range of validity, split at
$|h\xi|=\eta$ on each Fourier line $\zeta=\xi+i\sigma$,
$\sigma=\pm1/2$. By K §3, at low frequency
$|\zeta^2 M^{-1}A_-|\le12+\epsilon$ and
$|\zeta^2 M^{-1}|\le C$; at high frequency
$|M^{-1}|\le C_\eta h^2$, $|\zeta M^{-1}A_-|\le C_\eta h$.
Here $\eta$ is chosen small depending on $\epsilon$.
Pairing the differentiated equation after inversion with $w'$ gives
$$
 D^2\le C W\|B\|_2^\#+C_\eta hD\|B\|_2^\#
 +C_\eta\mu D(Y+h^2\|s''\|_2^\#).
$$
Use $\|B\|_2^\#\le C(d^{-2}W+h^2Y^2)$ as in K (8).
The square-root cross term $hY\sqrt W$ is bounded by
$C(W/d+h^2dY^2)$. Now (2) bounds $h^2dY^2$ by $C\mu^2d^{-3}$
and $\mu Y$ by $C\mu^2(d^{-3}+D/h)$. Absorb $C_\eta\mu^2 D/h$.

For the second estimate take the norm after two derivatives instead:
$$
 E\le (12+\epsilon)\|B\|_2^\#+C_\eta h\|B'\|_2^\#
 +C_\eta\mu(Y_1+h^2\|s'''\|_2^\#). \tag{5}
$$
The leading term uses
$$
 \|B\|_2^\#\le e^{h/2}[(1+\epsilon)d^{-2}+C_\epsilon]W+Ch^2Y^2.
$$
Indeed $a_*=1+\sinh^2(h)\operatorname{sech}^2(y+h/2)$ before translation,
and the $O(d^{-3/2})$ contribution to $U$ from $w$ fits the allowance
by interpolation in (1). Differentiating $U$ gives
$\|U'\|_2^\#\le C d^{-5/2}$. Thus
$$
 \|B'\|_2^\#\le C\left(d^{-2}D+d^{-5/2}\sqrt{WD}
                  +h^2 YY_1+h^4d^{-5/2}Y^2\right).
$$
Here $\|w\|_\infty\le C\sqrt{WD}$ and the last two terms differentiate
$B_1$. After multiplication by $h$, the first two terms cost
$C(h/d)(d^{-2}W+\mu^2d^{-4})$ by the first part of (4).
By (2)–(3),
$$
 h^3YY_1\le C\mu^2(h^2d^{-6}+h d^{-2}E),\qquad
 h^5d^{-5/2}Y^2\le C\mu^2 d^{-4}.
$$
The last term of (5) is bounded by
$C_\eta\mu^2(d^{-4}+E/h)$, since $h d^{-9/2}\le C d^{-4}$.
As $hd^{-2}\le C/h$, all terms in $E$ on the right are absorbable
with coefficient $o(1)$. Choose $\epsilon$, then $\eta$, then $A$,
then $h$ to obtain (4).

At zero height $W+D+E=O(\mu^2)$. Indeed the even real-line inverse
in K §4 gives
$W\le C(\|w\|_\infty W+h^2Y^2+\mu(Y+h^2\|s''\|_2^\#))$.
Use the assumed smallness of $w$, (2) and the first bound of (4) to
absorb the $O(\mu^2/h)W$ term. The rest follows from (4).

## Fourth moment and comparison

Set $F(t)=W(t)^2$. On each weighted Fourier line imaginary translation
multiplies the Fourier data by $e^{-t(\xi+i\sigma)}$, since
$\partial_t=i\partial_y$. Equivalently this formula follows first on
bounded frequency intervals and then by exhaustion. Plancherel gives
$$
 F^{(4)}(t)=16\sum_\sigma\int \xi^4
 |\widehat{e^{\sigma y}w_t}(\xi)|^2\,d\xi\le16 E(t)^2
$$
with unitary Fourier normalization; $w_t$ here denotes the translate.
All derivatives through order three at zero are $O(\mu^4)$ by the
same moments. Pick $q$ strictly between
$q_*=(\sqrt{5+4\sqrt{2305}}-3)/2$ and $4\alpha+2$.
Then $q_*(q_*+1)(q_*+2)(q_*+3)=2304=16\cdot12^2$.
By (4), Young's inequality and sufficiently small $\delta$, for
$d\le d_0$ with $d_0>0$ fixed small we obtain
$$
 F^{(4)}\le b d^{-4} F+C\mu^4 d^{-8},
 \qquad 2304<b<q(q+1)(q+2)(q+3).
$$
For $d\ge d_0$ the bound $|F^{(4)}|\le C(F+\mu^4)$ gives
$|F^{(j)}|\le C\mu^4$ through order three by ordinary Gronwall.
For smaller $d$, $B_0\mu^4 d^{-q}$ is a supersolution for large
$B_0$, since $q>4$, and dominates all four initial data at $d_0$
in the increasing $t$ direction. Comparison follows by integration
four times with nonnegative kernel (or the cooperative first-order
system). Thus on the bootstrap interval
$$
 W\le C\mu^2 d^{-q/2},\qquad D\le C\mu^2 d^{-q/2-1}.
$$
These strictly improve (1) by factors tending to zero since
$2\alpha+1>q/2$. Also $Y\le C\mu h^{-3}=o(h^{-9/4})$
since $\alpha>3/4$. For each fixed pair (2) controls $s''$ and hence
the continuation triple in the prescribed two-sided weighted $H^1$
space. ZC §8 therefore reaches $d=Ah$.

Finally use the exact distorted optical test $\Phi$ in K §5, derived
in ZC §§2–4. With $ck=2\cos(k/2)$, $0<k<2$, the absolute pairing of
$\Phi$ with
$\mathcal R=-c^2 w'+(1+T^{-1})(O-a_*R)/\mu$
is at least $c_0 h^{-2}e^{-\pi k/(2h)}$. Shift to $t=\pi/2-Ah$
as in K §5; the test is bounded by $C_A e^{-kt/h}$. On that line
$$
 \|\mathcal R_t\|_1
 \le C(D+h^2 WY/\mu+h^6Y^3/\mu)
 \le C_A(\mu^2 h^{-q/2-1}+\mu^2 h^{-3})=o(h^{-2}).
$$
The first inequality uses the mean value bound on $a-a_*$ and the
cubic remainder of the hyperbolic sine. Since $e^{kA}$ is bounded
for fixed $A$, this contradicts the exact pairing. The argument uses
the actual localized profiles, not a radiation amplitude inferred
from truncating a formal series.
