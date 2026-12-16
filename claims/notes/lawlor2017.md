# lawlor2017 - Lawlor et al. 2017, Genome Res 27:208 (PMID 27864352, PMC5287227, doi 10.1101/gr.212720.116)

## What was read
Full text from Europe PMC (PMC5287227): abstract, all Results, figure legends (Fig. 1-5), Methods, Data access. Not read: the Supplemental Material archive (tables S1-S13, figures S1-S24, source code); Table 1 of the article (cell counts per type) was only partly extracted by the XML conversion, counts are taken from the text.

## Design
Islets from ProdoLabs or IIDP, 8 cadaveric donors (5 ND, 3 T2D; text: "five ND, three T2D"), mostly newly diagnosed T2D. Fluidigm C1 (10-17 um chips), SMARTer v1, Nextera XT, NextSeq500, GRCh37, RSEM TPM. 1,050 cells captured (622 ND, 428 T2D), 72 low-gene cells removed, 978 retained; 340 "multiple"-marker cells removed as stacked doublets, leaving 638 cells (abstract: "638 cells"). Classification by Gaussian mixture on INS, GCG, SST, PPY, KRT19, PRSS1, COL1A1: 239 alpha, 264 beta, 25 delta, 18 PP/gamma, 1 GHRL+ (epsilon), 19 stellate, 24 acinar, 27 ductal, 21 none (Table 1 numbers across all cells before doublet removal). ND-only analysis: 380 cells (168 beta, 138 alpha, 16 delta, 12 PP). T2D 258 cells. Paired bulk islet RNA-seq at three stages (baseline, intact, dissociated).
Statistics: edgeR on single-cell counts with sex as blocking factor, FDR < 5%; signature genes by pairwise comparisons intersected; ANOVA with Tukey HSD (fold change > 4) for gene lists; gage KEGG GSEA. Cells are the unit; donor not modelled beyond sex.

## DEG counts reported (T2D vs ND, FDR < 5%, text, Fig. 5)
beta 248, alpha 138, delta 24 (total 410); acinar 74, ductal 35, stellate 28 (Supplemental Fig. S23). Overlap with cell-type-agnostic analysis (Fig. 5F): 165/248 beta, 67/138 alpha, 23/24 delta missed when cell types were not separated. Validation in Wang 2016 and Segerstolpe 2016 (Supplemental Table S13): 54/77 up and 32/171 down in T2D beta; 39/60 up and 14/78 down in alpha.

## Left out
- Single-cell vs bulk correlations (R2 0.75-0.98): technical.
- 30 predicted cell-surface signature genes (Table S9): list only.
- Monogenic diabetes gene list, 197 T1D/T2D GWAS genes (Table S11) and 263 GWAS-locus genes (Table S12): counted into the genetic_enrichment claim, not split per gene.
- Numbers of delta/PP signature genes in situ beyond HADH/LEPR: folded into notes.
- Gene-count claims for the T2D vs ND DEG numbers (248/138/24/74/35/28): no direction; only named genes are claims, the lists are in Table S6.
- The statement that most DE genes are missed without cell-type separation (Fig. 5F): method comparison.
- Beta-cell-specific genes LDHB/LDHA ratio and GPD1/GPD2 comments: descriptive.
- Delta, PP/gamma and epsilon in "none" cells etc.: no claim.

## Supplementary tables (Supplemental Material zip on PMC / Genome Res site, plus GEO GSE86473)
| table | content | counts |
|---|---|---|
| S1 | donor information | 8 donors |
| S2 | sequencing statistics, cell QC | - |
| S3 | log2 CPM thresholds for marker-gene cell classification | - |
| S4 | genes used for t-SNE / clustering (ND 1824, T2D 1908, combined 2754 genes) | - |
| S5 | cell cycle phase assignments (proliferation) | - |
| **S6** | **pairwise cell-type DE results and the T2D vs ND DE per cell type** (sheet layout not visible without the file; the text cites S6 for both uses) | 410 endocrine DEGs: beta 248, alpha 138, delta 24; acinar 74, ductal 35, stellate 28 |
| S7 | cell-type signature genes at FDR 5% | 154 endocrine (61 beta, 51 alpha, 17 delta, 25 gamma); 202 exocrine (109 stellate, 31 acinar, 62 ductal) |
| S8 | GSEA KEGG per ND cell type | - |
| S9 | 30 signature genes with predicted cell-surface localisation | 30 |
| S10 | previously reported alpha/beta-specific genes and their expression here | 1683 beta, 1853 alpha reported; 115 and 75 confirmed |
| S11 | eQTL (536), monogenic and T1D/T2D GWAS (197) gene lists | 68 eQTL genes >= 4-fold in a cell type |
| S12 | GWAS-catalog SNP-nearby genes with cell-type-specific expression | 263 |
| S13 | validation of T2D DE genes in Wang 2016 and Segerstolpe 2016 | see above |
Titles of S-tables are from the in-text citations; table contents were not opened.

## Inventory line
pmid 27864352; doi 10.1101/gr.212720.116; modality scRNA (Fluidigm C1, SMARTer); region islet; n: 5 ND and 3 T2D donors, stated in Results text; 978 cells after QC (1,050 captured), 638 after doublet removal (622 ND and 428 T2D captured); accession GEO GSE86473 (processed), SRA SRP075970 and BioProject PRJNA323853 (raw); author cell labels from marker-gene Gaussian mixture classification (Supplemental Tables, GEO); reuses_data_of none (validation against Wang 2016 and Segerstolpe 2016 only).
