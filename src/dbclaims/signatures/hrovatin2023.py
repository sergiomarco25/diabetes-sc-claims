"""Gene signatures for hrovatin2023 claims (claims/SIGNATURES.md).

Source: raw/supplements/hrovatin2023/42255_2023_876_MOESM3_ESM.zip (publisher), unpacked to tables/S*.xlsx:
  S3  postnatal / embryonic endocrine cell-type DE (sheets postnatal_DE_<type>: gene, logFC, padj, gene_symbol)
  S4  human T1D / T2D beta-cell DE used for the cross-species gene sets (sheets T1D_DE, T2D_DE)
  S5  markers of coarse beta-cell states (sheets NOD-D, dbdb&mSTZ, adult, ...: min_lfc over the other states)
  S7  curated beta-cell function genes and heterogeneity markers (from the literature)
  S10 NOD (T1D) and db/db + mSTZ (T2D) beta-cell DE, `hc` = the authors' DE gene group (up_4 = T1-up4, ...)
Mouse symbols are kept as given; human sets are tested in mouse data by same-symbol (case-insensitive) matching.
"""
import pandas as pd

from _common import SUPP, Signatures, top

PAPER = "hrovatin2023"
T = SUPP / PAPER / "tables"


def xl(n, sheet):
    return pd.read_excel(T / f"S{n}.xlsx", sheet_name=sheet)


def main():
    s = Signatures(PAPER)
    # postnatal cell-type markers (S3)
    for claim, sheet, ct in [("C03", "postnatal_DE_alpha", "Alpha"), ("C04", "postnatal_DE_beta", "Beta"),
                             ("C06", "postnatal_DE_gamma", "PP")]:
        d = xl(3, sheet).dropna(subset=["gene_symbol"])
        t = top(d[(d.padj < 0.05) & (d.logFC > 0)], "logFC")
        s.add(f"{ct}_postnatal_markers", [claim], "state_markers", ct, t, gene="gene_symbol", stat="logFC",
              padj="padj", source=f"S3.xlsx|{sheet}", selection="padj<0.05 & logFC>0, top 100 by logFC")
    # healthy adult beta-cell state markers (S5)
    d = xl(5, "adult").dropna(subset=["gene_symbol"])
    s.add("beta_adult_state_markers", ["C26"], "state_markers", "Beta", top(d[d.min_lfc > 0], "min_lfc"),
          gene="gene_symbol", stat="min_lfc", cell_state="healthy adult", source="S5.xlsx|adult",
          selection="markers of the healthy adult state (min logFC vs every other state > 0), top 100 by min_lfc")
    # maturity and insulin genes (S7, the authors' curated literature lists; Fig. 4d shows a subset)
    het, fun = xl(7, "beta_heterogeneity_markers"), xl(7, "beta_function_genes")
    genes = pd.concat([het[het.subtype.eq("mature")].gene_name,
                       fun[fun.function.isin(["insulin synthesis and processing", "insulin secretion"])].gene_name])
    t = pd.DataFrame({"gene": genes.dropna().astype(str).str.strip().drop_duplicates()})
    s.add("beta_maturity_insulin_genes", ["C13", "C14"], "pathway_genes", "Beta", t,
          source="S7.xlsx|beta_heterogeneity_markers (mature) + beta_function_genes (insulin synthesis/secretion)",
          selection="authors' curated maturity and insulin genes, human and mouse symbols")
    # human T2D / T1D beta-cell DE sets scored in mouse models (S4)
    for name, sheet, claims in [("human_T2D_beta_up", "T2D_DE", ["C17", "C18", "C19"]),
                                ("human_T1D_beta_up", "T1D_DE", ["C20"])]:
        d = xl(4, sheet).dropna(subset=["gene_symbol"])
        d = d[d.padj < 0.05]
        g = d.groupby("gene_symbol").logFC.agg(["min", "max"])
        up = g[g["min"] > 0].sort_values("max", ascending=False).reset_index()  # up in every human dataset listing it
        print(f"{sheet}: {len(up)} genes up (padj<0.05), {int((g['max'] < 0).sum())} down, "
              f"{int(((g['min'] < 0) & (g['max'] > 0)).sum())} discordant across datasets dropped")
        s.add(name, claims, "de_up", "Beta", up, gene="gene_symbol", stat="max",
              comparison=f"human {sheet.split('_')[0]} vs non-diabetic", source=f"S4.xlsx|{sheet}",
              selection="padj<0.05 & logFC>0 in every human dataset that lists the gene")
    # NOD DE gene group T1-up4 (S10)
    d = xl(10, "T1D_DE")
    t = d[d.hc.eq("up_4")].sort_values("log2fc", ascending=False)
    s.add("NOD_beta_T1up4", ["C44"], "de_up", "Beta", t, gene="gene_symbol", stat="log2fc", padj="qval",
          cell_state="T1-up4", comparison="NOD diabetic vs healthy", source="S10.xlsx|T1D_DE",
          selection="DE gene group up_4 (T1-up4), all genes")
    s.unresolved(["C07"], "Spock3 in delta cells", "a single-gene cell-type specificity claim; oktopy 0.7.0 has no "
                 "class-specificity test")
    s.unresolved(["C16", "C21"], "stronger in NOD than in db/db and mSTZ", "a comparison between models; a direction "
                 "re-test in each model would not test it")
    s.unresolved(["C24", "C25", "C28", "C30", "C32", "C34", "C35", "C36", "C55", "C56", "C57"],
                 "cross-dataset translation, state structure, co-localisation or DEG overlap",
                 "not a gene-direction or state-existence claim, or the contrast is not available")
    s.unresolved(["C29", "C33", "C37", "C38", "C46", "C58", "C60", "C61", "C62"], "pooled-model or sex DE groups",
                 "the claim's contrast is not available (pooled db/db + mSTZ, NOD and T2D models pooled, or aged sex); "
                 "a gene list would not be tested")
    return s.write()


if __name__ == "__main__":
    main()
