"""Gene signatures for fasolino2022 claims (claims/SIGNATURES.md).

Sources (raw/supplements/fasolino2022/, the publisher's copies, Springer static-content; MOESM n = Table S(n-2),
checked against the table legends of the Europe PMC full text, 2026-12-16):
  MOESM6  Table S4: Beta-1 (positive logFC) vs Beta-2 (negative logFC)
  MOESM7  Table S5: Ductal-1 (positive) vs Ductal-2 (negative)
  MOESM10 Table S8: AAb+ (positive) vs control (negative), individual-cell strategy, one sheet per cluster
  MOESM12 Table S10: T1D (positive) vs control (negative), individual-cell strategy, one sheet per cluster
Columns: gene, logFC, pVal, FDR (Benjamini-Hochberg).
Named pathways with no gene table use MSigDB Hallmark v2024.1 sets.
"""
import pandas as pd

from _common import SUPP, Signatures, gmt, gmt_union, top

PAPER = "fasolino2022"
D = SUPP / PAPER
F = {n: D / f"42255_2022_531_MOESM{n}_ESM.{e}" for n, e in [(6, "csv"), (7, "csv"), (10, "xlsx"), (12, "xlsx")]}
FDR, LFC = 0.05, 1.0  # DE lists: FDR < 0.05 and |logFC| >= 1; per-cell tests make 2,000-10,000 genes FDR-significant,
# so a fold-change cut keeps lists that test something (46-1,412 genes; T1D lists stay larger than AAb+, as reported)


def table(n, sheet=None):
    d = pd.read_csv(F[n]) if sheet is None else pd.read_excel(F[n], sheet_name=sheet, index_col=0)
    d = d.dropna(subset=["gene"]).copy()
    d["a"] = d.logFC.abs()
    return d


def main():
    s = Signatures(PAPER)
    # subcluster markers: within-class states
    for claims, n, sign, state, ct, src in [(["C04"], 6, -1, "Beta-2", "Beta", "Table S4"),
                                            (["C05"], 7, 1, "Ductal-1", "Ductal", "Table S5"),
                                            (["C06"], 7, -1, "Ductal-2", "Ductal", "Table S5")]:
        d = table(n)
        t = top(d[(d.FDR < FDR) & (d.logFC * sign > 0)], "a")
        s.add(f"{state.replace('-', '')}_markers", claims, "state_markers", ct, t, stat="logFC", padj="FDR",
              cell_state=state, source=f"{F[n].name}|{src}",
              selection=f"FDR<0.05, higher in {state} than its sister cluster, top 100 by |logFC|")
    # disease DE per cluster (only the side the claim asserts)
    for claims, n, sheet, ct, kind, comp in [(["C10"], 12, "Beta-1", "Beta", "de_down", "T1D vs control"),
                                             (["C11"], 10, "Beta-1", "Beta", "de_down", "AAb+ vs control"),
                                             (["C17"], 12, "Ductal-1", "Ductal", "de_up", "T1D vs control"),
                                             (["C18"], 10, "Ductal-1", "Ductal", "de_up", "AAb+ vs control"),
                                             (["C19"], 12, "Ductal-2", "Ductal", "de_up", "T1D vs control")]:
        d = table(n, sheet)
        sign = 1 if kind == "de_up" else -1
        t = d[(d.FDR < FDR) & (d.a >= LFC) & (d.logFC * sign > 0)].sort_values("a", ascending=False)
        print(f"{claims[0]} {sheet} {comp} {kind}: {len(t)} genes "
              f"(all FDR<0.05 on that side: {((d.FDR < FDR) & (d.logFC * sign > 0)).sum()})")
        s.add(f"{sheet.replace('-', '')}_{comp.split()[0].replace('+', '')}_{kind}", claims, kind, ct, t, stat="logFC",
              padj="FDR", cell_state=sheet, comparison=comp, source=f"{F[n].name}|{sheet}",
              selection="FDR<0.05 & |logFC|>=1, individual-cell strategy; the side the claim asserts; by |logFC|")
    # named pathways: MSigDB Hallmark
    s.add("hallmark_TNFA_NFKB", ["C15", "C16"], "pathway_genes", "Beta", gmt("HALLMARK_TNFA_SIGNALING_VIA_NFKB"),
          cell_state="Beta-2", source="MSigDB h.all v2024.1|HALLMARK_TNFA_SIGNALING_VIA_NFKB",
          selection="the pathway the claim names")
    s.add("hallmark_apoptosis_inflammatory", ["C21", "C22"], "pathway_genes", "Ductal",
          gmt_union(["HALLMARK_APOPTOSIS", "HALLMARK_INFLAMMATORY_RESPONSE"]),
          source="MSigDB h.all v2024.1|HALLMARK_APOPTOSIS + HALLMARK_INFLAMMATORY_RESPONSE",
          selection="apoptosis and immune response sets; 'stress' is too broad to name one set and is not represented")
    s.add("hallmark_IFNA", ["C25"], "pathway_genes", "Ductal", gmt("HALLMARK_INTERFERON_ALPHA_RESPONSE"),
          source="MSigDB h.all v2024.1|HALLMARK_INTERFERON_ALPHA_RESPONSE",
          selection="interferon alpha/beta response (Hallmark has one type I interferon set)")
    s.unresolved(["C07"], "Hybrid population", "a population defined by co-expressed hormones (doublet-like); no "
                 "marker table, and a hormone co-expression test is not one of the re-test templates")
    s.unresolved(["C20"], "fewer DEGs in AAb+ than T1D ductal-2", "a comparison of DEG counts between two contrasts; "
                 "a direction re-test of the genes would not test it")
    s.unresolved(["C29"], "MHC class II in immune, endothelial and ductal cells", "a cell-type specificity claim; "
                 "oktopy 0.7.0 has no class-specificity test")
    return s.write()


if __name__ == "__main__":
    main()
