# zakharov2020 (NOD islet immune time course), extraction notes

Zakharov PN et al. 2020 J Exp Med, "Single-cell RNA sequencing of murine islets shows high cellular complexity at all stages of autoimmune diabetes". PMID 32251514, PMCID PMC7971127. Extracted 2026-12-16 (40 claims). The task title was approximate; the actual title is above.

## What was read
Europe PMC full-text XML: abstract, all Results, Figure 1-8 and S1-S5 legends, Discussion (first half), Materials and methods, supplementary table legends. Not read: Tables S1-S6 themselves and figure panels (so gene lists only in figures are left as gene_source "Fig. ...").

## Design and data (for inventory)
- Female NOD/ShiLtJ mice only. Islets sorted into CD45+ leukocytes, CD45-CD31+ endothelial and CD45-CD90+ mesenchymal cells (no endocrine cells), 10x Chromium v2 (NOD 4, 8, 15 wk; NOD.Ifngr1-/-) and v3 (NOD.Rag1-/-), GRCm38. 16,702 leukocytes and 28,414 non-immune cells in total; T cells: 2,649 CD4 and 1,873 CD8; 2,031 cDCs; 5,975 macrophages.
- **Libraries pool mice (unit_of_analysis)**: "4-12 mice per one sample"; one library per time point (4, 8, 15 wk; 4 wk and 8 wk repeated in two independent experiments), one NOD.Ifngr1-/- library (8 wk), one NOD.Rag1-/- library (8-16 wk). No animal-level replicates in the scRNA data, no control strain in the time course, all statistics are cell-level (Seurat Wilcoxon, Benjamini-Hochberg). So age trends rest on one pooled library per time point.
- Bulk RNA-seq (separate experiment): FACS macrophages from NOD and C57BL/6J (B6) at 2, 4, 8, 12 wk; 3-4 biological replicates per condition, each from 6-14 pooled mice; DESeq2. Only the 12 vs 4 wk NOD contrast (1,216 up genes) and the null B6 statement became claims. The modality vocabulary has no bulk code; scRNA was used and the notes say so.
- Accession: GEO GSE141786 (scRNA-seq and bulk). Reference datasets used for annotation: GSE89555, GSE7852, GSE113624 (CD4), GSE41867, GSE83978 (CD8). reuses_data_of: none (Ferris 2017 macrophage work is cited, not re-used here).
- Author cell labels: cluster names (e.g. CD4-3(Foxp3), CD8-2(Gzma), Mac-3(Cxcl9)); supplied via the GEO record only if the processed objects were deposited (not checked; supplementary tables hold DE gene signatures).

## Left out and why
- Flow cytometry validations, ImmGen marker checks (Fig. S1D): technical validation. Non-immune clusters (endothelial, mesenchymal): the authors focus on leukocytes.
- CD4 T cell GSEA against reference datasets (Fig. 3C, S2C, S3B-C, S3G): cell identity annotation, Table S5 is reference design only.
- Population-specific signatures of CD8-3 (Junb, only 13 genes), the early effector CD8-1 vs CD8-5,7 pathway comparison (Fig. S3D,E): not stated as testable conclusions.
- Discussion speculation (peripheral priming in pancreatic lymph node, T cell specificity, relation to human T1D islets).
- The first sentences on B cells being important in diabetes (background).

## Modelling decisions
- Comparison for time-course claims: "along NOD age (4, 8, 15 wk)"; fractions are relative to all sorted islet cells (immune plus sorted non-immune), not whole islets or beta cells, so tests need datasets that contain immune cells (human insulitic islets, or mouse NOD islet datasets such as GSE117770).
- Knockout claims: "NOD.Rag1-/- vs NOD", "NOD.Ifngr1-/- vs NOD" (single libraries, different chemistry for Rag1).
- No-difference/limited-change claims (direction NA, phrased explicitly): CD8-2 CTL absolute abundance, Mac-1 (Apoe), Mac-2 (Atf3), Mac-2 in NOD.Rag1-/-, B6 macrophages bulk.
- Trajectory claim: Monocle3 with Mac-5 (Stmn1) as authors' chosen root.

## Supplementary tables (not downloaded)
| Table | Content | Reported counts / thresholds |
|---|---|---|
| Table S1 | DE genes among CD4 T cell subsets (Fig. 3) | Wilcoxon, adj. P < 0.05, log2FC > 0.3 (signatures); 2,649 CD4 T cells, populations CD4-0, 1/4/5, 2, 3, 6, 7, 8 |
| Table S2 | DE genes among CD8 T cell subsets (Fig. 4) | same thresholds; CD8-3 defined by 13 genes; 1,873 CD8 T cells |
| Table S3 | DE genes among cDC subsets (Fig. 5) | same; 2,031 cDCs |
| Table S4 | DE genes among macrophage subsets (Fig. 7) | same; 5,975 macrophages, Mac-1..5 |
| Table S5 | design of DE analyses of public reference datasets for T cell annotation | not a result |
| Table S6 | reagents, software, datasets | not a result |
The bulk macrophage DE (1,216 genes up at 12 wk vs 4 wk; Fig. 6C,E top 300 by adj. P) and the stage-1 vs stage-2 macrophage comparison (Fig. 8G) have no supplementary table. Sheet names not stated in the text.
