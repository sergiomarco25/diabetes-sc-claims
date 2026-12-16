# Loader brief (diabetes field, 2026-12-16)

Write `src/dbclaims/build/<dataset>.py` for each dataset you are given. Template: the lung field's loaders, e.g.
~/notebooks/lung_fibrosis_claims/src/lfclaims/build/strunz2020.py (table + cellinfo), natri2024.py (CELLxGENE h5ad),
adams2020.py and _geo.py helpers. This project's helpers: src/dbclaims/build/_common.py (OBS columns, CLASS_RULES,
author_map, finish, summary, hba1c_stage) and src/dbclaims/build/_geo.py (series_table, read_10x_h5, cell call).

Each loader: a module docstring stating the source files, the donor selection rule, how disease / donor / sample are
derived and the counts of donors per group it yields; `AUTHOR_TO_CLASS = {}` filled with `C.author_map(...)`;
`load()` returning an AnnData with raw integer counts in X (cells x genes, gene symbols as var_names; human symbols
for human data, mouse symbols for mouse data) and the obs columns of _common.OBS:
- dataset, donor (prefixed with the dataset id, e.g. "bandesh_HP-123"), sample (library), region (`islet` or
  `pancreas`), disease (human: control / T1D / AAb / T2D / preT2D / other; mouse: control / NOD / STZ / db_db / HFD /
  other), disease_raw (the dataset's own label), sex ("male"/"female"/"unknown"), age (years for human, NaN if absent),
  pmi NaN, stage = HbA1c via `C.hba1c_stage(disease, hba1c)` (human; NaN for mouse), author_cell_type, species
  ("human"/"mouse"), bmi, hba1c, model (human: "T1D" or "T2D" spectrum label of the dataset; mouse: the model), model_age
  (mouse age in weeks; NaN for human).
- Never pool donors: a library pooling several donors without a per-cell donor assignment is dropped (say so).
- Raw counts only (integers). Expected counts (RSEM) are rounded (say so). Never use normalised values.
- If the authors' labels exist, keep them in author_cell_type and keep finer labels (subtypes, states) as extra obs
  columns (e.g. `author_state`). If there are no labels, author_cell_type = "unknown" (harmonise then labels by markers).
- Large h5ad: read with `oktopy.h5io.read_csr` (see the lung natri2024 loader) or h5py, not a full anndata.read_h5ad
  with X duplicated. CELLxGENE files have raw counts in `raw/X` and Ensembl ids as var_names with `feature_name` the
  symbol: use symbols (make unique).

Data: raw/<dataset>/ (symlink to the group data area; raw files read-only: never write next to them).
Python: ~/notebooks/diabetes_sc_claims/.venv/bin/python (oktopy 0.7.0, scanpy, anndata, h5py).
The login node has a storage fault: run anything that reads the data on a compute node, e.g.
  srun -p cpu_p --qos=cpu_normal -c 4 --mem=64G -t 1:00:00 bash -c 'cd ~/notebooks/diabetes_sc_claims && export TMPDIR=/ictstr01/groups/ml01/datasets/projects/2025_pdstriatum_sergio.salas/diabetes_sc_claims/tmp && .venv/bin/python -I -c "import sys; sys.path.insert(0,\"src\"); from dbclaims.build import X; a=X.load(); print(a)"'
(use `-p interactive_cpu_p --qos=interactive_cpu` for short checks; keep memory requests modest). Python with `-I`
plus an explicit sys.path for src/. Commands longer than ~2 min: run them in the background or via sbatch and wait.

Check each loader: it runs, counts are integers, donors per disease group match the survey (inventory/survey/), the
sum of donors per group equals the unique donors, the author-label map is sensible. Then run harmonise for it:
  .venv/bin/oktopy harmonise <dataset>   (on a compute node; writes harmonised/<dataset>.h5ad and a donor table)
and report its label-vs-marker agreement. Do not run pseudobulk / de-cache (the main session does).
Do not edit config/ files; if config/harmonise.toml markers or label rules need a change, say so in your report
(rule in _common.CLASS_RULES may be extended, but print the before/after map for every dataset you touch).
Report: per dataset, cells, genes, donors per disease group, the author-label map, harmonise's agreement numbers,
memory and time of the harmonise run, and anything dropped and why.
