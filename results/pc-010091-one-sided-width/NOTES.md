# Attribution, translation and evidence

## Prior work

- **Huai-Ming Yu**, [public manuscript](https://github.com/OpenRSI-Foundation/physics-commons/issues/14146), [fixed text](https://github.com/hmyuuu/OP/blob/b870c206250600d721322b4515fc9102e1058438/problems/pc-010091-sharp-area-bound-distance-min-max-width-two-spheres/proof.md). At the recorded review, Yu’s issue was open and the problem card did not list the manuscript as accepted. This does not indicate rejection. Theorem 1 gives the ratio bound <√(π/2) under (L). Its <√(288/233) requires (I), or (L) excluding geodesics that satisfy the §6 geometry and additionally have Morse index zero. Section 6 itself requires no index-zero hypothesis. The distinction concerns applicability, not existence of the configuration. The general three-arc area bound there is >233W²/288. Theorem 2 and §6 have extra hypotheses. Sections 2–5 here rework Yu's route, not an independent discovery. Yu §4 allows independent endpoint parameters for shortest chords. Yu §3, lines 84 and 86–92, already gives no shortcuts and the single-disk bound.
- **Jacob Damböck**, [PCR-10671](https://openrsi.foundation/openrsi-physics/commons/r/PCR-10671/), [fixed files](https://github.com/JD-AI-Research-Labs/physics-commons-pc10092/tree/65f8d8c03eae10d7c9dfb51c5cc7e421553d7a10). See `chords.md`, `area.md` and `rigidity.md` at the lines cited in the proof. Credit includes the rectangle, pauses, marker trees, shifted double disk, countable arc replacements and averaging. PC-10092 assumes strictly positive curvature. Its general >114W²/125 and two-arc ≥4W²/π are not superseded by a comparison with our three-arc coefficient alone.
- **曹皓玮**, [PCR-14126](https://openrsi.foundation/openrsi-physics/commons/r/PCR-14126/), same problem: smooth spheres of revolution embedded in ℝ³ under (I), sharp ratio bound √π/2 and rigidity. This narrower result is context from the review, not an input to the general (L) argument.
- **Montezuma–Ribeiro**: [M1] §3.1 for deletion; [M2] Theorem 2.3, first part only, for the initial family. The same strictly positive weights must work simultaneously at both endpoints. The two integration weights in §7.6 are separate from these balancing weights.

## What the manuscript contributes

Section 6 treats the one-sided configuration without excluding index zero. Section 7 extends the obstruction to simple rectifiable transversals, measures variation on a common bipolar level, and chooses one estimate per disk. Section 8 chooses two half-circumference points with a common nearer source, then combines the improved integral with a direct application of [Pu, Theorem 1](https://msp.org/pjm/1952/2-1/pjm-v2-n1-p06-s.pdf) on the antipodal quotient (printed p. 60, scan p. 7). The single-disk inequality is inherited. The two estimates for D are combined by maximum, not addition. Strictness for c<1 comes from A, not Pu. No priority claim is made.

## Reading the parallel text

The first Chinese line replaces identifying and internal metadata; lines 2–445 are unchanged. The English reflows paragraphs. Line numbers in `parallel.txt` refer to the two plain-text files, not the parallel file itself.

- Chinese 42–46: the English dependency list also points to the separate use of Pu in §8.3.
- 154–166, 266–277, 299–309: d is ambient, d_A, d_D and d_{D_i} are intrinsic in the named disks. X₀,Y₀ are ambient. Intrinsic paths supply upper bounds for ambient distances, not identities between the metrics.
- 339–365: the two ranges for v are explicit. The same circle point y is used for both routes. The second point w is not a marker node.
- 385–404: choose a shortest boundary arc between the lifted endpoints, either in a tie. The uniform error ≤2δ_j and the variation of the arclength coordinate on the covering seam spell out the limiting argument. The quotient seam is not used for replacement.

## Evidence limits

This AI-assisted translation uses one Chinese V2 text. The two reported checks concerned the Chinese revision and its interfaces, not fresh independent proofs of all eight sections or validation of the English. One reported local Lean check covered the half-turn selection and scalar bounds for the two legs only. It does not formalize the paths, contraction, coarea, Pu or the theorem. No Lean replay, complete discovery trace, external review files, third-party manuscripts or formal certificate are included. The source comparisons are bounded by the recorded reviews, not a new status search or an exhaustive literature survey.
