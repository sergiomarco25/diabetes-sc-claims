"""segerstolpe2016: Segerstolpe et al. 2016 (Cell Metab), human islets of 6 non-diabetic and 4 type 2 diabetic organ
donors (Nordic Network, Prodo), Smart-seq2 single cells, ArrayExpress E-MTAB-5061
(raw/segerstolpe2016/pancreas_refseq_rpkms_counts_3514sc.txt, E-MTAB-5061.sdrf.txt).

The table holds, per gene (symbol, RefSeq accessions), 3,514 RPKM columns followed by 3,514 count columns in the order
of its `#samples` header: only the count columns are read (rounded to integers; they are integer already). Cells: the
SDRF `single cell quality` == "OK" (2,209 cells); "OK, filtered" (submitted as low quality) and "not OK" (empty and
2-cell control wells) are dropped. Donor = SDRF `individual` (H1-H6, T2D1-T2D4; one per cell, no pooling); sample =
the plate (cell name before "_"). Disease from SDRF `disease`: normal -> control, type II diabetes mellitus -> T2D.
HbA1c from `clinical information` ("HbA1c 5.0%"; not available for H5 or H6, NaN); age, sex, BMI from the SDRF.
Author labels: `inferred cell type` (15 labels, e.g. "alpha cell", "co-expression cell"). Region `islet`, model T2D.
Yields 10 donors: control 6, T2D 4.
"""
import numpy as np
import pandas as pd

from oktopy.config import RAW
from dbclaims.build import _common as C

D = RAW / "segerstolpe2016"
AUTHOR_TO_CLASS = {}


def load():
    import scipy.sparse as sp
    with open(D / "pancreas_refseq_rpkms_counts_3514sc.txt") as h:
        cells = h.readline().rstrip("\n").split("\t")[1:]
        nfield = len(h.readline().rstrip("\n").split("\t"))
    n = len(cells)
    assert nfield == 2 + 2 * n, (nfield, n)
    sdrf = pd.read_csv(D / "E-MTAB-5061.sdrf.txt", sep="\t", dtype=str).set_index("Source Name")
    sdrf = sdrf.reindex(cells)
    assert sdrf["Characteristics [individual]"].notna().all(), "cells without SDRF row"
    keep = np.where(sdrf["Characteristics [single cell quality]"].eq("OK").values)[0]
    # counts block: columns 2+n .. 2+2n-1; one RPKM column per kept cell is read too, to check the column order
    usecols = [0] + [2 + n + i for i in keep] + [2 + i for i in keep[:50]]
    t = pd.read_csv(D / "pancreas_refseq_rpkms_counts_3514sc.txt", sep="\t", skiprows=1, header=None,
                    usecols=usecols, index_col=0, dtype={i: np.float32 for i in usecols[1:]})
    genes = t.index.astype(str).values
    counts = t[[2 + n + i for i in keep]].values
    rpkm = t[[2 + i for i in keep[:50]]].values
    assert ((counts[:, :50] > 0) == (rpkm > 0)).mean() > 0.99, "count and RPKM columns do not line up"
    assert np.allclose(counts, np.rint(counts)), "count columns are not integers"
    m = sp.csr_matrix(np.rint(counts).T.astype(np.float32))
    s = sdrf.iloc[keep]
    dis_raw = s["Characteristics [disease]"].astype(str)
    disease = dis_raw.map({"normal": "control", "type II diabetes mellitus": "T2D"})
    assert disease.notna().all(), dis_raw.unique()
    hba1c = pd.to_numeric(s["Characteristics [clinical information]"].str.extract(r"HbA1c\s*([\d.]+)")[0],
                          errors="coerce")
    cid = s.index.astype(str)
    obs = pd.DataFrame({
        "donor": "segerstolpe_" + s["Characteristics [individual]"].astype(str).values,
        "sample": cid.str.split("_").str[0].values, "region": "islet",
        "disease": disease.values, "disease_raw": dis_raw.values,
        "sex": s["Characteristics [sex]"].str.lower().where(lambda x: x.isin(["male", "female"]), "unknown").values,
        "age": pd.to_numeric(s["Characteristics [age]"], errors="coerce").values,
        "pmi": np.nan, "hba1c": hba1c.values,
        "bmi": pd.to_numeric(s["Characteristics [body mass index]"], errors="coerce").values,
        "author_cell_type": s["Characteristics [inferred cell type]"].astype(str).values,
        "species": "human", "model": "T2D", "model_age": np.nan,
    }, index=cid)
    obs["stage"] = C.hba1c_stage(obs["disease"], obs["hba1c"])
    a = C.finish([m], [obs], [genes], "segerstolpe2016")
    C.author_map(obs["author_cell_type"], AUTHOR_TO_CLASS)
    C.summary(a)
    return a
