# Data licence and attribution

This package contains no event data of MicroBooNE. It downloads, or helps to prepare, these two public data sets:

- MicroBooNE Collaboration, "MicroBooNE BNB Inclusive Overlay Sample (No Wire Info) large", Zenodo, 2023, DOI 10.5281/zenodo.8370883
- MicroBooNE Collaboration, "MicroBooNE BNB Electron Neutrino Overlay Sample (No Wire Info)", Zenodo, 2022, DOI 10.5281/zenodo.7261921

Both are licensed under Creative Commons Attribution 4.0 International (https://creativecommons.org/licenses/by/4.0/). If you pass on prepared files, results or figures made from them, name the MicroBooNE Collaboration and both DOIs, link the licence, and say what was changed.
The preparation changes the data as follows: event identifiers and truth are removed, both samples are mixed, events and hits are sorted, and fields are renamed (`prepare.py`).

The MicroBooNE open-data pages ask users to acknowledge the collaboration and to make software products public. MicroBooNE and Fermilab do not endorse this task or any result of it. Describe results as "using MicroBooNE open data", not as MicroBooNE results.

`split.json` lists run numbers of the two data sets, and `reference/` holds counts made from them and numbers read from figures of arXiv:2110.13978 and arXiv:2110.14080.
