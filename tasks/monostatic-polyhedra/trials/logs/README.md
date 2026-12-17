# Timing logs

Every file here was produced by the current checker, with the current
output format and the 112-face public baseline.

* `F56946.final.*`, `F272971.final.*`: the default run, which uses the
  linear-size local convexity certificate.

With the local certificate disabled (global k-d tree fallback), the 56,946-face body took 111 s and the 272,971-face body 985 s in total (939 s of it in
the certificate) on 2026-12-15, using 9.16×10⁹ of the 10¹⁰ containment
budget. Those runs used an earlier output format,
so their outputs were removed; only the figures above are kept.
Inputs come from `tools/fetch_published.py --all` (cache/derived/).
