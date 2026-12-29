# A spin-selective insertion bound and the conducting-plate test for beryllium

Partial result for [PC-90205](https://openrsi.foundation/openrsi-physics/commons/p/PC-090205/), with the point nucleus, infinite mass, two spin states and kinetic energy \(-\Delta/2\) of [the question](https://github.com/OpenRSI-Foundation/physics-commons/issues/2155).

For every integer \(Z\ge4\) we obtain the exact-Hamiltonian bound
\[
 E_Z(3)-E_Z(4)>\frac{Z(Z-3)}{64}.
 \tag{1}
\]
In particular \(I_1(4)>1/16\) hartree, enough even for the two-electron comparison by monotonicity. The argument uses neither an approximation to the three-electron ground state nor a numerical lower bound on its energy.

The point is to localize **only** the spin species to be inserted. The relevant decay threshold need not be the ordinary ionization energy: it can be much higher because the remaining electrons must then fit into a particular spin sector.

## General channel test

Write \(E(n)=E_Z(n)\), \(q=Z-n\ge1\), and \(E(u,m)\) here with two arguments for the energy with \(u\) up and \(m\) down electrons. Use the fixed-spin representation, antisymmetric separately in each species; it is unitarily equivalent to the corresponding spin-count sector of the full exterior power by antisymmetric extension with the binomial normalization. Choose a sector attaining \(E(n)\), \(u+m=n\), and a normalized ground state there (Zhislin's theorem for positive ions, as used in [Qian, §2](https://github.com/QingyunQian/OpenProblemHunter/blob/591782d9650d4c67184a6449c740fb5b679549a2/problems/PC-090205-atom-plate-ionization-bootstrap/proof.md)). For \(m>0\) set
\[
 \delta=E(u,m-1)-E(n).
\]
For any scale \(s>0\) satisfying
\[
 \delta\ge Zs/2+3s^2/2,                                             \tag{2}
\]
put \(b=2+\operatorname{arcosh}(15\sqrt m)/\sqrt3\), \(h=b+7\). Then
\[
 E(n)-E(n+1)\ge qs\left(\frac1h+\frac{12}{h^2(h+4)}\right)
 -s^2\left(\frac1{32}+\frac1{448}\right).                            \tag{3}
\]
Thus if the right side exceeds \(1/32\) at \(n=Z-1\), a first-transfer counterexample must have \(\delta<Zs/2+3s^2/2\) in that channel. This is not an assumption on the spin of the final atom. For \(m=0\) simply insert a down-spin hydrogenic \(1s\) orbital of charge \(q\), giving a step at least \(q^2/2\) by spherical averaging.

**Tail estimate.** Take one down coordinate of radius \(r\). For a bounded radial Lipschitz multiplier \(f\) vanishing on \(sr\le2\), the eigenfunction identity and the lower bound on the remaining \(u,m-1\) electrons give
\[
 \frac12\langle |f'|^2\rangle
 =\langle f\Psi,(H-E(n))f\Psi\rangle
 \ge \langle (\delta-Z/r)f^2\rangle
 \ge \frac{3s^2}{2}\langle f^2\rangle .
\]
Although the single-coordinate multiplier breaks down-spin antisymmetry, the eigen-equation holds against such tests: the antisymmetric projection commutes with the Hamiltonian. The remaining coordinates retain precisely the antisymmetry needed for the estimate; the marked electron's kinetic energy and repulsions are nonnegative.

Use \(f=\sinh(\sqrt3\min\{(sr-2)_+,b-2\})\). In the transition region \(|f'|^2=3s^2(1+f^2)\), elsewhere it vanishes almost everywhere. Cancelling the transition term yields
\[
 \sinh^2(\sqrt3(b-2))\Pr(sr\ge b)\le\Pr(2<sr<b).
\]
Hence \(\Pr(sr\ge b)\le1/(225m)\). Increasing \(b\) preserves this bound.

**Cut and insert.** Multiply the ground state by the product over down electrons of cutoffs equal to one up to \(sr=b\), linear to zero at \(sr=b+1\), and zero thereafter. Its squared norm after cutting is at least \(224/225\) by the union bound. The sum of expected squared partial gradients of the product is at most \(s^2/225\), since the other factors are bounded by one. The eigenfunction identity again gives a normalized energy increase at most \(s^2/448\).

Insert a down electron outside \(R=(b+1)/s\), in the spherical orbital with reduced radial function proportional to
\[
 (r-R)_+\exp[-s(r-R)/4].
\]
This is an \(H^1\) orbital (divide by \(r\) and multiply by the constant unit spherical harmonic). Antisymmetrizing in the down coordinates gives disjoint terms according to which electron lies outside, including disjoint gradients almost everywhere. Thus the normalized energy is the product energy. The up coordinates are completely unrestricted. Newton's spherical average of the repulsion at fixed old position \(x\) is \(1/\max(r,|x|)\le1/r\); the new potential energy is therefore at most \(-q\langle1/r\rangle\).

The reduced radial kinetic energy is \(s^2/32\) by integration of the squared derivative. Under the radial probability law \(T=sr=b+1+Y\), \(Y\) is gamma of shape three and scale two. Thus \(ET=h\), variance 12 and third central moment 48. Expanding \(1/T\) with exact remainder and using Cauchy–Schwarz gives
\[
 E(1/T)=1/h+h^{-2}E[(T-h)^2/T]
 \ge 1/h+h^{-2}\frac{12^2}{12h+48}.
\]
This proves (3), also with any larger \(b\) and the corresponding \(h\).

## Application to the entire three-to-four electron step

Spin reversal lets us choose \(m\le1\) for three electrons. The empty-species bound already implies (1) when \(m=0\). For \(m=1\) the residual electrons have parallel spins. Dropping repulsion and filling the first two distinct spatial hydrogenic orbitals gives
\[
 E(2,0)\ge-5Z^2/8.
\]
Conversely, using two opposite spins in the charge-\(Z\) hydrogenic ground orbital and sending the third electron to infinity gives \(E(3)\le E(2)\le-Z^2+5Z/8\). The direct integral is \(5Z/8\), obtained by averaging \(1/\max(r,t)\) against two radial densities \(4Z^3r^2e^{-2Zr}\). It follows that
\[
 \delta\ge (3Z^2-5Z)/8\ge 7Z^2/32
 =Zs/2+3s^2/2,\qquad s=Z/4.
\]
Take \(b=4\), since \(\cosh(2\sqrt3)>15\) already by summing through the sixth power. Now \(h=11\) and \(q=Z-3\ge s\). Therefore the step is at least
\[
 qs\left(\frac1{11}+\frac{12}{121\cdot15}-\frac1{32}-\frac1{448}\right)
 >qs/16 ,
\]
which proves (1). For \(Z=4,\ k=1,2\) this gives \(I_k(4)>1/16\ge k/32\). For \(k=3,4\), \(E_4(4-k)\ge-8\) and \(E_4(4)\le-16+5/2\) suffice.

## Comparison and limitation

The [original materials](https://github.com/DelicateNorman/pc-open-questions-20261216/blob/c0044078ac9431065999ba7b8808adfa92847d2b/plate/lithium.md) give lithium via a two-electron spectral bound. [Qian's accepted contribution](https://github.com/OpenRSI-Foundation/physics-commons/issues/2424) uses momentum-averaged insertion and screened removal; its Theorem 1 at \(Z=4\) gives \(1/(45\cdot4^{2/3})\) for the first step and \(5/(45\cdot4^{2/3})\) after two, below the respective plate thresholds. Its large-\(Z\) improvements do not certify these two cases. The uniform positive bound and large-removal asymptotic cited on the problem page do not give these numerical comparisons there. The new mechanism replaces the correlated core energy comparison by a one-sided **spin-restricted** residual threshold and leaves the other species uncut. It certifies both missing Be channels and gives a quadratic lower bound along the four-electron sequence. We claim no priority for spectroscopic estimates. For larger neutral atoms the residual spin sector can have low energy; (2) at a scale sufficient for (3) has not been shown generally. The all-\(Z\) plate conjecture remains open.
