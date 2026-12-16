"""hfd2026: high-fat diet time course (Singh, Pydi et al.; GEO GSE329967, public 2026-05-25): islets of C57BL/6
mice, 10x Chromium 3' v3, one library per mouse. Source: raw/hfd2026/GSM97141{62..82}_<arm>-<W>W-<r>R_
filtered_feature_bc_matrix.h5 (21 Cell Ranger filtered matrices, mm10; the series' scATAC samples are not used).

Design: RC = regular chow (control), HFD = high-fat diet; 1R/2R/3R = replicate mice. The series matrix
(GSE329967-GPL24247_series_matrix.txt.gz) states only "HFD feeding for 8, 16 and 24 weeks, along with age-matched
controls on regular chow"; samples carry no age or sex. Reading (2026-12-16, an inference, for review): the HFD number
is weeks on diet and the RC number is age in weeks; the RC ages 14 / 22 / 30 match HFD 8 / 16 / 24 weeks on diet from
6 weeks of age, and RC 8 W is a young baseline. So model_age = age in weeks: RC = the number, HFD = 6 + weeks on diet
(14, 22, 30); `weeks_on_diet` keeps the HFD number (0 for RC).
Donors: donor = the mouse (library). 21 mice: 12 control (RC 8/14/22/30 W, 3 each), 9 HFD (8/16/24 W on diet, 3
each). Sex not reported (unknown). No author labels in the h5 files (author_cell_type "unknown"; harmonise labels by
markers). Cells: the Cell Ranger filtered barcodes, no further filter.
"""
import re

import numpy as np
import pandas as pd

from oktopy.config import RAW
from dbclaims.build import _common as C
from dbclaims.build import _geo as G

D = RAW / "hfd2026"
AUTHOR_TO_CLASS = {}
HFD_START_WEEKS = 6


def load():
    files = sorted(D.glob("GSM*_filtered_feature_bc_matrix.h5"))
    assert len(files) == 21, len(files)
    parts, obs_parts, genes = [], [], []
    for f in files:
        gsm, lib = re.match(r"(GSM\d+)_((RC|HFD)-(\d+)W-(\d)R)_", f.name).group(1, 2)
        arm, w, rep = re.match(r"(RC|HFD)-(\d+)W-(\d)R", lib).groups()
        w = int(w)
        m, bc, sym, _, _ = G.read_10x_h5(str(f))
        parts.append(m)
        genes.append(sym)
        obs_parts.append(pd.DataFrame({
            "donor": f"hfd2026_{lib}", "sample": lib, "region": "islet",
            "disease": "control" if arm == "RC" else "HFD",
            "disease_raw": f"{'regular chow, ' + str(w) + ' weeks of age' if arm == 'RC' else 'high-fat diet, ' + str(w) + ' weeks on diet'}",
            "sex": "unknown", "author_cell_type": "unknown", "species": "mouse", "model": "HFD",
            "model_age": float(w if arm == "RC" else HFD_START_WEEKS + w),
            "weeks_on_diet": float(0 if arm == "RC" else w), "geo": gsm,
        }, index=[f"{lib}_{b}" for b in bc]))
    a = C.finish(parts, obs_parts, genes, "hfd2026")
    C.author_map(a.obs["author_cell_type"], AUTHOR_TO_CLASS)
    C.summary(a)
    print(a.obs.groupby(["disease", "disease_raw"], observed=True)["donor"].nunique().to_string(), flush=True)
    return a
