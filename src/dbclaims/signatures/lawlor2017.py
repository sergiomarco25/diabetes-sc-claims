"""Gene signatures for lawlor2017 claims (claims/SIGNATURES.md).

Source: raw/supplements/lawlor2017/supp_gr.212720.116_Supplemental_Table_S7.xlsx (Europe PMC supplementary files):
one sheet per cell type, genes specific against the other two exocrine classes, with a logFC column per comparison
(e.g. Stellate-Acinar logFC, Stellate-Ductal logFC).
"""
import pandas as pd

from _common import SUPP, Signatures, top

PAPER = "lawlor2017"
S7 = SUPP / PAPER / "supp_gr.212720.116_Supplemental_Table_S7.xlsx"


def main():
    s = Signatures(PAPER)
    for claim, ct, n_paper in [("C05", "Stellate", 109), ("C06", "Acinar", 31), ("C07", "Ductal", 62)]:
        d = pd.read_excel(S7, sheet_name=f"{ct}.Signature.Genes")
        d = d.rename(columns={"Associated.Gene.Name": "gene"}).dropna(subset=["gene"])
        lfc = [c for c in d.columns if str(c).endswith("logFC")]
        assert len(lfc) == 2, (ct, list(d.columns))
        d["min_lfc"] = d[lfc].min(axis=1)
        print(f"{ct}: {len(d)} signature genes (paper: {n_paper})")
        s.add(f"{ct}_signature", [claim], "state_markers", ct, top(d, "min_lfc"), stat="min_lfc",
              source=f"{S7.name}|{ct}.Signature.Genes",
              selection="the authors' signature genes, top 100 by the smaller of the two logFCs")
    s.unresolved(["C08"], "KEGG pathways enriched in beta cells", "pathway specificity to one cell type; no KEGG "
                 "library here and oktopy 0.7.0 has no class-specificity test")
    s.unresolved(["C10", "C11", "C12", "C13"], "single-gene cell-type expression", "a single-gene cell-type "
                 "specificity claim; oktopy 0.7.0 has no class-specificity test")
    s.unresolved(["C16"], "no ST8SIA1/CD9 or Fltp beta subtypes", "absence of previously reported subtypes; the "
                 "reported genes are short lists from other studies")
    return s.write()


if __name__ == "__main__":
    main()
