# Standard reference

**This is our own training of the public TFlaT code.** It is not a result published by its authors or by Belle II. It stands at L2, "matches the best reproducible method". L2 needs a mean ε of at least 0.97 times the unrounded mean of the three files here, 0.4175 at present (`task.md` section 9).

Three networks of the reference method (`task.md` section 10), trained with `reference/run_tflat.py` of version 1.1 on the full training file, on 2026-12-25 and 26. Each used one NVIDIA A100 with 40 GB at NERSC. Version 1.2 has the same training settings.

| Seed | ε on the test file | ε on the validation file | Epochs, best | Training events | Hours |
|---|---|---|---|---|---|
| 1 | 0.43075 | 0.43218 | 73, 53 | 715,040,256 | 9.1 |
| 2 | 0.42996 | 0.43173 | 74, 54 | 724,835,328 | 9.3 |
| 3 | 0.43061 | 0.43178 | 81, 61 | 793,400,832 | 10.1 |
| Mean | **0.43044** | 0.43190 | | | |

The standard deviation between seeds is 0.00042, or 0.10% of ε. The test file was used once, for this table.

Seed 1 was also trained for twice as many steps (2026-12-27), as section 10 asks. The best validation loss was not better (0.42548 against 0.42521), so the reference stays as it is.

| File | Content |
|---|---|
| `predictions_seed<k>.parquet` | predictions for the test file; this folder is the argument of `check.py --standard` |
| `report.json` | all metrics from `check.py`. It was made without `--standard`, so it shows L1; with this folder as the standard the result is L2 |
| `predictions_training.json`, `curves/` | training records and curves |
| `longer-training/` | training curve and summary of seed 1 with twice as many steps. This network is not part of the reference |
| `weights-sha256.txt` | hashes of the weights |
| `manifest.json`, `statement.txt`, `pip-freeze.txt` | declarations and Python packages |

**Weights:** https://huggingface.co/datasets/OpenPhysics-Bench/data-track-signature-task/tree/main/belle2-flavour-tagging-weights. Its folders `net1` to `net3` can be copied into the `--work` folder of `run_tflat.py`, which then does not train these seeds again.

**Do not train on the predictions of this folder.** They are predictions for the test events.

**The statement in `statement.txt` comes from an automated run.** No person has signed it.

**Rerunning the networks** changes the numbers a little. We reran all three on all 1,000,000 test events:

| Rerun on | RMS change of `qr`, seeds 1, 2, 3 | Largest change of `qr` | Events that change by more than 0.001 | Change of ε, relative |
|---|---|---|---|---|
| NVIDIA A100 with 40 GB, as in the training | 0.00023, 0, 0.00024 | 0.0051, 0, 0.0081 | 0.6%, 0, 0.6% | −0.0004%, 0, −0.0011% |
| NVIDIA A100 with 80 GB | 0.00023, 0.00023, 0 | 0.0051, 0.0048, 0 | 0.6%, 0.6%, 0 | −0.0004%, +0.0043%, 0 |
| A100 with 40 GB, TF32 switched off | 0.00034, 0.00036, 0.00038 | 0.0071, 0.0120, 0.0079 | 2.2%, 2.6%, 2.9% | −0.0023%, +0.0047%, +0.0039% |
| x86-64 CPU (`qr` within 0.00001 of the line above) | 0.00034, 0.00036, 0.00038 | 0.0071, 0.0120, 0.0079 | 2.2%, 2.6%, 2.9% | −0.0023%, +0.0048%, +0.0038% |

TF32 is a reduced precision that TensorFlow uses by default on an A100. A rerun is accepted if the RMS change is at most 0.001, the largest change at most 0.02 and the relative change of ε at most 0.05% in every file, and the level stays the same (`task.md` section 12). All reruns above pass.
We measured no other GPU type than the A100.
