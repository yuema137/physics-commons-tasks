# Selected research record, 2026-12-30 UTC

Retrospective English excerpts from the retained research index. Times mark events, not net effort. This is **not** an original session export, a complete discovery history or a complete audit of tool pairs. Private communication, identifying paths, unrelated activity and third-party texts are omitted.

| UTC | Recorded action and outcome |
|---|---|
| 17:40:27 | Checked hashes of the prior version and two earlier reviews. Located 2522, 4035, 13915 and 8274 in the contribution index; recorded Lean and Mathlib versions. |
| 17:40:49 | Compared the previous argument and its source fingerprints. |
| 17:41:01 | Checked four cached source digests and read selected sections of the local-tower and optimized-reference work, including the sharpness and correlation supplements. |
| 17:41:13 | Compared the public challenge record, fixed return-probability README and the v1 perturbation argument. See the [source locations](SOURCES.md). |
| 17:41:35–17:41:52 | Original Lean input matched [Proof.lean](Proof.lean) byte for byte. `lake env lean -j2 -DwarningAsError=true` on that source returned status 0. Eleven axiom lines, each using a subset of `propext`, `Classical.choice`, `Quot.sound`. |
| 17:42:04, 17:42:12 | Timestamps only. The source notes associate these with reconsidering the earlier witness; they are not paired command/output records. |
| 17:43:05 | The comparison of successive mathematical drafts returned 1 because the texts differed. This was expected. A lookup for `proof.md` at an earlier location failed; it is not recorded as a successful read. |
| 17:43:11 | Used the cached criterion text instead, including the all-ball definition in the fixed PCR-346 proof. |
| 17:44:01 | Closure record binds the result, scope, Lean source and research index. |

**Separate packaging replay, 17:55:53–17:56:29 UTC.** The unchanged input `2c519f5b98f530b7d9492ebd43f7aee3b63aab6ad155108f2be3415b36c493a3` compiled in an isolated temporary directory. Exit 0, empty stderr. All eleven axiom lines in [stdout](lean-output.txt) matched the historical output after excluding its time and status wrappers. This run does not fill gaps in the original record. See [scope of checks](README.md).
