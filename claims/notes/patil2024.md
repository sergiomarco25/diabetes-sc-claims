# patil2024 - Patil et al. 2024, Cell Rep Med (PMID 38677282, PMCID PMC11148720, DOI 10.1016/j.xcrm.2024.101535)

XGBoost classification of single islet cells from HPAP T1D, AAb+ and control donors.

## What was read
Full text through NCBI efetch (Europe PMC returned 503): summary, Introduction, all Results, Discussion, Limitations, STAR Methods
(first part; ML training details skimmed), figure legends and the supplementary table list. The supplementary tables and PDF were not opened. 21 claims.

## Cohort (as stated)
50 donors: T1D n = 9, AAb+ n = 10, CTL n = 31 (Results and Methods). Cells: AAb+ 36,244, T1D 34,524, CTL 123,102 (193,870 combined,
169,027 after final processing; the text also says about 169,000). T2D donors were excluded. Cell types (scSorter, 10): acinar, alpha, beta, delta, ductal, endothelial, epsilon, immune, PP, stellate
(43,401 acinar, 47,988 alpha, 36,837 beta). Confirmatory cohort: 2 T1D vs 2 CTL donors (Table S17). Data: PANC-DB
(https://hpap.pmacs.upenn.edu/analysis, processed Seurat object); no GEO accession; code github.com/AbhijeetRPatil/ML_Islets.
Author labels available: those cell types, per cell, in the Seurat object (not in a public repository). AAb+ determined by anti-GAD.
Reuses HPAP donor data of fasolino2022 (the "first series of 24 donors", 11 CTL, 8 AAb+, 5 T1D) and an earlier Patil et al.
HPAP release (reference 20).

## What the claims are
Most results concern classifier performance and classifier-selected features. Per the task, these are described faithfully:
performance and donor-specific classifier output are `not_testable`; the 66-gene shared signature (Table S21), the HLA class I
module score and HLA class I / CXCL8 direction claims are written so they can be tested as gene sets or DE.

## Left out and why
- Comparisons of XGBoost with linear and radial SVM and naive Bayes (Fig. S3, Table S2): benchmarking.
- Reduced classifier performance for delta and immune cells (few cells).
- KEGG terms for each annotated classifier (HIV/HPV infection, cytokine signalling; Fig. 3B, S4, S5): feature-list enrichments, weakly specific; the 66-gene pathways are included.
- Lipid mRNA metabolic process, defense to external biotic, antimicrobial (Fig. 3A) for the unannotated classifier: same reason.
- HLA class II and non-HLA selection frequencies (Fig. 6B-C) as separate claims: folded into the HPAP092 claim.
- Predictions of a candidate use in early detection: aspirations (Discussion).
- The speculation that T1D-like AAb+ donors progress faster: Discussion.

## Statistics
Classifier: 5-fold CV hyperparameter search, 100 random train/test repetitions (cells, not donors), mean accuracy, sensitivity, specificity;
donor-wise LOOCV as a supplement (Fig. S8-S11). Gene ranking by robust rank aggregation (RRA, p < 0.05) and selection frequency.
Pathways: DAVID (S15, S16, S24), clusterProfiler (S18-S20). DE comparators: Wilcoxon on cells, DESeq2 on donor pseudobulk.
Cell-level (not donor-level) train/test splits mean the 99% accuracy partly reflects donor identity.

## Supplementary tables (Cell Rep Med, files mmc2-mmc25; names as in the paper)
| table | contents |
|---|---|
| Doc S1 | Figures S1-S12 |
| S1 | classifier performance (accuracy, sensitivity, specificity) by pairwise comparison, all cells and per cell type |
| S2 | XGBoost vs SVM linear, SVM radial, naive Bayes |
| S3 / S4 / S5 | ranked RRA gene lists (p < 0.05), unannotated and per annotated cell type: T1D vs CTL / T1D vs AAb+ / AAb+ vs CTL |
| S6 / S7 / S8 | unranked gene lists with selection frequency: T1D vs CTL / T1D vs AAb+ / AAb+ vs CTL |
| S9 / S10 / S11 | DE gene lists, individual-cell approach (Wilcoxon, adjusted p < 0.05): T1D vs CTL / T1D vs AAb+ / AAb+ vs CTL, unannotated and per cell type |
| S12 / S13 / S14 | DE gene lists, pseudobulk (DESeq2, adjusted p < 0.05): T1D vs CTL / T1D vs AAb+ / AAb+ vs CTL |
| S15 / S16 / S24 | GO and KEGG (DAVID) on gene lists with selection frequency > 50: T1D vs CTL (S6) / T1D vs AAb+ (S7) / AAb+ vs CTL (S8) |
| S17 | clinical information of all donors (history, BMI, age, AAb tests, HbA1c, C-peptide) |
| S18 / S19 / S20 | GO-BP and KEGG (clusterProfiler) on RRA lists S3 / S4 / S5 |
| S21 / S22 / S23 | shared RRA_combined ranked gene lists (S3 / S4 / S5 combined across cell types), with GO and KEGG |
Reported DEG counts: single-cell DE about 11,000 genes; pseudobulk DE about 10 genes (text; contrast not stated; 9 T1D vs 31 CTL). Classifier feature counts: 66 genes common to all annotated T1D vs CTL classifiers, more than 100 unique per cell type.
Sheet names were not read from the files.

## Quirks
- The abstract says "50 donors"; there is no GEO deposition.
- Fig. 4F and the beta cell claim depend on very few beta cells in T1D donors (two beta cells in HPAP021 and HPAP022).
- CXCL8 in AAb+ is high in HPAP092 only.
