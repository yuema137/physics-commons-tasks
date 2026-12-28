# A uniform lower bound of 0.01856 for the 19-bead elastic Hertzian protector

**[PC-851](https://openrsi.foundation/openrsi-physics/commons/p/PC-000851/), instance P1-19, part (b).** This is a computer-assisted lower bound, not a solution of the global optimization problem. The companion [certificate.py](certificate.py) uses integer and rational arithmetic. No numerical trajectory is used.

## 1. Statement, improvement and attribution

The striker has radius $r_0=1$. The design variables satisfy
$0.135\le r_i\le1$ for $1\le i\le19$ and $\sum_{i=1}^{19}r_i\le7.88$.
Put $m_i=r_i^3$, let $u_i$ be displacement toward the wall, and write $v_i=\dot u_i$.
Initially all displacements vanish, $v_0=1$ and all other velocities vanish.
With $u_{20}=0$, the elastic equations are

$$
\begin{aligned}
\delta_i&=u_{i-1}-u_i,\qquad F_i=k_i(\delta_i)_+^{3/2}\quad(1\le i\le20),\\
k_i&=(r_{i-1}^{-1}+r_i^{-1})^{-1/2}\quad(1\le i<20),\qquad k_{20}=2\sqrt{r_{19}},\\
m_i\dot v_i&=F_i-F_{i+1}\quad(0\le i\le19),\qquad F_0=0 .
\end{aligned}
$$

Here $s_+=\max(s,0)$. The objective is the whole-event peak of $F_{20}$ divided by
$F_{\rm ref}=2(5/8)^{3/5}$. Once all overlaps are nonpositive and
$v_0\le\cdots\le v_{19}\le0$, free flight continues forever without changing the peak.

**Theorem.** Every feasible design has $F_{20}(t)>K=0.028$ at some $t\in[0,150]$. Consequently

$$
J^*=\inf_r J(r)\ \ge\ \frac{0.028}{F_{\rm ref}}\ >\ 0.01856 .
$$

The first inequality is non-strict: we take an infimum of pointwise strict bounds.
Since $F_{\rm ref}^5=125/16$, the last comparison is exactly
$16\cdot2800^5>125\cdot1856^5$ after scaling by $10^5$ before taking powers.
Even against the unrounded bound $0.02642/F_{\rm ref}$ of
[Feng-Yuan Kuang, v1](https://github.com/fykuang02/PC-851/tree/v1),
the increase exceeds the required $0.001$:

$$
\frac{0.028-0.02642}{F_{\rm ref}}>0.001
\quad\Longleftrightarrow\quad
16\cdot158^5=1\,575\,452\,876\,288
>1\,250\,000\,000\,000=125\cdot100^5 .
$$

**Prior work.** [Denis Titov, PC-851 issue 315](https://github.com/OpenRSI-Foundation/physics-commons/issues/315)
used the center-of-mass and early-energy approach.
[Yi Tang, issue 654](https://github.com/OpenRSI-Foundation/physics-commons/issues/654)
developed the determinant cancellation and split-energy method for the **damped** problem PC-90021
([lower-bound proof](https://github.com/abnormalphty/pc-90021/blob/351c85f81a4ab109561703f5d45c5909473ebc0b/paper/lower.tex)).
[Kuang, issue 6073](https://github.com/OpenRSI-Foundation/physics-commons/issues/6073)
used ordered bridge eigenvalues, compact half-cosine tests and a selected-bead impulse certificate for the **elastic** problem.
We retain Kuang's obstruction and energy variables. The improvements here are a joint allowance for prefix mass deficits and adjacent large beads, a sharper contact coefficient, and propagation over all orders of **two** radius classes rather than a common threshold.

The [PCR-6073 verification record](https://openrsi.foundation/openrsi-physics/data/records/r/PCR-6073.json)
leaves three steps unchecked, not refuted: the whole-step comparison for the early impulse, the determinant identity, and the greedy mass bound.
Sections 5, 3 and 4, respectively, prove these steps below. No conclusion of that verification or of the damped model is assumed.

## 2. A necessary inequality under a wall-force cap

Multiplying the equations by $2v_i$ and summing gives the conserved doubled energy

$$
\sum_{\ell=0}^{19}m_\ell v_\ell^2+
\frac45\sum_{i=1}^{20} k_i(\delta_i)_+^{5/2}=1 .
$$

The vector field is locally Lipschitz and the velocities are bounded, hence the solution exists globally.
For contacts $1\le i\le20$ set

$$
P_i=\sum_{\ell=0}^{i-1}m_\ell,\quad M=P_{20},\quad c_i=k_i^{-2/3},
\quad h_i=P_ic_i,\quad H=\sum_{i=1}^{20}h_i,\quad
D=\sum_{i=1}^{20}h_i(1-P_i/M).
$$

Suppose $F_{20}\le K$ through time 150 and $\int_0^{t_0}F_{20}(t)\,dt\le I<1$ for some $0\le t_0\le8$. We show

$$
\frac{(1-I)^2}{2K}+(1-I)t_0\le K^{2/3}(H+0.156D). \tag{1}
$$

Set $x=Kt$, $\lambda=K^{5/3}$, $\beta=2\lambda/3$, $a=Kt_0$,
$g_i=F_i/K$, $w=g_{20}$, $y_i=\delta_i/(c_iK^{2/3})$.
Extend these time functions and the displacements by zero for $x<0$; primes denote $x$ derivatives.
Since $y_i\le g_i^{2/3}$, the tangent at 1 gives $y_i-1\le(2/3)(g_i-1)$, also for open contacts.
Sum the equations from bead $i$ to bead 19 and substitute $u_\ell=\sum_{j>\ell}\delta_j$:

$$
g_i=w+\lambda\sum_{j>i}c_j(P_j-P_i)y_j'',\qquad
S(x)=K\sum_{\ell=0}^{19}m_\ell u_\ell=\lambda\sum_{i=1}^{20}h_i y_i .
$$

Only $j\ge2$ are differentiated; their initial overlap velocities and accelerations vanish, so the extensions are $C^2$.
For $x\ge0$, total momentum gives $S=x-\int_0^x(x-z)w(z)\,dz$.
Through $150K$ the integral costs at most $Ix+(x-a)_+^2/2$ by splitting at $a$. Thus
$S\ge(1-I)x-(x-a)^2/2$, a bound valid also for negative $x$.

Take a compactly supported probability density $\phi$ of mean $1-I+a$ and define distributions recursively:

$$
\phi_j=\phi+\beta\sum_{i<j}h_i(1-P_i/P_j)\phi_i''. \tag{2}
$$

Section 3 constructs $\phi$ so all $\phi_j$ are probability measures supported below $150K$.
Integrate the tangent inequalities against $h_i\phi_i$ and sum. The term in $w-1$ is nonpositive. The remaining term, by (2), gives

$$
\sum_i h_i\int(y_i-1)\,d\phi_i
\le \beta\sum_{i<j} h_i c_j(P_j-P_i)\int y_j''\,d\phi_i
=\sum_j h_j\int(y_j-1)\,d(\phi_j-\phi).
$$

Indeed one can approximate $y_j-1$ and its first two derivatives uniformly on a neighborhood of the common compact support by smooth functions with a cutoff there. This justifies the distributional identity for these $C^2$ tests; constants cancel because the measures have equal mass.
Cancellation gives $\int S\,d\phi\le\lambda H$.
The quadratic lower bound gives
$(1-I)^2/2+(1-I)a-\operatorname{Var}(\phi)/2\le\lambda H$.
The variance estimate below and division by $K$ prove (1).

## 3. Determinant identity and positive tests

For $i,\ell<j$ let

$$
B_j(i,\ell)=\sqrt{c_i c_\ell}\big(\min(P_i,P_\ell)-P_iP_\ell/P_j\big).
$$

**Minor formula.** For any $i_1<\cdots<i_d<j$, append $i_{d+1}=j$ and write $p_s=P_{i_s}$, $p_0=0$.
The matrix $(\min(p_s,p_t))_{s,t=1}^{d+1}$ equals
$L\operatorname{diag}(p_s-p_{s-1})L^\top$ with $L_{st}=\mathbf1_{s\ge t}$.
Its determinant is the product of the increments. Taking the Schur complement at the final diagonal entry divides this determinant by $p_{d+1}$ and subtracts $p_sp_t/p_{d+1}$ from each remaining entry.
Scaling rows and columns by $\sqrt{c_{i_s}}$ gives the principal minor

$$
\left(\prod_{s=1}^d c_{i_s}\right)
\frac{\prod_{s=1}^{d+1}(p_s-p_{s-1})}{p_{d+1}}
=\prod_{s=1}^d h_{i_s}(1-p_s/p_{s+1}).
$$

In (2) each such increasing chain occurs exactly once on iterating down to $\phi$, multiplying $\beta^d\partial_x^{2d}\phi$ by this product.
By multilinearity in columns, the coefficient of $z^d$ in $\det(\mathrm{Id}+zB_j)$ is the sum of exactly these principal minors. Thus
$\phi_j=\det(\mathrm{Id}+\beta B_j\partial_x^2)\phi$ as a polynomial of operators, with empty determinant 1.

**Simultaneous positivity.** The minors imply positive definiteness. The matching principal block of $B_{20}$ minus $B_j$ is
$(1/P_j-1/M)vv^\top$ with $v_i=\sqrt{c_i}P_i$.
By the min-max principle, the decreasing eigenvalues of $\beta B_j$, padded with zeros, are bounded termwise by the decreasing eigenvalues $\tau_1,\ldots,\tau_{19}$ of $\beta B_{20}$.
Translate the convolution of the 19 densities

$$
f_\tau(x)=\frac{\cos(x/\sqrt{\tau})}{2\sqrt{\tau}}\,
\mathbf1_{\{|x|\le\pi\sqrt{\tau}/2\}}
$$

to the required mean to obtain $\phi$. Each density is continuous at its endpoints; its derivative jumps by $1/(2\tau)$ at each. Hence $(1+\tau\partial_x^2)f_\tau$ is the equal mixture of the two endpoint atoms. Replacing $\tau$ in the operator by any $\theta\in[0,\tau]$ yields a convex mixture of this law and $f_\tau$. Assigning the ordered determinant factors to their respective convolution factors proves positivity and unit mass for every $\phi_j$.

The trace gives $\sum_\ell\tau_\ell=\beta D$. Integrating $s^2\cos s/2$ from $-\pi/2$ to $\pi/2$ and adding variances gives
$\operatorname{Var}(\phi)=(\pi^2/4-2)\beta D\le 2\lambda(0.156)D$.
Section 4 gives $M<7.048$ and $c_i\le2.457$ for $i<20$; thus $D\le19(2.457)(7.048)/4<83$.
By Cauchy-Schwarz all supports end at or before
$1+8K+(\pi/2)\sqrt{19\beta D}<150K$.
The certificate uses $\pi<355/113$ for the variance and $\pi<22/7$ for the support.

## 4. Mass, radius counts and geometry

**Greedy mass lemma.** Write $b=0.135$, $B=b^3$.
Suppose at most $j$ beads exceed $r\in[b,1]$. Sort the 19 radii in decreasing order **only for this lemma**. Their caps are $j$ ones followed by $19-j$ copies of $r$.
Starting at $b$ everywhere, spend the spare length $7.88-19b$ from left to right up to these caps. For every prefix of size $q$, its resulting sum is the smaller of the sum of its caps and $7.88-(19-q)b$. Neither can be exceeded by any feasible prefix.
For each $s\ge0$, $\sum_i(r_i-s)_+$ is the maximum over $0\le q\le19$ of the prefix sum minus $qs$, so this too is maximized simultaneously. Integrate against $6s\,ds$ on $[0,1]$, using $\int_0^x6s(x-s)\,ds=x^3$. This proves the greedy upper bound on mass, even when not all length is used.

`mass(j,r)` implements this construction including the striker, with its radius argument in thousandths. It gives $M<7.048$ without restrictions. If `mass(j-1,1000*r)` is below the mass cell's lower endpoint $L$, at least $j$ beads exceed $r$. `radius(L,j)` verifies this strict comparison for every threshold used.

**Joint geometric estimate.** Return to physical order and fix $L\le M\le U$.
Put $z_i=(m_i-B)/(1-B)$, so $z_0=1$ and $0\le z_i\le1$.
For $i<20$ the compliance is $(m_{i-1}^{-1/3}+m_i^{-1/3})^{1/3}$.
For $A=x^{-1/3}+d$ with $d>0$, the second derivative of $A^{1/3}$ is
$x^{-7/3}A^{-5/3}(10x^{-1/3}+12d)/81>0$.
Interpolating separately in each mass and bounding the four corners gives

$$
c_i\le2.457-0.420(z_{i-1}+z_i)-0.356z_{i-1}z_i .
$$

Indeed with $j=0,1,2$ unit masses the cube of the corner bound is at least $j+(2-j)/b$.
For each $n=4,5,6$, replace the product by its lower bound $z_{i-1}+z_i-1$ if $i\le n$ and by zero otherwise. Call the resulting affine upper bound $A_i$.
Set $p_i=\min(i,U-(20-i)B)$ and $f(p)=p[1+0.156(1-p/U)]$.
Since $P_i\le p_i$, $f'\ge0.844$ on $[0,U]$ and $c_i\ge2^{1/3}>1.259$,

$$
h_i[1+0.156(1-P_i/M)]\le c_i f(P_i)
\le A_i f(p_i)-1.06(p_i-P_i).
$$

For the wall use $c_{20}M\le1.229U$ since $c_{20}^3=1/(4r_{19})$.
Substituting $P_i=1+(i-1)B+(1-B)\sum_{j=1}^{i-1}z_j$ gives an upper bound of the form $C-\sum_{j=1}^{19}d_jz_j$.
For a fixed sum of the $z_j$, moving mass from a larger coefficient to a smaller one until a box constraint binds cannot increase the subtracted sum. Thus fill in increasing coefficient order.
The total lies between $(L-1-19B)/(1-B)$ and $(U-1-19B)/(1-B)$.
In the sorted fill each coordinate is nondecreasing in that total. Evaluating negative coefficients at the upper endpoint and nonnegative ones at the lower endpoint, clipping each coordinate to $[0,1]$, therefore bounds the subtracted sum from below. `geometry` implements this relaxation. The minimum $G$ over the three $n$ still bounds $H+0.156D$ from above.

## 5. Early impulse for all orders of two radius classes

**Energy variables.** For $1\le i\le20$ define

$$
\begin{aligned}
X_i&=\sum_{\ell=i}^{19}m_\ell v_\ell^2+
       \frac45\sum_{\ell=i}^{20}k_\ell(\delta_\ell)_+^{5/2},\\
Y_i&=\sum_{\ell=i}^{19}m_\ell v_\ell^2+
       \frac45\sum_{\ell=i+1}^{20}k_\ell(\delta_\ell)_+^{5/2}.
\end{aligned}
$$

Empty sums are zero. In particular $X_{20}=(4/5)k_{20}(u_{19})_+^{5/2}$ and $Y_{20}=0$; set $Y_0=1$.
Then $Y_{i-1}-X_i=m_{i-1}v_{i-1}^2$ and $X_i-Y_i=(4/5)k_i(\delta_i)_+^{5/2}$.
Differentiating the sums cancels all internal power transfers:
$\dot X_i=2F_i v_{i-1}$ and $\dot Y_i=2F_i v_i$ for the latter with $i<20$.
Put $W_i=X_i^{2/5}$ and $Z_i=\sqrt{Y_i}$. Since
$F_i=(5/4)^{3/5}k_i^{2/5}(X_i-Y_i)^{3/5}$, at positive output levels we have

$$
\begin{aligned}
\dot W_i&\le (4/5)^{2/5}k_i^{2/5}r_{i-1}^{-3/2}
                 (Z_{i-1}^2-W_i^{5/2})^{1/2},\\
\dot Z_i&\le (5/4)^{3/5}k_i^{2/5}r_i^{-3/2}
                 (W_i^{5/2}-Z_i^2)^{3/5}\quad(i<20).
\end{aligned}
$$

The first uses $X_i-Y_i\le X_i$; the second uses $m_i v_i^2\le Y_i$.
All propagated outputs start at zero.

**Whole-step comparison lemma.** Let a continuous nonnegative output $q$ start a step of length $\Delta$ at most $v$. Wherever $q>0$ suppose it is continuously differentiable with $\dot q\le R(u,q)$, where $u$ bounds the input throughout the step and $R$ is nonnegative, nondecreasing in its first argument and nonincreasing in its second. Then throughout the step
$q\le v+\Delta R(u,v)$.
Indeed, at any time with $q>v>0$, take the last time since the step began at which $q=v$. On the intervening interval $q\ge v$, so integration proves the assertion. For $v=0$ start at the last crossing of any $\epsilon\in(0,q)$ and use $R(u,\epsilon)\le R(u,0)$ before letting $\epsilon$ decrease to zero. This does not differentiate fractional powers at zero.

Apply the lemma with $\Delta=1/100$ and the positive part of each radicand. For a whole-step input cap $w$ on $W_i$ and previous cap $z$ on $Z_i$, the new whole-step cap is

$$
\min\{w^{5/4},\ z+\Delta C(w^{5/2}-z^2)_+^{3/5}\}.
$$

For a whole-step input cap $z$ on $Z_i$ and previous cap $v$ on $W_{i+1}$, use

$$
\min\{z^{4/5},\ v+\Delta D'(z^2-v^{5/2})_+^{1/2}\}.
$$

The first alternatives follow from $Y_{i-1}\ge X_i\ge Y_i$. The second alternatives are the lemma, with $C,D'$ bounding the corresponding differential coefficients. In particular these are not Euler approximations.

**Coefficients and skipped beads.** First bound $W_1$ from $Z_0=1$ with coefficient $0.797$ since $k_1^2\le1/2$.
For a selected bead $i$ of radius at least $r$, a neighboring sphere has radius at most 1, hence each sphere contact satisfies $k^2\le r_i/(1+r_i)$.
The resulting factor $r_i^{-13/10}(1+r_i)^{-1/5}$ decreases with radius. We may take

$$
C=1.144\,r^{-13/10}(1+r)^{-1/5},\qquad
D'=0.915\,r^{-13/10}(1+r)^{-1/5}.
$$

For the last selected bead replace $D'$ by $1.207\,r^{-13/10}$ to allow $k_{20}^2=4r_{19}$.
The certificate verifies the constants by fifth powers. If beads are skipped, the preceding output $W_{j+1}$ with $j<i$ still dominates $W_i$ by interlacing. The same holds for $W_1$ before the first selection. The last output dominates $W_{20}$ and therefore
$F_{20}\le(5/4)^{3/5}4^{1/5}W_{20}^{3/2}\le1.51 W_{\rm last}^{3/2}$.

**All orders.** Select the largest $m$ beads, breaking ties arbitrarily. Three have the threshold from `radius(L,3)` and the other $m-3$ have that from `radius(L,m)`. Traverse them in physical order.
For each pair $(a,s)$ of counts already traversed, store a sequence of whole-step caps. Start at $(0,0)$ with the $W_1$ sequence. For each possible final class propagate its predecessor sequence through one bead of that class, using the wall allowance only when $a+s=m$. Take the pointwise maximum of the resulting sequences.
Inductively the actual preceding sequence is bounded by the stored predecessor at every step. The lemma thus applies to the actual next bead with that input, step by step from zero. Taking the maximum covers either final class. This argument does not require monotonicity of the discrete update in its old output or a single ordering realizing every maximum.

## 6. Exact finite certificate and conclusion

Run `python3 -IB certificate.py` with Python 3.8 or later, without optimization flags. The only dependency is the standard library.

The closed mass cells use consecutive endpoints, in thousandths,
$1000,4000,4500,4700,4800,4840,\ldots,7040,7048$ (spacing 40 from 4800 to 7040).
For $L<4.7$ use $t_0=I=0$; otherwise use $m=4$ for $L<5.5$, $m=5$ for $5.5\le L<6.56$, and $m=6$ thereafter.
For example, on $[6.52,6.56]$ the two thresholds are $0.945$ and $0.880$.

For clarity, the integer rounding conventions are as follows:

* State caps are numerators over $Q=10^{20}$, coefficients are rounded up in thousandths. `ceil_root` rounds a nonnegative rational up to an integer before taking an upward integer root; this leaves the ceiling of the root unchanged. It uses integer square roots or integer Newton iteration with a final power check.
* For numerator $x$ of a $W$ cap, $\lfloor\sqrt{x^5/Q}\rfloor$ rounds $Q^2(x/Q)^{5/2}$ down. Use it when subtracting, and add one when an upper bound is needed. For a nonnegative gap numerator $A$ over $Q^2$, the upward slope numerators over $Q$ are $\lceil\sqrt A\rceil$ and $\lceil(A^3/Q)^{1/5}\rceil$. Products with coefficient numerators are divided upward by $100000$ to include the step length. Both interlacing alternatives are rounded up as well.
* For a last output numerator $x$, the wall-force cap is $151\lceil\sqrt{x^3/Q}\rceil/(100Q)$. Sum the caps times $\Delta$ through the step **before** the first cap at least $K$, or all 800 steps if none reaches $K$. This yields $I$ and $t_0\le8$ without assuming anything about the later force.

For each cell the rational check uses $\widehat k=\lceil Q K^{2/3}\rceil/Q$ and verifies $0\le I<1$, $G>0$ and

$$
\frac{(1-I)^2}{2K}+(1-I)t_0-\widehat k G>0 .
$$

The output ends with `rows 61 worst at 6520 margin 0.12588162582969525`.
Floating-point conversion is only for display. The positive margins contradict (1) on every cell, proving the theorem. Neither the minimizing radii nor the exact infimum is determined.
