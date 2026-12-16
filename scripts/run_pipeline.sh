#!/bin/bash
# oktopy steps for every dataset of [pipeline] datasets, from a step on (default pseudobulk), as a batch job:
#   sbatch -p cpu_p --qos=cpu_normal -c 16 --mem 250G -t 24:00:00 -o <log> scripts/run_pipeline.sh [FROM] [TO]
# R (edgeR) comes from [envs] r_env; TMPDIR on Lustre (some nodes have a full /tmp).
set -u
G=$(readlink -f $HOME/notebooks/diabetes_sc_claims/data)/diabetes_sc_claims  # through the untracked data link
export TMPDIR=$G/tmp; mkdir -p $TMPDIR
export PATH=$HOME/.local/share/mamba/envs/mast_rev/bin:$PATH
cd $HOME/notebooks/diabetes_sc_claims
Rscript -e 'suppressMessages(library(edgeR)); cat("edgeR", as.character(packageVersion("edgeR")), "\n")'
.venv/bin/oktopy run --from ${1:-pseudobulk} ${2:+--to $2} 2>&1
echo "exit $? $(date)"
