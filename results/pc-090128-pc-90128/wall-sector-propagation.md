# A particle-sector obstruction to pinning in the XY ladder

Use \(K=2H\) and the wall \(D\) of
[PC-90128](https://github.com/OpenRSI-Foundation/physics-commons/issues/1715).
In the neutral sector there are equally many up spins on \(x\ge1\)
and holes (down spins) on \(x\le0\). Let \(P_j\) project onto exactly
\(j\) of each, and \(P_{\le N}=\sum_{j=0}^N P_j\). No restriction
on their distances from the wall is implicit. In particular
\(P_0=|D\rangle\langle D|\).

**Result.** Set
\[
 L_N=(N+3)2^{N+1},\qquad
 B_N(E)=100(N+3)+2|E|,\qquad c_N(E)=B_N(E)^{-L_N}.
\]
For every \(N\ge0\), real \(E\), and \(\phi=P_{\le N}\phi\),
\[
                   \|(K-E)\phi\|\ge c_N(E)\|\phi\|.             \tag{1}
\]
This holds on the infinite ladder and on every open ladder of half
length \(L\ge L_N\). The residual is taken **without** projecting the
output. In particular the estimate is uniform in spatial extent.

For every neutral \(\psi\) in the operator domain, on the infinite
ladder or for \(L\ge L_{N+1}\), it follows that
\[
 \|(K-E)\psi\|+2(\|P_{N+1}\psi\|+\|P_{N+2}\psi\|)
       \ \ge\ c_{N+1}(E)\|P_{\le N+1}\psi\|.                   \tag{2}
\]
Thus an infinite eigenvector with wall overlap has nonzero weight in
**every pair of consecutive positive particle sectors**. More precisely
if \(w>0\), its normalized zero projection \(\psi\) must satisfy
\[
       \|P_{N+1}\psi\|^2+\|P_{N+2}\psi\|^2\ge w c_{N+1}(0)^2/8 .
\]
For a neutral trial vector of Schmidt rank at most \(d\ge1\) across
the single central cut,
\[
               \|K\psi\|\ge c_{2d-1}(0)|\langle D,\psi\rangle|
                 \qquad (L\ge L_{2d-1}\text{ or infinite}).      \tag{3}
\]
An exact wall-visible neutral eigenvector on finite ladders must
therefore have central rank at least
\((1/2-o(1))\log_2 L\) as \(L\to\infty\), regardless of the size of
its nonzero overlap. Fixed central rank cannot certify a positive atom
by a vanishing-residual sequence in this sector, even with unlimited
rank on every other cut.

### Comparison

[Issue 2039](https://github.com/OpenRSI-Foundation/physics-commons/issues/2039)
identifies the wall atom in the thermodynamic representation.
[Issue 5185](https://github.com/OpenRSI-Foundation/physics-commons/issues/5185)
controls spatial shells, and [issue 5579, §§1–4](https://github.com/fykuang02/PC-90128/blob/v1/README.md)
uses the local lowering commutator to give a square-root factorial
obstruction in spatial norm, exponential under a conditional dilution
assumption. Spatial lower tails alone do not require arbitrarily many
simultaneous defects: even a single particle-hole pair can have
arbitrarily long spatial tails. Here we propagate a vacancy estimate
**conditional on a remote particle count**, trading one particle for
an enlarged distance threshold. Neither dilution nor decay is assumed.
This addresses a limitation of bounded-complexity variational tests
such as those motivated by [Kos and Nielsen, Table I and Appendix G](https://arxiv.org/abs/2612.19000);
it does not extrapolate their data or assume their trial states obey
any extra symmetry. The sign of \(w\) with unbounded sector support
and rank remains open.

### Proof

Use the Hilbert space on all finite changes of \(D\), also allowing
nonneutral sectors for the lowering maps. The finite-vector core is
essentially self-adjoint for the symmetric exchange matrix: after
\(j\) exchanges from any basis state the number of changed sites is
at most its initial count plus \(2j\); the sum of absolute amplitudes
of active exchanges is at most five per changed site plus two for
the wall. Iterating the resulting column bounds gives analytic
vectors by a factorial estimate, so Nelson's theorem applies. The
same estimate at \(D\) and stabilization of moments give the limiting
spectral measure as in the question; in particular the normalized
zero projection when it exists is neutral and has overlap \(\sqrt w\).
Finite ladders use the identical argument below with absent bonds
omitted.

Write \(b_{j,y}=S^-_{j,y}\), \(n_{j,y}=b_{j,y}^*b_{j,y}\).
For \(r\ge1\) let \(Q_{k,r}\) project onto at least \(k\) up spins
at rungs \(x\ge r\), including both legs, with \(Q_{0,r}=I\). These
are diagonal projections on the whole space. The one-step inclusion
\[
             Q_{k,r+1}K=Q_{k,r+1}KQ_{k,r}                       \tag{4}
\]
is meant on the core: an exchange cannot create \(k\) particles at
or beyond \(r+1\) without at least \(k\) at or beyond \(r\).
It also holds on bounded defect sectors by continuity. Indeed on
inputs with at most \(2N+1\) changed sites the image has at most
\(2N+3\) changes, so the row and column sums of absolute entries of
this restricted matrix are at most \(5(2N+3)+2\). Its norm is at most
\(20(N+2)\) by the Schur test. All such inputs are in the domain
by core approximation and closedness.

Fix \(\phi=P_{\le N}\phi\) and let \(e=(K-E)\phi,\ \delta=\|e\|\).
For \(j<r\) put
\[
 F_k(j,r)=\max_{y=0,1}\|Q_{k,r} b_{j,y}\phi\|.
\]
At each interior rung the exact identity
\[
 b_{j-1,y}\phi+b_{j+1,y}\phi+3b_{j,1-y}\phi
 =(2n_{j,y}-1)\big((K-E)b_{j,y}\phi-b_{j,y}e\big)
\]
follows from the incident exchanges, as in issue 5579 §2. The
involution commutes with the count projections. Applying \(Q_{k,r+1}\),
using (4), the restricted norm estimate and nesting, gives for \(j+1<r\)
\[
 F_k(j-1,r+1)\le [20(N+2)+|E|+3] F_k(j,r)
                        +F_k(j+1,r)+\delta .                    \tag{5}
\]
In particular the maximum of the new adjacent pair and \(\delta\)
is at most \(B_N(E)\) times the old maximum; the other member
\(F_k(j,r+1)\) can only decrease.

Suppose \(\|Q_{k+1,R}\phi\|\le a\) for \(R\ge1\). Start at
\(j=R,\ r=R+2\). Both \(F_k(R,R+2)\) and \(F_k(R+1,R+2)\)
are at most \(a\): the lowered site itself was an additional up
spin at or beyond \(R\), separate from the \(k\) remote ones.
Apply (5) successively, lowering \(j\) and raising \(r\) each time,
until \(j=-N\), i.e. for \(R+N\) steps. For
\(R'=2R+N+2\) we obtain
\[
 F_k(i,R')\le B_N(E)^{R+N}\max(a,\delta),\qquad -N\le i\le0 .
\]
Indeed each such rung was passed during the iteration, and increasing
its count threshold in space only decreases the norm. On these
\(N+1\) left rungs at least \(N+2\) sites are up, since at most \(N\)
holes are available. Summing the squared norms over the two legs
and these rungs thus gives
\[
 (N+2)\|Q_{k,R'}\phi\|^2
 \le 2(N+1) B_N(E)^{2(R+N)}\max(a,\delta)^2 .
\]
The count is unaffected by lowering to its left. This proves the
one-sector descent
\[
 \|Q_{k,R'}\phi\|\le B_N(E)^{R+N+1}
              \max(\|Q_{k+1,R}\phi\|,\delta).                  \tag{6}
\]

Begin with \(Q_{N+1,1}\phi=0\). Iterate (6) for \(k=N,\ldots,0\),
updating \(R\) to \(R'\) each time. Since \(R'+N+2=2(R+N+2)\),
the final threshold is \(L_N-N-2\). All intermediate sites needed
are present for \(L\ge L_N\), and every application of the commutator
is at an interior rung. The accumulated exponent is at most \(L_N\)
since \(R+N+1<R'-R\). The final projection is the identity, proving
(1).

Only the two unit exchanges across the middle change the right count,
by one, and their sum has norm at most two. Consequently
\[
 (K-E)P_{\le N}\psi=P_{\le N}(K-E)\psi+[K,P_{\le N}]\psi,
 \qquad
 \|[K,P_{\le N}]\psi\|\le2(\|P_N\psi\|+\|P_{N+1}\psi\|).
\]
To avoid the \(P_N\) term when testing an empty pair, one can instead
use the full residual of the truncation through \(N+1\):
the commutator now sees only \(P_{N+1},P_{N+2}\). Applying (1)
at that cutoff proves (2).
These commutators extend from the core by boundedness. Finally the
neutral Schmidt matrix is block diagonal in the shared number of
holes and particles. Each nonzero number block consumes at least
one rank. With nonzero wall overlap one rank is spent at zero, so
one of \((1,2),\ldots,(2d-1,2d)\) must be empty. Apply (2) at
that pair and use monotonicity of \(c_N(E)\) to obtain (3) and its
analogue at \(E\). Thus a wall-visible eigenvector requires
\(L<(2d+2)2^{2d}\), giving the asserted asymptotic rank bound.
This argument does not bound the rank of a nonneutral superposition
by that of its neutral projection or conversely.
