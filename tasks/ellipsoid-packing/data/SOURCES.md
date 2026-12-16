# Sources (not redistributed)

These files were fetched on 2026-12-15 with curl and handled as untrusted
data. They were never executed. They have been removed from the package;
re-download them into a fresh empty directory if needed.

| file | origin | sha256 |
| --- | --- | --- |
| cond-mat/0403286 e-print (gzip tar: paper.tex, paper.bbl, figures/) | https://arxiv.org/e-print/cond-mat/0403286 | 33f3f69dec185c1f3cd1f762c2eda8433bb12c2eac65f5517087470d21eb59d7 |
| 1608.07697 PDF (v1, 16 pages) | https://arxiv.org/e-print/1608.07697 (served as PDF) | 2bd3dce138a75884a360badda0eb527e755fcb845e339224aa7cccdcc83bf0dd |
| its `pdftotext -layout` output (poppler) | derived | 11c52e6d577ebc5918f49aadf2af0b1af6531fce7c6be3c7cc8883748857df62 |
| Supplementary Fig. 1 raster, `pdfimages -f 11 -l 11 -j` first image (962x719) | derived | c8f084591f8f2155b008b8c68542cf61d52e74afc8a59ef5f6c2e9be34596508 |

## Kept in the package (our derived data)

`sqtr-jin2017-coordinates.json` is our verbatim transcription of the
Supplementary Data block of arXiv:1608.07697v1 (PDF pages 14-16): the
particle count, semi-axes, cell vectors, and 24 centres with semi-axis unit
vectors, all as the decimal strings printed. Attribution: Jin, Jiao, Liu,
Yuan & Li, Phys. Rev. E 95, 033003 (2017).

To re-create it:

```sh
DL=$(mktemp -d) && curl -L -o $DL/jin2017.pdf https://arxiv.org/e-print/1608.07697
shasum -a 256 $DL/jin2017.pdf          # must match the table above
pdftotext -layout $DL/jin2017.pdf $DL/jin2017.txt
cd "$DL" && python3 -I <task>/baselines/sqtr.py --extract $DL/jin2017.txt
```

To repeat the figure reading (provenance only; needs Pillow):

```sh
pdfimages -f 11 -l 11 -j $DL/jin2017.pdf $DL/fig
python3 -E <task>/baselines/digitize_jin_fig.py $DL/fig-000.jpg
```
