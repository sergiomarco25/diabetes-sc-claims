"""fasolino2022: Fasolino et al. 2022 (Nat Metab), HPAP islets of 24 donors along the type 1 spectrum, CELLxGENE h5ad
(raw/fasolino2022/b984e7ba-cc0f-4fb4-a18d-af7f4aff55a7.h5ad; raw counts in raw/X, Ensembl ids, symbols in raw/var
feature_name, 65,266 cells x 25,629 genes; 10x 3' v2 and v3). GEO GSE148073 holds only 14 of the donors: not used.

Donors: every donor_id of the release (24, HPAP ids); donor = "fasolino_" + donor_id. The release has no library id;
sample = donor (one islet preparation per donor).
Disease: the authors' disease_state: Control -> control, AAB -> AAb (autoantibody-positive, CELLxGENE "normal"),
T1D -> T1D; disease_raw keeps disease_state. Yields 11 control, 8 AAb, 5 T1D donors (matches the survey).
Covariates: age from development_stage (years; children included, youngest 1 year), sex. The release carries no BMI or
HbA1c: both NaN, so stage is NaN for every donor (and would be for T1D / AAb anyway). Region `islet`.
Author labels: cell_label (14). author_cell_type is the broad type (beta_major / beta_minor -> beta; duct_major /
duct_acinar_related -> ductal; acinar / acinar_minor_mhcclassII -> acinar; stellates -> stellate); the authors' label
is kept in author_state. `hybrid` (polyhormonal, CELLxGENE "unknown") and `immune_stellates` (a mixed immune + stellate
cluster, CELLxGENE "unknown") are not given a class (excluded from cell-class analyses, kept as labels).
Counts are integers already (rint is a no-op).
"""
import numpy as np
import pandas as pd

from oktopy.config import RAW
from dbclaims.build import _common as C

H5 = RAW / "fasolino2022" / "b984e7ba-cc0f-4fb4-a18d-af7f4aff55a7.h5ad"
AUTHOR_TO_CLASS = {}
DISEASE = {"Control": "control", "AAB": "AAb", "T1D": "T1D"}
BROAD = {"acinar": "acinar", "acinar_minor_mhcclassII": "acinar", "alpha": "alpha", "beta_major": "beta",
         "beta_minor": "beta", "delta": "delta", "duct_major": "ductal", "duct_acinar_related": "ductal",
         "endothelial": "endothelial", "epsilon": "epsilon", "pp": "pp", "stellates": "stellate",
         "hybrid": "hybrid polyhormonal", "immune_stellates": "mixed immune/stellate"}


def load():
    import anndata as ad
    from oktopy import h5io

    o = h5io.read_df(H5, "obs")
    var = h5io.read_df(H5, "raw/var")
    X = h5io.read_csr(H5, key="raw/X")
    dx = o["disease_state"].astype(str)
    lab = o["cell_label"].astype(str)
    for name, vals, rule in (("disease_state", dx, DISEASE), ("cell_label", lab, BROAD)):
        unknown = sorted(set(vals) - set(rule))
        assert not unknown, f"{name} values without a rule: {unknown}"
    disease = dx.map(DISEASE).values
    donor = ("fasolino_" + o["donor_id"].astype(str)).values
    obs = pd.DataFrame({
        "donor": donor, "sample": donor, "region": "islet",
        "disease": disease, "disease_raw": dx.values,
        "sex": o["sex"].astype(str).values,
        "age": o["development_stage"].astype(str).str.extract(r"(\d+)-year")[0].astype(float).values,
        "pmi": np.nan, "stage": C.hba1c_stage(disease, np.full(len(o), np.nan)),
        "author_cell_type": lab.map(BROAD).values, "author_state": lab.values,
        "species": "human", "bmi": np.nan, "hba1c": np.nan, "model": "T1D", "model_age": np.nan,
        "assay": o["assay"].astype(str).values,
    }, index=o.index.astype(str))
    obs["dataset"] = "fasolino2022"
    sym = var["feature_name"].astype(str).values
    X.data = np.rint(X.data).astype(np.float32)
    a = ad.AnnData(X, obs=obs, var=pd.DataFrame(index=pd.Index(sym)))
    a.var_names_make_unique()
    C.author_map(obs["author_cell_type"], AUTHOR_TO_CLASS)
    C.summary(a)
    return a
