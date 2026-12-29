# Choosing the helper after filtering in W-to-GHZ distillation

Partial answer to [Qingyun Qian's question](https://github.com/OpenRSI-Foundation/physics-commons/issues/2891). Write $h$ for binary entropy in bits and put

$$
e(t)=h((1-\sqrt{1-t^2})/2),\qquad
F(x)=h(x)-\tfrac12 e(2x),\qquad 0\le x\le 1/2 .
$$

**Result.** For trace-preserving LOCC with vanishing error on the entire output,

$$
R_{W\to GHZ}\ \ge\ F(x_*)>0.64685956,\qquad
x_*=\arg\max_{0\le x\le1/2} F(x).
$$

The gain over $F(1/3)=0.643271954\ldots$ comes from selecting the helper **after** a three-party local filtering race, without learning the excitation location. There is a sharp separation: even arbitrary single-copy separable preprocessing cannot improve the old yield if the helper for each input is preassigned, whereas outcome-dependent assignment attains the new optimum as a supremum. These two optimality statements concern the single-letter Smolin–Verstraete–Winter (SVW) yield with Bell fusion, defined below, not arbitrary LOCC.

**Baselines.** [SVW, Theorem 2 and Example 11](https://arxiv.org/abs/quant-ph/0505038) give $F(1/3)$ by simultaneous GHZ and Bell distillation and time sharing. The retry idea is inspired by [Fortescue and Lo](https://arxiv.org/abs/quant-ph/0607126), who target random Bell pairs. Here the click must preserve genuine tripartite entanglement and *increase* the clicking party's excitation weight. The upper bound is still $(\log_2 3)/2=0.792481\ldots$; see [Zhang and Cui's separable-channel strong converse](https://github.com/OpenRSI-Foundation/physics-commons/issues/3092) and [the correction to the marginal-bound baseline](https://github.com/OpenRSI-Foundation/physics-commons/issues/8039) using [Zhu, Chen and Hayashi](https://arxiv.org/abs/1002.2511). No matching unrestricted converse is claimed.

## 1. Trace-preserving construction

Fix $0<x<1/2$ and let $\lambda=(1-2x)/x$. In each round on a fresh or retried copy, all parties locally use the same instrument in the computational basis:

$$
K_1=\operatorname{diag}(\sqrt q,\sqrt p),\quad
K_0=\operatorname{diag}(\sqrt{1-q},\sqrt{1-p}),\quad
p=\frac{\lambda q}{1-q+\lambda q},\quad 0<q<1.
$$

They announce the outcomes. With no clicks the state is exactly W again: every term has one excitation. With a unique click, say at $A$, the squared amplitudes are proportional to $p(1-q)^2,q(1-p)(1-q),q(1-p)(1-q)$, so the normalized state is

$$
\sqrt{1-2x}|100\rangle+\sqrt x(|010\rangle+|001\rangle).
$$

The helper is $A$ in this case, and similarly under permutation. Retire multiple-click copies. Stop after at most $L$ rounds, retiring any unfinished copy. Per round the no-click probability is $w=(1-p)(1-q)^2$, and the single-click probability is $v=p(1-q)^2+2q(1-p)(1-q)$. A copy is retained with probability $P=v(1-w^L)/(1-w)$, equally divided among helpers. This can be made arbitrarily close to one with **fixed finite** parameters: $v/(1-w)\to1$ as $q\downarrow0$, then take $L$ large.

Each receiver has entropy $h(x)$ and their joint state is $(1-2x)|00\rangle\langle00|+2x|\Psi^+\rangle\langle\Psi^+|$. Its entanglement of formation is $e(2x)$ by [Wootters](https://arxiv.org/abs/quant-ph/9709029). Equivalently, in any decomposition a pure vector with squared Bell component $y$ has concurrence $y$; convexity of $e$ and the two opposite relative phases at $y=2x$ prove the assertion. SVW Theorem 2 thus gives simultaneous rates $h(x)-e(2x)$ GHZ and $e(2x)$ Bell pairs on the receiver edge, up to arbitrarily small slack.

For each of the three helper classes use exactly $\lfloor n(P/3-\delta)\rfloor$ copies, with fixed small $\delta>0$. The probability that any class is short tends to zero by binomial concentration. Conditional on any sufficient record the sorted inputs are exactly the three prescribed tensor powers. Run the three SVW protocols with equal output counts, rounding Bell counts down to even integers. Split each edge equally between its two neighboring edges, fusing two incident pairs into one GHZ by a local CNOT at the common party, measurement of the target and a communicated bit correction at the far end. Thus half the total Bell count becomes additional GHZ states.

For any rate below $F(x)$ first choose $P$ sufficiently close to one, then the stock and coding slacks sufficiently small. Trim the output to the prescribed length; on shortage prepare a fixed output of that same length. The joint trace-norm error is at most twice the shortage probability plus the sum of three full-block errors, by convexity, telescoping and contractivity. Those errors vanish by SVW's joint fidelity guarantee. There is no postselection in the resulting channel.

## 2. What is optimized

Allow pure branches of arbitrary single-copy product-Kraus preprocessing, complete on the input space. In each branch choose a helper and designate the other two as receivers $B,C$. The single-letter SVW recipe uses a pure ensemble of their marginal with average entropy $E$, crediting

$$
G=\min(S_B,S_C)-E\quad\text{GHZ},\qquad E\quad\text{Bell}.
$$

One can pool different letters with the same helper before taking the minimum, summing receiver entropies and using product ensembles. Allow arbitrary time sharing, discards, and Bell fusion (two incident pairs per GHZ). The score is the asymptotic yield certified by these resource rules; this is not an upper bound on what a different decoder or a joint nonproduct ensemble could do. Even ignoring edge imbalance and replacing the minimum by the average gives at most the sum of the per-letter scores

$$
f=\tfrac12(S_B+S_C-E_F(\rho_{BC})).
$$

We bound the expected score per original input. The bounds also apply with classical adaptation between separately processed inputs by conditioning on the past; the preassigned case fixes each helper before that input is processed, allowing different helpers on different inputs. Attainment uses actual LOCC, with balanced edges. In particular the upper arguments do not rely on assuming the receiver entropies are equal.

## 3. Pointwise optimum over the entire single-copy orbit

After local changes of basis any nonzero product branch has the form

$$
\sqrt v|000\rangle+\sqrt a|100\rangle+\sqrt b|010\rangle+\sqrt c|001\rangle,\qquad v+a+b+c=1 .
$$

Indeed, take the normalized images of the local zeros as the new zeros, and resolve each image of one into parallel and orthogonal components, absorbing phases. If a zero image vanishes the surviving state is product, which can be represented by $v=1$. Ancillas do not enlarge the local spans. The receiver marginal is a mixture of the unnormalized vector $\sqrt v|00\rangle+\sqrt b|10\rangle+\sqrt c|01\rangle$ and the term $a|00\rangle\langle00|$. Its concurrence is $2\sqrt{bc}$: in every pure decomposition the single-excitation components are proportional to the same vector and their total weight is $b+c$, so the average pure concurrence is fixed. Hence $E_F=e(2\sqrt{bc})$.

Let $x=(b+c)/2$. Dephasing bounds $S_B\le h(b)$ and $S_C\le h(c)$. We claim

$$
\tfrac12[h(b)+h(c)-e(2\sqrt{bc})]\le F(x).
$$

For $b=x+d>c=x-d>0$ put $s=\sqrt{1-4bc}$. The derivative in $d$ of the bracket multiplied by $\ln 2$ is

$$
-\ln(b/c)-\ln((1-c)/(1-b))+2(b-c)\operatorname{atanh}(s)/s .
$$

It is negative, since $b+c\le1$ gives

$$
\frac{\ln(b/c)}{b-c}
=\int_0^\infty\frac{dt}{(t+b)(t+c)}
\ \ge\int_0^\infty\frac{dt}{t^2+t+bc}
=\frac{2\operatorname{atanh}(s)}s .
$$

Continuity covers endpoints. Thus even assigning the helper after seeing all outcomes cannot beat $F(x_*)$. Section 1 saturates this bound in the limit.

## 4. Why a preassigned helper cannot gain

Fix helper $A$ and write $F_0=F(1/3)$, $m=-F'(1/3)/2$. The stronger branch inequality is

$$
f\le F_0+m(a-1/3).
$$

In fact the one-qubit determinant for $B$ is $b(1-b)-bv$, and similarly for $C$. Entropy as a function of determinant $D$ has derivative $2\operatorname{atanh}(\sqrt{1-4D})/(\sqrt{1-4D}\ln2)\ge2/\ln2$. Therefore Section 3 sharpens to

$$
f\le F(x)-2xv/\ln2 .
$$

The tangent inequality for concave $F$ gives $F(x)\le F_0+m(a+v-1/3)$. For $x\ge 1/10$ the vacuum penalty dominates $mv$ since $0<m<0.13$. For smaller $x$, $f\le h(1/10)<0.47<F_0-m/3$.

For a branch with product operator $K$ and probability $p_K$, we have $p_K a\le\|K|100\rangle\|^2/3$: project the first party's image of one perpendicular to its image of zero. By completeness $\sum_K p_K a\le1/3$. Averaging proves the preassigned bound $F_0$, attained by ordinary SVW time sharing. Thus it is the dependence of the helper on the local record, not merely allowing more general filters, that breaks this barrier.

## 5. Numerical checks

Strict concavity follows from strict concavity of $h$ and convexity of $e$ (its second derivative in natural units is $(\operatorname{atanh}s-s)/s^3$ for $s=\sqrt{1-t^2}$). The derivative

$$
(\ln2)F'(x)=\ln((1-x)/x)-2x\,\operatorname{atanh}(\sqrt{1-4x^2})/\sqrt{1-4x^2}
$$

changes sign from positive to negative between $0.30395$ and $0.30396$. The rational choice $x=0.30395$ alone suffices for the stated rate. Reproducible interval checks (Python with python-flint 0.9.0):

```python
from flint import arb as R, ctx
ctx.prec = 128
def h(x):
    return -(x*x.log()+(1-x)*(1-x).log())/R(2).log()
def values(x):
    s = (1-4*x*x).sqrt()
    return h(x)-h((1-s)/2)/2, (((1-x)/x).log()-2*x*s.atanh()/s)/R(2).log()
y, d = values(R(30395)/100000)
z, t = values(R(1)/3)
assert y > R("0.64685956") and d > 0 > values(R(30396)/100000)[1]
assert R("0.64327") < z < R("0.64328") and 0 < -t/2 < R("0.13")
assert h(R(1)/10) < R("0.47")
```
