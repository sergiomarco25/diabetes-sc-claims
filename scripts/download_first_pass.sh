#!/bin/bash
# First-pass downloads (2026-12-16; public, open-access data named in the task brief and verified in
# inventory/survey/). Each dataset in its own raw/<id>/ folder with SOURCE.txt (URLs, date). Resumable (wget -c).
# Run on a compute node: sbatch ... scripts/download_first_pass.sh
set -u
R=${DIABETES_SC_CLAIMS_RAW:-$HOME/notebooks/diabetes_sc_claims/raw}
geo(){ g=$1; echo "https://ftp.ncbi.nlm.nih.gov/geo/series/${g:0:${#g}-3}nnn/$g/suppl/$2"; }
mat(){ g=$1; echo "https://ftp.ncbi.nlm.nih.gov/geo/series/${g:0:${#g}-3}nnn/$g/matrix/${g}_series_matrix.txt.gz"; }
get(){ id=$1; shift; mkdir -p $R/$id; for u in "$@"; do echo "$u" >> $R/$id/SOURCE.txt; wget -nv -c --tries=50 --timeout=60 --waitretry=10 --retry-connrefused -P $R/$id "$u" && echo "ok $id $(basename $u)" || echo "FAIL $id $u"; done; date -I >> $R/$id/SOURCE.txt; }
# --- human, T2D spectrum ---
get bandesh2026 https://datasets.cellxgene.cziscience.com/464a2c70-ebab-48c2-818d-be44c0a9c29e.h5ad $(mat GSE221156)
get segerstolpe2016 https://www.ebi.ac.uk/biostudies/files/E-MTAB-5061/pancreas_refseq_rpkms_counts_3514sc.txt https://www.ebi.ac.uk/biostudies/files/E-MTAB-5061/E-MTAB-5061.sdrf.txt
get lawlor2017 $(geo GSE86469 GSE86469_GEO.islet.single.cell.processed.data.RSEM.raw.expected.counts.csv.gz) $(mat GSE86469)
get camunassoler2020 $(geo GSE124742 GSE124742_All_human.counts.tab.gz) $(mat GSE124742)
get wang2023 $(geo GSE200044 GSE200044_processed_matrix.tar.gz) $(geo GSE200044 GSE200044_multiome_beta_annotation.csv.gz) $(mat GSE200044)
get fang2019 $(geo GSE101207 GSE101207_RAW.tar) $(mat GSE101207)
# --- human, T1D ---
get fasolino2022 https://datasets.cellxgene.cziscience.com/b984e7ba-cc0f-4fb4-a18d-af7f4aff55a7.h5ad $(mat GSE148073)
get melton2025 $(geo GSE273597 GSE273597_RAW.tar) $(mat GSE273597)
# --- mouse: the Mouse Islet Atlas (Hrovatin 2023), split into one dataset per model by its loaders ---
get hrovatin2023 https://datasets.cellxgene.cziscience.com/2cf0b367-e31b-4ab3-8557-8f2c4ac2a31a.h5ad
du -sh $R/*
echo DONE
