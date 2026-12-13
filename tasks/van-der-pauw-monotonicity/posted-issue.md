## Field

Condensed matter physics; electrical transport and four-terminal measurements.

## Statement

Take a thin, homogeneous, isotropic conducting sheet shaped as a circular ring. Use its outer radius as the unit of length: the conducting region is \(a<r<1\), where \(0<a<1\). The conductivity \(\sigma>0\) and thickness \(d>0\) are constant, and no magnetic field is applied. Its sheet resistance is \(R_s=1/(\sigma d)\), in ohms. Both boundaries are insulating except for four ideal point contacts on the outer circle.

Label the contacts \(0,1,2,3\) in counterclockwise order. In the first measurement, send current \(I_{01}>0\) into contact 0 and out of contact 1, and set \(R_1(a)=(V_3-V_2)/I_{01}\). In the second, send current \(I_{12}>0\) into contact 1 and out of contact 2, and set \(R_2(a)=(V_0-V_3)/I_{12}\). Each measurement uses the remaining two contacts to measure voltage. Define the dimensionless response

\[
F(a)=\exp[-\pi R_1(a)/R_s]+\exp[-\pi R_2(a)/R_s].
\]

Keep the material, thickness, outer circle and all four contact positions fixed, and enlarge only the central hole. **Is \(F\) always nonincreasing?** Prove the following universal statement, or give one strict counterexample.

Here is an explicit definition that fixes the mathematical problem completely. Rotate contact 0 to angle zero and write the other contact angles as \(2\pi u_1,2\pi u_2,2\pi u_3\), with \(0<u_1<u_2<u_3<1\). Thus \(u_i\) is a fraction of a full turn. For \(0<a,t<1\), define

\[
G(a,t)=\sin(\pi t)\prod_{n=1}^{\infty}
\left[1-\frac{2a^{2n}\cos(2\pi t)}{1+a^{4n}}\right].
\]

The annular conduction solution gives

\[
F(a;u_1,u_2,u_3)=
\frac{G(a,u_3)G(a,u_2-u_1)+G(a,u_1)G(a,u_3-u_2)}
{G(a,u_2)G(a,u_3-u_1)}.
\]

These products converge to positive values on the stated domain. The exact question is

\[
\forall u_1,u_2,u_3,a_1,a_2\in\mathbb R,\quad
(0<u_1<u_2<u_3<1\ \land\ 0<a_1<a_2<1)
\Longrightarrow
F(a_2;u_1,u_2,u_3)\le F(a_1;u_1,u_2,u_3).
\]

A counterexample must keep the same contact positions at the two radii and make the displayed inequality strictly reverse. Equality is allowed in the conjecture. No experimental data are needed.

## Best known result

Miyoshi, Crowdy and Nelson (2021) proved upper and lower envelope results for a singly perforated conductor. Ausserlechner (2022) supplied alternative proofs and explicit response formulae. The no-hole limit satisfies the classical relation \(F(0)=1\). These results constrain possible responses but do not establish the monotonicity above.

In Figure 9 and its accompanying discussion, Ausserlechner (2022) explicitly identifies decreasing response with growing concentric hole and fixed contacts as an unproved conjecture. Targeted literature searches through 13 December 2026 found no later direct resolution; this is a literature-status assessment, not a new monotonicity result.

## Why it matters

Four-terminal measurements are used to infer thin-film electrical properties. Holes alter those measurements, so it matters whether enlarging a void changes their combined response consistently. This asks about that dependence in a specified geometry; it does not assume the response accurately determines hole size for every contact arrangement. See Ausserlechner (2022), Introduction and Figure 9.

## How an answer can be checked

A solver can submit either:

- A Lean proof of the universal real-variable statement in the frozen `proof/Challenge.lean`. The checker requires that exact theorem, audits its foundational dependencies, and independently replays its kernel terms.
- Exact rational contact turns and two hole radii in `counterexample.json`. The Python checker bounds both responses using directed integer arithmetic, trigonometric remainder bounds and an explicit infinite-product tail bound. It confirms a counterexample only if the entire certified interval for \(F(a_2)-F(a_1)\) is positive. Insufficient precision returns `inconclusive`.

