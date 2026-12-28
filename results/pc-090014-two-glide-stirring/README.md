# PC-90014: a two-glide protocol with pinned score 0.00257794

This is a numerical record improvement under criterion (a), not a continuum bound. The [protocol](submission/protocol.json) adapts Xinglang Zhang and Zhiqing Cui's [two-glide seed](https://github.com/DelicateNorman/pc-90014/blob/c70021e432a1960e36030672158bc7329557873d/submission/protocol.json) under [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/). We spectrally smoothed the starting point, reoptimized all slabs and truncated the coefficients. The adapted data are offered under CC BY 4.0.

Download Walter Lehn's [original checker](https://github.com/xallace/physics-commons-p5/blob/499cfb5c9d8282c2e0ecb1a679bb8f4900e22e66/check.py) as `check.py` beside this README. Verify its SHA-256 against [method.txt](method.txt). With Python 3.12, NumPy 2.6.0 and SciPy 1.18.1 run:

```
RSI_CHECK_THREADS=2 python check.py submission/protocol.json --quiet
python audit.py submission/protocol.json 256 80
```

[Checker output](check_output.txt) is the original verdict, including historical record fields and machine-dependent runtime. The method's `verdict.json` refers to this same output. The optional search commands generate diagnostic output locally; search logs are not included.

AI-generated work. [Work summary](log.md).
