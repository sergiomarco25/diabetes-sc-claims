"""Shared reader for the Mouse Islet Atlas (Hrovatin et al. 2023, Nat Metab; GEO GSE211799; CELLxGENE h5ad
raw/hrovatin2023/2cf0b367-e31b-4ab3-8557-8f2c4ac2a31a.h5ad, 301,796 cells x 30,849 genes, raw counts in raw/X, Ensembl
ids as var_names and the symbol in raw/var feature_name). The atlas holds 9 studies; this field never pools mouse
models, so each disease model is its own dataset (mia_nod, mia_stz, mia_dbdb), read here from the rows of one study.

Common rules (decisions 2026-12-16):
- study = obs `dataset` (the atlas' study label: "8-16wNOD", "mSTZ", "db/db", ...); the CELLxGENE release has no
  column named `study`. sample = obs `dataset__design__sample` (one library); every library has one CELLxGENE
  donor_id.
- Cells the atlas flags as low quality are dropped: obs `low_q` == True. This flag covers every doublet label of the
  integrated annotation (alpha+beta, beta+delta, ...), `lowQ` and the low-quality beta subtypes (lowQ, lowQ-hMT).
- author_cell_type = cell_type_reannotatedIntegrated (the atlas' integrated cell type; `E endo.` / `E non-endo.` are
  its embryo-like labels and stay unmapped); author_state = cell_subtype_beta_coarse_reannotatedIntegrated (coarse
  beta-cell states: adult, agedM, agedF, imm., chem, db/db+mSTZ, NOD-D; NaN for non-beta cells, written "nan");
  author_state_fine = cell_subtype_beta_fine_reannotatedIntegrated. The original study's own label
  (cell_type_originalDataset_unified) is kept as `author_cell_type_original`.
- Sex from obs `sex` (CELLxGENE; ground truth or data-driven per `sex_annotation`). Gene symbols are mouse; stage,
  bmi, hba1c, age, pmi NaN; species "mouse"; region "islet".
"""
import re

import numpy as np
import pandas as pd

from oktopy.config import RAW
from dbclaims.build import _common as C

H5 = RAW / "hrovatin2023" / "2cf0b367-e31b-4ab3-8557-8f2c4ac2a31a.h5ad"


def _weeks(age):
    """Atlas age strings ('8 w', '16-18 w', '182 d', '4 m') -> weeks (a range gives its midpoint)."""
    s = str(age).strip()
    m = re.match(r"([\d.]+)(?:-([\d.]+))?\s*([wdmy])", s)
    if not m:
        return np.nan
    v = float(m.group(1)) if m.group(2) is None else (float(m.group(1)) + float(m.group(2))) / 2
    return v * {"w": 1.0, "d": 1 / 7, "m": 30.44 / 7, "y": 365.25 / 7}[m.group(3)]


def load_study(dataset, study, disease_of_design, model, donor_of_sample=None, author_to_class=None):
    """Rows of one atlas study (obs `dataset` == study) whose obs `design` has a rule in disease_of_design
    (design -> disease); designs without a rule are left out (asserted to be listed in skip by the caller).
    donor_of_sample: function sample -> donor id (default: dataset + '_' + the library id)."""
    import anndata as ad
    from oktopy import h5io

    o = h5io.read_df(H5, "obs")
    st = o["dataset"].astype(str)
    design = o["design"].astype(str)
    lowq = o["low_q"].astype(str) == "True"
    in_study = st == study
    keep = in_study & design.isin(list(disease_of_design)) & ~lowq
    print(f"{dataset}: study {study}: {int(in_study.sum())} cells; designs {sorted(design[in_study].unique())}; "
          f"kept designs {sorted(disease_of_design)}; low_q dropped {int((in_study & lowq & design.isin(list(disease_of_design))).sum())}; "
          f"kept {int(keep.sum())}", flush=True)
    o = o[keep.values]
    var = h5io.read_df(H5, "raw/var")
    X = h5io.read_csr(H5, key="raw/X", rows=keep.values)
    lib = o["dataset__design__sample"].astype(str).str.split("__").str[-1]
    donor = (lib.map(donor_of_sample) if donor_of_sample else dataset + "_" + lib)
    d = o["design"].astype(str)
    obs = pd.DataFrame({
        "donor": donor.values, "sample": o["dataset__design__sample"].astype(str).values, "region": "islet",
        "disease": d.map(disease_of_design).values, "disease_raw": d.values,
        "sex": o["sex"].astype(str).replace({"nan": "unknown"}).values, "age": np.nan, "pmi": np.nan,
        "stage": np.nan, "bmi": np.nan, "hba1c": np.nan,
        "author_cell_type": o["cell_type_reannotatedIntegrated"].astype(str).values,
        "author_state": o["cell_subtype_beta_coarse_reannotatedIntegrated"].astype(str).values,
        "author_state_fine": o["cell_subtype_beta_fine_reannotatedIntegrated"].astype(str).values,
        "author_cell_type_original": o["cell_type_originalDataset_unified"].astype(str).values,
        "species": "mouse", "model": model, "model_age": o["age"].astype(str).map(_weeks).values,
        "strain": o["strain"].astype(str).values, "diabetes_model": o["diabetes_model"].astype(str).values,
        "geo": o["GEO_accession"].astype(str).values, "library": lib.values,
    }, index=o.index.astype(str))
    obs["dataset"] = dataset
    for c in C.OBS:
        if c not in obs:
            obs[c] = np.nan if c in C.NUMERIC else "unknown"
    sym = var["feature_name"].astype(str).values
    X.data = np.rint(X.data).astype(np.float32)
    a = ad.AnnData(X, obs=obs, var=pd.DataFrame({"gene_id": var.index.astype(str).values}, index=pd.Index(sym)))
    a.var_names_make_unique()
    if author_to_class is not None:
        C.author_map(obs["author_cell_type"], author_to_class)
    C.summary(a)
    print(a.obs.groupby(["disease", "disease_raw", "donor"], observed=True).size().to_string(), flush=True)
    return a
