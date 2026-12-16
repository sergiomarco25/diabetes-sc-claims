"""camunassoler2020: Camunas-Soler et al. 2020 (Cell Metab), human islet cells of the Alberta IsletCore, Smart-seq2
Patch-seq and sorted (FACS) cells, NCBI GEO GSE124742 (raw/camunassoler2020/GSE124742_All_human.counts.tab.gz).

Donors, disease and cell types come from the authors' own metadata (their GitHub repository, commit in SOURCE.txt):
patchclamp_wcryo_human.metadata.tab (patch-seq cells, fresh and cryopreserved) and patchclamp_FACS_human.metadata.tab
(sorted cells), joined by cell id; cell_typing_merged.csv and cell_typing_FACS_endocrine.csv give the authors' cell
type per cell. GEO's own sample characteristics carry no donor, so a cell without a row in these tables is dropped.

Disease from `DiabetesStatus`: healthy / cryo_healthy -> control, T2D -> T2D, prediabetic -> preT2D,
cryo_T1D -> T1D, T2Dreversed (a donor whose diabetes resolved after bariatric surgery) -> other. Donor =
"camunas_" + DonorID (cryopreserved donors keep their own id, e.g. cryo_R119_T1D). sample = the plate.
Covariates: Age, Sex, BMI, HbA1c per donor; stage = HbA1c for the type 2 spectrum only (hba1c_stage), so the T1D
donors never enter the gradient. model = "T1D" for the T1D donors, "T2D" otherwise.
Counts are raw read counts (Smart-seq2; integers). Region `islet`, species human.
Caveat kept in the docstring: very few cells per donor (patch-seq), and cryopreserved T1D samples differ in handling
from the fresh ones.
"""
import numpy as np
import pandas as pd

from oktopy.config import RAW
from dbclaims.build import _common as C

D = RAW / "camunassoler2020"
AUTHOR_TO_CLASS = {}
DISEASE = {"healthy": "control", "cryo_healthy": "control", "T2D": "T2D", "prediabetic": "preT2D",
           "cryo_T1D": "T1D", "T2Dreversed": "other",
           "elevated HbA1c": "other"}  # HbA1c 5.7-6.4 without a diagnosis: kept out of the contrasts (2026-12-16)


def _meta():
    cols = ["DonorID", "Cryopreserved", "DiabetesStatus", "Age", "Sex", "Body mass index (BMI):",
            "Glycated hemoglobin (HbA1c)", "plate"]
    out = []
    for f in ("patchclamp_wcryo_human.metadata.tab", "patchclamp_FACS_human.metadata.tab"):
        t = pd.read_csv(D / f, sep="\t", low_memory=False, index_col=0)
        t = t[[c for c in cols if c in t.columns]].copy()
        t["source"] = "patch-seq" if "wcryo" in f else "sorted"
        out.append(t)
    m = pd.concat(out)
    m = m[~m.index.duplicated()]
    lab = pd.concat([pd.read_csv(D / f, sep="\t", header=None, index_col=0)[1]
                     for f in ("cell_typing_merged.csv", "cell_typing_FACS_endocrine.csv")])
    m["author_cell_type"] = lab[~lab.index.duplicated()].reindex(m.index).fillna("unknown").astype(str)
    return m


def load():
    import scipy.sparse as sp
    t = pd.read_csv(D / "GSE124742_All_human.counts.tab.gz", sep="\t", index_col=0)
    m = _meta().reindex(t.columns)
    keep = m["DonorID"].notna().values & m["DiabetesStatus"].notna().values
    print(f"{t.shape[1]} cells in the matrix, {int(keep.sum())} with donor metadata", flush=True)
    t, m = t.loc[:, keep], m[keep]
    x = sp.csr_matrix(t.T.values.astype(np.float32))
    dis = m["DiabetesStatus"].astype(str).map(DISEASE)
    assert dis.notna().all(), m.loc[dis.isna(), "DiabetesStatus"].unique()
    hba1c = pd.to_numeric(m["Glycated hemoglobin (HbA1c)"], errors="coerce").values
    obs = pd.DataFrame({
        "donor": "camunas_" + m["DonorID"].astype(str).values,
        "sample": m["plate"].astype(str).values if "plate" in m else m["DonorID"].astype(str).values,
        "region": "islet", "disease": dis.values, "disease_raw": m["DiabetesStatus"].astype(str).values,
        "sex": m["Sex"].astype(str).str.lower().map({"f": "female", "m": "male"}).fillna("unknown").values,
        "age": pd.to_numeric(m["Age"], errors="coerce").values,
        "bmi": pd.to_numeric(m["Body mass index (BMI):"], errors="coerce").values,
        "hba1c": hba1c, "stage": C.hba1c_stage(dis.values, hba1c),
        "author_cell_type": m["author_cell_type"].values, "species": "human",
        "model": np.where(dis.values == "T1D", "T1D", "T2D"),
        "enrichment": m["source"].values,
    }, index=t.columns)
    a = C.finish([x], [obs], [t.index.astype(str).values], "camunassoler2020")
    C.author_map(obs["author_cell_type"], AUTHOR_TO_CLASS)
    C.summary(a)
    return a