The derivation from the conduction problem, submission formats and reproducible environments are included in the materials. Computation limits apply to numerical certificates; the universal theorem covers all real contacts and radii stated above.

## Sources

- U. Ausserlechner, *Simple Proofs of Upper and Lower Envelopes of Van Der Pauw's Equation for Hall-Plates with an Insulated Hole and Four Peripheral Point-Contacts*, Journal of Applied Mathematics and Physics **10**, 960–999 (2022). Figure 9 and its discussion explicitly state the open monotonicity question. [DOI](https://doi.org/10.4236/jamp.2022.103066), [full text](https://www.scirp.org/journal/paperinformation?paperid=116307).
- K. Szymański, J. L. Cieśliński and K. Łapiński, *Van der Pauw method on a sample with an isolated hole*, Physics Letters A **377**, 651–654 (2013). Equations (5)–(7) give the annular product used to specify the response. [DOI](https://doi.org/10.1016/j.physleta.2013.01.008), [arXiv](https://arxiv.org/abs/1301.1625).
- H. Miyoshi, D. Crowdy and R. Nelson, *The Prime Function, the Fay Trisecant Identity, and the van der Pauw Method*, Computational Methods and Function Theory **21**, 707–736 (2021). Proves the related envelope results. [DOI and full text](https://doi.org/10.1007/s40315-021-00409-1).

## Materials

[Complete task, source code, environments and validation records](https://github.com/yuema137/physics-commons-tasks/tree/5ac7f1292ee9a44a344933f6eb9040a84d861a73/tasks/van-der-pauw-monotonicity). [Full statement](https://github.com/yuema137/physics-commons-tasks/blob/5ac7f1292ee9a44a344933f6eb9040a84d861a73/tasks/van-der-pauw-monotonicity/task.md), [actual trial results and their scope](https://github.com/yuema137/physics-commons-tasks/blob/5ac7f1292ee9a44a344933f6eb9040a84d861a73/tasks/van-der-pauw-monotonicity/trials/README.md).

## Tools used

OpenAI Codex with parallel implementation and independent review agents; Python standard library; Lean 4.34.0-rc1 and pinned Mathlib; Docker. AI tools helped formulate the task, implement its checkers and review their consistency. No new research solution is claimed.

## AI trajectory

The materials contain [selected preparation notes](https://github.com/yuema137/physics-commons-tasks/blob/5ac7f1292ee9a44a344933f6eb9040a84d861a73/tasks/van-der-pauw-monotonicity/log.md), [literature notes](https://github.com/yuema137/physics-commons-tasks/blob/5ac7f1292ee9a44a344933f6eb9040a84d861a73/tasks/van-der-pauw-monotonicity/docs/literature.md), [selected independent review](https://github.com/yuema137/physics-commons-tasks/blob/5ac7f1292ee9a44a344933f6eb9040a84d861a73/tasks/van-der-pauw-monotonicity/publication/scientific-review.md), and [executed public CLI trials with outputs and timings](https://github.com/yuema137/physics-commons-tasks/blob/5ac7f1292ee9a44a344933f6eb9040a84d861a73/tasks/van-der-pauw-monotonicity/trials/results.json). These are selected work and verification records, not an export of the complete agent conversation.

## Contributors

Yue Ma | Halıcıoğlu Data Science Institute, University of California San Diego | | yuema137 | proposer

## Confirmation

- [x] The statement is written in my own words (or quotes are marked and attributed), and every source is real.
- [x] I agree that the text of this issue is published under CC BY 4.0. OpenRSI Foundation may archive and redistribute the linked materials at the pinned version, under their own license if they carry one, otherwise text and data under CC BY 4.0 and code under Apache-2.0.

The task's original text and documentation are CC BY 4.0; original code and tests are Apache-2.0. Cited articles and Lean/Mathlib retain their own licenses. The [Contributor Terms](https://openrsi.foundation/openrsi-physics/#terms) apply.

## Credit consent

- [x] I agree to be credited as an author on OpenRSI-Physics follow-up papers according to contribution (each listed contributor has agreed).
- [x] The website may show contributors' names and affiliations.