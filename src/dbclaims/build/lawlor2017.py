"""lawlor2017: Lawlor et al. 2017 (Genome Res), human islets of 5 non-diabetic and 3 type 2 diabetic organ donors
(IIDP), Fluidigm C1 single cells, NCBI GEO GSE86469
(raw/lawlor2017/GSE86469_GEO.islet.single.cell.processed.data.RSEM.raw.expected.counts.csv.gz,
GSE86469_series_matrix.txt.gz).

Counts: RSEM expected counts (genes x 638 cells), rounded to the nearest integer (expected counts are fractional).
Genes are Ensembl ids with no symbols in the file: symbols from the Cell Ranger GRCh38-2020-A feature table (the
first 10x h5 inside raw/melton2025/GSE273597_RAW.tar, 36,601 genes), then, for ids missing there, the CELLxGENE var
tables (feature_name) of raw/bandesh2026 and raw/fasolino2022 (read with h5py). Ids found in neither (retired or
renamed Ensembl genes, about 1% of the counts) are dropped; symbols that occur twice are made unique.
Cells: all 638 GEO samples (one cell each, the authors' QC-passed set). Donor = `islet unos id` (8 donors; no
pooling); sample = the C1 run (title before "_"). Disease from GEO: Non-Diabetic -> control, Type 2 Diabetic -> T2D;
age, sex, BMI from GEO, race as extra obs column; HbA1c is not released (NaN). Author labels: GEO `cell type`
(Alpha, Beta, Delta, Gamma/PP, Acinar, Ductal, Stellate, None/Other). Region `islet`, model T2D.
Yields 8 donors: control 5, T2D 3.
"""
import glob
import tarfile

import numpy as np
import pandas as pd

from oktopy.config import RAW
from dbclaims.build import _common as C
from dbclaims.build import _geo as G

D = RAW / "lawlor2017"
AUTHOR_TO_CLASS = {}


def ensembl_to_symbol():
    """Ensembl gene id -> symbol from local files: Cell Ranger features (melton2025), then CELLxGENE var tables."""
    import h5py
    maps = []
    with tarfile.open(RAW / "melton2025" / "GSE273597_RAW.tar") as tf:
        for mem in tf:
            if mem.name.endswith(".h5"):
                with h5py.File(tf.extractfile(mem), "r") as h:
                    maps.append(pd.Series(h["matrix/features/name"][:].astype(str),
                                          index=h["matrix/features/id"][:].astype(str)))
                break
    for p in sorted(glob.glob(str(RAW / "bandesh2026" / "*.h5ad"))) + sorted(glob.glob(str(RAW / "fasolino2022" / "*.h5ad"))):
        with h5py.File(p, "r") as f:
            v = f["var"]
            idx = v[v.attrs["_index"]][:].astype(str)
            fn = v["feature_name"]
            maps.append(pd.Series(fn["categories"][:].astype(str)[fn["codes"][:]], index=idx))
    mp = pd.concat(maps)
    return mp[~mp.index.duplicated()]


def load():
    import scipy.sparse as sp
    x = pd.read_csv(D / "GSE86469_GEO.islet.single.cell.processed.data.RSEM.raw.expected.counts.csv.gz", index_col=0)
    ids = x.index.astype(str).str.split(".").str[0]
    mp = ensembl_to_symbol()
    ok = ids.isin(mp.index)
    tot = x.values.sum(axis=1)
    print(f"Ensembl ids mapped to symbols: {ok.sum()} of {len(ids)}; count share dropped "
          f"{tot[~ok].sum() / tot.sum():.4f}", flush=True)
    genes = mp.reindex(ids[ok]).values
    m = sp.csr_matrix(np.rint(x.values[ok]).T.astype(np.float32))  # RSEM expected counts rounded
    cells = x.columns.astype(str)
    gt = G.series_table(D / "GSE86469_series_matrix.txt.gz").set_index("title").reindex(cells)
    assert gt["islet unos id"].notna().all(), "cells without GEO sample"
    dis_raw = gt["disease"].astype(str)
    disease = dis_raw.map({"Non-Diabetic": "control", "Type 2 Diabetic": "T2D"})
    assert disease.notna().all(), dis_raw.unique()
    obs = pd.DataFrame({
        "donor": "lawlor_" + gt["islet unos id"].astype(str).values,
        "sample": cells.str.split("_").str[0].values, "region": "islet",
        "disease": disease.values, "disease_raw": dis_raw.values,
        "sex": gt["sex"].str.lower().where(lambda s: s.isin(["male", "female"]), "unknown").values,
        "age": pd.to_numeric(gt["age"], errors="coerce").values, "pmi": np.nan, "hba1c": np.nan,
        "bmi": pd.to_numeric(gt["bmi"], errors="coerce").values,
        "author_cell_type": gt["cell type"].astype(str).values, "race": gt["race"].astype(str).values,
        "species": "human", "model": "T2D", "model_age": np.nan,
    }, index=cells)
    obs["stage"] = C.hba1c_stage(obs["disease"], obs["hba1c"])
    a = C.finish([m], [obs], [genes], "lawlor2017")
    C.author_map(obs["author_cell_type"], AUTHOR_TO_CLASS)
    C.summary(a)
    return a
