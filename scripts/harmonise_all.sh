#!/bin/bash
# Harmonise every dataset given as an argument (or every loader that has no harmonised h5ad yet).
# Run as a batch job: sbatch -p cpu_p --qos=cpu_normal -c 8 --mem 200G -t 12:00:00 -o <log> scripts/harmonise_all.sh [DATASET...]
set -u
P=$HOME/notebooks/diabetes_sc_claims
G=$(readlink -f $HOME/notebooks/diabetes_sc_claims/data)/diabetes_sc_claims  # through the untracked data link
export TMPDIR=$G/tmp
cd $P
if [ $# -gt 0 ]; then SETS="$*"; else
  SETS=$(for f in src/dbclaims/build/*.py; do b=$(basename $f .py); case $b in _*|__*) continue;; esac;
         [ -f $G/harmonised/$b.h5ad ] || echo $b; done)
fi
echo "datasets: $SETS"
for d in $SETS; do
  echo "=== $d $(date +%H:%M:%S)"
  $P/.venv/bin/oktopy harmonise $d 2>&1 | grep -v "^\s*$" | tail -40
  echo "--- exit ${PIPESTATUS[0]} $d $(date +%H:%M:%S)"
done
echo ALLDONE
