# A first-layer identity and the five-step honeycomb

Partial result on [PC-90126](https://github.com/OpenRSI-Foundation/physics-commons/issues/1707), the line conjecture of [Pylyavskyy, Conjecture 1.3](https://arxiv.org/abs/2612.21013). Use three labeled colors, each edge once, on the stay/east/north honeycomb with periods $(W,0),(c,d)$, $d\ge1$, $0\le c<W$. Parallel edges remain distinct. Take the stay matching as reference.

**Theorem.** Let $(p,q)$ be primitive with $q>0$. If $W=5q$ and the lattice line meets vertical coordinate zero, elementary positivity holds at every height and twist. In particular at $W=5q$ with $3\nmid q$ it holds for every line of that direction. There is no bound on $p$.

### Layers

Give each matching on a line a nonnegative integer index increasing by one per primitive step. Let $P(x,y,z)$ be the ordered coloring enumerator, homogeneous of degree $D$ because the sum of heights is fixed. Put $s=x+y$, $t=xy$. For every $j$,
$$
 [z^j]P=\sum_k B_{j,k}s^{D-j-2k}t^k,\qquad B_{j,k}\in\mathbb Z_{\ge0}.
$$
Indeed fix the third matching of index $j$ and ignore fibers with no admissible coloring. The complement is a disjoint union of even cycles. The essential ones have the same primitive homology up to sign: an embedded essential circle on a torus is primitive, and disjoint circles have intersection zero. If this class is not parallel to the line, the two allowed heights must agree, so every admissible term is a power of $t$. Otherwise every essential cycle independently transfers one index unit between the two colors when reversed. Starting with the orientation minimizing the first index $k$, interchanging the colors gives the opposite extreme, so $m$ essential cycles give $t^k s^m$ times the number of contractible-cycle choices. This also covers $m=0$. This is the two-color switch of Pylyavskyy, Proposition 4.1.

Write the unique integral elementary expansion as
$$
 P=\sum_{b,h} A_{b,h} e_1^{D-2b-3h}e_2^b e_3^h
$$
with only nonnegative exponents and missing entries zero. Then $A_{b,0}=B_{0,b}$. Since $(e_1,e_2,e_3)=(s+z,t+sz,tz)$, comparing $[z]$ gives
$$
 A_{k-1,1}= B_{1,k}-(D-2k)B_{0,k}-(k+1)B_{0,k+1},
 \qquad 1\le k\le\lfloor(D-1)/2\rfloor.
$$
In particular, if $P(x,y,0)=Zs^D$ (including $Z=0$), **the entire first layer is nonnegative**, in every degree. For $D=5$ no higher layer exists, and
$$
 P=Z e_1^5+B_{1,1}e_1^2 e_3+B_{1,2}e_2e_3 .
$$
With $C_{ijk}=[x^iy^jz^k]P$, the pure boundary gives $C_{410}=5Z$. The last coefficient $C_{221}-2C_{311}+10Z$ and the honeycomb boundary formula are already in [Kuang and Yu, thin.md, Sections 4 and 2](https://github.com/fykuang02/PC-90126/blob/v1/thin.md). Our observation is that writing the coefficient as $C_{221}-2C_{311}+2C_{410}$ permits cancellation separately in each fiber fixing the index-one color. The terms with four, two or zero essential cycles switchable along the specified direction have respective multipliers $6-2\cdot4+2=0$, $2-2=0$, and $1$. A balanced fiber with nonparallel essential cycles has zero such switchable cycles, not necessarily zero essential cycles.

### Boundary and application

Write the vertical winding as $b$. Summing displacements shows that the north count is $db$, so in a coloring $\sum b_i=W$. When the line meets $b=0$, take index $b/q$. Thus $D=W/q=5$. More generally if the common residue is $r\in[0,q)$ then $3r\equiv W\bmod q$, proving the assertion when $3\nmid q$.

For clarity, the odd-degree pure boundary of [Kuang and Yu, thin.md, Section 2](https://github.com/fykuang02/PC-90126/blob/v1/thin.md) follows here without counting words. Fix a third matching of index zero. It uses no north edges, so in each horizontal row it takes all stays or all east edges (the row is an even cycle). Its complement consists of all north edges and one horizontal perfect matching per row. Traverse each complementary cycle along north edges from black to white, then along horizontal edges backwards. Each circuit has strictly positive vertical winding. Since the two indices sum to an odd number, they differ, so in every contributing fiber all cycles are parallel to $(p,q)$ and each has vertical winding $q$ in this orientation. Their north counts sum to $Wd$, hence there are exactly $W/q$ cycles. All orientations are allowed and the two indices sum to the number of cycles: this fiber gives precisely $s^{W/q}$. This proves the boundary condition and the theorem. The same argument proves first-layer positivity for every odd $W/q$ at zero residue.

For general odd $W/q$, the first layer means precisely exponent one of $e_3$ **before** shifting the indices. We do not claim full positivity in arbitrary odd degree.

The minimum index among all individual matchings on the line need not be zero. Subtracting that minimum $a$ divides $P$ by $e_3^a$. Because the quotient is a symmetric polynomial, uniqueness in the polynomial ring in $e_1,e_2,e_3$ ensures no negative powers survive. Reversal of orientation likewise preserves positivity by $e_i(x^{-1})=e_{3-i}(x)/e_3(x)$ with $e_0=1$ and a common shift.

### Scope and independent check

[Qian](https://github.com/OpenRSI-Foundation/physics-commons/issues/2007) gives a reduction and the horizontal width-three case; [Zhang and Cui](https://github.com/OpenRSI-Foundation/physics-commons/issues/2087) cover horizontal width six. [Kuang and Yu](https://github.com/OpenRSI-Foundation/physics-commons/issues/5078) already give the boundary and treat width five in Section 4 of thin.md. The new step is extracting the whole first layer by fixing index **one**, rather than estimating the central count. It removes the need for the width-five finite estimates and extends the result to unbounded widths at zero residue.

For example take $W=5q$, $q\ge2$, $d=2$, $c=4$, and the line $(1,0)+\mathbb Z(-1,q)$. The primitive count change is $(-q,2q,-q)$ in east, north, stay order, with maximum fraction $1/5<2/9$. The three possible horizontal widths are $W,2W/\gcd(W,4),2W/\gcd(W,6)$ (orders of the three edge differences modulo the period lattice). All exceed six for $q=2$ and for every $q\ge 5$, so changing coordinates does not reduce this family to small width. In these frames the heights are at most six, not in the large-height regime. The boundary is nonempty: take one east row and one stay row as the third matching; complementary cycles advance by $-1$ horizontally per two north steps, hence shift by $-5$ after accounting for the twist, giving five cycles of winding $(-1,q)$.

At $q=2$ independent direct enumeration gives $(C_{500},C_{410},C_{320},C_{311},C_{221})=(2,10,20,1120,2860)$, so $P=2e_1^5+1080e_1^2e_3+640e_2e_3$. To reproduce, recursively assign each black site in row order to any unused adjacent white site, subtracting four from the column on wrapping north. Retain matchings with north count divisible by four and twice the east count plus the north count equal to twenty. Their counts by index are $(2,425,790,275,30,1)$. Count ordered edge-disjoint pairs from this list; the unused edges give the unique third matching of complementary index. The proof does not depend on this computation.
