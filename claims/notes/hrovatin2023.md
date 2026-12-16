# hrovatin2023 (Mouse Islet Atlas), extraction notes

Hrovatin K et al. 2023 Nat Metab, "Delineating mouse beta-cell identity during lifetime and in diabetes with a single cell atlas". PMID 37697055, PMCID PMC10513934, DOI 10.1038/s42255-023-00876-x. Extracted 2026-12-16 (62 claims).

## What was read
Europe PMC full-text XML (PMC10513934): abstract, all Results sections, Table 1 and 2, Fig. 1-6 legends, Extended Data Fig. 1-10 legends, Methods, Data availability. Not read: Supplementary Notes 1-11, Supplementary Tables and Supplementary Figures (not in the XML), and figure panels themselves (gene panels of Fig. 4d, 4e, 5f, 6d are not in the text, so claims citing them carry empty gene lists and say so).

## Data (for inventory)
- Atlas of 9 mouse islet scRNA-seq datasets (10x Chromium), 56 samples, 301,796 cells (102,143 beta cells). Sample = jointly processed cells; may be a single animal or pooled animals ("Each sample contains islets from multiple mice"). Many datasets pool animals (aged: 2 male + 2 female pooled before FACS; 4m: 6 males pooled).
- Datasets: Embryonic GSE132188 (4 samples), P16 GSE161966 (3), 4m GSE211796 (4, new), Aged GSE211795 (3, new), mSTZ GSE128565 (7 samples; 1 healthy control, 1 untreated mSTZ, rest treated), db/db GSE174194 (8; 2 control, 2 db/db sham, rest treated), 5wNOD GSE144471 (3), 8-16wNOD GSE117770 (9: healthy 8 wk n=3, diabetic 14 and 16 wk n=6), Chem GSE142465 (15 samples). New data and atlas in GEO super-series GSE211799; cellxgene collection 296237e2-393d-4e31-b590-b03f74ac5070; code https://github.com/theislab/mouse_cross-condition_pancreatic_islet_atlas.
- Validation (not in atlas): mouse GSE137909 (Feng, STZ), GSE83146; human GSE148073 (T1D), GSE81608, GSE198623, GSE81547, GSE86469, GSE124742, GSE164875, GSE101207, GSE154126, GSE83139.
- reuses_data_of: the atlas re-uses seven published datasets (Table 1 reference numbers: embryonic ref 60, P16 ref 79, mSTZ ref 30, db/db ref 23 (in-house), 5wNOD ref 176, 8-16wNOD ref 27 (Thompson et al.), Chem ref 28) plus human and mouse validation datasets; author names for refs other than 27 not verified from the text.
- Author cell labels: atlas-level re-annotation (cell types, coarse and fine beta-cell states, low-quality and doublet labels) in the deposited atlas (GEO GSE211799, cellxgene) and Supplementary Table 2.

## Left out and why
- Technical integration benchmarks (scIB, scVI vs scArches), ambient RNA handling, Moran's I metric, gene-programme method development: methods.
- The statement that expression changes in UPR, ROS defence and senescence genes occur in all three models (Fig. 4d): no gene list or direction in the text.
- Shared human heterogeneity genes (Tm4sf4, Clu; Fos, Herpud1, Rgs4): listed only as overlap with another paper's meta-analysis.
- Treatment effects (VSG, insulin, GLP-1, estrogen) and the chemical-stress dataset: discussed only in Supplementary Notes.
- Speculation that the intermediate state reflects treatment or progression (the authors say it is unclear).

