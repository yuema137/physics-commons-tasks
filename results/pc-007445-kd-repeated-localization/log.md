# Work log — retrospective English summary, 2026-12-30 UTC

This summary draws on a timed research note and a later transcription of selected visible calls. Times are clock readings or brackets, not independently established execution times. The [excerpts](trace/excerpts.txt) are neither a full export nor a replay.

- **01:10:35–01:11:12.** Read the revised question, two-path result and background. The initial candidate orthogonalized the surviving columns. A class-wide ceiling was still needed. A limited search returned the challenge and the earlier solution.
- **01:11:40.** Checked the scalar skew expression in section 03. At ratio 0.1 the sampled values were 0.333, 0.539, 0.500, 0.279 and 0.115.
- **01:12:01–01:12:50.** The note describes retaining residual overlap via the real Gram identity, choosing a maximum-overlap pair before optimizing, bounding complementary powers and subtracting the shared real overlap. The judgment that dropping residual affinity was too loose is from the note. Section 04 records only four clock calls; there is no numerical output for that discarded bound.
- **01:13:10–01:13:35.** A preliminary rational sample gave a loose bound of 5/4. A subsequent grid search gave envelope maxima 1.125, 1.25, 1.4 and 1.5 in dimensions 3 through 6. For dimension 5 the envelope already exceeds the weak-attenuation construction limit of 5/4. This is failure of the estimate, not disproof of an advantage. The final argument for 3 and 4 uses inequalities, not interpolation from this grid.
- **01:14:02–01:15:13.** Rechecked the upheld revision and recorded the proof. Section 09 shows only selected patch lines. The rational sample in section 10 tested 501 points per dimension and three amplitude transmittances, 1/100000, 1/2 and 99999/100000. See `checks/sample.py` for that arithmetic without the historical shell wrapper.

Independent mathematical and physical review came later. The optional Lean material is kept separately under `review/`; it is not a record of discovery.
