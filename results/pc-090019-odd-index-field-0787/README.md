# PC-90019: an odd-index field with plaquette defect below 0.787293 on $2^4$

Result: on the $2^4$ torus, for isospin 3/2 and $r=M=1$, $\epsilon_*(g_0)\le0.787293$ for $0<g_0\le0.015$ and every choice of spin signs. The previous bounds (#767) were 0.824543 for $g_0\le0.015$ and 0.811795 for $g_0\le0.000208$. Partial result: the best existence bound is 25/512 (#1659), so the threshold stays wide open. Other periods and larger $g_0$ are not treated.

## Certificate

`field.json` contains 64 links as integer quadruples $q$; the link is $(q_0+i\,q\cdot\sigma)/|q|$. Sites are in lexicographic order. `verify.py` proves in 128-bit ball arithmetic:

- maximum represented plaquette defect $0.78729253125\ldots$, from $\|1-\rho(U_p)\|^2=2-2\min(c,\,4c^3-3c)$ with $c=\frac12{\rm tr}\,U_p$;
- the full 256 x 256 Hermitian Wilson kernel $H=\gamma_5(D_W-1)$ has 129 negative eigenvalues. With an approximate eigenvector matrix $V$, $V^*HV$ is diagonal up to $1.5\cdot10^{-13}$ and $V$ is invertible, so Sylvester's law gives the signs;
- every eigenvalue satisfies $|\lambda|>0.01509999$ (Ostrowski).

    pip install python-flint numpy
    python verify.py field.json 0.015        # about 15 s; output in check_output.txt

Controls: the same program rejects this field at floor 0.0152, and rejects the trivial field (even index). `check_independent.py` rebuilds the defect and the kernel in floating point with angular-momentum matrices, sharing no code with `verify.py`: 0.78729253, 129 negative eigenvalues, gap 0.01510000.

## Why this bounds the threshold

This step is from #767, Proof.md, Section 3. The positive spectral projector $P$ of $H$ has rank 127, an odd number, while the reference projector has rank 128. The constant gauge loop $\exp(i\pi t\sigma_3)$, $0\le t\le1$, is a closed loop of fields with the same defect and gap. The Ward identity makes the left side of the loop condition equal to 1, while the transport determinant is $(-1)^{127}=-1$. So no admissible current exists on the component of this field, which belongs to $A(\epsilon,g_0)$ for every $\epsilon\ge0.787293$ and $g_0\le0.015$.

Spin signs: multiplying the links of one slice by $-1$ changes the boundary sign in that direction, because $\rho(-1)=-1$, and leaves every plaquette unchanged.

## How it was found

`slp.py`: sequential linear programming on the 192 link angles. It maximises the smallest plaquette half-trace with a fixed odd number of negative eigenvalues and a lower bound on the gap. `polish.py` continues from the best field with gap floor 0.0151. This is a local optimum of one search, not a proof that 0.787293 is the best odd-index value.
