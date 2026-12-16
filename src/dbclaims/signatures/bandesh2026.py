"""Bandesh 2026, Dataset EV7 (MOESM10): T2D vs non-diabetic pseudobulk edgeR per cell type -> beta-cell DE lists.

Selection (the paper's own threshold): FDR_edgeR < 0.05 and |FC| >= 1.5 (|logFC| >= log2 1.5), split up / down.
Checked against the paper: 316 up and 195 down in beta cells (claims C21, C22).
Usage: python -I src/dbclaims/signatures/bandesh2026.py PROJECT_ROOT
"""
import sys
from pathlib import Path

import numpy as np
import pandas as pd

ROOT = Path(sys.argv[1])
F = ROOT / "raw/supplements/bandesh2026/44318_2026_744_MOESM10_ESM.xlsx"
SEL = "FDR_edgeR<0.05 & |logFC|>=log2(1.5), T2D vs ND, Dataset EV7"
USES = {"up": "bandesh2026-C20;bandesh2026-C21", "down": "bandesh2026-C20;bandesh2026-C22"}

t = pd.read_excel(F, sheet_name="Beta", header=1)
t = t[t["Comp"].astype(str).eq("T2D-ND")]
t["gene"] = t["GeneID"].astype(str).str.split(":", n=1).str[1]
sig = t[(t["FDR_edgeR"] < 0.05) & (t["logFC_edgeR"].abs() >= np.log2(1.5))]
rows = []
for kind, part in (("up", sig[sig.logFC_edgeR > 0]), ("down", sig[sig.logFC_edgeR < 0])):
    part = part.reindex(part.logFC_edgeR.abs().sort_values(ascending=False).index)
    print(f"beta {kind}: {len(part)}")
    for r, (_, x) in enumerate(part.iterrows(), 1):
        rows.append({"signature_id": f"bandesh2026__beta_T2D_DE_{kind}", "paper": "bandesh2026",
                     "claim_ids": USES[kind], "kind": f"de_{kind}", "cell_type": "Beta", "cell_state": "",
                     "comparison": "T2D vs non-diabetic", "gene": x["gene"], "rank": r,
                     "stat": round(float(x["logFC_edgeR"]), 4), "padj": float(x["FDR_edgeR"]),
                     "source": "MOESM10|Beta", "selection": SEL})
out = pd.DataFrame(rows)
out.to_csv(ROOT / "claims/signatures/bandesh2026.tsv", sep="\t", index=False)
print(f"{len(out)} rows; all FDR<0.05 = {(t.FDR_edgeR < 0.05).sum()}")
