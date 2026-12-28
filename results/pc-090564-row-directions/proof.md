# Two five-row bounds for stabilizer purity

For [PC-90564](https://openrsi.foundation/openrsi-physics/commons/p/PC-090564/) let $G=\mathbb F_5^2$, $\omega=\exp(2\pi i/5)$, $\sum_x|c_x|^2=1$. Including the identity, set

$$
P=\frac1{25}\sum_{a,b\in G}\left|\sum_{x\in G}\overline{c_{x+a}}c_x\omega^{b\cdot x}\right|^4.
$$

Write $r_i\in\mathbb C^5$ for the five rows and $p_i=\|r_i\|^2$. We refine [Zhang and Cui's equation (1)](https://github.com/DelicateNorman/pc-90564/blob/b45fcd79a1f2292fc42e9e5150dd6e5339129677/submission/proof.md) from [their submission](https://github.com/OpenRSI-Foundation/physics-commons/issues/9628), which covers at most four nonzero rows in two directions and certain neighborhoods.

**Theorem.** Either condition implies $625P>49.005$:

- A. Four rows lie on a common complex line, with the remaining row arbitrary.
- B. After affine relabeling, rows 0, 1, 2 lie on one complex line and rows 3, 4 on another, with $p_0p_2\le(31/200)u^2$ for $u=p_0+p_1+p_2$.

Directions need not be orthogonal. Row phases are unrestricted and zero rows are allowed. Choose any unit direction for an all-zero group. Affine relabeling permutes shifts and frequencies up to phases, preserving $P$. Any pair can be sent to 3, 4; the midpoint of the remaining triple is then 1. We make no ratio assertion at $u=0$.

## Marginal and shift variances

Set $Z=25P$, so $625P=25Z$ and the target is $Z>1.9602$. Let $M=5\operatorname{Tr}\rho^2-1$ for either one-body marginal, and $S=5\sum_i p_i^2-1$. Group the squared moduli in the definition into the identity, four nonidentity first-site diagonal operators, twenty first-site operators with nonzero shift, twenty-four nonidentity second-site operators and 576 two-site operators nontrivial on both sites. The sums are $1,S,M-S,M,24-2M$: the diagonal sum follows by Fourier Parseval; Pauli orthogonality gives total squared modulus 25 and local totals including identity $5\operatorname{Tr}\rho^2$, equal by purity of the joint state. Bounding the sum of squares within each group by its size times its squared mean yields

$$
Z\ge f(M,S)=1+\frac{M^2}{12}+\frac{(24-2M)^2}{576}+\frac3{10}(S-M/6)^2.
$$

For a first-site shift $a$ put $g_i^{(a)}=\langle r_{i+a},r_i\rangle$, $q_a=\sum_i|g_i^{(a)}|^2$, $D=q_1-q_2$. The five squared Fourier moduli for this shift have mean $q_a$, with $q_{-a}=q_a$. Hence $M-S=10(q_1+q_2)$. Splitting the twenty terms into shifts $\pm1$ and $\pm2$ gains $5D^2$, giving $Z\ge f+5D^2$. Alternatively retain the within-shift variance for $a=1$ alone. The unnormalized Fourier transform of the cyclic autocorrelation gives the squared moduli. Parseval gives five times the sum of squared nonzero-lag autocorrelations as the sum of squared deviations. Keeping lags $2,-2$ gives

$$
Z\ge f+10\left|\sum_i g_{i+2}^{(1)}\overline{g_i^{(1)}}\right|^2.
$$

## B. Three plus two

Let $s$ be the squared overlap of the unit directions. The second marginal is their pure-state mixture with weights $u,1-u$, so $M=4-10u(1-u)(1-s)$. Of the five shift-two pairs only $\{0,2\}$ lies within one group; the other four are a subset of the six cross pairs. Thus $q_2\le p_0p_2+su(1-u)$.

Take the tangent plane of the convex quadratic $F=f+5D^2$ at $(M_0,S_0,D_0)=(303/200,731/2400,1/32)$. Its slopes are $a=61/600,b=1/32,10b$. Put $C=F_0-aM_0-bS_0-10bD_0$. Since $S+10D=M-20q_2$,

$$
Z\ge C+(a+b)M-20bq_2
\ge C+(a+b)(4-10u(1-u))-20b(31/200)u^2,
$$

where we dropped $10(a-b)su(1-u)\ge0$. The last quadratic has minimum $8905311601/4542720000>1.9602$ at $u=638/1183$.

## A. Four plus one

Move the singleton to 0 and now put $u=p_0$, $v=(1-u)/4$. With $s$ as before,

$$
M=m(u)+10su(1-u),\quad m(u)=4-10u(1-u),\qquad
S=h(u)+5\sum_{i\ne0}(p_i-v)^2,\quad h(u)=5(u^2+(1-u)^2/4)-1.
$$

At $(m(u_0),h(u_0))$ for $u_0=2163/5000$ the slopes of $f$ are $A=187761193/1800000000>0.104$ and $B=4834259/100000000>0.048$. Completing the square in the tangent gives

$$
f\ge L+H(u-u_*)^2+10Asu(1-u)+5B\sum_{i\ne0}(p_i-v)^2,
$$

where $H=968586427/720000000>1.34$, $u_*=419030717/968586427\in(0.4326,0.4327)$ and $L=68343139213843318138726799/34869111372000000000000000>1.95999$.

If $Z\le1.9602$, the nonnegative terms beyond $L$ sum to less than $0.00021$. Hence $|u-u_*|<0.013$, $0.419<u<0.446$, $u(1-u)>0.24$, $s<0.00085$, and $|p_i-v|<0.03$ for $i\ne0$. Thus $0.108<p_i<0.176$ away from the singleton. Entries 1, 2, 3 of $g^{(1)}$ have moduli between 0.108 and 0.176; entries 0 and 4 have moduli at most $\sqrt{0.446\cdot0.176\cdot0.00085}<0.009$. Exactly one lag-two product uses two large entries. The other four each contain a small entry, so

$$
Z\ge f+10(0.108^2-4\cdot0.009\cdot0.176)^2>1.95999+0.00028387584>1.9602,
$$

a contradiction. All finite decimals are exact rationals.

## Remaining region

If the middle weight in B is at least the smaller endpoint weight $x$, the product is at most $x(u-2x)\le u^2/8$. Also $p_0p_2\le(u-p_1)^2/4$. Together with Zhang and Cui's four-nonzero-row result, any state with at most two row directions and $625P\le49$ must have all five rows nonzero in a three-plus-two split, the midpoint strictly lightest in the triple, $p_1/u<1-\sqrt{0.62}$ and $p_0p_2/u^2>0.155$. This region remains open. The hypotheses are not equivalent to Schmidt rank at most two.
