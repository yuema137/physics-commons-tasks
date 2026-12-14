Showing 1 of 30 activities (limited to 1)

---

**Recommendation: ready after the repairs and final replay.** The two reports agree on the correctness questions. Neither found a false continuum gap for a well-formed stable pair or a false uniform guarantee on the specified box. The severity difference on source freezing is best resolved by treating it as **high for a claim of blind, post-freeze evaluation**. It does not affect the mathematical validity of a certificate independently checked for the correct pair. [Review A, findings](ASTRA-A.md#L9) · [Review B, findings](ASTRA-B.md#L7)

The parent reproduced explicit-`null` acceptance with the full cube and confirmed that mode or timestamp changes can preserve the old method digest. The unreadable-output example has a different evidence status. The Mac run produced a host-readable file. An uncaught read failure remains visible in the old code and plausible under ordinary Linux permissions, but the Mac experiment did **not** reproduce it. [Old output reader](../../tools/evaluate_method.py#L20)

### Conditions that make the repair sound

| Priority | Assessment |
|---|---|
| **High — generation storage** | A byte- and inode-bounded `/output` tmpfs plus bounded export closes the writable-host-directory finding. Check the generation image’s declared Docker **volumes before creating the container**. An image can declare an additional writable volume even with a read-only root filesystem. Reject unexpected volume declarations or explicitly cover every permitted writable destination with evaluator-controlled limits. Mount only the frozen method and that run’s individual input read-only. A read-only mount still reveals everything beneath it, so mounting the whole suite would disclose later cases. |
| **High — export and verification** | Treat the wrapper’s entire stream as candidate data. Enforce the byte cap while reading, bound or discard stderr, and validate the exact allowed names, unique keys, encoded lengths and decoded sizes before staging files under evaluator-chosen names. The stream can be collected while the container runs, but it should become eligible for checking only after successful generation and confirmed termination. The verifier image must come from an **evaluator-controlled trust decision**. Pinning a candidate-nominated digest would freeze the wrong authority. Start the trusted checker from its own image, with the external instance supplied separately and the staged submission mounted as data. Accept only a successful verifier invocation with a well-formed result bound to that instance. |
| **High for blind evaluation — freezing** | Retain the evaluator-owned snapshot **before** the draw and run those retained bytes. Canonicalize file modes and timestamps consistently, represent empty directories, and ensure the snapshot shares no writable file backing with the submission tree. Freeze the wrapper, generation and verifier image IDs, command, method seed, limits, repeat count, and sampling specification. The sampling seed for a blind draw is then generated and recorded. If the candidate controls its generation image, the experiment identifies the behavior of the **method-plus-image bundle**. A successful run alone cannot establish that a particular source file inside that bundle performed the design. |
| **Medium — file ingestion and cleanup** | `O_NOFOLLOW` protects the final path component. For family references and other nested submission paths, also prevent traversal through mutable or symlinked parent directories, or read from a privately staged immutable tree. Check and read the same open descriptor, enforcing the byte limit during the read. Apply the same discipline to the exported outcome file. For cleanup, require a successful daemon query that identifies the exact container as absent. If creation or termination is still uncertain, consume no result and retain explicit unrun rows. Apply this rule to the verifier container as well. |
| **Medium — receipt meaning** | Hash the domain, selector tree, and the instance, structure, and certificate of every used reference **as read for verification**. Bind each reference index to those hashes. A selector can then report that its inputs match a particular receipt. Anyone can manufacture a self-consistent receipt and matching hashes. A proof claim still requires fresh verification or a receipt obtained through a trusted evaluator channel. The optional binding check is sufficient for provenance if its output keeps that distinction explicit. [Current selector](../../tools/select_uniform.py#L22) |

I support the numeric and reporting changes as proposed. Checking decimal expansion before constructing a `Fraction` addresses the allocation at its source. Distinguishing an omitted instance from explicit `null` preserves compatibility. Reporting unavailable score comparisons as `null` also gives the right interpretation when two runs produce identical abstentions.

For the final replay, two controls are particularly informative beyond those already listed: confirm the writable-storage policy on an image with an unexpected declared volume, and confirm that a well-formed candidate export claiming success earns no credit when the trusted verifier rejects the files. The mixed suite should retain the repeated positive, repeated proven zero, and repeated unresolved case. Fresh fixture cases can all remain unresolved and still demonstrate that the repaired evaluation protocol works.

### Equal shear modulus and density

**B’s observation is correct for every admissible geometry.** Let both phases have the same shear modulus \(\mu>0\) and density \(\rho>0\), while their bulk moduli may differ. Choose any real wave vector \(q\ne0\), a nonzero polarization \(p\perp q\), and displacement \(u(x)=p\,e^{iq\cdot x}\). Then \(\nabla\cdot u=0\), so the stress throughout both phases is
\[
\sigma=\lambda(x)(\nabla\cdot u)I+2\mu\,\varepsilon(u)=2\mu\,\varepsilon(u).
\]
Both displacement and stress are smooth across every interface, so displacement and traction satisfy perfect bonding regardless of interface orientation. The equation of motion reduces to
\[
-\nabla\cdot\sigma=-\mu\Delta u=\mu |q|^2u=\rho\omega^2u.
\]
For any \(\omega>0\), choose \(|q|=\omega\sqrt{\rho/\mu}\). This plane wave is a Bloch mode for the chosen lattice. Thus **every positive frequency belongs to the spectrum**, and every geometry has zero complete-gap width. In the task’s four coordinates the condition is \(r=1\) and \(e=(1+\nu_B)/(1+\nu_A)\). A Layer 3 box containing even one such point cannot admit \(G>0\). [Material definitions](../../task.md#L106) · [Continuum model](../../task.md#L160)

A statement-only clarification is sufficient: “If the two solids have the same density and shear modulus, a transverse plane wave can propagate at every positive frequency, even when their bulk moduli differ. The current zero-gap certificate recognizes the identical-material special case.” This preserves the distinction between a physical impossibility theorem and the outcomes the checker implements.

I compared both saved reports and assessed the proposed design read-only. The repairs and final replay are prospective; the reproduction claims above are the parent’s results.

**中文结论。** 两份审查的实质结论一致。修复方案可行，发布前要确认三件事：候选镜像不能另开未限额的可写卷；判分只能来自评估方选定的独立验证镜像；回执哈希只能说明文件是否匹配，回执本身还要有可信来源。物理上，只要两相的密度和剪切模量相同，横波就能在每个正频率传播，体积模量不同也无法产生完整禁带。这一点可直接写进题面，无需新增判题功能。
