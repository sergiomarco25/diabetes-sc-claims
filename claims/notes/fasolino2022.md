# fasolino2022 - Fasolino et al. 2022, Nat Metab (PMID 35228745, PMCID PMC8938904, DOI 10.1038/s42255-022-00531-x)

Single-cell multi-omics (scRNA-seq, CyTOF, IMC, IF) of HPAP islets from T1D, AAb+ and non-diabetic donors.

## What was read
Full text from Europe PMC (NIH author manuscript, JATS XML): abstract, all Results sections, figure legends (main and
Extended Data), Discussion, Methods, Data availability and the list of supplementary tables. The supplementary tables
themselves (xlsx/csv on PMC) and the supplementary PDF (Figs. S1-S10) were not opened; figure-only facts (Fig. S4-S12) are
cited from text and legends only. 38 claims.

## Cohort (as stated)
scRNA-seq: 81,313 libraries/cells before QC, 69,645 after QC; 24 donors: T1D n = 5, AAb+ n = 8, control n = 11 ("Results,
first paragraph"). CyTOF: 12 donors also profiled by scRNA-seq (4 control, 4 AAb+, 4 T1D); about 7 million cells; 35 proteins.
IMC: more than 1 million cells, 143 slides, "19 donors" in the text including 11 not profiled by the other assays; the Fig. 5h
legend gives 4 T1D, 7 AAb+, 5 control (16 donors). Not reconciled. IF: control n = 3, T1D n = 2. Accession GEO GSE148073;
HPAP/PANC-DB (https://hpap.pmacs.upenn.edu/); cellxgene collection 51544e44-293b-4c2b-8c26-560678423380. Code:
github.com/GregorySchwartz/multiomics-single-cell-t1d. Reference for label transfer: EGAS00001004653 (snRNA-seq islets),
GSE145126 (Hybrid cells).
Author cell labels: Alpha, Beta-1, Beta-2, Delta, PP, Epsilon-1, Epsilon-2, Ductal-1, Ductal-2, Acinar-1/-2 (Acinar-2 appears in
Table S6), Endothelial, Stellate, Immune, Hybrid (Garnett classes plus TooManyCells clusters).

## Left out and why
- Technical statements (QC, doublet removal, clustering unaffected by age/BMI/AAb status, label transfer agreement).
- Immune cluster composition (macrophage-dominated, with stellate and Schwann cells in the 'immune' cluster); no claim.
- Overlap between AAb+ and T1D DEGs (2,896 genes, 28% for Beta-1; 25% Ductal-1; 11% Ductal-2) as a concordance claim: T1D and AAb+ were kept
  separate. The overlap numbers are quoted in the AAb+ claims. Protein folding / viral / autophagy 'common' pathways were
  left as the general statement only.
- Epsilon-1/Epsilon-2 and Immune cell DE (Extended Data Fig. 5a-c): described only in figure legends, no text conclusion.
- Beta-2 'chaperone-mediated protein folding' dysregulated in both groups: no direction, skipped.
- Discussion statements that T1D ductal cells differ from AAb+ ductal cells in MHC II: not reported separately in Results; folded into notes.
- ML cell annotation method (CyTOF/IMC), CELLEX/CELLECT method: methods only.
- Hypothesis that T1D ductal cells act as decoy receptors to inactivate CD4+ T cells: interpretation.

## Statistics
Cell-level tests dominate: Chi-squared/Fisher on pooled cell counts, edgeR on individual cells (TooManyCells; FDR < 0.05
and FC > 0.1), Metascape on at most 3,000 DE genes (cut-off 1e-6), GSEA preranked (MSigDB hallmark or user sets). The pseudobulk
alternative (muscat, edgeR; p < 0.05 and FC > 1) was computed, but the authors use the cell-level gene lists for downstream work
because pseudobulk gives few genes. Box plots across donors: D'Agostino-Pearson normality then Kruskal-Wallis or one-way ANOVA.
Donor numbers are small (5 T1D); gene counts such as 9,512 down genes reflect cell-level pseudo-replication.
Authors acknowledge the pseudobulk vs mixed-model debate in the Discussion.

## Supplementary tables (PMC: NIHMS1772547-supplement-Table_S*.xlsx/csv; names as in the paper)
| table | contents | notes |
|---|---|---|
| S1 | donor clinical information | needed for anti-GAD titres (also Table 1 of the paper) |
| S2 | donor HLA typing | |
| S3 | scRNA-seq summary statistics | |
| S4 | DE Beta-1 vs Beta-2 (positive FC = Beta-1) | cluster-vs-cluster, csv |
| S5 | DE Ductal-1 vs Ductal-2 | csv |
| S6 | DE Ductal-2 vs Acinar-2 | csv |
| S7 | DE Epsilon-1 vs Epsilon-2 | csv |
| S8 | DE AAb+ (positive FC) vs Control, individual cells strategy | one list per cell type (sheets not inspected) |
| S9 | DE T1D (positive FC) vs AAb+, individual cells | |
| S10 | DE T1D (positive FC) vs Control, individual cells | |
| S11 | DE AAb+ vs Control, pseudobulk | muscat/edgeR |
| S12 | DE T1D vs AAb+, pseudobulk | |
| S13 | DE T1D vs Control, pseudobulk | |
| S14 | 1,473 genes correlated with GAD titre in Beta-1 of GAD+ AAb+ donors | columns gene, logFC, pval, FDR |
| S15 | CyTOF antibody panel | |
| S16 | IMC antibody panel | |
| S17 | Garnett marker file (17 cell types) | marker genes for author cell labels |
Columns in S8-S13: gene (NCBI symbol), logFC, pval, FDR. Sheet names were not read from the files; check on download.

## Reported DEG counts (cell-level edgeR, versus Control)
Beta-1: T1D 9,512 down, AAb+ 3,666 down, 2,896 (28%) shared. Beta-2: 283 up genes shared (4%), very few down. Ductal-1: T1D 7,175 up,
AAb+ 4,371 up, 2,283 (25%) shared. Ductal-2: T1D 6,841 up, AAb+ 1,106 up, 11% shared. Pseudobulk counts are not given in text.
Numbers for other cell types (alpha, delta, epsilon, immune) are only in Fig. S9-S10 and Extended Data Fig. 5.

## Quirks
- The Fig. 3 legend gives R2 > 0.99 for GAD correlations, the Methods Spearman > 0.9 with p < 0.05.
- Modality vocabulary has no entry for CyTOF; claims C35-C38 are tagged 'imaging' (see claim notes). CyTOF/IMC protein claims are not_testable in RNA.
- HPAP019 (AAb+ donor 1) was beta-cell enriched before capture; AAb+ composition claims are not made.
- HPAP T1D donors are long-standing disease; beta cells are scarce, and acinar and ductal shares rise by isolation purity.
