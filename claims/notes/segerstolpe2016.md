# segerstolpe2016 - Segerstolpe et al. 2016, Cell Metab 24:593 (PMID 27667667, PMC5069352, doi 10.1016/j.cmet.2016.08.020)

## What was read
Full text from Europe PMC (PMC5069352): abstract, all Results sections, figure legends (Fig. 1-7), Experimental Procedures, accession numbers.
Not read: Document S1 (Supplemental Experimental Procedures, Fig. S1-S7) and the Excel tables themselves; claims rely on the main text and legends. Donor table (Fig. 1A: age, sex, BMI, HbA1c) is an image, not in the XML.

## Design
Human islets from Prodo Labs, cultured 4 days; 10 donors (6 healthy, 4 T2D; text: "six healthy and four T2D donors"); Smart-seq2 on FACS-sorted cells in 384-well plates; ~350 cells per donor; 3,386 sequenced, 2,209 kept. HiSeq 2000, 43 bp; RPKM via rpkmforgenes (hg19). Whole-islet RNA-seq for 7 donors (H3, H4, H6 and all T2D).
Cell labels (Table S1): alpha 886, beta 270, gamma/PP, delta, epsilon 7, acinar 185, ductal 386, stellate 54, endothelial 16, mast 7, MHC class II 5, unclassified exocrine 2; excluded: "co-expression" 39 (likely doublets), "unclassified endocrine" 41. Endocrine n = 1,554.
Statistics: cell-type markers by one-way ANOVA on the five healthy male donors; BMI correlations Spearman on the same five donors; T2D vs healthy by Kruskal-Wallis across four groups (disease x sex), Bonferroni and BH FDR alpha 0.01, sex-associated genes removed. Cells are the unit; donor not modelled.
Dissociation/FACS bias: alpha cells over- and beta cells under-represented relative to tissue.

## Left out
- Functional GLP1R experiments (exenatide-stimulated INS release regardless of T2D, FACS, IHC; Fig. 7B-D): no testable expression claim; only the GLP1R beta/delta expression claim is kept.
- GSIS and RNAscope validation (FAP/GCG, LEPR/SST; Table S3), PDX1/NKX6-1 FACS: folded into notes of marker claims.
- Hormone share of transcriptome (INS, PPY, SST ~50% in beta, gamma, delta; GCG, GHRL ~20%): no template.
- Cell-type counts per donor and correlation of single cells with whole islets (rho 0.86-0.92): technical.
- Rare proliferating acinar (n = 8) and ductal (n = 2) cells (Fig. S7): descriptive, genes not named.
- Statement that T2D DE genes exist in endocrine and exocrine cell types (Fig. 6A): counts are not in the text (bar graph only); no direction.
- Inter-individual variation dominating within-cell-type clustering: methods remark.
- Cell-type-agnostic vs cell-type-resolved BMI correlations (Fig. 5C): method comparison.

## Supplementary tables (Excel files on the Cell Metab site, mmc2-mmc8; also in PMC)
| table | file | content | counts reported |
|---|---|---|---|
| Table S1 | mmc2 | highly variable genes, top expressed genes per cell type, donors, whole-islet RNA-seq of donors, cell-type composition per donor, per-cell stats and cell-type classification of all cells | 2,209 cells |
| Table S2 | mmc3 | cell-type-enriched genes (ANOVA, healthy male donors), one sheet per cell type | acinar 332, ductal 408, epsilon 39; alpha/beta/gamma/delta "several hundred" in total (Fig. 2C table, image only) |
| Table S3 | mmc4 | RNAscope quantification (FAP/GCG, LEPR/SST), one sheet per donor and target | - |
| Table S4 | mmc5 | DE between subpopulations within cell types: alpha (2 clusters), beta (5 clusters), acinar (2 clusters) | 439 genes up in proliferating alpha cells |
| Table S5 | mmc6 | gene-BMI Spearman correlations per cell type and across all cells (healthy male donors), lists |rho| > 0.5 | not reported |
| **Table S6** | mmc7 | **DE healthy vs T2D per cell type (alpha, beta, gamma, delta, acinar, ductal)**, adjusted p <= 0.01, sex-associated genes removed | counts only in Fig. 6A bar graph, not in text |
| Table S7 | mmc8 | GSEA of T2D vs healthy, one sheet per cell type, FDR <= 1% | gene sets named in Fig. 6C |
Document S2 is the article with supplemental information.

## Inventory line
pmid 27667667; doi 10.1016/j.cmet.2016.08.020; modality scRNA (Smart-seq2); region islet (cultured isolated islets, Prodo); n: 6 healthy (non-diabetic) and 4 T2D donors, stated in Results text; 2,209 cells after QC (3,386 sequenced); accession ArrayExpress E-MTAB-5061 (single-cell RNA-seq), E-MTAB-5060 (whole-islet RNA-seq); author cell labels in Table S1 (all cells); reuses_data_of none.
