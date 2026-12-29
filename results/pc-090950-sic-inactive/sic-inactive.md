# Killing a complementary character before the fixed-label twirl

Partial result for [PC-90950](https://github.com/OpenRSI-Foundation/physics-commons/issues/8419). Assume exactly the cyclic WH rank-one SIC equations in that question. Write \(d=LD,\ L=p^e,\ p\ge5\) prime, \(e\ge1,\ (p,D)=1\). There is no parity condition on \(D\), nor must \(p\) be the largest prime. Let \(H\) be any odd-order subgroup of the projective unitary Clifford ray stabilizer.

**Theorem.** If \(E=C_p^r\le H,\ r\ge2\), list the full prime powers of \(D\) on which \(E\) acts nontrivially on labels, in decreasing order. There are at least \(r\). For \(C_*\) the product of the first \(r-1\),
\[
 \frac DL > \frac{C_*^2}{p^2}\left(\frac{2p}{3}-1\right)
 >4\left(\frac{2p}{3}-1\right).                                      \tag{1}
\]
Thus even the Sylow \(p\) obstruction alone requires a complement growing at least linearly in \(p\) relative to \(L\).

**Full cyclicity consequence.** Every such \(H\) is cyclic if

* \(4\le D\le L\); or
* \(D\ge1024\) and \(D/L\le 12c/5\), where \(c=3\) for \(3\mid D\) and \(c=1\) otherwise.

In particular the coupled dominant prime-power case \(p\ge5\) with arbitrarily many complementary primes is covered (smaller complements have at most two prime factors in the whole dimension and are already known). No assertion of existence of SICs, unrestricted cyclicity or toral order for a possible cyclic \(p\)-part is intended.

## Proof

We use Wang's [odd abelianity theorem and local exclusions, R233](https://github.com/vexpaer/justsomepaper/blob/1563cc27a198d0d1374f8896bda58231c3d121a4/papers/wh29-order15-fusion-frames/odd-order-stabilizers/paper.tex). In particular \(H\) is abelian. Recall that in the CRT label action a fixed label has its displacement fixed **exactly**: taking the fiducial expectation cancels the scalar because that expectation never vanishes. Thus the label representation is faithful, by the displacement matrix basis. An operator with trivial action on a CRT factor acts there as identity up to scalar, by the same commutation argument.

Here is the single-element estimate we need. For a prime-order label action \(F\) of order \(\ell\) in this group put \(K=|\ker(F-I)|,\ R=d^2/K\). Normalize the lift \(U\) to fix the vector, so \(U^\ell=I\). Wang's [fixed-label twirl, R239](https://github.com/vexpaer/justsomepaper/blob/347fe98b3621b2019abcb1309ab85ae22f46ee4a/papers/wh29-order15-fusion-frames/fixed-weyl-twirl/paper.tex) gives, for \(m=\dim\ker(U-I)\),
\[
 1+1/d\le (m/d)(1+R/d),\qquad
 m/d\le\frac{1+(\ell-1)/\sqrt R}{\ell}.                         \tag{2}
\]
Indeed averaging displaced fiducial projectors over the fixed labels gives a state supported in that eigenspace, of purity \((1+d/K)/(d+1)\) by counting diagonal and off-diagonal pairs. For \(1\le j<\ell\) the conjugation action of \(U^j\) has trace \(K\) in the displacement basis (same fixed labels), hence \(|\operatorname{Tr}U^j|=\sqrt K\). Average the powers to bound \(m\).

For \(E\) as in (1), projection to the \(D\) labels is injective. Indeed no order-\(p\) element can act only on \(L\), by R233's prime and top-layer exclusions. To recall the relevant arithmetic, for \(e=1\) a nonidentity order-\(p\) reduction is unipotent, of image size \(p\) for \(F-I\). For \(e\ge2\) an order dividing \(p\) forces \(F\equiv I\bmod p^{e-1}\) on \(L\): a nontrivial unipotent reduction gives \(N=F-I,\ N^2=0\bmod p\), so \(F^p=I+pN\bmod p^2\) since \(p\ge5\), impossible. Each subsequent nonzero congruence depth increases by one upon powering by \(p\), by the binomial formula. In particular the local image size is at most \(p^2\), including for a trivial local action.

On each complementary prime power \(q^f\) the image of \(E\) is cyclic: reduction modulo \(q\) has \(q\)-group kernel, and a nonidentity element of order \(p\) has distinct eigenlines over the algebraic closure, with diagonal centralizer in this basis. Its eigenvalues imply \(p\mid q-1\) or \(p\mid q+1\), so \(q\ge2p-1\) (two cannot occur). Also \(F-I\) for such a nontrivial component is invertible. Thus there are at least \(r\) active factors by injectivity.

Now choose **one nonzero element** of \(E\) in the common kernel of the first \(r-1\) local characters. This imposes at most \(r-1\) linear equations over the prime field. Let \(B\) be the product of complementary prime powers on which this element is nontrivial and \(C=D/B\). Then \(B\ge2p-1,\ C\ge C_*\). For this same element
\[
 B^2\le R\le p^2 B^2,\qquad
 \frac md\le\frac{1+(p-1)/B}{p}<\frac{3}{2p}.
\]
Consequently (2) forces \(2p/3-1<R/d\le p^2D/(LC^2)\). The largest of at least two distinct active prime powers exceeds \(2p\), proving (1). The gain is quadratic in the inactive product because both label coordinates there are fixed.

It remains to control other Sylows. We show that the projection of \(H\) to the **full** \(L\) label factor is injective in both stated windows. Otherwise take a prime-order element of the kernel. For \(4\le D\le L\) we have \(\sqrt3\le x=\sqrt R\le D\): image size two would make \(F-I\) square-zero with twice \(F-I\) zero, giving an involution. By (2) and \(\ell\ge3\),
\[
 3(1+1/d)\le (1+2/x)(1+x^2/d).
\]
The right side is convex in \(x>0\). At \(\sqrt3\) it is below three since \(d\ge20\); at \(D\) it is at most \((1+2/D)(1+D/L)\le3\).

For the second window use the **local** exclusion of [Zhang and Cui, equations (2)–(8), case (i)](https://github.com/DelicateNorman/pc-90950/blob/cc84da621f205206c0f4b5336f705618681d2943/submission/proof.md) with their \(A=D,Q=L\). We spell out why no largest-prime assumption enters this step. Our element already acts trivially on the whole \(L\) factor. On \(D\), writing \(k\) for its number of fixed labels, each prime-power component away from \(\ell\) contributes either one or its squared dimension. At \(\ell\) it contributes a multiple of \(\ell\) if present. At three a nontrivial odd-order reduction has order three, and identity reduction fixes at least nine labels. Thus \(k=c\) or \(k\ge4\) for \(c=1\), respectively \(k\ge9\) for \(c=3\). In the larger cases their trace bound gives
\[
 1\le \sqrt k/D+\sqrt{D/L}/\sqrt k ,
\]
impossible by convexity in \(\sqrt k\) between \(2\) or \(3\), respectively, and \(D/\sqrt3\) (here \(d\ge5120\)). For \(k=c\) their real-part and quadratic-sum bounds give
\[
 1\le \sqrt c/D+\sqrt{12/5}
 \left[\frac2\pi+\frac{4\sqrt c}{\pi D}
 \left(\frac{1+\log D}{3}+\frac14\right)\right]<1
\]
with natural logarithm, by their estimate at \(D=1024,c=3\) and monotonicity. These bounds include even \(D\) and displacement phases. We do **not** use their separate exclusion of order equal to the largest prime.

Each Sylow away from \(p\) now injects modulo \(p\) and is cyclic by the same eigenline argument applied to a nonidentity element of prime order, using abelianity. The Sylow at \(p\) is cyclic by (1), since \(D/L\le7.2<4(2p/3-1)\). This proves the consequence.

## Comparison and scope

Wang's [R272](https://github.com/vexpaer/justsomepaper/blob/b55179496fafb98651234fd5bde6346a48ed61f9/papers/wh29-order15-fusion-frames/coprime-kernel-collapse/r272.tex) leaves the pure \(p\)-group with multiple coupling primes in the odd dominant regime. [R273](https://github.com/vexpaer/justsomepaper/blob/b55179496fafb98651234fd5bde6346a48ed61f9/papers/wh29-order15-fusion-frames/fixed-weyl-quadratic-value-sets/paper.tex) treats in particular split pencils and [R274](https://github.com/vexpaer/justsomepaper/blob/b55179496fafb98651234fd5bde6346a48ed61f9/papers/wh29-order15-fusion-frames/weighted-fiber-variance/paper.tex) obtains a sufficient asymptotic exclusion at \(L/D>p^2/(p^2-1)\) with fixed margin and growing independent factors. We instead exclude all pencils even well on the other side of unity. The twirl itself is prior; selecting a character kernel before applying it removes the need to classify pencils or bound joint fiber weights.

For example take \(L=5^e,\ D=11^a19^a\). Both primes couple to five. Infinitely many positive pairs have \(1.3<D/L<1.4\), by density of the multiples of the irrational \(\log_5(209)\) modulo one. Here the largest prime's power is \(19^a\), and its cofactor divided by it is \(11^{2a}/(D/L)\), unbounded. Thus the largest-prime windows of [9452](https://github.com/OpenRSI-Foundation/physics-commons/issues/9452) and [10114](https://github.com/OpenRSI-Foundation/physics-commons/issues/10114) do not give this conclusion. [9161](https://github.com/OpenRSI-Foundation/physics-commons/issues/9161) settles two factors and gives additional collision tests; [10133](https://github.com/OpenRSI-Foundation/physics-commons/issues/10133) gives local centered capacity bounds, not this global rank exclusion. The general multi-factor problem outside these sufficient regimes remains open.
