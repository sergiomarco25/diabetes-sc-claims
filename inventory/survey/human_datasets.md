# Human islet / pancreas datasets (survey 2026-12-16, metadata only; donor counts checked against per-sample or per-cell metadata unless "paper")

| dataset | accession | assay | tissue | ND | T1D | AAb+ | T2D | preT2D | files | raw counts | labels | notes |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| bandesh2026 | GSE221156; CELLxGENE e51bae9a | 10x 3' v2/v3 | islets | 17 | 0 | 0 | 17 | 14 | CELLxGENE h5ad 5.87 GB | y (raw.X) | y (14 types) | GEO libraries pool 2 donors in 12 cases; CELLxGENE has per-cell donor. HbA1c, BMI per cell. IIDP. Same lab as Lawlor 2017 |
| fasolino2022 | GSE148073 (14 donors only); CELLxGENE 37b21763 | 10x | islets (HPAP) | 11 | 5 | 8 | 0 | 0 | CELLxGENE h5ad 0.82 GB | y | y | all HPAP donors; inside Elgamal 2023 and PanKbase |
| pankbase | Zenodo 23745703 (v3.5) | 10x mixed | islets | 69 | 12 | 12 | 36 | 11 (preprint) | RDS 9.22 GB | probably | y | superset of fasolino, HPAP, bandesh and others: never with its sources. Not downloaded (first pass) |
| HPAP / PANC-DB | PANC-DB | 10x | islets | 29 | 10 | 9 | 17 | - (Elgamal, paper) | FASTQ | y | - | registration + data-use agreement: not used |
| wang2023 | GSE200044 | multiome RNA | islet nuclei | 6 | 0 | 0 | 6 | 8 | processed_matrix 1.1 GB + beta annotation | probably | partial | the paper's 34 donors are snATAC only (GSE169453); 20 with RNA |
| segerstolpe2016 | E-MTAB-5061 | Smart-seq2 | islets | 6 | 0 | 0 | 4 | 0 | counts+RPKM 689 MB, SDRF | y | y | Nordic Network |
| lawlor2017 | GSE86469 | Fluidigm C1 | islets | 5 | 0 | 0 | 3 | 0 | RSEM expected counts 12 MB | partial (expected counts) | y | IIDP, Stitzel lab |
| xin2016 | GSE81608 | C1 SMARTer | islets | 12 | 0 | 0 | 6 | 0 | RPKM 35 MB | n | y | RPKM only: not used |
| wang2016 | GSE83139 | C1 SMARTer | islets | 3 (+2 children) | 1 | 0 | 2 | 0 | CPM 46 MB | n | y | normalised only: not used |
| baron2016 | GSE84133 | inDrop | islets | 3 | 0 | 0 | 1 | 0 | 25 MB | y | y | 1 T2D: not used |
| fang2019 | GSE101207 | Drop-seq | islets | 6 | 0 | 0 | 3 | 0 | RAW.tar 402 MB | y | n | marker labels |
| weng2023 | GSE195986 | Drop-seq | islets | 7 | 0 | 0 | 4 | 0 | 87 MB | y | n | same lab as fang2019, overlap unverified: not used first pass |
| camunassoler2020 | GSE124742 | Smart-seq2 Patch-seq | dispersed islets (Alberta) | 18 | 3 | 0 | 7 | 0 | counts 54 MB | y | on GitHub | donor ids on GitHub (jcamunas/patchseq) |
| schukarucha2025 | GSE280267 | Patch-seq | Alberta | 26 | 0 | 0 | 9 | 0 | 2 MB | y | ? | very few cells per donor: not used |
| melton2025 | GSE273597 (+GSE273594 multiome) | 10x snRNA | whole pancreas (nPOD) | 11 | 12 | 9 | 0 | 0 | RAW.tar 1.79 GB (unfiltered h5) | y | n | donor -> disease only in the paper's Table S1 |
| excluded | Kang 2023 GSE217837 (no disease), GSE335464 (in vitro), Munoz Garcia 2024 GSE263365 (no controls), GSE313831 (CF-related diabetes) |

Corrections to the survey deck: GSE221156 is 17 ND / 14 preT2D / 17 T2D (deck "17 / 17" omits prediabetes); Fasolino
11 ND / 8 AAb+ / 5 T1D on CELLxGENE (GEO has only 14 donors); Wang 2023 has RNA for 20 donors (6/8/6); Segerstolpe 6/4
and Lawlor 5/3 confirmed. HPAP needs registration and a data-use agreement.
