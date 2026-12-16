# Timing logs

Every file here was produced by the current checker, with the current
output format and the 112-face public baseline.

* `F56946.final.*`, `F272971.final.*`: the default run, which uses the
  linear-size local convexity certificate.
* `F56946.kdtree.*`: the same 56,946-face body with the local certificate
  disabled, which forces the global k-d tree fallback.

The 272,971-face k-d tree fallback took 985 s in total (939 s of it in
the certificate) on 2026-12-15, using 9.16×10⁹ of the 10¹⁰ containment
budget. That run used an earlier output format with an older baseline,
so its output was removed; only the figures above are kept.
Inputs come from `tools/fetch_published.py --all` (cache/derived/).
