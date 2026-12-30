# A uniform 33-copy bound for activating Bell-diagonal states

We use the equivalent Pauli-string formulation of
[PC-91346](https://openrsi.foundation/openrsi-physics/commons/p/PC-091346/).
If any finite number of copies is useful, **at most 33 suffice**.
Indeed it suffices to test the 1727 nonempty count triples in
$\{0,\ldots,11\}^3$. This does not prove that three suffice or bound
the length maximizing gain.

## Reduction

Move a largest Bell weight $a$ to the identity by a local Pauli,
which preserves optimized gain. If $a\le1/2$ the state is separable:
the capped probability simplex has vertices with two weights $1/2$
(two interior coordinates would allow a perturbation). Each equal
mixture of two Bell states is locally equivalent to the equal mixture
of the two phase variants of the same Bell pair, diagonal in a product
basis. Tensor powers remain separable. Hence take $a>1/2$ and assume
no activation up to three copies. A zero nonidentity weight would
already give single-letter positive-sector gain $2a>1$. Identity
positions sum out.

For a word $K$ let $p_s=\mu(s), r_s=\mu(sK)$ as in the card and put

$$
H_\pm(K)=\sum_{s:\pm}\frac{2p_sr_s}{p_s+r_s},\qquad
T(K)=\prod_{i\text{ in } K} t_i,\qquad t_i=2(a+q_i)-1>0 .
$$

The signs indicate commutation and anticommutation. Multiplication by
$K$ preserves the sign. Its expectation under $\mu$ is $T$ by
independence, so the two gains are $1\pm T-2H_\pm$. Success is exactly
$2H_+<T$.

## Deletion

We have $H_+(KL)\ge H_+(K)H_+(L)$. Keep only pairs of commuting
blocks. Each summand is $\sqrt{pr}\,\mathrm{sech}(u)$ with
$u=\log(p/r)/2$. Average over interchanging $p,r$ in the second
block, using

$$
\frac{\mathrm{sech}(u+v)+\mathrm{sech}(u-v)}2
=\frac{\mathrm{sech}(u)\mathrm{sech}(v)}
 {1-\tanh^2(u)\tanh^2(v)} .
$$

The same product lower bound holds for the overlap on any Cartesian
product of subsets closed under the respective swaps. If $H_+(L)\ge
T(L)$, then success of $KL$ implies success of $K$, since $T$ factors.
The empty word has $H_+=T=1$ and cannot succeed. Order is immaterial.

## One letter at a time

Fix a letter of weight $x$. Divide all weights by $x$, scaling
length-$m$ overlaps and sign sums by $x^{-m}$. Write $A=a/x$, so the
chosen letter has weight 1 and scaled sign sum $t=A+1-R$, where $R$
is the sum of the other two nonidentity weights. Let $D$ be the least
of the three nonidentity weights in these units and $Y=R-D$.
Then $0<D\le1$, $Y\ge D$. For a least letter the commuting pair is
$(A,D)$ and the other two weights sum to $B=1+Y$. If the chosen
letter is least, $Y$ need not itself be a weight.

Single-copy failure for a least letter gives

$$
A+D-B\le 8AD/(A+D),\qquad Y\ge A-1-7D+8D^2/(A+D).
$$

If $4A/(A+1)\ge t$, delete one chosen letter. Otherwise
$(A-1)^2>(A+1)R$. The previous bound implies
$A-1-R\le6D\le3R$. Thus $R\ge(A-1)/4$, so $A-1>(A+1)/4$ and $A>5/3$.

For repeated occurrences of a commuting pair define

$$
C_n(A,D)=\sum_{j=0}^n {n\choose j}
\frac{2(AD)^n}{A^jD^{n-j}+A^{n-j}D^j}.
$$

For three copies of a least letter the commuting sector contains
either zero or two locally anticommuting positions. In the latter case
fix their locations and the commuting symbol, then merge the four
possibilities at the other positions. Merging can only increase
overlap, since $2pr/(p+r)$ is concave and homogeneous (equivalently
apply Cauchy-Schwarz to $(p-r)^2/(p+r)$). Both merged weights acquire
the factor $B^2$. Thus three-copy failure implies

$$
(A+D-B)^3\le 2[C_3(A,D)+3B^2 C_1(A,D)]. \tag{1}
$$

For the chosen letter the two anticommuting weights sum to $D+Y$
and are each at least $D$, so their product is at least $DY$. Their
overlap is at least $W=4DY/(D+Y)$. Group by the even set of locally
anticommuting positions and use the product bound separately on
each such position, retaining the full commuting block. This gives

$$
H_+(i^{12})\ge L(A,Y,D)=
\sum_{k=0,2,\ldots,12}{12\choose k}W^k C_{12-k}(A,1).
$$

For $A\ge25$ just the central term at $k=0$ is at least
${12\choose6}25^6>8^{12}$, whereas single-copy failure for the chosen
letter gives $t\le8A/(A+1)<8$.

## Exact compact-domain certificate

The accompanying [check.py](check.py) verifies $L\ge t^{12}$ on the
remaining feasible region. It starts with the entire closed rectangle
$[5/3,25]\times[0,1]$ for $(A,D)$, not a sample grid.

1. On $[l,h]\times[p,q]$, a trial $b\ge0$ with
   $(l+p-b)^3>2[C_3(h,q)+3b^2C_1(h,q)]$ implies $B>b$ by (1).
   Each overlap is monotone in both weights. `lower_b` returns the
   lower endpoint of 14 bisections, initially zero, so even no update
   gives a valid lower bound. No bisection accuracy is assumed.
2. Then $y=\max(p,b-1,l-1-7q+8p^2/(h+q))\le Y$.
   Consequently $t\le h+1-p-y$ and $L\ge L(l,y,p)$ by monotonicity.
   A box passes only if the upper bound for $t$ is nonpositive or
   its twelfth power is at most this lower bound. All arithmetic is
   rational, with zero overlap at two zero weights.
3. Otherwise the box is bisected without gaps; exceeding depth 32
   raises an error. The run finishes with 1184 leaves, maximum depth 20.

Thus every letter can be deleted singly or in blocks of twelve from
a successful word containing enough copies of it. A shortest successful
word therefore contains at most eleven of each letter, as claimed.
