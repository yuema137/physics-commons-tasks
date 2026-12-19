"""Express the published CMS H->mumu beam-spot ("GeoFit") muon pT correction for 2016 as a correction table,
applied after the Rochester UL2016 data scale.

Published technique: CMS, JHEP 01 (2021) 148, arXiv:2009.04363, Section 5 ("Event selection"): an analytical
correction to the muon pT proportional to pT^2 x charge x d0(beam spot). The coefficients are not in the paper;
the 2016 values used here are from public analyst code (identical in two repositories):
  MiT-HEP/ChargedHiggs src/GeoFit.cpp, PtGeo_BS_Roch (commit 9749818297, 2019-11-05)
  kondratyevd/hmumu-coffea nanoaod/corrections/geofit.py (commit bafb7a8ef9, 2021-10-14)
  pt' = pt - f(|eta|) * (dxybs * q) * pt^2 / 1e4,  f = 411.34 (|eta|<0.9), 673.40 (0.9-1.7), 1099.0 (>=1.7).
To first order in the (small) correction, q/pt' = q/pt + (f / 1e4) * dxybs, i.e. a linear dxybs term with
c = f / 1e4 1/(GeV cm). The second-order difference is checked in reference/geofit_exact_check.py.
These coefficients were derived for the pre-UL 2016 (legacy) reconstruction; applying them to UL2016 NanoAOD is
our choice, not a CMS recommendation.
Applied only for |dxybs| < 0.1 cm (v1.1, see below).
Usage: python -I reference/geofit_table.py reference/geofit_2016_rochester.json
"""
import json
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
F = {"b": 411.34, "o": 673.40, "e": 1099.0}
roch = json.load(open(os.path.join(HERE, "rochester_2016bUL.json")))["tables"][0]
edges = [-2.4, -1.7, -0.9, 0.9, 1.7, 2.4]
ce = [F["e"] / 1e4, F["o"] / 1e4, F["b"] / 1e4, F["o"] / 1e4, F["e"] / 1e4]
# v1.1: applied only for |dxybs| < 0.1 cm. For a few strongly displaced muons (|dxybs| ~ 0.15-0.2 cm, high pt,
# high |eta|) the first-order term would flip the curvature sign, which the checker refuses; such muons are not
# prompt and the beam-spot constraint does not apply to them.
dedges = [-10.0, -0.1, 0.1, 10.0]
c = [ci if j == 1 else 0.0 for ci in ce for j in range(3)]
gf = {"features": [{"name": "eta", "edges": edges}, {"name": "dxybs", "edges": dedges}],
      "a": [1.0] * 15, "b": [0.0] * 15, "linear": {"dxybs": c}}
doc = {"format": "cms-dimuon-resolution/correction-table/v1",
       "description": "Rochester UL2016 data scale + published CMS H->mumu beam-spot (GeoFit) 2016 correction, first order",
       "tables": [roch, gf]}
json.dump(doc, open(sys.argv[1], "w"), indent=1)
print("wrote", sys.argv[1], "c =", c)
