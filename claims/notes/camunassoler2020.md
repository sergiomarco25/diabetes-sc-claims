# camunassoler2020 (Camunas-Soler et al. 2020 Cell Metab; PMID 32302527, PMC7398125)

Read: full text from NCBI efetch (PMC JATS XML; Europe PMC returned HTTP 503): summary, Introduction not needed, all Results, Discussion, Methods (statistics, correlation, PS gene set), Figure 1-7 legends, Data availability. Supplementary files could not be downloaded (PMC returns HTML to curl): `NIHMS1595474-supplement-1.pdf` (Supp Figures and probably Tables S1, S3, S4, S6) and three xlsx (`-3`, `-4`, `-5`, probably S2, S5, S7). 23 claims.

Design: patch-seq (patch-clamp + Smart-seq2) of 1,369 cells from 34 donors (summary); 28 donors in the first batch (18 ND, 7 T2D, 3 excluded, Supp Table S1); 1,021 cells passed QC; 3,518 FACS cells from 14 donors (8 ND, 6 T2D) without patch-clamp; T1D cohort: 3 T1D and 3 matched ND donors, cryopreserved islets, 348 cells, 11 beta cells from 2 T1D donors. T2D beta cells from recent-onset donors (<9 years) not on insulin. Per-group cell counts are not in the text. Accession: GSE124742; code and processed data github.com/jcamunas/patchseq.

Choices
- Claims linking electrophysiology to genes (correlations, k-NN prediction, knockdown, RBP4+ electrophysiology, T2D exocytosis) are not_testable.
- Claims with a stated T2D vs ND (or T1D vs ND) expression difference are testable: exocytosis-positive gene set up and exocytosis-negative set down in T2D (geneset_shift, member genes in Supp Table S2), ETV1, NFKBIA/IL6R/IRAK1/STAT3, T1D beta and alpha genes, T1D composition.
- T1D claims are kept as T1D vs non-diabetic (never mixed with T2D); very small n (2-3 donors).
- Null claim: INS, PDX1, MAFB unchanged in T1D beta cells (direction NA).
- Left out: cell-culture and patch-seq quality controls (Supp Fig 1-2), random-forest cell-type classifier from electrophysiology (Fig 6A-D), glucose metabolism discussion, alpha Ca2+ current in T1D, claims that rest on the Discussion.

Supplementary tables (names from text; sheet names unavailable)
- Supp Table S1: donor characteristics and exclusions (ND, T2D).
- Supp Table S2: gene correlations with exocytosis in ND and T2D beta cells (bootstrapped Spearman z-scores, early/total/late/Ca-normalised exocytosis) and T2D vs ND fold changes shown in Fig 5D. This is the gene source for the T2D gene-set claims; no DEG count is reported in the text. Differential expression used Mann-Whitney U with BH (VOOM-LIMMA with sex covariate for small groups).
- Supp Table S3: donors for siRNA knockdown; S4: qPCR confirmation of knockdown.
- Supp Table S5: Predictive Set, 484 genes.
- Supp Table S6: T1D and matched control donors and cell counts; Supp Table S7: T1D vs ND differential expression for beta and alpha cells and cell-type markers (no count reported; RBP4, FFAR4 down, HLA-DMA, FAS up in beta cells).
