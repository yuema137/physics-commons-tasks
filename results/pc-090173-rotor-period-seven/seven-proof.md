# PC-90173: two forbidden binary blocks and a classification at period seven

This is a partial, computer-assisted result for [the pair-only problem](https://github.com/OpenRSI-Foundation/physics-commons/issues/1913) at zero total momentum and energy $11/2$. The input is an event-label word, not a periodic phase point. No recurrence of the latter is assumed.

**New obstruction.** With $b_i=[e_{i-1}\ne e_{i+1}]$, neither `10101111` nor `11110101` can occur, even in a finite portion of an admissible trajectory. For example the ten-label block `1323132132` is impossible. The obstruction is independent of any genericity or ergodicity assumption.

**Period seven.** An ordered seven-letter word gives a realizable bi-infinite periodic code if and only if cyclic neighbors are different and its cyclic bits have no `111`. Exactly 42 of the 2187 ordered inputs qualify. In particular `1213123` occurs as a finite block by the proposal's finite result but cannot repeat indefinitely.

**Dependencies.** The no-adjacent-repeat theorem and the exclusion of `11111` are from [the proposal](https://github.com/DelicateNorman/pc-open-questions-20261216/blob/2fe614c1f0059af36caa598201d97cc07961708c/rotor/grammar.md). Use Qingyun Qian's [issue 2213](https://github.com/OpenRSI-Foundation/physics-commons/issues/2213), [proof](https://github.com/QingyunQian/OpenProblemHunter/blob/ea3e38b82e5a8d72a5b0a25bfa4f1e5493884266/problems/PC-090173-rotor-words/proof.md), for the additional exclusions `111100`, `001111`, `0011100` and realization of every unequal-neighbor bi-infinite sequence avoiding `111` in its bits. These are cited results; their computations are not repeated here. The chart, norm and Hessian estimate below follow the proposal and [Qian's numerical analysis](https://github.com/QingyunQian/OpenProblemHunter/blob/ea3e38b82e5a8d72a5b0a25bfa4f1e5493884266/problems/PC-090173-rotor-words/numerics.md). New ingredients are the linked two-direction corridor test, simultaneous transport of two first variations with a quadratic remainder, and the new exclusions and counts.

## 1. From a word to two linked trajectories

Number the eight proposed bits from $-2$ to 5. At bit 0 the labels at $-1,0,1$ are all different. Relabel them $2,3,1$. Each 0 repeats the previous-but-one label and each 1 chooses the third. Forward from 0 one needs `3132132`. Backward from 0 one needs `3231`, i.e. `3132` after exchanging labels 1 and 2. This accounts for all ten labels, including the end labels defining the outer bits. Time reversal will give the other forbidden block.

Use $x=(\theta_1-\theta_2)/2$, $y=(\theta_1+\theta_2)/2-\theta_3$, $p=x'$, $q=y'$. Define $X=2x$, $B=y-x$, $C=y+x=X+B$. Events of types 3,1,2 mean respectively $X,B,C\in2\pi\mathbb Z$. The equations are

$$
x''=-\sin X+(\sin B-\sin C)/2,\qquad
y''=-3(\sin B+\sin C)/2,\qquad
p^2+q^2/3+3-\cos X-\cos B-\cos C=11/2.
$$

At event 0 lift to $x=0$ and $0<y<2\pi$. By global angle inversion if necessary take $p>0$: a zero normal velocity at equality would keep the pair together by uniqueness. The same reasoning gives transversality at all hits. Parameterize

$$
v=\sqrt{3.5+2\cos y},\qquad (p,q)=(v\cos a,\ \pm\sqrt3\,v\sin a),\qquad 0\le a<\pi/2.
$$

Reversing time and exchanging rotors 1 and 2 maps the entry state to $(0,y,p,-q)$. Thus **one and the same** $(y,a)$ must allow six further events on one sign and three on the other. Both assignments are checked, including $a=0$. The code's Boolean `back` denotes the negative sign, not necessarily the shorter flight.

## 2. Finite corridor test

Divide $X,B,C$ by $2\pi$ and take floors away from the boundaries. Before the next required event, the only possible cells and oriented crossings are:

| number already seen after 0 | cell | next event | equation and direction |
|---:|---|---:|---|
|0|(0,0,0)|1|$B=0$ down|
|1|(0,-1,0)|3|$X=2\pi$ up|
|2|(1,-1,0)|2|$C=2\pi$ up|
|3|(1,-1,1)|1|$B=0$ up|
|4|(1,0,1)|3|$X=2\pi$ down|
|5|(0,0,1)|2|$C=2\pi$ down|

Start in the first open cell. In each cell the equality $C=X+B$ and the open ranges of the other two coordinates exclude the other boundary of the requested type. For instance in row 2 one has $C>0$, and in row 5 one has $C<4\pi$. At a hit only the crossed floor changes, since triples are forbidden. For the short direction use just rows 0 to 2.

`seven.cpp` tracks a bit mask of possible rows. Initially only row 0 is set. For each step $h=1/8$, process rows in increasing order, retaining each old possibility and adding its successor if the requisite oriented crossing could occur. Thus even multiple events arbitrarily close together in one step are allowed. If the last required crossing is possible the directional rejection fails immediately. Otherwise intersect with the closed cells compatible with the endpoint. Using closed cells permits hits at grid times. An empty mask proves impossibility in that direction, since every actual prefix through the endpoint would still be represented. A surviving mask at the time limit is **not** a rejection.

Here are the necessary crossing tests. In the norm below, position errors in $X,B,C$ are at most $2r/\sqrt3$, speed errors at most $2r$. Each component acceleration has magnitude at most 4. The difference between a physical component and its endpoint chord is therefore at most $4h^2/8=1/128$. With endpoint radii $r_0,r_1$, the min and max of the two computed signed distances to the requested wall must straddle zero after padding by $1.167\max(r_0,r_1)+10^{-9}+1/128$. The computed final speed in the required direction must be at least $-0.501-2r_1$ (the acceleration allowance is $4h=0.5$). Endpoint cell tests use $1.167r_1+10^{-9}$. These are necessary conditions, never sufficient acceptance tests for a word.

## 3. Enclosing a whole launch rectangle

Use $z=(X,B,-C)$ and the projection $\Pi=I-\mathbf1\mathbf1^\top/3$. Then $z''=-3\Pi\sin z$ and for state differences

$$
\|\Delta\|_*^2=(3|\Delta z|^2+|\Delta z'|^2)/6
=3\Delta x^2+\Delta y^2+\Delta p^2+\Delta q^2/3 .
$$

Projection of a coordinate axis onto the sum-zero plane has length $\sqrt{2/3}$, giving the component bounds used above.
At a step start the state is enclosed as

$$
s+\xi d+\eta f+E,\qquad |\xi|,|\eta|\le1,\quad \|E\|_*\le e,\quad
r\ge\|d\|_*+\|f\|_*+e .
$$

Initially $s$ is the center launch; $d,f$ are its derivatives in height and angle times the respective half widths $d_y,d_a$. Since $v\ge\sqrt{1.5}$, $|v'|<0.82$ and $|v''|\le 1/v+1/v^3<1.4$, the first-order velocity remainder in $(p,q/\sqrt3)$ is bounded by
$0.7d_y^2+0.83d_y d_a+1.18d_a^2$. Position is affine. The implementation adds $10^{-10}$ for initialization and separately $10^{-10}$ in forming $r$.

For a physical state and the exact solution started at the computed center, their difference obeys $\Delta z''=-M\Delta z$ where $M$ averages $3\Pi\operatorname{diag}(\cos z_i)\Pi$ along the straight segment between them. On the sum-zero plane its spectrum is in $[-3,3]$. Differentiation gives

$$
\frac d{dt}\|\Delta\|_*\le
\frac{3-\lambda_{\min}(M)}{2\sqrt3}\|\Delta\|_* .
$$

In particular $e^{\sqrt3/8}<5/4$ bounds growth on every subinterval, also for the linearized flow along the center. For the sharper full-step estimate put

$$
L(c)=\sum c_i-\sqrt{\tfrac12\sum_{i<j}(c_i-c_j)^2}.
$$

This is the smaller eigenvalue for the unaveraged matrix with diagonal entries $c_i$ before the projections and factor 3 (restrict to the orthonormal directions of $(1,-1,0)$ and $(1,1,-2)$). It is concave and 3-Lipschitz in the maximum norm by the Rayleigh quotient.
The guarded center energy is below 5.51, so $|z_i'|\le2\sqrt{5.51}$; the cosine interpolation error is at most $(4\cdot5.51+4)h^2/8<0.051$. Segment averaging adds at most $(7/6)(5/4)r/2<0.75r$ per cosine. Hence the time average of the minimum eigenvalue is at least

$$
\ell=\max(-3,(L_{\rm start}+L_{\rm end})/2-3(0.0511+0.75r)).
$$

Here $L_{\rm end}$ is evaluated at the new numerical center; the spare $0.0001$ covers the endpoint and arithmetic errors detailed below. With $u=(3-\ell)/27.71$ we have $27.71<16\sqrt3$ and $0\le u<0.22$ in exact arithmetic using the exact eigenvalues. The growth factor is bounded by $1+u+0.6u^2$, by summing the exponential tail. The numerical version can differ by roundoff, covered in the update.

**Transport of the affine part.** Let $w$ be the exact linearized solution at the center starting from $\xi d+\eta f$ and let $M_0$ denote the instantaneous center matrix. The remainder $\Delta z-w_z$ has homogeneous matrix $M$ and forcing $(M_0-M)w_z$. The matrix norm difference is at most $(3/2)\max_i|\Delta z_i|\le\sqrt3\|\Delta\|_*$; the factor $1/2$ is the integral of the interpolation parameter. Thus the forcing in state norm is at most $\|\Delta\|_*\|w\|_*$ since $|w_z|\le\sqrt2\|w\|_*$. Applying the uniform subinterval bound to both factors and to the forced propagator gives a contribution at most $h(5/4)^3 r(r-e)$. Here $h(5/4)^3=125/512<0.245$. In particular the error need not pay quadratic growth in $e$ alone. The implemented update is

$$
e_{\rm next}=e(1+u+0.6u^2)+0.245r(r-e)+2\cdot10^{-9}.
$$

The computed center and both computed variations are restarted each step. If the resulting $r$ exceeds 0.65, that attempted directional rejection fails and cannot certify a rectangle.

## 4. Taylor and binary64 audit

Use binary64 round-to-nearest with correctly rounded basic operations and square root, gradual underflow, no contraction, reassociation or fast math. No library trigonometric functions are used. `seven_check.py` checks the numerical constants with rational arithmetic; its diagnostic decimals are not decision inputs.

**Exact Taylor truncation.** In time scaled by $h$, the program calculates through degree 18. For a difference argument with coefficients $Z_j$, the sine coefficients obey $kS_k=\sum_{j=1}^k j Z_j C_{k-j}$ and the cosine coefficients use $-S$ instead of $C$. Equating accelerations gives the divisor $128(k+1)(k+2)$ including the half and $h^2$. `J` propagates the value and two independent derivatives by the product rule. At scaled time 1 the velocities use weights $8k$.

For any point of an exact step define positive majorants of scaled derivatives divided by factorials:

$$
A_1=5/8,\quad B_0=1,\quad B_k=\frac1k\sum_{j=1}^k j A_j B_{k-j},\quad
A_{k+2}=\frac{B_k}{16(k+1)(k+2)}.
$$

The absolute row sum of $3\Pi$ is 4. Thus $A$ bounds the differences at positive orders and $B$ bounds sine and cosine. Each variation starts with norm at most 0.65, hence has norm below 1 throughout the step. For its difference coordinates take $D_0=7/6$, $D_1=1/4$ and

$$
D_{k+2}=\frac{\sum_{j=0}^k D_j B_{k-j}}{16(k+1)(k+2)}
$$

from the linearized equation. These same bounds apply to $x,y$ and their variations by half-sums or half-differences. Taylor's theorem gives component errors at most $8\cdot19\max(A_{19},D_{19})<6\cdot10^{-11}$ for positions and velocities.

**Trigonometry.** The binary constant for $\pi$ is checked to $10^{-15}$ by Machin's identity. `sc` checks $|n|\le12$ and computed reduced argument of magnitude below 0.8. The two reduction operations therefore cost less than $1.2\cdot10^{-14}$ including the $\pi$ error. For the computed reduced argument each term $x^j/j!$ uses at most 36 rounded operations and at most ten additions follow in either sum. The sum of absolute terms is below 3. Thus the roundoff is at most $3\cdot46\,2^{-53}/(1-46\,2^{-53})$ plus negligible underflow (less than $10^{-290}$); truncation costs at most $0.8^{19}/19!$. The full sine or cosine error is below $10^{-13}$ including quadrant reduction. The guard, not correctness of rounding to a nearest quadrant, is what matters.

**Taylor arithmetic.** `Bound` in `seven_check.py` stores an absolute majorant $m$ of an exact quantity and a majorant $e$ of its absolute numerical error. For a product use $m_1e_2+m_2e_1+e_1e_2$ before rounding, for a sum add errors; after each operation add $2^{-53}(m+e)+10^{-38}$ and round the nonnegative bounds upwards on a $10^{-38}$ grid. The script propagates a common bound for both position series and a common bound for each variation. The argument $2x$ is covered by the same bound as a sum. At order zero use the trigonometric bound plus the argument error, then the product rule for variations. The larger acceleration expression is explicitly checked to dominate the other. The guards on $s$ and $r$ ensure the starting component bounds $(12,5)$ for positions and velocities and $(1,2)$ for their variations. Total Taylor roundoff is below $10^{-10}$ per component. Including truncation, the combined norm error in all three returned states is below $3\cdot2.5(10^{-10}+6\cdot10^{-11})<1.3\cdot10^{-9}$ since $\sqrt{3+1+1+1/3}<2.5$.

**Other operations.** The following loose allowances indicate how to audit the scalar padding independently.

* Widths are inflated by $10^{-13}$ to cover midpoint arithmetic on endpoints of magnitude below 7. The represented outer grid covers $[0,2\pi]\times[0,\pi/2]$ with shared endpoints. Initially $d_y\le0.051$, $d_a\le0.786$. The error in $v^2$ is below $3\cdot10^{-13}$, in $v$ below $2\cdot10^{-13}$, in each initial velocity below $2\cdot10^{-12}$. Since $v^2\ge1.5$, the error in the computed logarithmic derivative times $d_y$ is below $10^{-12}$. Each initial variation component is consequently within $10^{-11}$, so the initialization padding suffices.
* At an energy guard all three cosine arguments are sums of at most two components bounded by 12. Their cosine errors are below $2\cdot10^{-13}$, so the energy error is below $10^{-10}$. In $L$ the square root is the Euclidean norm of three differences divided by $\sqrt2$. The error in each difference is below $5\cdot10^{-13}$, and the sum of three nonnegative squares incurs relative error below $10^{-14}$ apart from absolute underflow below $10^{-300}$. The norm is Lipschitz even at zero, so $L$ has error below $10^{-11}$ for a supplied state. Replacing the exact center endpoint by the Taylor result changes a cosine by less than $10^{-9}$. All these errors fit the interpolation slack.
* Weighted state norms also sum nonnegative squares, so their absolute evaluation errors for the bounded components are below $10^{-12}$. The additional $10^{-10}$ in $r$ covers both and the additions. With the computed $L$'s treated as inputs, the arithmetic in $u$ and the update costs below $10^{-11}$: intermediate magnitudes below 30, fewer than 40 elementary roundings each below $4\cdot10^{-15}$, amplification below 50 (the max is nonexpansive and the divisor exceeds 27). Thus $2\cdot10^{-9}$ covers this and the three Taylor errors. Wall tests involving only sums, differences and products by small constants cost below $10^{-12}$, absorbed by their explicit padding.

## 5. Reproduction and counts

In the directory containing these three files, run:

```sh
python3 -IB seven_check.py
clang++ -std=c++17 -O3 -ffp-contract=off -fno-fast-math -fsanitize=undefined -fno-sanitize-recover=all seven.cpp -o seven
./seven
```

The cover starts with 63 height strips for each of the two assignments. A rectangle is accepted only when at least one required direction is impossible. The preference for one sign at height 2.76 and deferral of the other test to depth 9 are search-order choices only. Otherwise bisect one dimension into closed halves. Depth exhaustion or any failed guard is fatal. The run ended with

```text
PASS 385053 cells 60183446 steps max depth 26 last step 65
```

The bound of 65 steps describes completed rejection tests, not a presumed deadline for coincidences. This proves the finite obstruction in Section 1. At length ten there are thus **at most** 1290 finite label blocks: 215 surviving eight-bit strings times six initial ordered label pairs. This does not claim that every survivor occurs.

Finally `seven_check.py` enumerates the $3^7$ ordered inputs, including the cyclic join. The previous exclusions eliminate 2103; all 42 words in the earlier sufficient family are realized by the cited theorem. The other 42 are exactly the shifts and permutations of `3132132`; their repeated bits contain `10101111`. Hence none has even a nonperiodic trajectory with that bi-infinite periodic code. This decides period seven but does not classify arbitrary periods.
