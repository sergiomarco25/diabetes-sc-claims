"""fang2019: Fang et al. 2019 (Cell Rep), human islets of 6 non-diabetic and 3 type 2 diabetic organ donors,
Drop-seq, NCBI GEO GSE101207 (raw/fang2019/GSE101207_RAW.tar, one digital expression table per donor:
GSM*_{H1..H6,T2D1..T2D3}.down.gene_exon_tagged.cleaned.dge.txt.gz; the tar also holds ChIP and MIN6 files of the
same paper, which are not read).

Donors: the donor is the file (H1-H6 control, T2D1-T2D3 T2D); one library each, no pooling. sample = donor.
The release carries no cell labels and no donor covariates (age, sex, BMI are only in the paper), so author_cell_type
is "unknown" (harmonise labels the cells by markers) and age / sex / bmi / hba1c are unknown or NaN; stage is NaN, so
this dataset does not enter the HbA1c gradient (decision 2026-12-16).
Cell call (decision 2026-12-16, for review): the tables are already the authors' cleaned digital expression matrices,
so only a light floor is applied, >= 500 UMIs and >= 200 detected genes per barcode (_geo.MIN_UMI / MIN_GENES).
Region `islet`, model T2D, species human.
"""
import tarfile

import numpy as np
import pandas as pd

from oktopy.config import RAW
from dbclaims.build import _common as C
from dbclaims.build import _geo as G

TAR = RAW / "fang2019" / "GSE101207_RAW.tar"
AUTHOR_TO_CLASS = {}


def load():
    import scipy.sparse as sp
    parts, obs_parts, genes = [], [], []
    with tarfile.open(TAR) as t:
        members = sorted((m for m in t.getmembers() if m.name.endswith(".dge.txt.gz")), key=lambda m: m.name)
        assert len(members) == 9, [m.name for m in members]
        for m in members:
            tag = m.name.split("_", 1)[1].split(".")[0]          # H1 ... T2D3
            d = pd.read_csv(t.extractfile(m), sep="\t", index_col=0, compression="gzip")
            x = sp.csr_matrix(d.T.values.astype(np.float32))      # cells x genes
            keep = (np.asarray(x.sum(1)).ravel() >= G.MIN_UMI) & (np.diff(x.indptr) >= G.MIN_GENES)
            x = x[keep]
            bc = d.columns[keep].astype(str)
            print(f"{tag}: {d.shape[1]} barcodes, {x.shape[0]} cells kept", flush=True)
            obs_parts.append(pd.DataFrame({
                "donor": f"fang_{tag}", "sample": f"fang_{tag}", "region": "islet",
                "disease": "T2D" if tag.startswith("T2D") else "control", "disease_raw": tag,
                "author_cell_type": "unknown", "species": "human", "model": "T2D",
            }, index=[f"{tag}_{b}" for b in bc]))
            parts.append(x)
            genes.append(d.index.astype(str).values)
    a = C.finish(parts, obs_parts, genes, "fang2019", union=True)
    C.author_map(a.obs["author_cell_type"], AUTHOR_TO_CLASS)
    C.summary(a)
    return a
