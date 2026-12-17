# Data sources

This package does not ship the large upstream files. They are downloaded on
demand into the git-ignored `cache/` directory and verified by digest:

```sh
python3 -I tools/fetch_published.py          # downloads a 9.3 MB archive; extracts the 56,946-face body + Reshetov dyadic
python3 -I tools/fetch_published.py --all    # also the 272,971-face body
```

The script downloads the archive into a new, empty directory
(`cache/download/`). It extracts only the files listed below, checks each
SHA-256, and converts the `normals`/`offs` arrays with our own
standard-library parser (`tools/npz_to_submission.py`, run with
`python3 -I`; no numpy and no unpickling). The resulting array digests
are compared with the `input_sha256` values of the upstream certificates.
No upstream code is executed. The output goes to
`cache/derived/<name>/polyhedron.json`.

## 1. Schettini Gherardini, certified mono-monostatic polytopes

* Paper: T. Schettini Gherardini, *An explicit mono-monostatic polyhedron*,
  arXiv:2609.07827v1 (7 Sep 2026), https://arxiv.org/abs/2609.07827
* Repository: https://github.com/Tancredi-Schettini-Gherardini/certified_gomboc
* Commit: `72aabdb1dc4ab5a42c0cb9b51189778e0b82dfce`
* Archive URL:
  https://codeload.github.com/Tancredi-Schettini-Gherardini/certified_gomboc/tar.gz/72aabdb1dc4ab5a42c0cb9b51189778e0b82dfce
  (SHA-256 on 2026-12-15:
  `0f0dd675b0e414944ecf25f1ffda52a334e59e731122f6247cb42ea0c513c052`. GitHub
  does not guarantee byte-identical archives, so the per-file digests below
  decide.)

| file in repository | size | SHA-256 | array digest (= upstream certificate `input_sha256`) |
| --- | --- | --- | --- |
| `LICENSE` | 1,086 B | `caef1dcc0f005ceeb8d93673bce107df76179694d14bc1967821b2d97ae32c7d` | — |
| `data/reshetov14_dyadic.npz` | 956 B | `c6df87c123c5eb2fdbdd81252298127b13db935653674b001faf159b28571ca6` | `d75cf2f2d399c4d5680e9a3ca2499999f4ee6b4965ab1629546260f0c275cd6f` |
| `data/polytope_F56946.npz` | 1.8 MB | `d5455f1a718a590766a8e56bd1a8b5e501b12a7553d4531ca384025f8ac5eb96` | `3b9618819b380c5218f6e43fffde57baecc145648c27f1ee1cfc9cb3d22e438f` |
| `data/polytope_F272971.npz` | 8.7 MB | `f872dc40d46e016917e5bfde48a8948792d0be213291907dec7e1ff613c0816c` | `93a20586d6bb77d8a0be613f70a3d41c7f37da25044355a0ac8d950529b3cd2a` |

The array digest is SHA-256 over the little-endian float64 bytes of
`normals` (M×3, C order) followed by `offs` (M).

**Licence notice.** The upstream data and code are distributed under the
MIT License:

> MIT License
>
> Copyright (c) 2026 Tancredi Schettini Gherardini
>
> Permission is hereby granted, free of charge, to any person obtaining a copy
> of this software and associated documentation files (the "Software"), to deal
> in the Software without restriction, including without limitation the rights
> to use, copy, modify, merge, publish, distribute, sublicense, and/or sell
> copies of the Software, and to permit persons to whom the Software is
> furnished to do so, subject to the following conditions:
>
> The above copyright notice and this permission notice shall be included in all
> copies or substantial portions of the Software.
>
> THE SOFTWARE IS PROVIDED "AS IS", WITHOUT WARRANTY OF ANY KIND, EXPRESS OR
> IMPLIED, INCLUDING BUT NOT LIMITED TO THE WARRANTIES OF MERCHANTABILITY,
> FITNESS FOR A PARTICULAR PURPOSE AND NONINFRINGEMENT. IN NO EVENT SHALL THE
> AUTHORS OR COPYRIGHT HOLDERS BE LIABLE FOR ANY CLAIM, DAMAGES OR OTHER
> LIABILITY, WHETHER IN AN ACTION OF CONTRACT, TORT OR OTHERWISE, ARISING FROM,
> OUT OF OR IN CONNECTION WITH THE SOFTWARE OR THE USE OR OTHER DEALINGS IN THE
> SOFTWARE.

Please cite arXiv:2609.07827 when using these data.

## 2. Reshetov's unistable bodies (shipped, small, self-derived)

`data/reshetov2014_appendix.json` (12 kB) contains the integer normals of
the 14-, 15-, 16- and 17-face bodies (only 14 and 15 are used, as controls). It also contains the paper's face
and vertex index lists, except the 16-face vertex list, which a page break
splits; only its length, 28, is recorded. The face plane of normal n is
n·x ≤ n·n.

* Source: A. Reshetov, *A unistable polyhedron with 14 faces*, Int. J.
  Comput. Geom. Appl. 24 (2014) 39–60, doi:10.1142/S0218195914500022 ;
  Appendix A.
