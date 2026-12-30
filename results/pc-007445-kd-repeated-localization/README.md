# PC-7445 — Strict KD advantage for repeated three- and four-path localization

**Partial result, revised (b).** For each $d\in\{3,4\}$, each uniform **pure** probe and each known intensity transmittance $0<t<1$, there exists one orthonormal readout $U_t$ with positive total KD negativity and no empty-device dark ports whose exponent exceeds the supremum over **all** complex orthonormal zero-negativity readouts for that probe, including those with any feasible number of dark ports. This is $\forall t\,\exists U_t$, not a common basis for every $t$. The readout is chosen before observing data. It may depend on dimension and probe phases, but not on the true location, trial count or observed record.

## Experiment and comparison

The uniformly chosen absorber location stays fixed. Each heralded photon passes once; trials are independent conditional on the location, with the same probe and basis throughout. Choose path phases so the probe is $\mathbf 1/\sqrt d$. Write $U_{ma}=\langle m|a\rangle$, $b_m=\sum_a U_{ma}$, $K(a,m)=U_{ma}\overline{b_m}/d$ and $N_{\rm tot}=\sum_{a,m}\max(0,-\Re K(a,m))$. Zero negativity is entrywise nonnegativity of the real parts, not reality of the amplitudes.

Let $\delta=1-\sqrt t$, $g=\delta^2/d$ and $k=1-2\delta/d$. For location $a$ the law is $p_a(m)=|b_m-\delta U_{ma}|^2/d$ and $p_a(\mathrm{abs})=(1-t)/d$. Include absorption in the sum below: its common mass contributes to the coefficient, but zero to the deficit. The mean dose is $N(1-t)/d$. Nothing is conditioned on survival.

$$
G=\min_{a<b}\sup_{0<s<1}\left[1-\sum_o p_a(o)^s p_b(o)^{1-s}\right],\qquad E=-\log(1-G).
$$

Use one-sided support limits and optimize separately for each pair. $G/g$ is the normalized worst deficit, not the exponent $E$ per incident trial.

| Dimension | All zero-negativity designs: $G/g$ | Constructed design: $G/g$ |
|---|---|---|
| 3 | $\le 9/8$ | $\ge 1+k/(g+2k)>4/3$ |
| 4 | $\le 5/4$ | $\ge 1+k/(g+3k)>9/7$ |

The gaps in $G$ exceed $5g/24$ and $g/28$, respectively. Strict monotonicity of $-\log(1-G)$ gives the exponent comparison. No uniform absolute gap as $t$ approaches one is claimed.

## How to check

Read [the analytic proof](proof.md). For each competing readout, select a maximum-overlap pair **before** optimizing the Chernoff parameter. Splitting the bright real and residual contributions is a mathematical upper bound, not an extra measurement. For the construction, orthogonalize the possible unnormalized survivor columns in one prescribed path order. The nested supports yield a lower bound for every pair. A hypothesis-specific zero is not an empty-device dark port.

No external data or computation is needed for the proof. From this directory, `python3 -IB checks/sample.py` runs only the Python arithmetic from historical section 10 with assertions enabled. Expect 501 envelope samples and three rational QR tests per dimension. These tests do not prove the continuum result. For the optional **post hoc** Lean checks see [review instructions](review/README.md). The problem uses expert review; there is no official checker verdict.

See [sources](SOURCES.md) for the revised question and prior two-path result, [work log](log.md) for the development, and [retrospective excerpts](trace/excerpts.txt) for selected inputs and outputs. Neither the sampled tests nor the independent review replaces the discovery record.

**Not settled:** part (a), either endpoint, $d\ge5$, the optimized-probe comparison, the absolute optimum, or whether that optimum requires dark outputs. No claim of superiority at each finite trial count or under adaptive, collective or randomized-basis protocols is made.
