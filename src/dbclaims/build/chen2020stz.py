"""chen2020stz: single high-dose streptozotocin time course (Chen et al.; GEO GSE137909): plate-based mSTRT-seq of
FACS-sorted RFP+ cells of Ngn3-Cre; Rosa26-RFP mice (lineage-traced pancreatic endocrine cells, sorted from the
pancreas). Cell composition here is the composition of sorted endocrine-lineage cells, not of islet or pancreas tissue:
composition claims about non-endocrine classes cannot be tested in it. Region "islet" (endocrine cells).
Source: raw/chen2020stz/GSE137909_UMI.txt.gz (genes x cells UMI counts, columns ID, Symbol, then one per cell named
<sample>_<well>) and GSE137909_metadata.txt.gz (one row per cell: treatment, insulin implants, time after STZ, age,
batch); sample = the cell title without its well number (17 samples, one mouse each; donor = the mouse).

Disease (decision 2026-12-16): adult untreated controls (Ngn3Cre_Control_1..3) -> control; adult STZ mice with insulin
implants at D6, D12 (2 mice), D30, D42, M2, M5, M9 (M9: implants discontinued in the last 2 months) -> STZ; STZ mice
without insulin (Ngn3Cre_STZ_M2_NoIns_1/2) and the postnatal maturation samples (P3, P12 x2, P21; untreated) -> other.
17 mice: 3 control, 8 STZ, 6 other.
model "STZ". model_age = weeks after STZ (D = days / 7, M = months x 30.44 / 7) for STZ-treated mice, NaN for others
(adult age is not given); obs `time_after_stz` keeps the authors' label and `age_raw` the age (Adult / P3 / P12 /
P21). Sex not reported (unknown). No author cell labels (author_cell_type "unknown").
"""
import numpy as np
import pandas as pd

from oktopy.config import RAW
from dbclaims.build import _common as C

D = RAW / "chen2020stz"
AUTHOR_TO_CLASS = {}


def _weeks_after(t):
    t = str(t)
    if t.startswith("D"):
        return float(t[1:]) / 7
    if t.startswith("M"):
        return float(t[1:]) * 30.44 / 7
    return np.nan


def load():
    import scipy.sparse as sp

    u = pd.read_csv(D / "GSE137909_UMI.txt.gz", sep="\t")
    meta = pd.read_csv(D / "GSE137909_metadata.txt.gz", sep="\t").set_index("title")
    cells = [c for c in u.columns if c not in ("ID", "Symbol")]
    assert set(cells) == set(meta.index), "UMI columns and metadata titles differ"
    meta = meta.loc[cells]
    vals = u[cells].values
    assert np.allclose(vals, np.round(vals)), "UMI table is not integer"
    m = sp.csr_matrix(vals.T.astype(np.float32))
    sym = u["Symbol"].astype(str).where(u["Symbol"].notna(), u["ID"].astype(str)).values
    sample = pd.Series(cells).str.replace(r"_\d+$", "", regex=True).values
    treat = meta["characteristics: Treatment"].astype(str).values
    ins = meta["characteristics: Insulin implants"].astype(str).values
    t = meta["characteristics: Time after STZ"].astype(str).values
    age = meta["characteristics: Age"].astype(str).values
    disease = np.where((treat == "Control") & (age == "Adult"), "control",
                       np.where((treat == "STZ") & (age == "Adult") & np.char.startswith(ins.astype(str), "Yes"),
                                "STZ", "other"))
    raw = [f"{s}: treatment {tr}, insulin implants {i}, time after STZ {tt}, age {ag}"
           for s, tr, i, tt, ag in zip(sample, treat, ins, t, age)]
    obs = pd.DataFrame({
        "donor": [f"chen2020stz_{s}" for s in sample], "sample": sample, "region": "islet",
        "disease": disease, "disease_raw": raw, "sex": "unknown", "author_cell_type": "unknown",
        "species": "mouse", "model": "STZ",
        "model_age": [_weeks_after(x) if d == "STZ" else np.nan for x, d in zip(t, disease)],
        "time_after_stz": t, "age_raw": age, "insulin_implants": ins,
        "batch": meta["characteristics: Batch"].astype(str).values, "sorted": "Ngn3-Cre lineage RFP+ endocrine",
    }, index=cells)
    a = C.finish([m], [obs], [sym], "chen2020stz")
    C.author_map(a.obs["author_cell_type"], AUTHOR_TO_CLASS)
    C.summary(a)
    print(a.obs.groupby(["disease", "sample"], observed=True).agg(cells=("donor", "size"), t=("time_after_stz", "first"),
                                                                     wk=("model_age", "first")).to_string(), flush=True)
    return a