## Modelling decisions
- Each model is its own comparison: "STZ vs control" (the paper's mSTZ = multiple low-dose; Feng uses single high dose, kept in separate claims), "db/db vs control (db/+)", "NOD vs control (8 wk healthy vs 14-16 wk diabetic)". The authors themselves pool db/db and mSTZ as "T2D model" / "db/db + mSTZ" in the DEG, coarse-state and endocrine edgeR analyses; these claims carry "pooled by authors" in `comparison` and `notes`. One claim (gene group 1 activity, Extended Data Fig. 9b) pools NOD, db/db and mSTZ ("diabetes model"); kept as written and flagged.
- NOD design is confounded: healthy = 8-week samples, diseased = 14 and 16 weeks (same strain, no control strain).
- Mouse-to-human claims (Fig. 4e gene sets, Extended Data Fig. 6e,f markers, Extended Data Fig. 10b DEG groups) have comparison written for the human side where testable; the human-derived gene sets (32 T1D, 59 T2D genes) are in Supplementary Table 4.
- Embryonic-only claims and embedding/reference-mapping statements are `not_testable`.
- Direction NA is used for non-directional overlap claims (Fig. 6b) in addition to true no-difference claims (T2D sets not up in NOD; T1D sets lacking in mSTZ; P16 sex null; human translation inconsistent); `notes` states which is which.
- unit_of_analysis: gene-set comparisons use cell-level Mann-Whitney U; beta-cell DEGs are cell-level diffxpy Wald tests along a MELD disease score (samples not modelled); endocrine-cell DEGs are edgeR on metadata-based pseudobulk per sample (10 healthy, 6 NOD, 3 db/db + mSTZ samples). Protein validation: three animals per group, qualitative.

## Supplementary tables (not downloaded; names from the text and Methods)
| Table | Content | Reported DEG counts / thresholds |
|---|---|---|
| Supplementary Table 1 | sample metadata (sex, age, condition) | 56 samples |
| Supplementary Table 2 | atlas cell-type and beta-cell state annotation incl. low-quality and doublet clusters | 617 Schwann cells; 853 lowQ cells; 9,966 doublets |
| Supplementary Table 3 | embryonic and postnatal endocrine cell-type markers | edgeR FDR < 0.05, logFC > 1.5 vs all other types; 52 postnatal, 4 embryonic samples |
| Supplementary Table 4 | human T1D (32 genes) and T2D (59 genes) beta-cell genes upregulated across datasets, enriched gene sets, plus literature sets | FDR < 0.25, logFC > 0.5 in at least half of the datasets (scanpy t-test) |
| Supplementary Table 5 | markers of coarse beta-cell states (conserved across datasets) | FDR < 0.1, logFC > 0 in all datasets, relative expression > 0.7 |
| Supplementary Table 6 | gene programmes (27 GPs, 14-228 genes) membership and enrichment | n/a |
| Supplementary Table 7 | literature beta-cell heterogeneity markers | n/a |
| Supplementary Table 8 | five gene groups of genes variable within healthy samples | n/a |
| Supplementary Table 9 | endocrine-cell DEGs and enrichment, NOD vs healthy and db/db + mSTZ vs healthy, in alpha, beta, PP, delta cells (edgeR) | FDR < 0.05, abs logFC > 1, relative expression > 0.1; "large number" in every cell type; counts not in the text (Supplementary Fig. 2) |
| Supplementary Table 10 | beta-cell DEGs along the MELD disease score, NOD (T1 groups: T1-up1..4, T1-down1..4) and db/db + mSTZ (T2 groups, down1..5), with membership, enrichment and states of high expression | diffxpy FDR < 0.05, logFC > 1, relative expression > 0.2; group sizes 12-349 genes; shared down genes 89 |
| Supplementary Table 11 | sex DEGs in aged beta cells and their groups (female1-4, male1-4) | aged: 26 male and 116 female upregulated genes; P16: none except Ddx3y, Eif2s3y, Uty; female4 = 78 genes |
| Supplementary Table 12 | sample group sizes of the human and mouse validation datasets | n/a |
| Supplementary Table 13 | antibodies | n/a |
Supplementary Fig. 2 holds the endocrine DEG counts; Supplementary Notes 1-11 hold method and state descriptions.
For the signature step: Tables 4, 5, 9, 10 and 11 carry the gene lists; no sheet names are given in the text.
