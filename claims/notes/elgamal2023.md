# elgamal2023 (Elgamal et al. 2023, Diabetes; PMID 37582230, PMCID PMC10588282, doi 10.2337/db23-0130)

## Read
Full text from Europe PMC JATS XML (PMC10588282, fetched 2026-12-16): abstract, highlights, Introduction, Research Design and Methods, Results (Fig. 1-3 legends), Discussion. Supplementary material (figshare doi 10.2337/figshare.23925765: Supplementary Tables 1-11, Supplementary Figs. 1-7, Supplementary Data) was not downloaded; its contents below come from the text.

## Cohort and data
HPAP (PANC-DB) isolated, cultured (about 4 days) and dissociated human islets, scRNA-seq of 67 donors downloaded (10 T1D, 17 T2D, 29 ND, 9 ND AAb+); 2 donors removed (HPAP-027, HPAP-093) leaving 65; 192,203 cells, 14 clusters, 10 cell types plus subtypes. Results state DE groups as T2D n = 17, T1D n = 10, AAb+ n = 9, ND n = 29 (these sum to 65 donors, matching the post-filter count; the Methods group counts for the 67 downloaded donors, 10+17+29+9, sum to only 65, an inconsistency in the paper). Pseudobulk DESeq2 (sex, scaled age, scaled BMI, chemistry, tissue source), FDR < 0.10; genes tested only when half of the samples per condition had >= 5 counts. Raw data on PANC-DB; processed data isletgenomics.org; code github.com/Gaulton-Lab/HPAP-scRNA-seq. No GEO accession stated.
Composition is the share of beta or alpha cells among all endocrine cells (alpha, beta, delta, gamma+epsilon), Wilcoxon rank sum; HPAP-019 excluded (beta-enriched before sequencing).

## Supplementary tables (DE gene lists)
| name | what it holds | counts reported |
|---|---|---|
| Supplementary Table 1 | donor characteristics (sex, age) | 67 donors |
| Supplementary Table 2 | batch / donor variables by cluster | - |
| Supplementary Table 3 | curated cell-type marker genes used for annotation | - |
| Supplementary Table 4 | top 10 marker genes per cell type (full lists in Supplementary Data) | - |
| Supplementary Table 5 | top 10 markers per subtype/state (full lists in Supplementary Data) | - |
| Supplementary Table 6 | T1D vs ND DEGs per cell type | 1,808 genes; beta 1,305, cycling alpha 260, alpha 35, mast 22, acinar 14 |
| Supplementary Table 7 | fgsea (GO, KEGG, Reactome) for T1D beta cells | FDR < 0.10 |
| Supplementary Table 8 | DEGs within 1 Mb of T1D / T2D fine-mapped risk loci | 98 T1D genes |
| Supplementary Table 9 | T2D vs ND DEGs per cell type | 84 genes; beta 79, plus acinar, alpha, endothelial |
| Supplementary Table 10 | fgsea for T2D beta cells | FDR < 0.10 |
| Supplementary Table 11 | overlap of alpha and beta DEGs with earlier studies | - |
AAb+ vs ND results appear in Fig. 2A (few genes) but the text does not name the table that holds them; likely within Supplementary Table 6 or the isletgenomics.org downloads. Total: 1,701 genes with significant change in at least one cell type across all conditions (FDR < 0.10).

## Left out
Reference-map and tool descriptions (CELLxGENE, ShinyCell, Azimuth), cell-type annotation markers other than beta (only used for annotation; marker lists are in Supplementary Table 4), the excluded alpha+beta cluster of 4,575 cells, sampling of 16 beta-cell genes (Supplementary Fig. 3), the claim that beta cell proportion was not associated with age of onset or disease duration (included in the note of the T1D composition claim only; not coded because no direction/statistic given), the Discussion statement that AAb+ shows no significant changes (merged into the AAb+ claim). Gamma and epsilon: the cluster is gamma+epsilon.

## Decisions
- T1D, AAb+ and T2D each have their own claims against ND; none pools disease types.
- Count statements ("1,305 of 1,808 DEGs in beta cells", "79 of 84") are direction NA / not_testable; true no-difference claims are the T2D and AAb+ beta composition claims and AAb+ DE claims.
- Alpha-share increases in T1D/T2D have no reported P value (authors attribute it to beta loss); kept as secondary.
- HPAP overlap: this paper is the HPAP islet scRNA reference; the earlier HPAP-subset studies it compares to (refs 9, 35-38) are not named in the text.
