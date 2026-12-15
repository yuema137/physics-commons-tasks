# Exact proof of a uniform material-domain guarantee

## Research benchmark and smoke-test domain

The initial research benchmark is M in
[`instances/uniform-benchmark-M.json`](../instances/uniform-benchmark-M.json):
density ratio [10,14], Young modulus ratio [75,105], nu_A [17/50,39/100],
and nu_B [8/25,37/100]. All real points are quantified. It is strictly
separated from the equal-density, equal-shear no-gap locus. No positive
benchmark-M guarantee is claimed by the supplied examples.

`instances/uniform-cube-domain.json` is **smoke-test-only**. The retained 1.6%
reference on that tiny domain validates the proof mechanism, not performance
on M. There is no required number of leaves or reference designs: a future
single-anchor proof covering M remains admissible.

## External parameter domain

    {
      "coordinates": ["density_ratio", "young_ratio", "poisson_A", "poisson_B"],
      "bounds": [["1","2"], ["10","20"], ["1/5","1/3"], ["-1/4","1/4"]]
    }

These numbers illustrate syntax, not a known positive-gap domain. All
endpoints are exact integers or rational strings. Both ratio lower bounds
must be positive; -1<nu_lower<=nu_upper<1/2. The box is closed, and every real
point in it is quantified. It is supplied by the evaluator, not inferred
from successful design outputs.

## Family format

    {
      "references": ["references/design-0", "references/design-1"],
      "cover": {
        "axis": 0, "split": "3/2",
        "left": {"reference":0, "omega_lower":"4", "omega_upper":"5"},
        "right": {"reference":1, "omega_lower":"6", "omega_upper":"7"}
      }
    }

The frequencies are syntax examples only. An internal node has exactly axis,
split, left and right. A split must be strictly inside its current interval.
A leaf has exactly reference, omega_lower and omega_upper. Every split is
checked on the inherited box, so the binary tree covers P without omissions.
Both child boxes include the split boundary. For executable selection choose
left on <= and right on >. No overlap ambiguity can invalidate the guarantee,
because both closed leaves are certified at the boundary.

Reference directories contain `instance.json`, `structure.json` and
`certificate.json`. Paths must remain inside the submitted family directory.
The main continuum checker recomputes each used anchor once and caches its
accepted result during this invocation. Submitted receipts are not evidence.
An anchor is a positive-gap certificate, not a zero-gap theorem.

## Material interval formulas

Normalize material A's mu and rho to one. Write r=rho_B/rho_A,
e=E_B/E_A, a=nu_A, b=nu_B. Then

    mu_A=1, rho_A=1,
    K_A=2(1+a)/[3(1-2a)],
    mu_B=e(1+a)/(1+b),
    K_B=2e(1+a)/[3(1-2b)], rho_B=r.

The denominators and numerators are positive on every admitted domain.
K_A is increasing in a; mu_B is increasing in e,a and decreasing in b;
K_B is increasing in e,a,b. Rational endpoint substitution therefore bounds
K,mu,rho for every real parameter in each leaf. This is valid for negative
Poisson ratios as well. The bounds may be conservative when parameters are
correlated; only their enclosure direction matters.

## Transfer of a complete continuum gap

For the same geometry let the checked anchor have materials (K0,mu0,rho0)
and gap (a0,b0), with omega_j,0(k)<a0 and omega_(j+1),0(k)>=b0 for all k.
Choose, over both phases and the entire parameter leaf,

    alpha = min(K_lower/K0, mu_lower/mu0),
    beta  = max(K_upper/K0, mu_upper/mu0),
    dmin  = min(rho_lower/rho0),
    dmax  = max(rho_upper/rho0).

All four numbers are positive. Isotropic energy is
2mu|dev epsilon|²+K|tr epsilon|². Hence

    alpha a0_form <= a_p_form <= beta a0_form,
    dmin m0 <= m_p <= dmax m0.

Min-max on the same Bloch space yields, for every ordered index l and k,

    L*lambda_l,0(k) <= lambda_l,p(k) <= U*lambda_l,0(k),
    L=alpha/dmax, U=beta/dmin.

If the leaf's submitted endpoints satisfy

    0<a<b, U*a0²<=a², L*b0²>=b²,

then omega_j,p(k)<a and omega_(j+1),p(k)>=b throughout that leaf. The strict
upper inequality comes from the strict checked anchor; the lower endpoint
of the high band can coincide with b because the gap is open. All index
multiplicities and translation modes remain in the ordering.

Finally, the minimum relative gap over all leaves is a uniform guarantee.
The continuum spectral reduction is the same min-max argument used by the
construction checker. No finite mesh eigenvalue or scalar sample is promoted
to a universal assertion. This is a mathematical reduction implemented with
exact rational checks, not a Lean formalization of elasticity.

## Commands, selector and outcomes

From the parent task directory:

    python3 verifier/check_uniform.py examples/uniform-cube --domain instances/uniform-cube-domain.json

The command above is the smoke test. To check a submitted benchmark-M family:

    python3 verifier/check_uniform.py FAMILY_DIRECTORY --domain instances/uniform-benchmark-M.json

Defaults: 240 seconds, 20 billion work units, 16 MiB per input file; budgets
are configurable. Reference verification uses the same shared budget. The retained classical
anchor costs about 5.94 billion work units in the recorded replay; two
similarly sized distinct references would exceed the former 10-billion default.
The new default allows that basic two-reference case. Larger or more expensive
families may require increased `--work` and `--seconds`, reported with results.
A failure to enclose a matrix or a resource limit is inconclusive, not an
absence theorem. A gap or partition that fails the proof conditions is an
invalid certificate. Successful output includes the exact domain fingerprint,
verified references, canonical hashes of the family and used reference inputs,
all leaf intervals, the uniform score, Python sources and native executable digest.

After a family is proved, select its design for a material instance with

    python3 tools/select_uniform.py examples/uniform-cube --domain instances/uniform-cube-domain.json --instance instances/epoxy-wc.json

The optional --receipt RECEIPT_JSON checks that the family, domain and selected
reference still match a receipt. This is provenance, not proof authentication:
a fabricated receipt can contain fabricated hashes. Use a receipt obtained
from the trusted checker or rerun the full proof check. The selector always
reports selection-only; it is not a proof checker and does not output
a new first-layer certificate. Its interval is justified by the complete
family proof. Materials outside the stated domain are rejected.
