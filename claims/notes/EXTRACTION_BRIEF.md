# Extraction brief for this field (diabetes islets, 2026-12-16)

Follow .claude/skills/claim-replication/references/extraction.md (read it first), the schema in config/schema.toml
(vocabularies) and claims/SCHEMA.md. Format example: ~/notebooks/lung_fibrosis_claims/claims/adams2020.yaml (another
field: copy its layout, not its vocabularies).

Field-specific rules:
- region: `islet` (isolated islets, the default), `pancreas` (whole pancreas tissue or nuclei from pancreas),
  `pancreatic_lymph_node`, `blood`. Mouse islets are `islet`.
- cell_type: Beta, Alpha, Delta, PP, Epsilon, Endocrine (other), Acinar, Ductal, Stellate, Endothelial, Pericytes,
  Schwann, Macrophages, Monocytes, Dendritic cells, Mast cells, T cells, NK cells, B cells, Plasma cells,
  Immune (other), All. Subtypes (e.g. "beta-1", "CD9+ beta", "senescent beta", "MHC-II+ ductal") go in cell_state.
- comparison: write the disease groups in these words so they map to one contrast, never mixing type 1 and type 2:
  "T2D vs non-diabetic", "prediabetic vs non-diabetic", "T2D vs prediabetic", "T1D vs non-diabetic",
  "AAb+ vs non-diabetic", "along HbA1c" (continuous), "within T2D donors", "within cells / between clusters" for
  marker and subpopulation statements, "obese vs lean" etc. Mouse: "NOD vs control (NOR / B6 / NOD-scid as stated)",
  "STZ vs control", "db/db vs control (db/+)", "ob/ob vs control", "HFD vs chow", "along NOD age" (time course).
  If a paper pools T1D and T2D in one comparison, say so and keep it as written (it will not be tested).
- direction is relative to the first group of the comparison (the case).
- genes: every gene the claim names; gene_source: the supplementary table (name and sheet) holding the full list.
- Quotes at most 15 words, verbatim, with location.
- Full text: Europe PMC `https://www.ebi.ac.uk/europepmc/webservices/rest/<PMCID>/fullTextXML` (fetch it with curl
  into the scratch folder named in your task; do not write into the project's data folders). Abstract only when no
  PMC full text, and say so.

Write for each paper: claims/<paper_id>.yaml (a YAML list of claims), claims/notes/<paper_id>.md (what was read, what
was left out, the supplementary tables and what they hold: names, sheet names, which DE lists, thresholds, counts of
DEGs the paper reports), and one line of facts for inventory/papers.tsv returned in your report (do not edit
papers.tsv yourself). Then validate: run `cd ~/notebooks/diabetes_sc_claims && .venv/bin/python -c "import yaml;
yaml.safe_load(open('claims/<paper_id>.yaml'))"` and check every field value is in the vocabularies of config/schema.toml.
