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
- Camunas-Soler 2020 donors labelled "elevated HbA1c" (no diagnosis) and "T2Dreversed" are `other`, kept out of every
  contrast; only its labelled prediabetic donors enter prediabetes contrasts.
- Wang 2023 (multiome): the authors label only beta nuclei (beta_1/beta_2, kept in author_state). Until 2026-12-17 the
  loader mapped those labels, leaving 99,194 of 130,265 nuclei Unknown; now every nucleus is labelled by marker
  clustering (step 9) and the clusters reviewed in config/cluster_classes.tsv.
- Marker-clustered datasets reviewed 2026-12-17 (config/cluster_classes.tsv, scripts/apply_cluster_classes.py, as the
  lung field): hormone transcripts are detected in nearly every cell, so z-scored cluster labelling gave beta clusters
  to rarer classes. hfd2026: 36,031 beta cells had been called Delta or Acinar (no Hhex or Ptf1a). fang2019: a
  354-cell "Epsilon" cluster detects GHRL in 6% of cells, now Endocrine (other). wang2023: two multiplet clusters
  Unknown, two PP clusters without PPY Endocrine (other), one PP cluster Alpha. Rerun the script after any
  `oktopy harmonise` or `relabel` of these datasets.
- melton2025 (HPAP-based T1D atlas) is left out until its donor-to-disease table (Table S1) is obtained by hand; T1D
  evidence is therefore Fasolino 2022 (5 T1D, 8 AAb+, 11 controls) and 3 cryopreserved T1D donors of Camunas-Soler.
- PMC refused scripted supplement downloads (segerstolpe2016 hung at 0 bytes); not worked around. Springer-hosted
  supplements (Bandesh 2026, Hrovatin 2023) were downloaded from the publisher.
- hrovatin2023-C56 pools T1D and T2D models: not_available (claims/contrast_overrides.tsv).
- Untested after the first full run (235 of 364, checked 2026-12-16): 90 have no signature genes (DE, pathway and
  module claims that name no genes; only Bandesh 2026 has curated lists); 42 lack units in the class/contrast (27
  Zakharov 2020 immune claims: mia_nod is CD45-depleted and labels all immune cells "immune"; Zakharov's own data are
  pooled libraries with no control strain; mia_stz has 1 vs 1 and mia_dbdb 2 vs 2 samples); 33 state claims have too
  few marker genes detected (mostly the genes named in Lawlor and Segerstolpe claims); ~70 are untestable by design
  (chromatin without ATAC tests, no genetic test configured, not_testable/not_available). Elgamal 2023 and Patil 2024
  (HPAP, registration) and Wang 2016 / Xin 2016 (CPM/RPKM only, no counts) have no loaded dataset.
- Signatures: Bandesh 2026 Dataset EV7 beta cells, FDR<0.05 and FC>=1.5 (316 up, 195 down, as the paper reports);
  other papers' gene claims use the genes named in the claims for now.
