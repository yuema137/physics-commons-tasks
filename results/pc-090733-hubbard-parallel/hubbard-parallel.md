# An exponential floor for canonical Hubbard pair correlations

Use exactly the Hamiltonian, even square tori and separate populations
\(N_\uparrow=N_\downarrow=V/4\) of
[PC-90733](https://github.com/OpenRSI-Foundation/physics-commons/issues/5722).
Write \(r\ge1\) for graph distance between \(x,y\).

**Theorem.** For \(U>0,\ \beta_*>0\) there is \(C=C(U,\beta_*)<\infty\)
such that for every finite \(\beta\ge\beta_*\) and \(V\ge8(r+1)\),
\[
 \Gamma_{L,\beta,U}(y-x)\ \ge\ \exp[-C(1+\beta)r].                  \tag{1}
\]
Consequently the even-volume lower limit at every nonzero fixed
displacement \(z\) is at least \(\exp[-C(1+\beta)\|z\|_1]\).
In particular at any fixed positive temperature the negative log of
this lower limit divided by distance has finite limsup, uniformly in
direction.

[The earlier pointwise bound](https://github.com/fykuang02/open-problem/blob/cfe82d7e72035e653ec7e8dd84896043d942925e/problems/PC-90733/README.md)
is \(\exp[-C r\log(2+r)]\), uniform even to zero temperature.
It does not exclude superexponential decay at fixed temperature.
We use its marked-jump method but replace sequential swaps by two
layers of hops. A single Taylor coefficient extracts the resulting
parallel word despite time ordering. We pay a temperature-dependent
cost for an occupation pattern; (1) does not improve the ground-state
result or imply the nonsummable power in the question.

## A canonical local pattern

For any set of \(s\le V/8\) sites and any fully specified occupation
pattern of both spins on it, let \(P\) be its projection. Then
\[
                    \langle P\rangle\ge e^{-c_U(1+\beta)s}.        \tag{2}
\]
Indeed, delete all Hamiltonian terms touching the set, leaving \(H_o\)
on \(M=V-s\) exterior sites. The deleted norm is at most \(c_U s\).
Order orbitals with the set first, so exterior even operators act on
the exterior factor. Let \(Z_o(u,v)\) be the exterior partition
functions. All populations needed are in \([V/4-s,V/4]\) for each
spin. Within this rectangle adjacent partition functions have ratios
in both directions at most \(\exp[c_U(1+\beta)]\).

To verify this, fix one population \(u\), suppress the other, and
use the positive weights
\(e^{-\beta E_i}|\langle j|c^\dagger_\ell|i\rangle|^2\)
over exterior eigenstates \(i,j\) at \(u,u+1\) and all exterior sites
\(\ell\) for the chosen spin. Their sum is \((M-u)Z_o(u)\);
inserting \(e^{-\beta(E_j-E_i)}\) gives \((u+1)Z_o(u+1)\).
The weighted mean energy difference is bounded above by
\(c_U M/(M-u)\) by summing
\(\langle i|c_\ell[H_o,c^\dagger_\ell]|i\rangle\), since the
commutator norms are locally bounded. Jensen gives the lower ratio;
annihilation in reverse gives the other, with denominator \(u+1\).
Both denominators are at least \(V/8\).

In the full canonical trace the denominator is at most
\(e^{\beta c_U s}\) times the sum of the exterior partition functions
over \(4^s\) patterns, by eigenvalue perturbation. The numerator is
at least \(e^{-\beta c_U s}\) times the one for the prescribed pattern
by scalar Jensen on each product of that pattern with an exterior
eigenvector. At most \(2s\) population steps compare any two terms,
proving (2).

## Marking in parallel

In the two real fixed-number factors let \(A=c_x^\dagger c_y\),
\(B=A\otimes I\), and \(F^2=\langle A\otimes A\rangle=\Gamma/2\).
The signs follow by moving the up annihilator past two down fields;
reality equates the adjoint expectation. With \(T\) the spin-summed
hopping with positive coefficients, up to a constant
\[
 H=-T-\lambda\sum_{i,p}J_{i,p},\qquad
 \lambda=U/2,\quad J_{i,p}=p_i\otimes p_i,\quad p_i=n_i,\ 1-n_i .
\]
As in Section 2 of the earlier bound, expand in ordered jumps \(J\)
with measure \(d\mu\) given by ordered Lebesgue times, summation over
labels and factor \(\lambda\) per jump. Each term is \(K\otimes K\)
for identical real one-spin free propagator/projection products. Thus
\(Z=\int(\operatorname{Tr}K)^2d\mu\) and
\(ZF^2=\int(\operatorname{Tr}AK)^2d\mu\), in particular \(F\ge0\)
denotes the nonnegative square root.

Place \(B\) at the cut and prescribe \(l\) jump labels, each with
a time interval of length \(h\) inside the thermal circle. Intervals
may coincide **for different labels**: only the label-time cells
must be disjoint up to null sets. For the normalized Gibbs expectation
\(W(t)\) of the time-ordered insertions with \(B\),
\[
 \left|h^{-l}\int f(t) W(t)\,dt\right|
                 \le F(1+1/(\lambda h))^{l/2},\qquad |f|\le1 .     \tag{3}
\]
Indeed marking existing jumps gives the integral with multiplier
summed over choices of one jump per cell and divided by
\((\lambda h)^l\). This sum before division is bounded by the product
of cell counts. Cauchy-Schwarz against \(\operatorname{Tr}AK\) leaves
the second moment of the product under \((\operatorname{Tr}K)^2d\mu/Z\).
Expanding each squared count into its second and first falling
factorials marks distinct jumps. Each normalized trace of their
ordered projections is bounded by one by Schatten Holder on the heat
factors. Thus the moment is at most \(((\lambda h)^2+\lambda h)^l\).
No ordering within a common interval is imposed.

## A constant-layer continuation estimate

Consider a word with \(B\) and \(l\le K_0\) other factors \(J\) or
\([H,J]\), grouped on either side of \(B\) into at most a fixed
number of ordered layers. Each layer is homogeneous (all derivatives
or all plain), with sites on a shortest path, separated within that
layer by graph distance at least four. For any fixed \(b>0\) its
expectation has modulus at most
\[
          F e^{C_b(1+\beta)K_0}+e^{-b(1+\beta)K_0}.                \tag{4}
\]
Here \(K_0\ge1\) is integral; constants can depend also on \(U,\beta_*\)
and the layer bound.

Assign layers disjoint intervals of equal fixed length \(\ell>0\)
in \([-1,1]\) in decreasing order from left to right, positive
before \(B\) and negative after it in the word. Give each factor
an independent uniform coordinate \(u_i\) in its layer interval.
Use the time \(t_i=z u_i\) for positive \(z<\beta_*/4\), interpreting
negative times cyclically. Average \(W(zu)\) multiplied by the product
over derivative slots of the signs of \(u_i\) minus their interval
midpoints (that is, \(+1\) on the upper half and \(-1\) on the lower).
Call the result \(f(z)\). By (3),
\[
                   |f(z)|\le F(1+1/(\lambda z\ell))^{l/2}.
\]

For each \(u\), order by the \(u_i\) and expand the Heisenberg
operators \(e^{zu_i H}J_i e^{-zu_i H}\) in that order. This represents
the ordered trace by cyclicity, including for negative times.
The coefficient operators at order \(m\) without \(u_i^m\) have
norm at most \(R^{-m}\) for some fixed \(R>0\), and support in the
radius-\(m\) ball about the site. Indeed a nonzero nested commutator
adds at most one site per step, and the sum of term norms meeting
the current support at step \(j\) is at most \(C_U j\); cancel \(m!\).
Even operators with disjoint supports commute.

If there are \(D\) derivative slots, **the coefficient of \(z^D\) is
exactly \((\ell/4)^D\) times the desired expectation**. To see why
sorting does not spoil extraction, consider any multi-index of total
order \(D\). Each derivative slot of order zero must be within distance
\(m\) of another slot of order \(m>0\) in its own layer; otherwise
its projection commutes past all slots in that layer, and averaging
its sign kills the term. Order one covers none. An order \(m\ge2\)
slot in a derivative layer covers at most \(2\lfloor m/4\rfloor<m-1\)
other sites there, since every subpath is shortest. But the number of
missing derivatives equals the sum of excess orders \(m-1\) on
positive-order derivative slots plus all orders on plain slots.
Thus no missing derivative is possible in a surviving term. All
orders are now prescribed, the factors within each layer commute,
and the signed first moment is \(\ell/4\).

For details of the cost, truncate at degree \(M_0\ge K_0\) on
\([\rho/2,\rho]\), \(0<\rho<\min(1,\beta_*/4,R/4)\). Counting
multi-indices bounds the remainder by
\(2^{K_0+1}(2\rho/R)^{M_0+1}\). The degree-\(D\) coefficient of
any polynomial of degree at most \(M_0\) is bounded by its supremum
there times \(C_0^{M_0}\rho^{-D}\), with absolute \(C_0\): expand
in Chebyshev polynomials at \(4z/\rho-3\), whose expansion coefficients
are bounded by twice the supremum, and use the three-term recurrence
for the coefficient sums in \(z/\rho\). Choose \(\rho\) fixed so
\(2C_0\rho/R<1/2\), then \(M_0=\lceil C'(1+\beta)K_0\rceil\)
with \(C'\) large enough to absorb the remainder even after division
by \((\ell/4)^D\). This proves (4), with the empty case following
directly by Cauchy-Schwarz.

## Closing the transfer

Take a shortest path \(0,\ldots,r\) (indices here label its successive
vertices, from \(x\) to \(y\)). Project by \(P\) onto double occupancy
at \(r\) and all odd internal indices, and emptiness elsewhere on
the path. These projections are single jumps. Write \(T_i\) for
the spin-summed hopping on edge \((i,i+1)\), and \(T_{\rm odd}\),
\(T_{\rm even}\) for the **products** over the corresponding left
indices. Then
\[
                P T_{\rm even} T_{\rm odd} B P=\pm P .             \tag{5}
\]
Indeed \(B\) sends an up particle from \(r\) to zero. To restore
both spin populations at every path site, each cut of the path
requires one forward up hop and zero down hops. There is just one
term per edge, so these choices are forced. They are feasible:
odd internal sites send first, then even sites, including zero.
This also works for \(r=1\). The sign is independent of the exterior
by ordering path orbitals first, since the word is even and acts
only on the path.

With \(N_i=1+J_{i,n}-J_{i,1-n}\) the total site occupation,
\(T_i=\pm[N_i,[H,N_{i+1}]]\) by the hopping commutator. Expand (5):
each edge contributes two slots, one plain and one derivative, with
bounded absolute coefficient sum. Within each matching, first split
edges by left index modulo four, keeping each edge's two slots
together when splitting. Within each residue group the different
edges' slots commute across edges (the derivative has radius one),
so gather the first slots and then the second slots into two layers.
Split each exterior \(P\) by index modulo four as well. This yields
a bounded number of layers as in (4), \(K_0=4r+2\), and total
absolute coefficient sum at most \(C_1^r\).

By (2) the modulus in (5) after Gibbs averaging is at least
\(e^{-c_U(1+\beta)(r+1)}\). Choose \(b\) in (4) so that even after
multiplication by \(C_1^r\) the additive error is below half this
bound. The remaining term forces \(F\ge e^{-C(1+\beta)r}\).
Squaring and adjusting the constant proves (1).
