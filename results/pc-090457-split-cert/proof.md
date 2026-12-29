# Split shadow certificates for distance-seven transversal T codes

For the [binary one-logical-qubit problem](https://github.com/OpenRSI-Foundation/physics-commons/issues/3691)
I obtain
\[
                         68\le n_{\min}\le 95 .
\]
Moreover **any length-68 solution must have \(d_X=23\)**. The lower
bound uses only parity consequences of the odd-power phase equations;
it does not require uniform exponents, double evenness, or a
nondegenerate code. This is a partial result: existence at lengths
68 through 94 is not decided.

The previous [general lower bound](https://github.com/H-Freax/physics-commons-submissions/blob/a3c11128440735366c32a40c3dab211ce12f81a0/PC-90457/submission/solution.md)
was 63, with a separate exclusion for projective length 64 and stronger
results for restricted exponents. Its support restriction and Golay
argument motivate the split below. Instead of prescribing a Golay
enumerator, we exploit **two separate half-weight characters** and the
joint weight region forced by a minimum logical support. A marked-bit
version recovers information lost on adjoining a coordinate. The
upper bound is the existing [doubled Golay construction](https://arxiv.org/abs/2307.14425),
also given in the versioned submission above; no new construction is claimed.

## Reduction to odd length with the all-ones logical

Use the question's \(C,g_0\). Modulo two, the trilinear overlap of
three vectors in \(C+\langle g_0\rangle\) is the product of their
logical bits: check generator triples, using the pair and single
conditions for repeated indices. In particular \(C\) is self-orthogonal
and orthogonal to \(g_0\); \(g_0\) has odd weight.

Delete zero stabilizer columns and cancel identical stabilizer columns
in pairs. The logical entries at zeros must be zero and those at equal
columns equal, since otherwise a weight-one or weight-two \(Z\) logical
would exist. Thus the trilinear identity survives and keeps the logical
row independent even if the stabilizer rank drops. Any new \(Z\)
logical extends by zeros, so its weight is at least seven. This reduction
need not preserve higher congruences. The remaining stabilizer columns
are distinct and nonzero.

If the reduced length is even append one zero coordinate to all rows;
otherwise append nothing. At this odd length \(n\), enlarge the stabilizer
space by \(\mathbf1+g_0\), calling the result \(E\). This preserves the
trilinear identity: with one new row the two terms cancel by the
bilinear identity, with two it follows by orthogonality, and the new
row is even. The logical coset is now \(\mathbf1+E\). Columns of \(E\)
remain distinct and nonzero, including the appended column if present.
Every odd vector in \(E^\perp\) pairs oddly with \(g_0\), so deleting
the appended bit if present gives an old \(Z\) logical. Hence
\[
  E^\perp\text{ has no weights }1,2,3,5,\qquad
  \text{no weight-seven dual word uses the appended bit}.       \tag{1}
\]
The weight-two exclusion uses distinctness. It suffices to exclude
all such odd lengths through 67, since any original length at most
67 would give one.

## Support and character inequalities

Take a minimum word in \(\mathbf1+E\) with support \(S\) of size
\(w\). It is odd and lies in \(E^\perp\), so \(w\ge7\). Its complement
indicator belongs to \(E\). On **each** of \(S,S^c\) the restriction
of \(E\) is self-orthogonal by the trilinear identity. Write \(u,v\)
for the respective weights of a stabilizer. Both are even.

On \(S\) alone the code \(D=E|_S\) has dual inheriting (1)'s forbidden
weights by zero extension. Each word of \(D\) belongs to its dual,
as does its odd complement. Thus
\[
 u\in U_w=\{0\le u\le w-7:\ u\text{ even},\ u\ne2\}.
\]
Also \(|D|\le 2^{\lfloor w/2\rfloor}\). In the full code every
stabilizer has weight at most \(n-w\) by logical minimality. Adding
the complement indicator takes \(v\) to \(n-w-v\), hence
\[
                      u\le v\le n-w-u .                         \tag{2}
\]

Define \(K_i(N,x)=[z^i](1-z)^x(1+z)^{N-x}\).
For the split enumerator every following row has nonnegative sum over
the stabilizers, for \(s,t\in\{0,1\}\):
\[
      (-1)^{s u/2+t v/2}K_i(w,u)K_j(n-w,v).                    \tag{3}
\]
Indeed half-weight modulo two is linear on each projected code since
overlap sizes are even. Expand both polynomials as sums of signs
of scalar products with test vectors of the prescribed split weights.
Each resulting sign times the prefactor is a character of \(E\),
whose sum is zero or \(|E|\). With \(s=t=0\) the sum vanishes for
\(i+j\in\{1,2,3,5\}\) by (1), so those rows may also be negated.
The same proof works without splitting on \(D\) or \(E\), using just
the first polynomial and first half-weight. On \(D\) one additional
valid row is \(2^{\lfloor w/2\rfloor}\mathbf1_{u=0}-1\) by its size bound.

## Exact exclusions

The accompanying `witnesses.json` and `check.py` give integer linear
combinations of the permitted rows **strictly negative at every allowed
point**, contradicting the nonnegative sum since the code contains zero.
Run `python3 -B -I check.py` with both files together. No LP solver is
needed. The branches are:

1. `support` for each odd \(7\le w\le21\): use \(D\) on \(U_w\).
   Hence \(w\ge23\).
2. For odd \(23\le n\le67\) set \(w_0=23\); for \(69,71,73\)
   set \(w_0=27\). `global` rules out \(w\ge w_0+2\) using only
   even total stabilizer weights from zero to \(n-w_0-2\). This branch
   is empty if \(n<w_0+2\).
3. `split` excludes \(w=w_0\) using (3) on **all** \(u\in U_w\)
   and even \(v\) satisfying (2). This proves the lower bound and
   forces \(w\in\{23,25\}\) at the three larger odd lengths.

The ordinary entries are `[i,j,s,t,sign,multiplier]`, with positive
integer multiplier. A first index of \(-1\) denotes only the size row.
Unsplit cases take second block length zero. For example the largest
combined row entry over all 114 points of `split67` is \(-99990370\).
The search used floating-point linear programming followed by integer
rounding; only the exact signs checked by polynomial recurrence matter.

## The boundary at 68

Any solution of length 68 is already reduced, by the bound just proved.
Its appended coordinate gives length 69. Mark this bit, let \(p\) indicate
membership in \(S\), and let \(c\) be the bit of a stabilizer there.
Separate it in (3): for test bit \(z\) replace the polynomial product by
\[
 (-1)^{zc} K_i(w-p,u-pc)
           K_j(69-w-1+p,v-(1-p)c).
\]
The character argument is unchanged. With no half-weight twist we may
negate at forbidden totals \(i+j+z\), **also** at total seven if
\(z=1\), by (1). The `marked` entries insert `z` after `j`. The checker
tests both bit values consistent with the block sizes. It excludes
\((w,p)=(25,0),(25,1),(23,1)\). Thus a minimum logical word has
weight 23 and avoids the marked bit. Since the new stabilizer generator
is the only generator using that bit, the zero-bit slice of the enlarged
logical coset is precisely the old logical coset with zero appended.
This proves the asserted original \(d_X=23\).
