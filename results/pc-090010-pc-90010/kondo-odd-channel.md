# A current-only exclusion region for coherent-TUR violations in the symmetric Anderson dot

Partial result for [PC-90010](https://github.com/OpenRSI-Foundation/physics-commons/issues/299).
Use the switch-on definition there, with independent thermal leads and an
initial number-diagonal dot state, and the stated identification with steady
rates (sublinear transients). Rates and scaling limits are taken where they
exist as in the question. No Fermi-liquid expansion is used.

Put $z=V/(2T)>0$, $C=\cosh z$, $s=\sinh z$, $L=C+1/(2C)$,
$I_0=V/\pi$ and $p=I/I_0$. Define $H=(C+1/C)/2$ and
$$
 m=1+\frac{(C-1)^2}{2C}\left[1-\frac{H+1}{C-H}
 \left(\frac{s\log C}{z\sinh(\log C)}-1\right)\right].
$$
For the actual interacting model, before
Kondo scaling, I obtain $0\le p\le1$ and
$$
 s S\ \ge\ \max\{I/(2C),\ m I_0-L(I_0-I)\}.                    \tag{1}
$$
Thus $Q_K\ge 1/(2C)$ unconditionally for positive currents. More importantly,
writing $p_*$ for the liminf of $p$ in the specified scaling,
$$
 p_*\ \ge\ 1-\frac{m-1}{L-1}\quad\Longrightarrow\quad Q_K\ge1. \tag{2}
$$
Strict inequality in the premise gives strict inequality in the conclusion.
For example at $x=4y$ a violation requires $p_*<0.876$ (the cutoff is
about $0.875861$). This is a test on the **first** cumulant alone, at
physical bias, without any bound on higher-order interaction corrections.
The decimal comparison follows e.g. by bounding $e^2$ between 7.3890560
and 7.3890562 by its Taylor series and using the first 30 terms of
$\log C=2\sum_{j\ge0}v^{2j+1}/(2j+1)$, $v=(C-1)/(C+1)$, with the
geometric tail bound. The implication follows by dividing
(1) by $I$: the second bound is increasing in $p$ since $1<m<L$
as shown below.

[419](https://github.com/OpenRSI-Foundation/physics-commons/issues/419)
and [1976](https://github.com/OpenRSI-Foundation/physics-commons/issues/1976)
give equilibrium and tilted higher-cumulant tests; the uniform cutoff of
[536](https://github.com/OpenRSI-Foundation/physics-commons/issues/536)
and [1497](https://github.com/OpenRSI-Foundation/physics-commons/issues/1497)
is for a truncated ratio. Here the restriction is instead on the measured
or certified exact current. I do not bound that current from below at
specified crossover coordinates, or decide the remaining low-current region.

## A finite-time noise projection

Use matched finite discretizations of the identical lead spectral measures.
At each energy and spin only the orbital coupled to the dot in each lead
is needed. Remove phases and take even and odd combinations $e_i,o_i$
of left and right annihilators, with left the sum divided by $\sqrt2$.
In the interaction picture of the free leads the evolution $U$ acts
only on the even modes and dot and preserves particle number. All formulas
below hold for **any** such evolution. The initial state has covariances
$$
 \langle e_i^\dagger e_j\rangle=\langle o_i^\dagger o_j\rangle=f_i\delta_{ij},
 \quad\langle e_i^\dagger o_j\rangle=c_i\delta_{ij},\quad
 f=(f_L+f_R)/2,\quad c=(f_L-f_R)/2,\quad h=1-f ,
$$
with the ordinary Fermi functions. Write $X=(N_L-N_R)/2$,
$D_i=e_i-U^\dagger e_i U$. Then
$$
 Y=X-U^\dagger X U=\tfrac12\sum_i(D_i^\dagger o_i-D_i o_i^\dagger).
$$
The first two two-measurement moments equal the ordinary moments of
the number difference operator since the initial state commutes with
the measured number. For left counting the difference from $Y$ is
half the change of dot number, of norm at most one. This affects the
mean by at most one and the standard deviation by at most one, hence
does not affect the rates when the variance rate is finite.

In the initial state inner product $\langle A^\dagger B\rangle$, split
the rightmost factors $o_i=(c_i/f_i)e_i+r_i$,
$o_i^\dagger=(c_i/h_i)e_i^\dagger+t_i$. Here $t_i$ need not equal
$r_i^\dagger$. The residuals on the right are orthogonal to the entire
even-channel/dot algebra, including when multiplied on the left by
operators of that algebra. Indeed in Wick expansion their contractions
with any preceding even-channel field vanish; the dot factors separate
by the product state and parity. In the squared norm of the sum of
residual terms the outer residuals must therefore contract with each
other (moving across an even number of fields), giving diagonal weights
$$
 p_i^{\rm res}=f_i-c_i^2/f_i,\qquad q_i^{\rm res}=h_i-c_i^2/h_i
$$
respectively, with no mixed contraction. In particular, with
$A_i=\langle D_i^\dagger D_i\rangle$, $B_i=\langle D_i D_i^\dagger\rangle$,
$$
 \operatorname{Var}Y\ge\tfrac14\sum_i(q_i^{\rm res} A_i+p_i^{\rm res}B_i),
 \qquad \langle Y\rangle=\sum_i c_i a_i,\quad
 a_i=(A_i+B_i)/2\in[0,2].                                    \tag{3}
$$
For the mean, thermal cyclicity of the single even mode gives
$\langle D_i^\dagger e_i\rangle=f_i\langle\{D_i^\dagger,e_i\}\rangle$
(equivalently evaluate the two diagonal blocks of that mode). The real
part of the anticommutator expectation is $a_i$ by the CAR for both
annihilators. Positivity of the analogous sum with $e_i+U^\dagger e_iU$
gives $a_i\le2$. Subtracting the occupied squared norms gives
$$
 A_i-\langle(e_i+U^\dagger e_iU)^\dagger(e_i+U^\dagger e_iU)\rangle
 =4\operatorname{Re}\langle D_i^\dagger e_i-e_i^\dagger e_i\rangle
 =4f_i(a_i-1).
$$
Thus $A_i\ge4f_i(a_i-1)$ and similarly $B_i\ge4h_i(a_i-1)$.

## Cost of reflection

Suppress indices and first take $u=\exp(E/T)\ge1$. With $M=1+2Cu+u^2$,
$$
 f=(1+Cu)/M,\quad c=us/M,\quad
 P=p^{\rm res}=1/(1+Cu),\qquad R=q^{\rm res}=u/(u+C)\ge P.
$$
The summand of the variance bound is
$N=Pa/2+(R-P)A/4$. Hence
$$
 sN\ge ca/(2C),\qquad
 sN\ge s N_0-Lc(2-a),\qquad N_0=P+(R-P)f.                     \tag{4}
$$
Indeed $sP/(2c)=M/[2u(1+Cu)]\ge1/(2C)$, and the second bound
uses $A\ge4f(a-1)$ with loss coefficient
$$
 \frac{s}{c}\left[P/2+(R-P)f\right]
 =\frac{M}{2u(1+Cu)}+\frac{C(u^2-1)}{u(u+C)}\le L .
$$
Multiplying the last slack by $2Cu(1+Cu)(u+C)$ gives
$C^2+2C^3u+(2C^4-2C^2+1)u^2$. For $E<0$ exchange particles
and holes, interchanging $A,B$ and $P,R$. In particular
$w(E)=2Lc-s N_0\ge0$ (set $a=A=B=0$ in (4)).

## Counting active modes without counting the whole reservoir

The constant loss $w$ cannot simply be summed over the reservoir.
We show that at time $t$ its cost per spin per unit time is at most
$\int_{-D}^D w(E)\,dE/(2\pi)$ asymptotically. This step uses the
single contact per spin, not a single-particle scattering assumption.

Partition the band into fixed intervals $J$ of maximum width $\ell$.
In the lead interaction picture the contact vector on $J$ has components
$v_i e^{i E_i b}$ at time $0\le b\le t$ (up to conjugation).
It can be replaced uniformly to error $O(t^{-m})$ for every fixed $m$
by vectors in a fixed space of dimension at most
$$
             (t+2t^{2/3})(|J|+2t^{-1/3})/(2\pi)+2.           \tag{5}
$$
Indeed multiply the exponential by a smooth cutoff equal to one on
$[0,t]$, tapering to zero with all derivatives flat on two margins
of length $t^{2/3}$, using rescaled fixed profiles. Expand periodically
on that enlarged interval and retain frequencies within $t^{-1/3}$
of $J$. For period $b_0=t+2t^{2/3}$ the omitted coefficients are
bounded by $K_n t^{(2/3)(1-n)}/(b_0|\omega-E_i|^n)$ by integration
by parts $n$ times. Summing the tails gives arbitrary inverse powers
by increasing $n$. Multiply by the contact amplitudes and use their
bounded squared sum at fixed band parameters; each retained frequency
contributes just one vector. This is uniform in reservoir discretization.

The replacement does not change the rates. For precision, both the
Hamiltonian change and its commutator with $X$ have norm $O(t^{-m})$
uniformly in time, by the CAR norm of a smeared field; the original
commutator is bounded independently of volume and time. Duhamel gives
propagator error $O(t^{1-m})$. Integrating the Heisenberg derivative
of $X$ thus gives $O(t^{2-m})$ error in $Y$, whose norm is $O(t)$.
This controls both moments without multiplying an error by reservoir
volume. These uniform estimates can be used in the reservoir limit
at each fixed large $t$ before taking long times. Equivalently one
can use the continuum contact vectors directly: finite energy mesh
approximants converge on compact time intervals by the same smeared
field estimates and convergence of thermal contractions (Dyson series
with bounded contact, or Wick expansion term by term at fixed order).

For the replaced evolution use a basis of the retained space within
each bin, completed by spectators. Spectators have $D_i=0$ in this
basis. The diagonal formulas (3) are in the **energy** basis, so we
detail the change of basis. For each diagonal weight $c,P,R$ in (3)
replace it by its value at a bin representative. The errors in the
weighted sums are bounded by the maximum oscillation times the sum
of the corresponding unweighted positive terms. Those sums are
basis invariant within each bin and bounded by four times the retained
rank, by $A+B\le4$. After the replacement they may be computed
in the retained basis alone.

The occupied estimate in that basis also has only $O(\ell)$ error
per retained vector. For a normalized vector $v$ supported in a bin,
thermal cyclicity in the original basis gives
$$
 \langle D(v)^\dagger e(v)\rangle
 =\langle\{D(v)^\dagger,e(fv)\}\rangle
 =f_J\langle\{D(v)^\dagger,e(v)\}\rangle+O(\ell),
$$
where $f_J$ is the representative value. This uses $\|D(v)\|\le2$
and $\|(f-f_J)v\|=O(\ell)$, not a product approximation for the
many-body state. Also $\langle e(v)^\dagger e(v)\rangle=f_J+O(\ell)$;
the hole estimate follows likewise. All constants here may depend
on the fixed positive temperature and finite band. Thus (4) applies
with errors $O(\ell)$ per retained vector.

Divide by time, take the reservoir then long-time limits for each
partition, then let $\ell\downarrow0$. By (5) the total rank per
time stays bounded, so the errors vanish. The current upper bound
comes from $a\le2$; for the second noise bound use the nonnegativity
of $w$ to replace each rank by its upper bound. Including both spins,
$$
 0\le I\le 2\int_{-D}^D 2c\,\frac{dE}{2\pi},\qquad
 s S\ge L I-2\int_{-D}^D w(E)\,\frac{dE}{2\pi}.
$$
The first noise bound in (4) passes directly to the limit. Extending
both integrals to the whole line only weakens the estimates. There
$\int 2c\,dE=V$. To integrate the projected noise (not the full
perfect-channel noise), put $b=E/T$. Direct substitution gives
$$
 \frac{sN_0}{2c}
 =\frac12\left(\frac{u+C}{1+Cu}+\frac{1+Cu}{u+C}\right)
 =1+\frac{(C-1)^2}{2C}\frac{\cosh b-1}{\cosh b+H}.
$$
This is strictly above one except at zero energy and at most $H<L$.
Its average against $2c\,dE/V$ equals $m$: use
$2c=s/(\cosh b+C)$, partial fractions and
$\int_{\mathbb R}db/(\cosh b+\cosh q)=2q/\sinh q$
(substitute $e^b$) at $q=z,\log C$. Thus $\int sN_0\,dE=mV$.
This proves (1) with the particle variance
convention of the question, uniformly in the interaction and bandwidth.
