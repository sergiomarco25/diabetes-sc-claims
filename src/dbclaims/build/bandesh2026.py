"""bandesh2026: Bandesh et al. 2026 (EMBO J), GSE221156, IIDP / HPAP islets from 48 donors along the type 2 spectrum,
CELLxGENE h5ad (raw/bandesh2026/464a2c70-ebab-48c2-818d-be44c0a9c29e.h5ad; raw counts in raw/X, Ensembl ids, symbols in
raw/var feature_name, 245,878 cells x 26,936 genes; 10x 3' v2 and v3).

Donors: every donor_id of the release (48; one `Islet` id each). GEO pools two donors in some libraries; the CELLxGENE
release carries a per-cell donor, and each of its 66 LibraryID values holds a single donor (26 come from multiplexed
runs), so nothing is dropped. donor = "bandesh_" + donor_id; sample = LibraryID.
Disease: CELLxGENE `disease`: normal -> control, prediabetes syndrome -> preT2D, type 2 diabetes mellitus -> T2D;
disease_raw keeps the CELLxGENE label. Yields 17 control, 14 preT2D, 17 T2D donors (matches the survey).
Covariates: age from development_stage (years), sex, BMI and HbA1c per donor (constant within donor); stage = HbA1c via
hba1c_stage. Region `islet`. Medication, Center, Purity, Viability kept as extra obs.
Author labels: Annotated_Clusters (14). author_cell_type is the broad type (Activated_Stellate -> Stellate,
Proliferating_Alpha -> Alpha); the authors' own label is kept in author_state. No beta subpopulation labels are in the
release. Counts are integers already (rint is a no-op).
"""
import numpy as np
import pandas as pd

from oktopy.config import RAW
from dbclaims.build import _common as C

H5 = RAW / "bandesh2026" / "464a2c70-ebab-48c2-818d-be44c0a9c29e.h5ad"
AUTHOR_TO_CLASS = {}
DISEASE = {"normal": "control", "prediabetes syndrome": "preT2D", "type 2 diabetes mellitus": "T2D"}
BROAD = {"Activated_Stellate": "Stellate", "Proliferating_Alpha": "Alpha"}


def load():
    import anndata as ad
    from oktopy import h5io

    o = h5io.read_df(H5, "obs")
    var = h5io.read_df(H5, "raw/var")
    X = h5io.read_csr(H5, key="raw/X")
    dx = o["disease"].astype(str)
    unknown = sorted(set(dx) - set(DISEASE))
    assert not unknown, f"disease values without a rule: {unknown}"
    disease = dx.map(DISEASE).values
    hba1c = pd.to_numeric(o["HbA1c"], errors="coerce").values
    lab = o["Annotated_Clusters"].astype(str)
    obs = pd.DataFrame({
        "donor": ("bandesh_" + o["donor_id"].astype(str).str.replace(" ", "_")).values,
        "sample": o["LibraryID"].astype(str).values, "region": "islet",
        "disease": disease, "disease_raw": dx.values,
        "sex": o["sex"].astype(str).values,
        "age": o["development_stage"].astype(str).str.extract(r"(\d+)-year")[0].astype(float).values,
        "pmi": np.nan, "stage": C.hba1c_stage(disease, hba1c),
        "author_cell_type": lab.replace(BROAD).values, "author_state": lab.values,
        "species": "human", "bmi": pd.to_numeric(o["BMI"], errors="coerce").values, "hba1c": hba1c,
        "model": "T2D", "model_age": np.nan,
        "islet_id": o["Islet"].astype(str).values, "center": o["Center"].astype(str).values,
        "medication": o["Medication"].astype(str).values, "assay": o["assay"].astype(str).values,
    }, index=o.index.astype(str))
    obs["dataset"] = "bandesh2026"
    sym = var["feature_name"].astype(str).values
    X.data = np.rint(X.data).astype(np.float32)
    a = ad.AnnData(X, obs=obs, var=pd.DataFrame(index=pd.Index(sym)))
    a.var_names_make_unique()
    C.author_map(obs["author_cell_type"], AUTHOR_TO_CLASS)
    C.summary(a)
    return a
