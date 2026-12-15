# Fixed-aperture ultrasound reception across a scan strip

Start with [the statement](TASK.md), [Chinese explanation](TASK.zh.md), [submission format](SUBMISSION-FORMAT.md), [mathematical model](MATHEMATICAL-MODEL.md) and [verification](VERIFICATION.md). Build and run using the included Dockerfile. The comparison artifact and exact improvement rule are in comparison.json.

This revision adds a continuous 9 mm by 1 mm source strip to the continuous 360–440 kHz frequency band. The fixed finite receiver and fixed-area binary aperture are evaluated by the same scalar two-leg Fresnel model.

20 tests and seven isolated-worker adversarial controls passed. The strongest reference's complete continuous enclosure was replayed in 21.12 seconds; its tighter explicit-point upper sets the strict improvement threshold. See general-controls/ and independent-audit/ for records.

Original task text/data: CC BY 4.0. Original code: Apache-2.0. Existing NOTICE and LICENSES are preserved. The Docker build installs python-flint 0.8.0 (GNU LGPL v3 or later); its FLINT/Arb dependencies retain their own open-source licenses. These libraries are dependencies, not original project code. The creator-only numerical exploration additionally uses NumPy and SciPy. No third-party paper PDF is bundled.
