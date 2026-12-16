"""Helpers shared by this field's loaders (from the lung field's, 2026-12-16): 10x readers from tar archives, the author-label -> cell-class rules, and
the final obs layout. Not a dataset (the leading underscore keeps it out of the pipeline's dataset list)."""
import gzip
import io
import re

import numpy as np
import pandas as pd

OBS = ["dataset", "donor", "sample", "region", "disease", "disease_raw", "sex", "age", "pmi", "stage",
       "author_cell_type", "species", "bmi", "hba1c", "model", "model_age"]
NUMERIC = ("age", "pmi", "stage", "bmi", "hba1c", "model_age")

# Author label -> cell class, by ordered regular expressions on the lower-cased label (first match wins). One rule set
# for every dataset of the field, so the same name always lands in the same class; each loader's AUTHOR_TO_CLASS is
# built from its own labels with it and printed, and harmonise checks it against marker genes.
CLASS_RULES = [
    (r"multiplet|doublet|low.?qual|unassigned|^unknown|^nan$|ambient|^mixed|unclassified|^none$|contaminat|\+.*\+.*doub|^co-?exp", None),
    (r"prolif|mki67|top2a|cycling", None),   # mixed lineages: excluded from classes (kept as author labels)
    (r"polyhormonal|multihormon|bihormon|ins.?gcg|gcg.?ins", None),
    (r"gamma.?delta|γδ|\bgd.?t\b", "T cells"),
    (r"mhc.?class.?ii|^mhc.?ii", "Immune (other)"),
    (r"^beta|beta.?cell|\bbeta\b|^b_|^ins\b|^ins\+|^β", "Beta"),
    (r"^alpha|alpha.?cell|\balpha\b|^a_|^gcg\b|^gcg\+|^α", "Alpha"),
    (r"^delta|delta.?cell|\bdelta\b|^d_|^sst\b|^sst\+|^δ", "Delta"),
    (r"^gamma|gamma.?cell|\bpp\b|pp.?cell|^ppy|pancreatic polypeptide", "PP"),
    (r"epsilon|ghrl", "Epsilon"),
    (r"endocrine|islet", "Endocrine (other)"),
    (r"acinar|exocrine|^prss|^cpa", "Acinar"),
    (r"duct|krt19|cftr|centroacinar", "Ductal"),
    (r"stellate|mesenchym|fibroblast|\bpsc\b|qpsc|apsc", "Stellate"),
    (r"pericyte", "Pericytes"),
    (r"endotheli|\bec\b|vascular|lymphatic", "Endothelial"),
    (r"schwann|glia", "Schwann"),
    (r"macrophage|\bmac\b|^mac|kupffer", "Macrophages"),
    (r"monocyte|^mono", "Monocytes"),
    (r"\bdc|dendritic|cdc|pdc", "Dendritic cells"),
    (r"mast|basophil", "Mast cells"),
    (r"plasma", "Plasma cells"),
    (r"\bb\b|b.?cell|b-lymph|^b_|b lymph", "B cells"),
    (r"\bnk\b|natural killer|^nk|ilc", "NK cells"),
    (r"\bt\b|t.?cell|t-lymph|^t_|cd4|cd8|treg|nkt|gamma.?delta|mait|t lymph", "T cells"),
    (r"immune|myeloid|lymphoid|leukocyte|neutrophil", "Immune (other)"),
]


def label_to_class(label):
    s = str(label).strip().lower()
    for pat, cls in CLASS_RULES:
        if re.search(pat, s):
            return cls
    return None


def author_map(labels, target):
    """Fill the loader's AUTHOR_TO_CLASS (target, in place) from its labels with CLASS_RULES; print the map."""
    target.clear()
    for lab in sorted(pd.unique(pd.Series(labels).astype(str))):
        c = label_to_class(lab)
        if c is not None:
            target[lab] = c
    unmapped = sorted(set(pd.unique(pd.Series(labels).astype(str))) - set(target))
    print("AUTHOR_TO_CLASS:", target, flush=True)
    print("labels left unmapped (excluded):", unmapped, flush=True)
    return target


def read_mtx_triplet(read):
    """read(kind) -> bytes for kind in matrix/barcodes/features(genes); returns (cells x genes CSR, barcodes, genes)."""
    import scipy.io
    m = scipy.io.mmread(io.BytesIO(_gunzip(read("matrix")))).T.tocsr()
    b = pd.read_csv(io.BytesIO(_gunzip(read("barcodes"))), sep="\t", header=None)[0].astype(str).values
    f = pd.read_csv(io.BytesIO(_gunzip(read("features"))), sep="\t", header=None)
    sym = f[1] if f.shape[1] > 1 else f[0]
    return m, b, sym.astype(str).values


def _gunzip(b):
    return gzip.decompress(b) if b[:2] == b"\x1f\x8b" else b


def finish(parts, obs_parts, genes_list, dataset, union=False):
    """Stack per-sample matrices (same genes, or the union when union=True) into an AnnData with the field's obs."""
    import anndata as ad
    import scipy.sparse as sp
    if union:
        allg = pd.Index(sorted(set().union(*[set(g) for g in genes_list])))
        fixed = []
        for m, g in zip(parts, genes_list):
            g = pd.Index(g)
            keep = ~g.duplicated()
            m = m[:, np.where(keep)[0]]
            idx = allg.get_indexer(g[keep])
            coo = m.tocoo()
            fixed.append(sp.csr_matrix((coo.data, (coo.row, idx[coo.col])), shape=(m.shape[0], len(allg))))
        parts, genes = fixed, allg
    else:
        genes = pd.Index(genes_list[0])
        for g in genes_list[1:]:
            assert list(g) == list(genes), "gene lists differ between samples"
    X = sp.vstack(parts, format="csr")
    X.data = np.rint(X.data).astype(np.float32)
    obs = pd.concat(obs_parts)
    obs["dataset"] = dataset
    for c in OBS:
        if c not in obs:
            obs[c] = np.nan if c in NUMERIC else "unknown"
    a = ad.AnnData(X, obs=obs, var=pd.DataFrame(index=genes))
    a.var_names_make_unique()
    a.obs_names_make_unique()
    return a


def summary(a):
    d = a.obs.groupby("donor", observed=True).first()
    print(f"{a.n_obs} cells, {a.n_vars} genes, {d.shape[0]} donors/animals", flush=True)
    print(d["disease"].value_counts(), flush=True)
    if d["stage"].notna().any():
        print("HbA1c by disease:", d.groupby("disease", observed=True)["stage"].describe()[["count", "mean"]], flush=True)


def hba1c_stage(disease, hba1c):
    """The stage column: HbA1c for donors on the type 2 spectrum (control, preT2D, T2D), NaN for T1D / AAb / other."""
    d = pd.Series(disease).astype(str).values
    h = pd.to_numeric(pd.Series(hba1c), errors="coerce").values
    return np.where(np.isin(d, ["control", "preT2D", "T2D"]), h, np.nan)
