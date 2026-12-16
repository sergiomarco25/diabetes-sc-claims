# bandesh2026 (Bandesh et al. 2026, EMBO J; PMID 41986506, PMCID PMC13226668, doi 10.1038/s44318-026-00744-w)

## Read
Published EMBO J full text, Europe PMC JATS XML (PMC13226668, fetched 2026-12-16): abstract, synopsis, Introduction, all Results sections, figure legends 1-5, Discussion, Methods (cohort, scRNA-seq, pseudobulk, edgeR, WGCNA, statistics), data availability. The bioRxiv preprint (PMC11785113) was not needed. Supplementary files were not downloaded: the full text only lists them (Table EV1, Appendix, Datasets EV1-EV15, Source data), without legends, so the contents below are inferred from how the text cites them.

## Cohort and data
48 IIDP/Prodo cadaveric donors, isolated islets (purity >= 80%), independent of HPAP: 17 ND, 14 prediabetic (PD; HbA1c 5.7-6.4%, ADA), 17 T2D (diagnosed; mean HbA1c 7.6%; PD 5.9%; ND 5.2%). 245,878 cells after QC (mean 5,122 per donor), 10x chemistry v2/v3, 54 libraries; 14 cell types (alpha, proliferating alpha, beta, delta, gamma, epsilon, acinar, ductal, stellate, quiescent stellate, endothelial, Schwann, mast, infiltrating immune). GEO GSE221156, BioProject PRJNA913127; code Zenodo 14656366; cellxgene collection 58e85c2f-d52e-4c19-8393-b854b84d516e.
Statistics: composition by ANOVA + Tukey on per-donor percentages of endocrine cells; DE by edgeR pseudobulk (chemistry, sex, ethnicity, scaled age, scaled BMI); FDR < 5%; WGCNA on beta-cell pseudobulk.

## Supplementary tables (DE gene lists)
| name | what it holds (inferred from text citations) | counts reported |
|---|---|---|
| Table EV1 | donor metadata (age, sex, BMI, HbA1c, ancestry, viability) | 48 donors |
| Dataset EV1 | cells per donor and QC | 245,878 cells |
| Dataset EV2 | cell-type signature genes (one vs all, Seurat LR, >= 8-fold, FDR < 5%) | alpha 270, beta 272, delta 173, gamma 130, epsilon 194 |
| Dataset EV3 | enrichments of the signature genes | - |
| Dataset EV4 | sex DEGs | 112 alpha, 64 beta, 45 delta; 27 shared (26 on X/Y) |
| Dataset EV5 | cell-type counts per donor (composition) | - |
| Dataset EV6 | beta (8), alpha and delta (7 putative) subpopulations: markers and per-donor proportions | - |
| Dataset EV7 | T2D vs ND pseudobulk DE (beta cells) | 746 beta DEGs FDR < 5%; 511 with FC >= 1.5 (316 up, 195 down) |
| Datasets EV8, EV9 | the remaining glycemic-state DE results (alpha, delta, gamma; beta PD vs ND is cited as EV9) | alpha 3, delta 2, gamma 6 DEGs; PD vs ND beta 1 DEG |
| Dataset EV10 | overlap of T2D beta DEGs with 11 earlier studies | 171 reported, 340 new |
| Dataset EV11 | MSigDB enrichment of up and down beta DEGs | neuroactive ligand-receptor q = 3.9e-4 (up); vitamin A q = 1.5e-3 (down) |
| Dataset EV12 | WGCNA beta modules (24) | black, salmon, gray60 |
| Dataset EV13 | 39,972 T2D GWAS index and proxy variants | - |
| Dataset EV14 | DEG x eQTL prioritisation, 58 candidate causal genes (27 concordant), protein data | - |
| Dataset EV15 | IMPC knockout mouse glycemic phenotypes of DEGs | 198/511 tested; 13 with glycemic defects |
The exact split of EV7/EV8/EV9 across cell types and contrasts is not stated; EV7 is cited for beta T2D vs ND and for alpha, delta, gamma together with EV8 and EV9. Check the sheet names before building signatures.

## Left out
Sex-difference DEGs (direction not stated); cell-type signature genes of non-beta types (counts only); HIPP immunofluorescence concordance, doublet, batch and ambient-RNA QC (methods); shRNA functional results for individual genes beyond the three not-testable claims (FXYD2, MPP1, CD82, GLUL, GOLT1A, SGK2, PITPNM2, PDZK1 knockdown phenotypes, pseudoislet viability): summarised in the not_testable entries only; IMPC mouse phenotypes of other genes (BNIP3, SLITRK1, IRF8); the alpha-cell ER stress / hypoxia and delta hypoxia subpopulations (only beta ones kept); the top five protein-coding DEGs (PDE4B, PHLDB2, OPLAH, ELFN1, SYT1: direction not stated); the 746 vs HPAP comparison.

## Decisions
- Beta proportion is as stated in the paper: of endocrine cells (per-donor percentages), not of all cells.
- Count claims (746 DEGs, 1,305 of 1,808 ...) use direction NA and not_testable; they are not no-difference claims. True no-difference claims: PD vs ND beta, alpha/delta/gamma DEGs, delta and PP proportions, alpha/delta subpopulations, beta clusters 2-6 and 8.
- Gamma cells are PP cells (cell_type PP); epsilon cells have their own vocabulary term.
- "Prediabetic" is HbA1c-defined (5.7-6.4%) in this cohort, not clinically diagnosed.
- The 316 up / 195 down DEGs are split into two de_gene claims pointing to Dataset EV7.
