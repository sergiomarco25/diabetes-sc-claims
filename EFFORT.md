# Effort log: diabetes islet claims

## Decisions
- 2026-12-16: field started (task from the PD session, on the user's request): pancreatic islets in type 1 and type 2
  diabetes, human first, then mouse models (NOD, STZ, db/db, ob/ob, HFD). Separate project pinning oktopy 0.7.0 (the
  latest release; 0.10.0 is being designed in another session). Local git only: no public repository, push, Zenodo or
  landing-page entry until the user says yes.
- 2026-12-16: starting point is the survey deck "Next diseases for claim replication: dataset options" (diabetes ranked
  first); its counts were marked not verified and are re-checked here (inventory/survey/).
- 2026-12-16: the user's own T2D spatial data (Xenium / MACSima) are not part of this field.

## Analysis choices to review (defaults set 2026-12-16)
- Diseases never pooled: T1D vs control, AAb+ vs control, T2D vs control, prediabetes vs control and T2D vs prediabetes
  are separate contrasts; each mouse model is its own disease value and contrast (config/contrasts.toml), and a
  multi-model mouse release is split into one dataset per model, so each model's controls are its own.
- The continuous `stage` is HbA1c (%), filled only for donors on the type 2 spectrum (control, prediabetes, T2D), so the
  HbA1c gradient never mixes type 1 donors in.
- Cross-species tests are context only (never in the rating): T1D <-> NOD and STZ; T2D <-> db/db, ob/ob, HFD and STZ;
  genes by one-to-one MGI orthologue (the table the lung field downloaded on 2026-12-11, copied).
- Cell classes: Beta, Alpha, Delta, PP, Epsilon, Acinar, Ductal, Stellate, Endothelial, Pericytes, Schwann and immune
  classes; polyhormonal and proliferating labels are not mapped (mixed); hormone transcripts are ambient in islet
  droplets, so marker-called endocrine clusters need a non-hormone marker detected (config/harmonise.toml).

## Steps
| Date | Step | Wall time | Code | What changed |
|---|---|---|---|---|
| 2026-12-16 | 1 Scope: `oktopy new` (0.7.0) in a venv on the spatial_agent env (the lung field's rapids env is gone), R from mast_rev | 30 min (two host restarts) | 0 | config/schema.toml, contrasts.toml, harmonise.toml, project.toml; src/dbclaims/build/_common.py, _geo.py (from lung) |