- Signatures curated 2026-12-16 (step 8): Fasolino 2022 (Springer; per-cell DE lists cut at FDR<0.05 and |logFC|>=1,
  because per-cell tests make 2,000-10,000 genes significant), Hrovatin 2023 (S3, S4, S5, S7, S10), Lawlor 2017 S7 and
  Segerstolpe 2016 S2 (Europe PMC supplementaryFiles; PMC itself still refuses). Pathways the papers name without a
  gene table use MSigDB Hallmark v2024.1 (copied from the PD field to raw/genesets/). Human T1D/T2D sets scored in
  mouse models match by symbol, case-insensitively. hrovatin2023-C17..C20 name one model each: contrast overrides
  added. Still untestable: single-gene cell-type specificity claims (oktopy 0.7.0 has no class-specificity test;
  ~15 claims) and pooled-model contrasts; listed in claims/signatures/*_unresolved.tsv.

- Drug candidates (2026-12-17, step 10): the T2D ranking is not usable as it stands. 21 drugs tie at score 1.00 and
  SCN3A alone carries 41 of the top 60 (sodium-channel blockers: phenytoin, procaine, quinidine...), because a single
  supported, high-certainty survey gene already reaches the maximum item weight. This is oktopy's known score
  saturation, left open at the 0.10.0 release. The T1D list, which has no survey findings behind it, spreads out
  normally (top score 0.41) and is led by DPP4 inhibitors, a real diabetes drug class. Read `targets.tsv` (genes that
  hold, with directions) rather than `candidates.tsv` until the score is reworked. **Reworked in oktopy 0.11.0
  (2026-12-17, step 11):** each item caps at 0.7 of its weight, items of one source combine before the sources do,
  targets are tempered by how many interchangeable ligands they have, and the drug score counts every fitting target.
  The ceiling is gone, but the T2D list is still led by the OPRD1 opioids: that target rests on one survey finding
  (E = 0.70) whose drugs are approved and unstudied in diabetes, so maturity and novelty decide the order. Visible
  now rather than hidden in a tie, and still not a plausible therapy; for review.
- Europe PMC rate-limits the repurpose lookups: a run makes a few hundred requests and the service drops out after
  three failures in a row, so the paper counts fill over several runs (three passes here; everything fetched is
  cached). Without a count a drug keeps the highest novelty factor, which flatters well-studied drugs.

## Steps
| Date | Step | Wall time | Code | What changed |
|---|---|---|---|---|
| 2026-12-16 | 1 Scope: `oktopy new` (0.7.0) in a venv on the spatial_agent env (the lung field's rapids env is gone), R from mast_rev | 30 min (two host restarts) | 0 | config/schema.toml, contrasts.toml, harmonise.toml, project.toml; src/dbclaims/build/_common.py, _geo.py (from lung) |
| 2026-12-16 | 2-3 Papers, datasets, claims: 12 papers, 364 claims (agents, two papers each), 12 datasets downloaded | ~3 h (host restarts killed agents twice) | 0 | inventory/, claims/*.yaml, contexts.toml rules (0 claims without a contrast) |
| 2026-12-16 | 5 Loaders and harmonisation (batch jobs) | ~3 h | ~900 lines (12 loaders) | src/dbclaims/build/; 12 harmonised datasets |
| 2026-12-16 | 6 Signatures: Bandesh 2026 EV7 | 15 min | 45 lines | claims/signatures/bandesh2026.tsv (511 genes) |
| 2026-12-16 | 7 Pipeline: pseudobulk to atlas (`scripts/run_pipeline.sh`, jobs dsc_pipe1, dsc_pipe2) | 2 h 25 min, then 47 min from contexts-data | 0 | The store step failed: camunassoler2020, wang2023, lawlor2017 and segerstolpe2016 wrote modality/region/cell_type as YAML lists; flattened to the house form "A; B" (contexts changed in spacing only) and re-run from contexts-data. 364 claims, 12 datasets, 4082 claim x dataset tests, reports/atlas.html. No claims/vocab/ yet (as in AD and lung): every claim logs "not in vocabulary" and the store has no ontology ids |
| 2026-12-16 | 8 Signatures for Fasolino, Hrovatin, Lawlor, Segerstolpe; re-run from contexts-data (dsc_pipe3) | ~1 h curation + 50 min run | ~330 lines (4 scripts, _common.py) | Untested 235 -> 207; 28 claims gained a verdict (6 Supported, 9 Likely supported, 7 Inconclusive, 2 Likely not, 1 Partly supported, ...); no other verdict changed |
| 2026-12-17 | 9 oktopy 0.10.0: pin, rating, celltypes, survey, timeline, translation, manuscripts; story (claims/synthesis.yaml, claims/narrative.md); cell-class review of wang2023, hfd2026, fang2019 and re-run from pseudobulk (jobs dsc_010, dsc_relA, dsc_relB) | ~2 h | ~520 lines (story), 7 + 5 review rows | Ratings under 0.10 identical to 0.7 (only the untested_category column added). Relabel: 14 claims changed (7 Inconclusive -> Likely supported, lawlor2017-C23 -> Likely not, segerstolpe2016-C15 -> Untested, 5 certainty changes); Untested 208. 52 statements, 0 synthesis errors. `oktopy manuscripts --fetch` crashes in 0.10.0 when a full text fails after the first paper (index.tsv columns from the first row): run through scripts/fetch_manuscripts.py; to fix in oktopy. Not run: repurpose (needs the disease ids: T1D and T2D are separate), multiverse |
| 2026-12-17 | 10 Drug candidates, type 1 and type 2 apart (`scripts/repurpose_by_disease.py`) | ~1 h 30 min (three passes: Europe PMC kept cutting out) | ~110 lines | `oktopy repurpose` filters its targets by organism only, so one run would pool T1D and T2D evidence. The script copies the store, deletes the other disease's human claims and synthesis statements (contrasts `within` and `not_available` stay in both), filters the survey findings and runs the step per disease. T2D: 303 claims, 76 findings, 219 targets, 380 candidates, 46/582 of the disease's own drugs recovered. T1D: 258 claims, no usable findings, 81 targets, 232 candidates. Atlas built with OKTOPY_REPURPOSE_DIR pointed at results/repurpose_t2d; both lists stay owner-only |
| 2026-12-17 | 11 Pin oktopy 0.11.0 (drug-candidate score reworked, oktopy PR #19, tag v0.11.0 on 0d3aff7) and re-run both diseases' candidates | ~20 min | 0 | The score no longer saturates: targets at evidence 1.0 fall from 38 to 0 (T2D) and stay 0 (T1D); T2D top score 1.00 -> 0.70 with 2 tied, and SCN3A drops from 17 of the top 20 to 4; T1D keeps the gliptins first (10 DPP4 drugs in the top 20, top score 0.41 -> 0.23). Claims, verdicts and certainties untouched: repurpose only consumes them, so no verdict diff was needed. The Ensembl lookup now batches sorted, so one cached request missed and refetched |
| 2026-12-17 | 12 Public release: `docs/index.html` (`oktopy atlas --public`), store committed, README/CITATION for a public repo, history rewritten to the noreply identity, repo sergiomarco25/diabetes-sc-claims with Pages | ~40 min | README and CITATION rewritten | Drug candidates are on the public page (`[repurpose] public = true`, the user's decision 2026-12-17 after seeing both lists). `oktopy audit`: 0 private mentions; no private datasets or papers in this field. The repurpose settings were storing absolute paths of this machine in meta.json and so in the page: the script now passes paths relative to the project. Schema `$id`s changed when `[release] public_repository` was set (`oktopy schema`) |
