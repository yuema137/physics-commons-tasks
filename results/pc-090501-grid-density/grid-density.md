# A three-junction obstruction for Type-I grid preparation

Partial result for [PC-90501](https://openrsi.foundation/openrsi-physics/commons/p/PC-090501/),
question 2. In the unrestricted adaptive recycling model of
[the proposal](https://github.com/OpenRSI-Foundation/physics-commons/issues/3709),
for the open square grid $G_L$,
$$
 \liminf_{L\to\infty} E^*(G_L)/L^2 \ \ge\ \frac{8038}{295}.
$$
This improves $20472/767$ by $2134/3835$. It does not determine the sharp
constant or improve the finite four-by-four estimates.

## Inputs from the cycle bound

I use [submission 4417](https://github.com/OpenRSI-Foundation/physics-commons/issues/4417),
[fixed proof, Sections 3 and 4](https://github.com/DTitovAI/physics-commons-research/blob/c2e2b5986cdcee33aaf3246b01263227efa19dbf/pc-90501-pivot/proof.md).
Here are the precise inputs. Let $N=L^2$, $b=4L-4$, and $k$ be the least
cycle rank of a trivalent (valency at most three) binary-bond tensor
network for the grid state. Equation (3) there gives
$$
 59 E^*(G_L)\ge 4556+754(N-9)+2134k\qquad(N\ge9).
$$
This is a historical-block charge, not a restriction to policies that
discard fragments: failed fusions retain the surviving parts in the
ledger even when disconnected. A successful internal fusion adds at
most one cycle. The cited expectation inequality applies before taking
the policy infimum, without a live-photon cap.

For sufficiently large $L$ the reduced network has a loopless cubic
multigraph with $V=2k-2$ junctions; each edge carries a chain of outputs.
A cut exposing $h$ bonds encloses an output set $S$ with
$\rho(S)=\operatorname{rank}_{\mathbb F_2}\Gamma_{S,S^c}\le h$ by
Schmidt rank. Chains containing any outer-rim site are dirty and carry
at most $5b$ outputs altogether. At most $R\le2b$ junctions touch a
dirty chain; call these exceptional and all others good. Write $s_v$
for the sum of incident clean chain lengths (numbers of outputs).
Each clean length is at most two, $s_v\le 3$ at good junctions and
$s_v\le6$ elsewhere. Call a good junction with $s_v=3$ full.

We use the following local facts of Section 4 there. A full junction
cannot have parallel edges to a good neighbor. The union of the outputs
incident to a full junction and a good neighbor has size at most five;
if five it is a cross (one site and its four grid neighbors). Indeed the
two-junction cut exposes four bonds, a dependent interior five-set must
be a cross, and six would permit two distinct five-site crosses sharing
four sites by shortening outward chains. Finally, by (4) there, a full
junction with all neighbors good receives at least two units of deficit
$3-s_w$ summed over its neighbors $w$.

## A cross with two additional sites

**Lemma.** If $S$ consists of an interior cross $C$ and at most two
further sites, all sites of $S$ off the rim, then $\rho(S)=|S|-1$.

Translate the center to the origin. A row dependence has support
$D\subseteq S$ whose odd neighborhood (sites with an odd number of
neighbors in $D$) lies in $S$. The center alone is a dependence, so
it suffices to rule out nonempty $D$ omitting the center, by adding
that dependence if necessary.

For each signed coordinate direction where $D$ extends strictly past
the origin, choose a site furthest in that direction and step once
further. The resulting site exists since $D$ is interior, is outside
$C\cup D$, and has just one neighbor in $D$. These witnesses are
distinct: each exceeds the bounding box in just its chosen direction.
Three directions are therefore impossible. With two directions the
two witnesses exhaust $S\setminus C$, so $D$ consists of exactly two
unit arms. For opposite arms a perpendicular step from either gives
a third odd site outside $C$; for perpendicular arms step from one
away from the direction of the other. With only one direction $D$
lies on a single open coordinate ray. Both perpendicular steps from
its furthest site give additional distinct odd sites outside $C$.
This proves the lemma.

## A load-two junction cannot have three full neighbors

Suppose a good junction $v$ with $s_v=2$ has only full neighbors.
The three neighbors are distinct by the parallel-edge exclusion.
The lengths are $(0,1,1)$ or $(0,0,2)$ up to permutation. Choose a
neighbor $u$ across a zero and another $w$ across a length $x\le1$.
The incident outputs of $u,v$ form a cross by the cited pair result.

Include all three junctions and all their incident chains up to but
excluding outside junctions. If $u,w$ are not adjacent, the cut exposes
five bonds and contains $5+3-x$ outputs. If this is eight, omit the
last output on a positive outward chain of $w$, moving the cut one
step inward without increasing its size. Such a chain exists since
$3-x>0$. This retains the cross. Either way seven interior sites
containing the cross have rank six, impossible.

If $u,w$ are adjacent, their common length $y$ is at least one since
$6-y\le5$ by the pair result. The triangle encloses $8-x-y$ outputs,
between five and seven, including the cross, with only three exposed
bonds. The lemma gives rank at least four, again impossible.

## Counting

Let $F$ be the number of full junctions, $T$ the number of good
load-two junctions, and $D=\sum_{\rm good}(3-s_v)$. At least $F-3R$
full junctions have only good neighbors. Sum the cited deficit
inequality over those junctions. Each deficit is counted at most
three times, but each of the $T$ unit deficits at most twice by the
new obstruction. Thus
$$
 2(F-3R)\le3D-T,\qquad D\ge 2(V-R-F)-T.
$$
Eliminating $T,F$ gives $D\ge V/2-2R$. Counting clean outputs twice,
$$
 2(N-5b)\le3(V-R)-D+6R\le \tfrac52 V+5R.
$$
Consequently $k\ge 1+2N/5-4b$. Inserting this into the historical-block
bound and taking the lower limit gives $(754+2134\cdot2/5)/59$ as
claimed. No change to the fusion model or assumption about optimal
policy structure is needed.
