# Mouse diabetes-model islet datasets (survey 2026-12-16, metadata only)

The anchor is the Mouse Islet Atlas (Hrovatin 2023, GSE211799; CELLxGENE 49e4ffcc, h5ad 4.07 GB, raw counts in
`raw.X`): 9 studies, 56 samples, 301,796 cells, with the authors' own labels kept as obs columns and a diabetes-model
column. It is split here into one dataset per model (never pooled), using its per-sample metadata.

| model | source inside the atlas | units | note |
|---|---|---|---|
| NOD progression | GSE117770 (Thompson 2019), study `NOD_elimination` | 3 animals per age (8, 14, 16 weeks), female, CD45-depleted | the only animal-level T1D beta-cell set |
| NOD IRE1a | GSE144471, study `NOD` | 2 KO, 1 WT at 5 weeks | small |
| mSTZ | GSE128565 (Sachs 2020) | 1 pooled library per arm (3 mice per pool) | no within-group replication: pool level only |
| db/db | GSE174194 (VSG study) | 2 WT, 2 sham, 1-2 pair-fed, 2 VSG (one library per mouse) | |
| ageing, P16, embryo, chem | in-house and spike-in | pooled libraries, Fltp-sorted | not a disease contrast; excluded from the contrasts |

Separate downloads (animal-level replication the atlas lacks):
| dataset | accession | model | units | files |
|---|---|---|---|---|
| hfd2026 | GSE329967 | high-fat diet 8/16/24 weeks vs regular chow 8/14/22/30 weeks | 3 animals per arm per time point | 21 filtered_feature_bc_matrix.h5, ~454 MB (the 6 GB RAW.tar also holds ATAC) |
| chen2020stz | GSE137909 | single high-dose STZ, time course | 1 animal per time point, 3 controls | UMI table 17 MB, metadata 30 KB (plate-based mSTRT-seq) |

Considered and not taken in the first pass: GSE141784 (Zakharov NOD immune time course; each library pools 4-12 mice,
so units are pools of 2/2/1 at 4/8/15 weeks), GSE272053 (diet x strain, genetically demultiplexed pools),
GSE200531 / GSE203376 / GSE165267 (one pooled library per arm, no biological replication), GSE241639 (Paired-Tag).
No public ob/ob or Akita islet scRNA-seq series was found, so `obob_vs_control` stays an empty contrast.
