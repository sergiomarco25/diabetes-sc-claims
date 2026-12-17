"""wang2023: Wang G et al. 2023 (Nat Genet), human islet nuclei, 10x multiome (RNA + ATAC), NCBI GEO GSE200044
(raw/wang2023/GSE200044_10x_filtered_matrix.tar.gz: one folder per donor, 10x/<donor>/{barcodes,features,matrix}, the
matrix holding both Gene Expression and Peaks rows; GSE200044_multiome_beta_annotation.csv.gz: beta-1 / beta-2 per
beta nucleus; GSE200044_series_matrix.txt.gz: per-donor disease, age, sex, BMI, HbA1c).

Donors: the 20 multiome donors (sample id A00xx / C00xx), one library each, no pooling; donor = "wang2023_" + id,
sample = the library id. Disease from `disease state`: Non-diabetic -> control, Pre-T2D -> preT2D, T2D -> T2D;
expected 6 control, 8 preT2D, 6 T2D. The paper's other donors (snATAC only, GSE169453) have no RNA and are not used.
Only the Gene Expression rows are read; nuclei are the cell-ranger-arc filtered barcodes.
Covariates: age, sex, BMI, HbA1c per donor; stage = HbA1c (hba1c_stage). Labels: the release labels only the beta
nuclei (subtype beta_1 / beta_2); those nuclei get author_cell_type "Beta" and author_state "beta_1"/"beta_2", every
other nucleus "unknown". AUTHOR_TO_CLASS stays empty, so harmonise labels every nucleus by marker clustering (Leiden,
author_cell_type = leiden_*); the beta subtypes stay in author_state. (Until 2026-12-17 the loader filled the map from
these labels, which left 99,194 of 130,265 nuclei Unknown and every non-beta class untested.)
Region `islet`, modality multiome-RNA, model T2D.
"""
import gzip
import io
import tarfile

import numpy as np
import pandas as pd

from oktopy.config import RAW
from dbclaims.build import _common as C
from dbclaims.build import _geo as G

D = RAW / "wang2023"
AUTHOR_TO_CLASS = {}
DISEASE = {"Non-diabetic": "control", "Pre-T2D": "preT2D", "T2D": "T2D"}


def _donors():
    t = G.series_table(D / "GSE200044_series_matrix.txt.gz")
    t = t[t["title"].str.endswith("_RNA")].drop_duplicates("sample id").set_index("sample id")
    return t


def load():
    import scipy.io
    meta = _donors()
    beta = pd.read_csv(D / "GSE200044_multiome_beta_annotation.csv.gz", index_col=0).set_index("X")["subtype"]
    parts, obs_parts, genes = [], [], []
    with tarfile.open(D / "GSE200044_10x_filtered_matrix.tar.gz", "r:gz") as tf:
        files = {}
        for m in tf:          # one streaming pass (gzip tar): keep each donor's three small/large members as bytes
            if not m.isfile():
                continue
            parts_ = m.name.split("/")
            if len(parts_) != 3 or parts_[2] not in ("barcodes.tsv.gz", "features.tsv.gz", "matrix.mtx.gz"):
                continue
            files.setdefault(parts_[1], {})[parts_[2]] = tf.extractfile(m).read()
            got = files[parts_[1]]
            if len(got) < 3:
                continue
            donor = parts_[1]
            f = pd.read_csv(io.BytesIO(got["features.tsv.gz"]), sep="\t", header=None, compression="gzip")
            rna = np.where(f[2].astype(str).eq("Gene Expression").values)[0]
            mat = scipy.io.mmread(io.BytesIO(gzip.decompress(got["matrix.mtx.gz"]))).tocsr()[rna].T.tocsr()
            bc = pd.read_csv(io.BytesIO(got["barcodes.tsv.gz"]), header=None, compression="gzip")[0].astype(str).values
            del files[donor]
            if donor not in meta.index:
                print(f"{donor}: not in the series matrix, skipped", flush=True)
                continue
            r = meta.loc[donor]
            dis = DISEASE[r["disease state"]]
            ids = np.array([f"{donor}_{b}" for b in bc])
            st = beta.reindex(ids)
            hba1c = float(r["hba1c"]) if r["hba1c"] not in ("", "NA") else np.nan
            obs = pd.DataFrame({
                "donor": f"wang2023_{donor}", "sample": r.get("library id", donor), "region": "islet",
                "disease": dis, "disease_raw": r["disease state"],
                "sex": {"F": "female", "M": "male"}.get(r["gender"], "unknown"),
                "age": float(r["age"]), "bmi": float(r["bmi"]), "hba1c": hba1c,
                "stage": C.hba1c_stage([dis], [hba1c])[0],
                "author_cell_type": np.where(st.notna().values, "Beta", "unknown"),
                "author_state": st.fillna("").astype(str).values,
                "species": "human", "model": "T2D",
            }, index=ids)
            print(f"{donor} ({dis}): {mat.shape[0]} nuclei, {int(st.notna().sum())} labelled beta", flush=True)
            parts.append(mat.astype(np.float32))
            obs_parts.append(obs)
            genes.append(f[1].astype(str).values[rna])
    a = C.finish(parts, obs_parts, genes, "wang2023")
    C.summary(a)
    return a
