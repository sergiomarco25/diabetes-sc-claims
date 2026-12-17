"""Gene signatures for segerstolpe2016 claims (claims/SIGNATURES.md).

Sources (raw/supplements/segerstolpe2016/, Europe PMC supplementary files):
  mmc3.xlsx  Table S2: cell-type differential expression; sheet 'cell type specific ε-cells' lists the genes
             enriched in epsilon cells (rank, geneIDs, then mean log2 RPKM per cell type).
Table S7 (mmc8) holds GSEA results for MSigDB C2 sets by name only; the T2D pathway claims use MSigDB Hallmark sets.
"""
import pandas as pd

from _common import SUPP, Signatures, gmt

PAPER = "segerstolpe2016"
S2 = SUPP / PAPER / "mmc3.xlsx"


def main():
    s = Signatures(PAPER)
    raw = pd.read_excel(S2, sheet_name="cell type specific ε-cells", header=None)
    hdr = raw.index[raw.iloc[:, 1].astype(str).eq("geneIDs")][0]
    d = raw.iloc[hdr + 1:, :2].dropna()
    d.columns = ["rank", "gene"]
    d["gene"] = d.gene.astype(str).str.strip().str.strip("'")
    print(f"epsilon: {len(d)} genes (paper: 39)")
    s.add("epsilon_enriched", ["C15"], "state_markers", "Epsilon", d, source=f"{S2.name}|cell type specific ε-cells",
          selection="all genes the authors list as enriched in epsilon cells, in their order")
    s.add("hallmark_OXPHOS", ["C05"], "pathway_genes", "All", gmt("HALLMARK_OXIDATIVE_PHOSPHORYLATION"),
          comparison="T2D vs non-diabetic", source="MSigDB h.all v2024.1|HALLMARK_OXIDATIVE_PHOSPHORYLATION",
          selection="mitochondrial energy metabolism; protein synthesis is not represented")
    s.add("hallmark_apoptosis", ["C06"], "pathway_genes", "All", gmt("HALLMARK_APOPTOSIS"),
          comparison="T2D vs non-diabetic", source="MSigDB h.all v2024.1|HALLMARK_APOPTOSIS",
          selection="the apoptosis part; diabetic nephropathy and cytokine signalling are not represented")
    s.unresolved(["C09", "C12", "C13", "C16", "C17", "C30"], "single-gene cell-type expression",
                 "a single-gene cell-type specificity claim; oktopy 0.7.0 has no class-specificity test")
    s.unresolved(["C19"], "acinar and ductal enriched genes", "two cell types in one claim; a state test over both "
                 "classes together would mix their lineage genes")
    return s.write()


if __name__ == "__main__":
    main()
