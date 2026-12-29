# A sharp time obstruction with a change of axis at each end of an Ising chain

**Partial result for [the end-to-end CNOT problem](https://github.com/OpenRSI-Foundation/physics-commons/issues/11316).** Measure time in units of $1/J$. In the local interaction frame the drift is
$$
\frac\pi2 (a(t)\cdot\sigma_1+c(t)\cdot\sigma_3)\,b(t)\cdot\sigma_2,
$$
with unit vectors. Allow arbitrary initial and final local gates. Suppose at each end the **unoriented line** of its vector is piecewise constant with at most one change. The two changes can be nonparallel rotations through arbitrary angles and need not be synchronized. Allow arbitrary measurable sign changes of both vectors and unrestricted middle control.

**Theorem.** Any such evolution that factors at the end as an entangling unitary on the two ends times a unitary on the middle takes time at least $\sqrt{3/2}$. For CNOT this is attained. Consequently a strictly faster exact CNOT must go beyond this class: for piecewise constant endpoint axes at least one end needs two or more genuine line changes. The theorem does not cover general continuously varying endpoint lines or repeated mixing at one end.

**Comparison.** [Yu, Theorems A–C](https://github.com/hmyuuu/OP/blob/ba78cabeff67f278ea9c21d98fe8fe7b5bda8276/problems/pc-091265-three-qubit-ising-chain-cnot-time/proof.md) gives $1.14$ generally, $1.21$ with one end unpulsed and the sharp constant for constant oriented end vectors. The latter reduction leaves one parity pair idle throughout. Here both parity pairs can evolve, and even both endpoint eigenbases can change. We exclude a speedup in this class, not by improving a decimal lower bound but by reducing the exact middle-return condition to a sharp two-trajectory problem. This is not a sharp result for all one-end controls.

## A pair comparison

Call $(A,B)$ an opposite-drive pair when it starts at $(I,I)$ and obeys
$$
\dot A=-i\pi u\cdot\sigma\, A,\qquad
\dot B=+i\pi u\cdot\sigma\, B,\qquad |u|\le1 .
$$
We use the sharp fact that reaching $(I,-I)$ or $(-I,I)$ takes at least $\sqrt{3/2}$. This is precisely the relaxed control problem in [Yu, Section 5, steps 2–3](https://github.com/hmyuuu/OP/blob/ba78cabeff67f278ea9c21d98fe8fe7b5bda8276/problems/pc-091265-three-qubit-ising-chain-cnot-time/proof.md). To recall the argument: a minimizing trajectory exists by compact convex velocities on the compact group. The maximum principle in right-translated coordinates gives costates with sum and difference proportional to $\mu,\nu$ satisfying $\dot\mu=2\pi u\times\nu$, $\dot\nu=2\pi u\times\mu$, maximizing $u\cdot\nu$. The costates cannot both vanish (free terminal time). If $\nu$ vanishes identically the drive is collinear with constant nonzero $\mu$, impossible since $B=A^{-1}$. Otherwise its norm is constant and positive by the maximizing rule, $\mu$ is constant and $u$ rotates uniformly. With $W=-i\omega\cdot\sigma$, $\omega=\pi\mu$, $S=-i\pi u(0)\cdot\sigma$, the solutions are $e^{-tW}e^{t(W\pm S)}$. At time $T$ the three exponentials $e^{TW},e^{T(W\pm S)}$ must be scalar: otherwise their common axis would make $W,S$ commute, again impossible. Thus the lengths of $\omega,\omega\pm\pi u(0)$ in units $\pi/T$ are integers $k,m,n$ with $m+n$ odd. Then $1\le |m-n|\le 2k\le m+n-1$, and
$$
T^2=(m^2+n^2)/2-k^2\ge [(m-n)^2+2(m+n)-1]/4\ge3/2.
$$

On any interval of fixed endpoint lines let $F_{ab}\in SU(2)$ be the middle propagator at endpoint eigenlabels $a,b\in\{+,-\}$, in chosen orientations. The pairs $(F_{++},F_{--})$ and $(F_{+-},F_{-+})$ are opposite-drive pairs. At each instant exactly one pair moves at unit control magnitude, the other is idle. Deleting each pair's idle times gives two durations summing to the interval length (equivalently use accumulated active time). Either pair may be reordered by negating its control.

Suppose, for example,
$$
F_{+b}=s_b F_{-b},\qquad s_b=\pm1,\qquad s_+s_-=-1 .
$$
Run the first pair, then the time-reversed, sign-negated drive of the second pair ordered as $(F_{-+},F_{+-})$. Its propagators are inverses, multiplying on the left. The resulting pair is $(s_+ I,s_- I)$, so **the interval alone** costs at least $\sqrt{3/2}$. The same holds exchanging the two labels. In particular this applies if all four matrices are signs times one common matrix and the four signs have negative product. A two-by-two sign array of positive product factors into row and column signs.

## Two switches

First assume both lines change, with end 1 changing first (exchange ends if needed). In the instantaneous endpoint eigenbases let $R_{ca}$ and $S_{db}$ be the basis overlaps at the changes on ends 1 and 3. Every entry is nonzero: a zero overlap of qubit eigenvectors would mean the same unoriented line. Denote the middle propagators of the three intervals by $F_{ab},G_{cb},H_{cd}$, respectively. A simultaneous change is included by taking $G=I$. The endpoint matrix element from $(a,b)$ to $(c,d)$ is the middle matrix
$$
R_{ca} S_{db}\ H_{cd}G_{cb}F_{ab}. \tag{1}
$$
There is no sum: each label changes basis just once. Free boundary gates can be absorbed by changing the input and output bases and the common middle factor, preserving whether the end gate is a product.

By factorization every triple product in (1) is proportional to a fixed middle unitary $L$, which we normalize to determinant one. All proportionality factors are signs since the products are in $SU(2)$. Comparing the two choices of $a$ with all other labels fixed and cancelling on the left gives $F_{+b}=s_b F_{-b}$. Comparing the two choices of $d$ and cancelling on the right gives $H_{c+}=t_c H_{c-}$. If either sign pair has negative product the interval comparison proves the bound.

Otherwise $s_b$ is independent of $b$ and $t_c$ independent of $c$. Write $F_{ab}=r_a F_{-b}$ and $H_{cd}=v_d H_{c-}$ with signs $r_a,v_d$. Now
$$
H_{c-}G_{cb}F_{-b}=e_{cb}L,\qquad e_{cb}=\pm1 .
$$
The product of the four $e_{cb}$ must be negative. Otherwise $e_{cb}=x_c y_b$ and the end matrix in (1) factors as $(x_cR_{ca}r_a)(v_dS_{db}y_b)$, contrary to entanglement.

**Remove the basis changes**: keep the three durations, signs and middle drives, using the same fixed oriented axes at the two ends throughout, identifying $c=a$ and $d=b$. The resulting conditional middle matrices are $H_{ab}G_{ab}F_{ab}=v_b r_a e_{ab}L$. Their signs have negative product. The interval comparison on the whole duration proves the claim. This replacement need not implement the original gate; only the opposite-drive endpoint signs matter.

## Fewer switches and attainment

For only one change on end 1, the nonzero blocks are $R_{ca}G_{cb}F_{ab}$ with $b$ unchanged. The same cancellation gives $F_{+b}=s_b F_{-b}$ and $G_{+b}=t_b G_{-b}$. If either sign ratio varies with $b$ the corresponding interval suffices. Otherwise $G_{cb}F_{ab}=v_c r_a e_b L$, making the end gate a product. The other order follows by symmetry. With no changes the four matrices must be signs times $L$ with negative sign product or the gate is local, giving the same bound.

For attainment, the [known pulse](https://arxiv.org/abs/1009.5968) in the proposal's convention adds $\frac\pi2(-Z_2+\sqrt{5/3}X_2)$ to the dimensionless drift. At $T=\sqrt{3/2}$ the middle rotation exponents have magnitudes $\pi,\pi,2\pi$ for endpoint sums $2,0,-2$, respectively. This is $-CZ_{13}\otimes I_2$ in endpoint-first ordering; free Hadamards on end 3 give the required CNOT up to phase.
