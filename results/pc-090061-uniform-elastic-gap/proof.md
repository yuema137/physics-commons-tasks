# Proof

Let $D$ be the crystal of `lower/structure.json`: simple cubic cell, one clipped-cube inclusion of phase B. Units: $\mu_A=\rho_A=1$. For $p=(r,e,x,y)$,
$$K_A=\frac{2(1+x)}{3(1-2x)},\qquad \mu_B=\frac{e(1+x)}{1+y},\qquad K_B=\frac{2e(1+x)}{3(1-2y)} .$$

**Theorem.** For every $p\in M=[10,14]\times[75,105]\times[.34,.39]\times[.32,.37]$ and every real Bloch vector, $\omega_6(p)<4.032\sqrt{14/r}$ and $\omega_7(p)\ge6.75\sqrt{10/r}$.

**1. Two reference pairs.** Take $p_-=(10,72,.34,.32)$ and $p_+=(14,109,.39,.37)$. Neither has to lie in $M$. Each of $K_A,\mu_B,K_B$ is monotone in each variable separately on $M$, so its extremes over $M$ are at corners. `compare.py` checks at all 16 corners, in exact fractions, that each modulus lies between its values at $p_-$ and at $p_+$. The elastic energy density $K|{\rm div}\,v|^2+2\mu|{\rm dev}\,\epsilon(v)|^2$ increases with $K$ and $\mu$. Hence the stiffness forms are ordered, $a_{p_-}\le a_p\le a_{p_+}$, for all $p\in M$ and all Bloch vectors.

**2. Density.** Divide the mass form by $r$. Then $r\omega^2$ is an eigenvalue of the form $a_p$ with density $1/r$ in A and 1 in B. This density is largest at $r=10$ and smallest at $r=14$.

**3. Min-max**, for each Bloch vector:
$$r\,\omega_7(p)^2\ge10\,\omega_7(p_-)^2,\qquad r\,\omega_6(p)^2\le14\,\omega_6(p_+)^2 .$$

**4. Certificates.** The unmodified single-pair checker proves, for all Bloch vectors, $\omega_7(p_-)\ge27/4$ (`lower/receipt.json`) and $\omega_6(p_+)<504/125$ (`upper/receipt.json`), for the same crystal.

**5. Width.** The ratio of the two edges is $q=\frac{6.75}{4.032}\sqrt{10/14}$ for every $p$. The relative gap is at least $2(q-1)/(q+1)\ge171801/500000$; `compare.py` checks this in exact arithmetic. $\square$

**What is taken from others.** The comparison with two different materials and the two reference pairs are from #1721, Section 4. The topology of the crystal is from #964. New here: the geometry, the two certificates and the value of $G$.

**Limits.** The certificates rely on the checker's double-precision factorization with a one-sided backward-error bound. No optimality; nothing is claimed outside $M$.