* Author copy:
  https://research.nvidia.com/sites/default/files/pubs/2014-03_A-unistable-polyhedron/polytop-ijcga-rev2.pdf
  (SHA-256 `12ff8457d1611d8f2619043f035e21851bd4c2361f1b5af82930fe7ec5115d96`;
  the PDF is not redistributed).
* Extraction: the arrays were parsed by script from the pdftotext output
  of that PDF, not hand-typed. The 14-face normals agree entry by entry
  with the copy in the upstream repository above.

`tools/make_examples.py` derives `examples/reshetov14` and `reshetov15` (controls) from
this file. It also builds the `examples/dkl2020-*` tetrahedra and
pentahedra from the one-decimal coordinates printed in Tables 1–2 of
Domokos, Kovács, Lángi, Regős, Varga, *Balancing polyhedra*, Ars Math.
Contemp. 19 (2020) 95–124, doi:10.26493/1855-3974.2120.085 (CC BY 4.0).

## 3. Public mono-monostatic bodies from unrefereed sources (shipped, small, attributed)

These bodies are unrefereed and AI-generated. Each was extracted
statically with `tools/extract_public_body.py`: the untrusted `run.py`
was parsed with `ast.literal_eval` on top-level assignments and was never
imported or executed. The four bodies were re-verified by this checker
as (S,H,U) = (1,0,1).

| shipped file | F/E/V | source | source file SHA-256 | licence |
| --- | --- | --- | --- | --- |
| `examples/public-granaria112/polyhedron.json` (sha256 `81b91c4e…939b`) | 112/330/220 | Granaria, https://github.com/lefttosolve2/open-math-agents/pull/264534 (2026-12-12, head `72f051106342ed4701f61f6471ef738e9eac6427`). This copy is the re-encoding (`REF_PLANES`/`REF_SCALE` = 10¹⁰) in PR #286371 `run.py`. | `604b2de3c44f0d0bf7e9ed67915a7b1b835e1e35c2cf10637263f2c0650755d9` | Apache-2.0 (repository licence) |
| `examples/public-mikkola112/polyhedron.json` (sha256 `adc141c1…34d4`) | 112/330/220 | mikkolaaks0, https://github.com/lefttosolve2/open-math-agents/pull/286371 (2026-12-13, head `19ffbf6eef2c3c62e0cf0d73eb918c21fc8b2cac`), `NEW_PLANES`/`NEW_SCALE` = 10¹¹ | same file as above | Apache-2.0 (stated in the PR README) |
| `examples/public-granaria113/polyhedron.json` (sha256 `f7bcecfa…2548`) | 113/333/222 | Granaria, https://github.com/lefttosolve2/open-math-agents/pull/247861 (opened 2026-12-10, head `f62c3ce984d8a034082c23e4406a4a41790f7f8b`), `B_NUM`/`B_DEN` | `160144a29867beafc8ee6d83437aeee8e3902b3020725fda8471d06572a0c8ac` | Apache-2.0 |
| `examples/public-granaria114/polyhedron.json` (sha256 `e7c8b719…1fcb`) | 114/336/224 | Dr.Jo (F.R.Granaria AC), *A Homogeneous Mono-Monostatic Convex Polyhedron with 114 Faces and Exact Integer Certification*, Zenodo, doi:10.5281/zenodo.25061767 (2026-12-10), `run.py`, `B_NUM`/`B_DEN` | `0f4aeeba253d904ba4918be9d0e80967d360a7324c6c6d564611a15e9115f0b6` | CC BY 4.0 |

The repository `lefttosolve2/open-math-agents` is licensed Apache-2.0
(GitHub API, 2026-12-15). The Apache-2.0 licence text and a NOTICE
crediting these authors must accompany the package at publication, when
LICENSES/NOTICE are added. To reproduce, download each `run.py` from the
PR head or Zenodo record above and run, for example:

```sh
python3 -I tools/extract_public_body.py RUN.py planes NEW_PLANES NEW_SCALE OUT   # mikkolaaks0 112
python3 -I tools/extract_public_body.py RUN.py planes REF_PLANES REF_SCALE OUT   # Granaria 112 (copy)
python3 -I tools/extract_public_body.py RUN.py polar B_NUM B_DEN OUT             # Granaria 113 / 114
```

Then compare the printed `output_sha256` with the table.



## 4. Regős (2025) lattice bodies (shipped, small, attributed; controls)

`examples/regos2025-P2`, `-P3` and `-PB` contain the integer vertex
coordinates of Tables 1–3 of K. Regős, *Homogeneous, Monostatic Lattice
Polyhedra, or the Magic Pyramid with 17 Sides*, Építés –
Építészettudomány 53 (2025) 203–217, doi:10.1556/096.2025.00142, CC BY
4.0. They were read from https://real.mtak.hu/229740/1/096-article-p203.pdf
(SHA-256 `e5efd3aa9307157dc31d35da31a0d6a768bc4dce4e4e26be939de992b71e1b57`)
by parsing the pdftotext output, and were not hand-typed. The checker
verdicts are P₂ (2,1,1), P₃ (3,2,1) and P_B (1,2,3), each with
F = V = 18. None is mono-monostatic.
