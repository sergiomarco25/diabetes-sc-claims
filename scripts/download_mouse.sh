#!/bin/bash
# Mouse additions (2026-12-16, after the mouse survey, inventory/survey/mouse_datasets.md): HFD time course GSE329967
# (21 per-mouse scRNA h5 files, about 454 MB; not the 6 GB RAW.tar, which holds the ATAC fragments) and the
# single-high-dose STZ set GSE137909 (UMI table and cell metadata). Resumable (wget -c); run on a compute node.
set -u
R=${DIABETES_SC_CLAIMS_RAW:-$HOME/notebooks/diabetes_sc_claims/raw}
mat(){ g=$1; echo "https://ftp.ncbi.nlm.nih.gov/geo/series/${g:0:${#g}-3}nnn/$g/matrix/${g}_series_matrix.txt.gz"; }
geo(){ g=$1; echo "https://ftp.ncbi.nlm.nih.gov/geo/series/${g:0:${#g}-3}nnn/$g/suppl/$2"; }
gsm(){ s=$1; echo "https://ftp.ncbi.nlm.nih.gov/geo/samples/${s:0:${#s}-3}nnn/$s/suppl/${s}_$2_filtered_feature_bc_matrix.h5"; }
get(){ id=$1; shift; mkdir -p $R/$id; for u in "$@"; do echo "$u" >> $R/$id/SOURCE.txt; wget -nv -c --tries=50 --timeout=60 --waitretry=10 --retry-connrefused -P $R/$id "$u" && echo "ok $id $(basename $u)" || echo "FAIL $id $u"; done; date -I >> $R/$id/SOURCE.txt; }
H=()
i=9714162
for s in RC-8W-1R RC-8W-2R RC-8W-3R RC-14W-1R RC-14W-2R RC-14W-3R RC-22W-1R RC-22W-2R RC-22W-3R RC-30W-1R RC-30W-2R RC-30W-3R \
         HFD-8W-1R HFD-8W-2R HFD-8W-3R HFD-16W-1R HFD-16W-2R HFD-16W-3R HFD-24W-1R HFD-24W-2R HFD-24W-3R; do
  H+=("$(gsm GSM$i $s)"); i=$((i+1))
done
get hfd2026 "${H[@]}" "$(mat GSE329967)"
get chen2020stz "$(geo GSE137909 GSE137909_UMI.txt.gz)" "$(geo GSE137909 GSE137909_metadata.txt.gz)" "$(mat GSE137909)"
du -sh $R/hfd2026 $R/chen2020stz
echo DONE
