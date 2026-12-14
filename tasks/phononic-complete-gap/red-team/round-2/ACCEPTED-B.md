Showing 1 of 62 activities (limited to 1)

---

**Final publication recommendation: ready.** Both remaining findings are closed. All files listed in the accepted source manifest matched their recorded hashes, and the final receipts support the stated claims. I found no remaining release blocker within the agreed scope of the physical theorem, certificate verification, and reproducible local evaluation. [Accepted source manifest](accepted-source-hashes.json)

- **Export decoding.** `decode_export` decodes strict UTF-8 once, checks depth and item limits on that text, and passes the same text to the JSON parser. This closes the encoding mismatch. The non-UTF-8 Docker control recorded `export-error` for both scheduled cases, confirming that the first rejection allowed evaluation to continue. [Decoder](../../tools/evaluate_method.py#L91) · [Docker controls](adversarial-controls.json)
- **Method intake.** Every enumerated entry now consumes one entry and its relative-path byte count before the cache exclusion is applied. The saved regression test specifically covers excluded names. [Intake accounting](../../tools/evaluation_common.py#L25) · [Regression result](tests-final.txt#L38)

| Final evidence | Verified outcome |
|---|---|
| Unit and adversarial controls | **56 unit tests passed; 11/11 Docker controls produced their expected outcomes.** The nested, oversized-integer, and non-UTF-8 export controls each recorded errors for both scheduled cases. [Unit log](tests-final.txt#L59) · [Docker receipts](adversarial-controls.json) |
| Repeated mixed suite | Epoxy/WC certified **1/50 twice**. Identical materials certified **zero twice**. Both auxetic runs remained **unresolved**. The evaluator source hashes match the current files. [Mixed report](final-reviewed-mixed/report.json) |
| Fresh suite | The sampler retains the method, wrapper, settings and image IDs before drawing entropy. The saved freeze agrees with the suite manifest, and the reported run settings match. Two fresh cases ran twice each. All four outcomes remained unresolved; each case had identical outcome bytes and a `null` certified-score comparison. [Sampler](../../tools/sample_material_suite.py#L32) · [Fresh manifest](final-reviewed-fresh-inputs/suite.json) · [Fresh report](final-reviewed-fresh/report.json) |
| Uniform proof and selector | The receipt certifies **\(G=2/125\) (1.6%)** for every real parameter point in the specified box. Its verifier source hashes match the current files, and it records the native executable digest. All four negative/resource controls behaved as expected, including an inconclusive result for resource exhaustion. The selector matched the unchanged family, rejected the changed reference, and retained its `selection-only` status. [Uniform receipt](uniform-final-docker-result.json) · [Uniform controls](final-uniform-controls.json) · [Selector controls](selector-binding-controls.json) |

This was a **read-only source and receipt review**. The parent executed the tests and container replays. I checked their records and source hashes. No files were changed or posted publicly during this review.
