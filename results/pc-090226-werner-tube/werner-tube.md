# A dimension-independent exclusion radius for pure witnesses of mixed Werner nonadditivity

**Partial result for [the mixed Werner problem](https://github.com/OpenRSI-Foundation/physics-commons/issues/2365).** Fix any finite power $n$ and any $1/2<p<1$. Strict subadditivity at those parameters is equivalent to a strict violation by a single pure state of a sum-of-swaps entropy inequality below. We give an explicit positive radius, independent of local dimension, excluding **all** such witnesses near the entire product optimizer orbit, including perturbations opening new Schmidt directions. The quadratic coefficient there can even be chosen independently of $n$. The radius itself decreases with $n$. This is not global additivity.

[Zhang and Cui](https://github.com/OpenRSI-Foundation/physics-commons/issues/2470) prove the global inequality for $L\ge1024$, $nd^2rL\le10^{-14}$ in the notation below. [Wang](https://github.com/OpenRSI-Foundation/physics-commons/issues/6247) controls the order of the regularized deficit near $p=1$, not exact local optimality at arbitrary interior parameters. [Adesso and Fang](https://arxiv.org/abs/2612.26557) treat a qubit on one side; a component arbitrarily close to a two-level seed can have full local support. Local additivity for minimum output entropy (e.g. [Gour and Friedland](https://arxiv.org/abs/1105.6122v4)) concerns entropy on tensor products of subspaces. Here the objective includes a nonconstant linear observable on pure projectors and has continuous families of minimizers. We compute the transverse form directly.

## Criterion and constants

Use nats, and let $F_i$ swap pair $i$, $T=\sum_i F_i$. Write
$$
p=\tfrac12+r/(1+r^2),\quad 0<r<1,\quad L=\ln(1/r^2),\quad
t=\frac{Lr}{1-r^2},\quad c=\ln(1+r^2)-tr .
$$
Here $tr$ means $t$ times $r$. Let $\mathcal M$ consist of products of $(a_i b_i-r b_i a_i)/\sqrt{1+r^2}$ for orthonormal local vectors $a_i,b_i$, including phases. For unit vectors set
$$
J(\psi)=S(\psi_A)+t\langle T\rangle_\psi-nc,\qquad
u=\mathrm{dist}(\psi,\mathcal M)
$$
in Hilbert norm. The seeds have $J=0$. Define $b=L/2$, $g(z)=z\coth(z/2)$ with $g(0)=2$, and
$$
\gamma=\min\{1,L\coth b-2,\ 2g(b)-g(2b),\ tr\}>0 ,
\qquad
\delta=\left(\frac{r^2}{1+r^2}\right)^n
\exp[-4-n(|c|+t)-2n^2t/r].
$$
Positivity uses $b\coth b>1$ and strict decrease of $\coth$ on the positive axis.

**Theorem.** If $u\le\gamma\delta^2/200$, then $J(\psi)\ge\gamma u^2/2$. Moreover $E_F(\rho_{d,p}^{\otimes n})<ne(p)$ in the question's units iff some unit vector has $J<0$.

For the equivalence, a strict ensemble improvement gives a negative component by linearity of the swap term. Conversely, let $\phi$ have $J<0$. Let $\Pi_s$ be the simultaneous swap-sector projections and let $q_s,v_s$ be their probabilities in a seed $\xi$ and in $\phi$. All $q_s$ are positive product probabilities. For small $\epsilon>0$ set
$$
\xi_\epsilon=\sum_s \sqrt{\frac{q_s-\epsilon v_s}{(1-\epsilon)q_s}}\,\Pi_s\xi .
$$
This normalized curve stays in the local two-level spaces where the seed matrix has full rank. Stationarity shown below gives $J(\xi_\epsilon)=O(\epsilon^2)$. Independent $U_i\otimes U_i$ twirls of $\phi,\xi_\epsilon$ with weights $\epsilon,1-\epsilon$ reproduce the target exactly: by symmetry each sector is replaced by its normalized projector and their averaged probabilities are $q_s$. The mean $J$ is negative. Each orbit average is a finite convex combination by compactness and Carathéodory; the rotations preserve entropy. This converts even a witness with the wrong individual sector probabilities into a strict ensemble improvement.

## Smooth lower comparison

Identify vectors with coefficient matrices $X$ across the two laboratories, using Frobenius norm. By the orbit symmetry work at the seed with all $a_i=|0\rangle,b_i=|1\rangle$. On Bob's side use ordered basis $|1\rangle,-|0\rangle$ on each active plane, so the seed $X_0$ is diagonal there with entries $\sqrt{\lambda_x}$, $\lambda_x=r^{2|x|}/(1+r^2)^n$ for bit strings $x$, and zero elsewhere. On active matrix indices the physical swap acts at a matched bit by flipping both bits with a minus sign, and at a mismatched bit by identity.

For $f(s)=-s\ln s$ use the minorant $f_\delta=f$ above $\delta$ and below it use
$$
f_\delta(s)=s[-\ln\delta+(1-s/\delta)+(1-s/\delta)^2/2].
$$
The logarithm series proves the comparison on $[0,\delta]$. This is $C^2$, with $|f_\delta''|\le4/\delta$ and $f_\delta''$ Lipschitz with constant $3/\delta^2$ on the nonnegative axis. Define
$$
B(X)=\mathrm{Tr} f_\delta(XX^\dagger)+t\langle X,TX\rangle-(nc-1)\|X\|^2-1 .
$$
On the unit sphere $J\ge B$, with equality at the seed. The full real derivative of $B$ there is zero: on a matched site the local operator for the half-gradient is
$$
K=\begin{pmatrix}tr&-t\\-t&L+tr\end{pmatrix},
$$
annihilating $(1,r)^t$ with other eigenvalue $G=L\coth b$. This follows from $f'(\lambda_x)=-\ln\lambda_x-1$ and the signed bit flip. All other gradient entries vanish.

Write $Q(H)$ for the degree-two Taylor term of $B(X_0+H)$. With $\Lambda=X_0X_0^\dagger$ and $D=HX_0^\dagger+X_0H^\dagger$, the entropy part is
$$
\mathrm{Tr} f_\delta'(\Lambda)HH^\dagger+
\tfrac12\sum_{x,y} f_\delta'{}^{[1]}(\lambda_x,\lambda_y)|D_{xy}|^2 ,
$$
where inactive eigenvalues are zero and the divided difference on the diagonal is the derivative. This trace formula follows by differentiating polynomials and approximating in $C^2$.

For $\|H\|\le1$ the absolute remainder is at most $40\|H\|^3/\delta^2$, independently of dimension. Indeed along the line the Gram matrix $A=XX^\dagger$ satisfies $\|A'\|_F\le4\|H\|$ and $\|A''\|_F\le2\|H\|^2$. The third trace derivative in a matrix direction $V$ is $2\sum_{ijk} f_\delta'{}^{[2]}(\lambda_i,\lambda_j,\lambda_k)V_{ij}V_{jk}V_{ki}$ in an eigenbasis, by the same polynomial argument. Its absolute value is at most $3\|V\|_F^3/\delta^2$ by the divided difference bound and Frobenius submultiplicativity applied to entrywise moduli. The chain rule adds at most $3(4/\delta)\|A'\|_F\|A''\|_F$. For a sharper bound integrate with Taylor weight $(1-s)^2/2$ using $\|A'(s)\|_F\le2(1+s)\|H\|$: the resulting constant is below 40. These estimates apply by smoothing the scalar function across the join (extend the polynomial to the left of zero and take a vanishing mollifier, with bounds converging to those stated).

## Active indices

For diagonal perturbations the form is the sum of $K$ on the $n$ bits minus $2\|\mathrm{Re}\,\mathrm{diag}(H)\|^2$. Thus off the complex seed line the gap is at least $G-2$. On the seed line only the real radial direction has negative coefficient $-2$; phase has zero coefficient.

For off-diagonal indices group by the set of $k\ge1$ mismatched bits. Substitution of the divided difference gives the sum of $K$ on the matched bits, plus $k g(b)$ times the identity, minus the following form on each unordered pair of entries $h=H_{xy}, l=H_{yx}$:
$$
z\coth z\,(|h|^2+|l|^2)+2(z/\sinh z)\,\mathrm{Re}(hl),
\qquad z=\tfrac12\ln(\lambda_x/\lambda_y).
$$
Indeed the entropy correction before symmetrizing the logarithms is
$-(\ln\lambda_x-\ln\lambda_y)|\sqrt{\lambda_y}h+\sqrt{\lambda_x}\bar l|^2/(\lambda_x-\lambda_y)$; the common diagonal cost per mismatch is $L/2+tr+t=g(b)$. Take continuous limits at zero. The subtracted form is at most $g(|z|)(|h|^2+|l|^2)$, and $g$ increases with $|z|\le kb$. For $k\ge2$ the gap is at least $kg(b)-g(kb)\ge2g(b)-g(2b)$.

For $k=1$ the only zero directions have the matched sites in the seed and $l=\bar h$. These are simultaneous infinitesimal rotations of $a_i,b_i$ inside their plane: the two physical diagonal amplitudes vary by opposite conjugates times $(1-r)/\sqrt{1+r^2}$ before the signed column change. The conjugate-exchange involution commutes with the real matched-site operators, so the complementary gap is at least $\min(G,2b/\sinh b)$; $2b/\sinh b=2t\ge tr$.

## Inactive indices and conclusion

For an entry with just one inactive string, the entropy coefficient before subtracting the norm multiplier is $-\ln\lambda_x-1$ for the **active** string $x$. For an inactive row this uses cancellation of $f_\delta'(0)$ against the divided difference with zero; for an inactive column it follows directly. With both strings inactive it is $f_\delta'(0)=-\ln\delta+3/2$.

First fix a single site outside the active planes, with one external letter there. On all other sites the operator on the perturbation is a sum of $K$ on matched bits and positive diagonal terms at least $tr+t$ on mismatches (the cost uses the active string only). At the exceptional site the two possible placements of the external letter couple by the swap. In physical coordinates with the remaining letter fixed, the matrix, up to ordering, is
$$
\begin{pmatrix}tr&t\\t&L+tr\end{pmatrix}.
$$
Indeed the remaining letter has different bit labels in the two active bases. The kernel has ratio $-r$ and gives exactly the simultaneous rotations of one of $a_i,b_i$ into the external direction with all other sites in the seed. The gap off this kernel is at least $\min(G,tr+t)$.

Finally let $U$ denote the part with external letters at two or more sites but only one string inactive, and $V$ the part with both strings inactive. Swapping at an external site of $U$ enters $V$; other swaps give the same positive matched and mismatched operators as above. Hence the $U$ block is at least $2tr$. The $V$ block is at least $-\ln\delta+3/2-(nc-1)-nt$. The cross term has magnitude at most $2nt\|U\|\|V\|\le tr\|U\|^2+(n^2t/r)\|V\|^2$. The choice of $\delta$ thus leaves gap at least $\min(tr,1)$ on this whole block. No other blocks couple since swaps preserve the sites carrying external letters.

Choose a closest seed by compactness. The chord $H$ to the given unit vector is real-orthogonal to all orbit tangents, including phase, and its real radial component is $-u^2/2$. The preceding bounds give $Q(H)\ge\gamma(u^2-u^4/4)-u^4/2$. Subtracting the remainder proves the claimed tube inequality. Thus at each fixed power any improving ensemble needs a negative witness a definite distance away from **every** seed, even if the local dimension is allowed to grow. This does not exclude a small probability of such distant witnesses.
