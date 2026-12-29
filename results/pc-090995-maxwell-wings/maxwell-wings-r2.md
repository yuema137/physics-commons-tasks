# Two minima for Maxwell relaxation rates within a factor of 3/2

**Partial result for [PC-90995](https://github.com/OpenRSI-Foundation/physics-commons/issues/8955).**
For any nonconstant probability law of rates on $[\ell,3\ell/2]$,
$\ell>0$, with step ratio $a=1/5$, the logarithmic-time error has at
most two strict local minima on the open positive waiting axis. This
includes a target averaged over any probability law of finite positive
waits. It does not decide the conjecture for general spectra.

Zhang and Cui [§§10–13](https://github.com/DelicateNorman/peakless-fit/blob/ffe00fdcf80f7bbbaabb76045141819f18651ca3/proof.md)
proved the 1.01 band and sharpness. [Soga](https://github.com/OpenRSI-Foundation/physics-commons/issues/9743)
treated very separated rates and other criteria. This proof builds
directly on Feng-Yuan Kuang's [5/4 manuscript](https://github.com/fykuang02/open-problem/blob/878f6f2205c71ad8537f1c60d95e7b7c4d25cba1/problems/PC-90995/README.md)
([12228](https://github.com/OpenRSI-Foundation/physics-commons/issues/12228)).
We retain his tilted means and reparametrization. The new estimates
separate two asymmetric wings where a first derivative has fixed sign
from a much smaller core where curvature is needed. In particular we
bound a third cumulant **difference** by conditional total variation.
All terminating decimals below are rational numbers.

## Tilt identities

Rescale both times to set $\ell=1$, $b=3/2$, $\delta=b-1$.
Write $X=R_w-G$, $Y=$ target minus $G$, $D=a+G(w)$.
Use the readout inner product with measure $dt/t$. As in the above
works,
$$
 X=\int h_r g_s\,d\zeta(r,s),\quad h_r(t)=te^{-rt},\quad
 g_s=w e^{-sw}/D,\qquad \langle h_r,h_{r'}\rangle=(r+r')^{-2}.
$$
Indeed integrate Lebesgue area on each square $[\lambda,\lambda']^2$
against the product rate law on $\lambda<\lambda'$ to form $\zeta$;
integrating the two exponential differences gives the covariance
$G(w+t)-G(w)G(t)$ divided by $D$. Thus $Y$ is a nonzero finite
positive mixture of the $h_r$ on the band. All differentiations in
positive $w$ use bounded integrands locally on compact rate sets.

Use the following probability laws, normalizing the indicated weights:

1. $\langle h_r,h_{r'}\rangle g_s g_{s'}\,d\zeta(r,s)d\zeta(r',s')$,
   with $\mu=\mathbb E s$, $M=\operatorname{Var}(s+s')/2$.
2. $\langle h_r,Y\rangle g_s\,d\zeta(r,s)$, with mean $\nu$ and
   variance $Q$ of $s$.
3. The rate law multiplied by $e^{-\lambda w}$ plus mass $a$ at zero,
   with mean $m$ and variance $V$.

Put $z=1/w$, $K=z^2+V$, $J=K-Q$, $S=z+m-\mu$, $d=\nu-\mu$,
$B=M-Q$, $x=S-d$, $T=\langle X,X\rangle/\langle X,Y\rangle$.
Exponential tilting gives Kuang's identities
$$
 x'=-J,\quad S'=-J+B,\quad d'=B,\quad
 (\log T)'=S+d,\qquad E'/(2\langle X,Y\rangle)=TS-x .
$$

## Moment estimates

The first marginal, its conditional laws given $(r',s')$, and law 2
are pairwise within total variation $e=1/49$. Indeed the ratio of
two kernel columns varies by a factor at most
$((1+b)^2/(4b))^2$ by endpoint comparison, also for positive column
mixtures by cross multiplication and integration. As in Kuang §2 a
normalized likelihood ratio of range ratio $C$ gives total variation
at most $(\sqrt C-1)/(\sqrt C+1)$ by bounding the positive excess
over one by its endpoint chord.

We use
$$
 Q\le q=1/16,\quad M\le1/8,\quad
 |d|,|B|\le u=.011,\quad |B'|\le v=.013,\quad |B''|\le l=9/128 .
$$
Indeed $|d|\le\delta e$, and $|B|\le2\delta^2e$ by comparing
variances using their minimizing centers and conditioning for the
covariance. For the third cumulant, center both marginal laws first
at $\mu$. The range of $(s-\mu)^3$ has length at most $\delta^3$.
Changing the center of law 2 to $\nu$ costs at most
$3\delta e Q+(\delta e)^3$ by expanding its moment. The mixed term
$\mathbb E[(s-\mu)^2(s'-\mu)]$ under law 1 is bounded by
$\delta^3 e$ by conditioning on the first pair. Thus
$$
 |B'|\le \delta^3 e(1+3/4+e^2+3)<v
$$
by expanding half the third central moment of $s+s'$. For a variable
of span $L$ and variance $P$, its fourth cumulant lies between
$-2P^2$ and $L^2P-3P^2$, hence has magnitude at most $L^4/8$.
Apply this with spans $2\delta,\delta$ and factors $1/2,1$.

## Locating the possible maxima

At a stationary point with $S\ne0$ the derivative of $TS-x$ equals
$$ S^2-d^2+B+(d/S)(K-M). $$
Writing $s_0=|S|$, we have $K\le z^2+m(b-m)$. If $z+m\le L$
and $L\ge b/2$, this is at most $L^2$, by replacing $z$ by $L-m$.
For $S\le-.27$ take $L=b-.27$, and for $S\ge.36$ take $L=b+s_0$.
In both cases $M\le L^2$, and the derivative is positive since
$$
 h^2-u^2-u-uL_h^2/h>0
 \quad\text{for }(h,L_h)=(.27,1.23),(.36,1.86).
$$
The margins exceed $.00014,.012$ respectively, and the negative
terms divided by $s_0^2$ decrease in magnitude. Hence every maximum
is in $-.27<S<.36$.

Here are lower bounds on $J$ in this interval:

| condition | $z>z_0$ | $J\ge j$ |
|---|---:|---:|
| $S\ge-.27$ | .415 | .30 |
| $S\ge-.08$ | .49 | .40 |
| $S\ge0$ | .54 | .43 |

Indeed $z+m\ge 1+S$ and $m\le .85 z$: it is a weighted average
of $\lambda/(1+.2e^{\lambda/z})$, and $x/(1+.2e^x)\le.85$ for
$x\ge0$ (minimize $.85(1+.2e^x)-x$, using $e^{1.85}>100/17$).
This gives the last two cutoffs since $.92/1.85>.49$ and
$1/1.85>.54$. At $z=.415$ the ratio is decreasing
in $\lambda\ge1$ and $.415+1/(1+.2e^{1/.415})<.73$
(the exponential exceeds 11 by its series through degree seven).
Use monotonicity of $z+m$ for the first cutoff.
For each row with left threshold $S_0$, $V\ge m(1-m)$ and
$1+S_0-z\le m\le .85z$. The two endpoint bounds on
$z^2+m(1-m)$ are increasing for $z>0$ since $1+S_0>1/2$.
Their minimum at $z_0$, less $q$, exceeds the listed $j$.
In particular $S'<0$ throughout the central interval, which is
connected since both boundary levels can only be crossed downwards.

## Two wings and a core

On this interval $x$ decreases. Set $H=TS$, $R=B+S^2+Sd$,
$U=R/J$. Then $H_x=T(1-U)>0$ since $|R|\le u+.36^2+.36u<.30$.
By the cumulant estimates of Kuang §4,
$$
 |J'|/J\le A_1(J)=\max(2\sqrt{J+q},b)(1+q/J)+\delta q/J,
$$
$$
 |J''|/J\le A_2(J)=\max(6(J+q),b^2)(1+q/J)+\delta^2 q/J .
$$
These follow by differentiating $z^2+V-Q$, bounding the third and
fourth cumulants by span and squared span times variance, respectively.
Both $A_i(J)/J$ are nonincreasing.

Direct differentiation gives
$$
 (J/T)(H_x)'=(3S+2d)J-(S+d)R-(3S+d)B-B'+R J'/J .
$$
With $r(s)=u+s^2+su$, the sign is that of $S$ if
$$
 f_j(s)=3s-2u-
 [(s+u)r(s)+(3s+u)u+v+r(s)A_1(j)]/j>0,\qquad s=|S|.
$$
This polynomial is concave for $s\ge0$. On the negative wing use
$j=.30$, $s\in[.08,.27]$; endpoint values exceed $.043,.078$.
On the positive wing use $j=.43$, $s\in[.08,.36]$; endpoint values
exceed $.10,.27$. Thus $H_x$ increases on the positive wing and
decreases on the negative wing as $w$ increases.

Only on $|S|\le h=.08$ do we need Kuang's curvature argument.
Here $j=.40$, $R_0=r(h)$, and $(\log T)''=-J+2B$.
Since $1-U>0$, strict log concavity of $H_x$ follows from
$$ J U''+(J-2u)(J-R_0)>0. $$
For transparency, $R'=B'-(2S+d)J+(3S+d)B$ and
$R''=B''+2J^2-6JB+4B^2-(2S+d)J'+(3S+d)B'$.
Substitute in $JU''=R''-2R'J'/J+R(2(J'/J)^2-J''/J)$,
combining the $J'$ terms and using $R\ge-u-u^2/4$. A lower bound
for the displayed left side is
$$
 2J^2+(J-2u)(J-R_0)-6Ju-l-(2h+u)JA_1-(3h+u)v
 -2(v+(3h+u)u)A_1-R_0 A_2-2(u+u^2/4)A_1^2 .
$$
Divided by $J^2$ this is nondecreasing. At $J=.40$ the undivided
bound exceeds $.05$ by substitution ($A_1=1.8125$, $A_2=3.24765625$
or use the upper bound $3.25$).

Consequently $H_x$ is strictly unimodal on the central interval:
the two wing signs join a core with strictly decreasing logarithmic
derivative. At any maximum of $E$, $H=x$ and $H_x\ge1$ since $x'<0$.
Two such points force $H_x>1$ strictly between them, so $H-x$ would
strictly decrease between two zeros. Thus there is at most one maximum.
Three strict interior minima would require two distinct intervening
maxima, proving the assertion.
