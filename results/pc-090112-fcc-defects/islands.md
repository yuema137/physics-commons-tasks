# A necessary connected defect for beating FCC at large sizes

Let $F(n)$ be the maximum number of unordered contacts in an $n$-point subset of
$\Lambda=\{p\in\mathbb Z^3:\sum p_i\text{ even}\}/\sqrt2$, and let $e(X)$ count unit distances in a finite set of real centers with all pairwise distances at least one.

**Theorem.** For every sufficiently large $n$, if $e(X)>F(n)$, $|X|=n$, then for **every** rigid image $L$ of $\Lambda$, the unit-distance graph induced on $X\setminus L$ contains a connected component of at least ten vertices. There is no restriction on the number of components or on vacancies in $L$.

In fact, writing $t=|X\setminus L|$, if all these components have at most nine vertices, then for $n$ sufficiently large and $t\ge 100$,
$$
F(n)-e(X)\ge t/3 .
$$
This is a partial result for [the eventual FCC question](https://github.com/OpenRSI-Foundation/physics-commons/issues/1241), not eventual equality without a defect hypothesis. The [Barlow theorem](https://github.com/OpenRSI-Foundation/physics-commons/issues/1353) concerns arbitrary close-packed stackings at special sizes; [the finite checker](https://github.com/OpenRSI-Foundation/physics-commons/issues/1396) treats individual inputs. Here the sizes run through all sufficiently large integers, and the points off the lattice need not be in any prescribed stacking.

## 1. An FCC increment estimate

For every fixed positive integer $k$ and all sufficiently large $m$ (depending on $k$),
$$
F(m+k)-F(m)\ \ge\ 6k-\lceil 2\sqrt{k}\rceil . \tag{1}
$$
We prove that an optimal cluster admits a fixed-size square terrace. Macroscopic convergence alone would not suffice; we also use saturation of directional boundary variation.

Take any sequence of optimal sets $S_m$ with $m\to\infty$, and $\eta=m^{-1/3}$. By [Cicalese, Kreutz and Leonardi, Theorem 2.3(i), Proposition 2.4 and Lemma 5.16](https://arxiv.org/abs/2204.12892), after translations and subsequence extraction,
$$
\eta^3\sum_{p\in S_m}\delta_{\eta p}\ \rightharpoonup\
\sqrt2\,{\bf1}_W\,dx ,
$$
where $W$ is the FCC truncated octahedron of volume $1/\sqrt2$. Translations can be absorbed into the lattice origin. Indeed maximizing contacts minimizes the directed missing-neighbor count $12m-2F(m)$.

For each of the twelve unit neighbor directions $v$, put
$$
\mu_{v,m}=\eta^2\sum_{p\in S_m,\ p+v\notin S_m}\delta_{\eta p}.
$$
By [Strachan, Theorem 5](https://arxiv.org/abs/2609.31331v1), their combined mass tends to $12\sqrt[3]2$. Extract simultaneous vague limits $\mu_v$. Testing against a smooth compactly supported $f$, cancellation over internal bonds gives
$$
\int f\,d(\mu_{v,m}-\mu_{-v,m})
=\eta^2\sum_{p\in S_m,\ p+v\in S_m}
[f(\eta(p+v))-f(\eta p)].
$$
Including missing neighbors in this last sum costs $O(\eta)$ by the mass bound. The limit is $\sqrt2\int_W\partial_v f$, hence
$\mu_v\ge\sqrt2(v\cdot\nu)_+\,d\mathcal H^2|_{\partial W}$ by positivity and the divergence theorem, with outward normal $\nu$.
Summing these lower bounds gives precisely
$$
\int_{\partial W}\sum_{i<j}(|\nu_i+\nu_j|+|\nu_i-\nu_j|)\,d\mathcal H^2
=12\,2^{2/3}|W|^{2/3}=12\sqrt[3]2
$$
by Proposition 2.4 above. Since the total limiting mass cannot exceed the limit of the masses, equality holds in every directional measure bound.

Choose a small open ball meeting the interior of the face with normal $(1,0,0)$ and no other face, with the same true for its doubled closed ball. In the small ball there are at least $c\eta^{-2}$ outgoing missing bonds of direction $v=(1,1,0)/\sqrt2$ for some $c>0$. In the doubled ball there are only $o(\eta^{-2})$ missing bonds tangent to that face, by the preceding measure limits. For any fixed lattice radius $R$, each such tangential bond is within unscaled distance $R$ of only boundedly many outgoing bond origins. Thus some outgoing bond $p,p+v$ in the small ball has no tangential missing bond origin within distance $R$ of $p$. The doubled ball contains this neighborhood for large $m$.

Within each plane of fixed first coordinate the tangent directions form a square grid with orthogonal unit generators $(0,1,\pm1)/\sqrt2$. For any fixed grid radius, by taking $R$ larger than that radius plus two, the grid disk about $p$ (in grid steps) is full and that about $p+v$ empty: a change of occupancy along a path would give a tangential missing bond in one orientation. Each site in the latter disk away from its rim has four neighbors in the lower plane, all occupied if the disks are chosen sufficiently large. This argument on every sequence excludes failure for arbitrarily large $m$.

Place $k$ new sites in the empty plane in a rectangle of sides $a=\lfloor\sqrt{k}\rfloor$ and $b=\lceil k/a\rceil$, filling successive rows of length $a$ with only the last possibly partial. The nonempty rows and columns are intervals, giving $2k-a-b$ internal contacts. Here $a+b=\lceil2\sqrt{k}\rceil$ by splitting at $a^2$ and $a(a+1)$. The four contacts below per site prove (1).

## 2. An off-lattice point has at most three lattice contacts

Scale by $\sqrt2$ and translate a contacted site to zero. Write $y$ for the off-lattice point, so $|y|^2=2$. All other contacted sites belong to the 54 nonzero even-sum integer vectors of squared length at most eight. If there are at least two others $a,b$, they are linearly independent since a line meets a sphere in at most two points. Write
$$
A=a\cdot a,\quad B=b\cdot b,\quad D=a\cdot b,\quad g=AB-D^2,\quad
h=8g-AB(A+B-2D).
$$
Solving $2a\cdot y=A$, $2b\cdot y=B$ and $|y|^2=2$ yields $h\ge0$ and
$$
2g y=x+s\sqrt h\,z,\quad
x=B(A-D)a+A(B-D)b,\quad z=a\times b,\quad s=\pm1.
$$
The following complete integer enumeration checks that no off-lattice candidate has a fourth contact. If $h$ is nonsquare then $z\ne0$ ensures a noninteger coordinate. Otherwise test divisibility and parity directly. A fourth contact $v$ would require $\ell=T\sqrt h$, tested by squaring and checking sign. The counts are incidences with unordered pairs $\{a,b\}$, not a count modulo rotations.

```python
from itertools import product, combinations
from math import isqrt
from collections import Counter

def dot(a, b):
    return sum(i*j for i, j in zip(a, b))

V = [v for v in product(range(-2, 3), repeat=3)
     if sum(v) % 2 == 0 and 0 < dot(v, v) <= 8]
assert len(V) == 54
counts = Counter()
for a, b in combinations(V, 2):
    A, B, D = dot(a, a), dot(b, b), dot(a, b)
    g = A*B - D*D
    h = 8*g - A*B*(A+B-2*D)
    if not g or h < 0:
        continue
    x = [B*(A-D)*i + A*(B-D)*j for i, j in zip(a, b)]
    z = [a[i-2]*b[i-1] - a[i-1]*b[i-2] for i in range(3)]
    for s in ((1, -1) if h else (1,)):
        r = isqrt(h)
        w = [i+s*r*j for i, j in zip(x, z)]
        if r*r == h and all(i % (2*g) == 0 for i in w) and sum(w) % (4*g) == 0:
            continue
        for v in V:
            if v == a or v == b:
                continue
            ell, T = g*dot(v, v)-dot(x, v), s*dot(z, v)
            assert ell*ell != h*T*T or ell*T < 0
        counts[tuple(sorted((A, B, A+B-2*D)))] += 1
assert counts == {(2, 2, 2): 24, (2, 6, 6): 72, (4, 6, 6): 72}
```

## 3. Replacement

Put $m=n-t$. For a component of $k\le9$ off-lattice centers the incident contacts number at most $3k+c(k)$, with $c(k)$ the unrestricted maximum. For $k=1,\ldots,9$ these upper bounds are
$$
3,\ 7,\ 12,\ 18,\ 24,\ 30,\ 36,\ 42,\ 48.
$$
Use the complete graph bound through four, impossibility of five equidistant points in three dimensions at five, and [Strachan, Theorem 1](https://arxiv.org/abs/2609.31331v1) at six through nine. Each entry is at most $6k-\lceil2\sqrt{k}\rceil$, and at most $6k-2k/3$. There is no double counting between components. In particular
$$
e(X)\le F(m)+6t-2t/3,
$$
with $F(0)=0$.

Choose $M$ so that (1) holds for every $m\ge M$ and $1\le k\le100$. For $m\ge M$, telescope (1) over the component sizes, using a fresh optimal FCC set at each step. This proves $F(n)\ge e(X)$. For $t\ge100$, alternatively write $t=100b+r$, $0\le r<100$. The total incremental loss from $6t$ is at most $20b+\lceil2\sqrt r\rceil$. For $b\ge1$ this is at most $t/3$, since $2\sqrt r-r/3\le3$ and $\lceil2\sqrt r\rceil\le2\sqrt r+1$. Thus the gap is at least $t/3$. Finally if $m<M$, then $t=n-O(1)$ and $F(n)=6n-O(n^{2/3})$ while $F(m)\le6m$, proving the same gap for all sufficiently large $n$. This finishes the proof.

More generally, along any sequence beating FCC with $t\to\infty$, the induced off-lattice graph must have at least $(3-o(1))t$ edges. Indeed (1) with any fixed block size $K$ gives $F(n)-F(m)\ge6t-(\lceil2\sqrt K\rceil/K)t-O_K(1)$ once $m$ exceeds the corresponding threshold, while bounded $m$ is handled by the leading asymptotic. Subtract at most $3t$ cross contacts and let $K\to\infty$. Neither this density condition nor the component obstruction rules out a large connected defect.
