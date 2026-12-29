# Extensive low-energy entropy for the spherical bosonic Gaffnian

**Partial result.** Use exactly the flux \(F=3N/2-3\) and unit projector weights of [PC-90559](https://github.com/OpenRSI-Foundation/physics-commons/issues/4119). For even \(N\ge8\) and even \(2\le j\le N/4\), put \(l=(N-j)/2\). Counting with multiplicity,
\[
 \#\{0<E\le Cj\}\ \ge\ \tfrac12 {l+3j\choose 3j}-1,\qquad C=300000.
 \tag{1}
\]
In particular, for any fixed sufficiently small \(\epsilon>0\),
\[
 \liminf_{N\to\infty,\ N\ {\rm even}}\frac1N
 \log\#\{0<E\le\epsilon N\}
 \ \ge\ \frac{3\epsilon}{C}\log\frac{C-\epsilon}{6\epsilon}.
 \tag{2}
\]
Take the largest even \(j\le\epsilon N/C\) and use \({l+3j\choose3j}\ge(l/(3j))^{3j}\). Thus there is positive entropy density below **every** positive energy density by monotonicity. Even the partition sum excluding the ground state has strictly positive lower exponential rate per particle at each fixed finite inverse temperature \(\beta>0\): subtract \(\beta\epsilon\) from (2) and take \(\epsilon\) sufficiently small.

[The single insertion bound](https://github.com/OpenRSI-Foundation/physics-commons/issues/4799) gives \(F\) positive directions below 2133; [the matched quasihole result](https://github.com/OpenRSI-Foundation/physics-commons/issues/5418) gives \(m{m+3\choose3}\) states including zero below a constant, \(m=N/2-1\). Neither gives positive entropy density. The related [four-body construction](https://github.com/OpenRSI-Foundation/physics-commons/issues/5417) costs order \(j^4\), insufficient at positive insertion density. Here the key is a **linear** energy budget uniform up to extensive \(j\). We give up control of the entire insertion span and instead bound both mean energy and largest eigenvalue of a trial density matrix. This result does not imply decay of the smallest positive eigenvalue.

## Initial space

Keep the same one-particle space of dimension \(d=F+1\) throughout. As in the [matched-pair construction](https://github.com/QingyunQian/OpenProblemHunter/blob/4f706935d4d16b7b6d081d62b1ac472f013bbe84/problems/PC-090559-advance/proof.md), symmetrize over \(2l\) variables the polynomials
\[
 \Delta(X)^2\Delta(Y)^2\prod_{a\ne b}(X_a-Y_b)\,S(X)T(Y),
\]
where both groups have size \(l\) and the symmetric factors have individual degrees at most \(3j/2\). The budget is \(3(l-1)+3j/2=F\). Any triple has vanishing order at least three: a repeated group supplies a squared difference and at least one cross factor survives in a mixed triple. This kills both forbidden rows by the triple-jet criterion of [the earlier variational proof](https://github.com/OpenRSI-Foundation/physics-commons/issues/4799). On \(l\) distinct doubled points only matched assignments remain, giving a common nonzero factor times \(S(x)T(x)\). All products of up to \(3j\) elementary symmetric functions occur by splitting the factors between \(S,T\). Algebraic independence gives \(D={l+3j\choose3j}\) independent lifts. Start with the normalized projector onto their span.

For clarity, the final kernel has dimension one: any zero mode vanishes to third order at triples by the same criterion. On setting two variables equal to \(x\), one can factor out \(\prod_{i=3}^N(x-z_i)^3\), exhausting the degree \(2F\) in \(x\). The residual zero mode has flux \(F-3\) on \(N-2\) particles. This restriction is injective since a symmetric polynomial vanishing on every pair is divisible by the squared Vandermonde, exceeding the degree budget. Induct down to two particles at flux zero; existence follows from the construction at \(j=0\).

## Particle addition and energy

Let \(O_p(Q)\) sum a symmetric \(p\)-particle operator over unordered subsets, extending \(Q\) by zero off the symmetric tensor space. Write \(P\) for the forbidden triple projector and \(Q\) for the sum of pair spin \(F,F-2\) projectors. The unnormalized one-slot partial traces satisfy
\[
 {\rm Tr}_1 P\le4Q,\qquad {\rm Tr}_1 Q\le4I.
\]
Indeed coupling to spin \(F/2\) requires pair spin at least \(F-2\), with only the two stated symmetric possibilities. Rotation invariance makes each block scalar. The total trace \(6F-2\) divided by the smaller dimension \(2F-3\) is at most four for \(F\ge 9\); the second bound uses \((4F-2)/d\).

Initially \(q=\langle O_2(Q)\rangle\le1944 F\). Here are details of the local estimate used in [the two-row argument](https://github.com/OpenRSI-Foundation/physics-commons/issues/5418). In any rotated magnetic basis, annihilation in orbital \(i=0,1,2\) from the top has norm at most \(3\sqrt2\) on zero modes and preserves the zero-mode condition, since annihilators commute with the forbidden cubic annihilators. Indeed a coherent orbital has occupation at most two there. Fourier extraction from coherent orbitals at polar parameter \(p=\sin^2(\theta/2)=i/F\) costs at most three: the squared coefficient \({F\choose i}p^i(1-p)^{F-i}\) exceeds \(1/9\) (use \((1-i/F)^{F-i}\ge e^{-i}\), treating \(i=0\) directly). Each normalized highest pair tensor has at most three ordered components in these orbitals. Its quadratic annihilator therefore has squared norm at most \(3(3\sqrt2)^4\) on zero modes by Cauchy-Schwarz. Rotational averaging each highest tensor projector gives the row projector divided by its dimension. Multiplying by the total dimension \(4F-2\) and dividing by \(2!\) gives the claimed bound.

From \(n\) to \(n+1\) particles use the trace-preserving map
\[
 \rho'=\frac{\sum_{i=1}^d a_i^\dagger\rho a_i}{n+d}.
\]
It maps the identity to \((n+1)I/(n+d)\), so \(\|\rho'\|_\infty\le\|\rho\|_\infty\le1/D\) throughout. Its adjoint on subset sums is given by
\[
 \sum_i a_i O_p(Q_p)a_i^\dagger
 =(n+d+p) O_p(Q_p)+p O_{p-1}({\rm Tr}_1 Q_p)
\]
on the \(n\)-particle sector. In normal order \(O_p\) has coefficient \(1/p!\) with ordered tensor indices. Moving the left annihilator through the creators gives the direct \(n+d\) term and \(p\) contractions. Moving the right creator back through the annihilators in these contractions gives \(pO_p\) and \(p^2/p!\) times the traced normal product, as stated.

Consequently for \(h=\langle O_3(P)\rangle\), starting at \(h=0\),
\[
 q'\le(1+2/d)q+8,\qquad h'\le(1+3/d)h+12q/d ,
\]
using \(n\le N\le d\). Throughout \(j\le d/4\) additions we have \(q\le e^{1/2}(1944F+8j)\le4000d\), hence \(h\le e^{3/4}48000j\le Cj/2\). The final density matrix puts at least half its mass at energy at most \(Cj\), and each eigenvector carries at most \(1/D\). Removing the unique ground state proves (1). The argument needs neither orthogonality of inserted orbitals after symmetrization nor a gap assumption.
