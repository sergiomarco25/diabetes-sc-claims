# Diabetes islet single-cell claims

Claims of single-cell and single-nucleus studies of pancreatic islets in type 1 and type 2 diabetes (human organ
donors; mouse NOD, streptozotocin, db/db and high-fat-diet models, each kept apart), each re-tested at donor level
across harmonised public datasets and rated for certainty.

**This is a first pass.** The claims, contexts and curated signatures were extracted and checked once; the choices
still to review are listed in `EFFORT.md` ("Analysis choices to review"). Verdicts may move as these are fixed.

A claim store for one field: published conclusions extracted as structured claims (`claims/<paper>.yaml`), re-tested
in every harmonised dataset of their species, rated for certainty (`claims/RATING.md`) and served to people and AI
tools. Made with `oktopy new` on 2026-12-16; the engine is the `oktopy` package
(https://github.com/sergiomarco25/oktopy), pinned in `requirements.txt` and `[project] oktopy` (0.11.0). Sister
fields: Parkinson's disease (https://github.com/sergiomarco25/pd-sc-claims), Alzheimer's disease
(https://github.com/sergiomarco25/ad-sc-claims) and lung fibrosis
(https://github.com/sergiomarco25/lung-fibrosis-sc-claims).

- Browse: the atlas at https://sergiomarco25.github.io/diabetes-sc-claims/ (`docs/index.html`). It opens on a story
  of what the literature adds up to, built on 52 consensus statements over the claims, then every claim with its
  rating and re-tests, the papers, cell types, datasets, a timeline of the studies and a knowledge graph.
- Type 1 and type 2 are never pooled, and neither are the mouse models: a claim is tested only in datasets of its
  own species, and each disease and each model is its own contrast and its own section of the story.
- Context, never rating: human claims are also tested in the mouse models and mouse claims in the human diseases, on
  counterpart comparisons (`[tests.cross_species]`), and each claim's result is reported per species, model, assay
  and comparison (`[groups]`). These never change a claim's rating.
- Drug candidates (`oktopy repurpose`) are computational hypotheses for research, not treatment advice: targets are
  the genes that hold up, and type 1 and type 2 are run separately (`scripts/repurpose_by_disease.py`).
- Ask: open an issue with the question form.
- Results, the effort it took and the choices made: `EFFORT.md`.

## Use it in Claude
The atlas (https://sergiomarco25.github.io/diabetes-sc-claims/) is for reading; the MCP server lets Claude (or any
MCP client) answer questions from the same claim store and cite claim and statement ids. The server needs no data
download: the store is in this repository (`claims/store/claim_store.sqlite`), and the server uses only the Python
standard library (3.9 or later).

```bash
git clone https://github.com/sergiomarco25/diabetes-sc-claims
cd diabetes-sc-claims
python3 -m venv .venv && . .venv/bin/activate
pip install -r requirements.txt   # oktopy at the pinned version (needs git)
```

To add the server to Claude Code, run in this folder:

```bash
claude mcp add diabetes-sc-claims -e DIABETES_SC_CLAIMS_STORE_DB="$PWD/claims/store/claim_store.sqlite" -- "$PWD/.venv/bin/oktopy" --project "$PWD" serve
```

## Layout
| Path | What |
|---|---|
| `config/project.toml` | every path, the dataset list, release rules and facts about this field (`oktopy.config`) |
| `config/schema.toml` | the claim schema: required fields and vocabularies; set `region` and `cell_type` for this field |
| `config/contrasts.toml` | case and reference groups of each contrast, and the disease stage |
| `config/harmonise.toml` | the harmonised data schema, cell classes and their marker genes |
| `config/contexts.toml` | how a claim's comparison, cell type and region map to a contrast, cell classes and regions |
| `config/server_instructions.md` | what the MCP server tells AI clients about this store |
| `claims/` | one YAML file of claims per paper (`example2024.yaml` shows the format), findings, reference knowledge |
| `inventory/` | papers screened (`papers.tsv`) and datasets (`datasets.tsv`) |
| `src/dbclaims/` | what is specific to this field: dataset loaders (`build/`), analyses |
| `workflow/` | the steps as a Snakemake workflow, with a laptop and a SLURM profile |
| `tests/` | checks run by CI: the config, the schema, every claim file |
| `.claude/skills/claim-replication/` | the method step by step as a Claude Code skill |

## Commands
Run `oktopy COMMAND` in this folder (`oktopy --help` lists them all), in the order a project runs them:

| Step | Commands |
|---|---|
| claims | `schema`, `merge` (validate and merge claim files), `contexts` (claim -> dataset, regions, cell classes, contrast), `supplements` (list or download the papers' supplementary files), `signatures` (each claim's genes for the re-tests) |
| per dataset | `harmonise DATASET` (loader, schema check, cell classes), `pseudobulk DATASET`, `de-cache DATASET` (edgeR) |
| re-tests | `tests internal DATASET`, `tests cross DATASET`, then `meta` (combine each claim's tests) |
| store | `store`, `rating` (verdict and certainty), `store` again (load the ratings), `serve` / `http` (MCP server), `atlas` (the browsable page, reports/atlas.html; wording in `[atlas]`) |
| robustness | `calibrate`, `power`, `multiverse` (shuffled-label checks and other methods; results/robustness/, results/multiverse/) |
| release | `release VERSION`, `config --show` |

`oktopy run` runs every step from `schema` to `atlas` for the datasets of `[pipeline] datasets`; on a cluster,
`snakemake --profile workflow/profiles/slurm` does the same with one job per dataset and step.
Steps from `contexts` on need pandas; `harmonise` and `pseudobulk` also anndata and scanpy (`oktopy[analysis]`);
`de-cache` needs R with edgeR and data.table (`[envs] r_env` in `config/project.toml`, or Rscript on the PATH).

## Reproduce it
The claims, the store and the atlas page in this repository are built from public data only; the harmonised matrices
themselves are not in the repository (they are rebuilt from the accessions in `inventory/datasets.tsv`). With the
data downloaded and `[paths] data_root` set, `oktopy run` rebuilds everything from the claim files to the atlas, and
on a cluster `snakemake --profile workflow/profiles/slurm` does the same with one job per dataset and step.
Datasets whose cell labels were reviewed by hand are recorded in `config/cluster_classes.tsv` and reapplied by
`scripts/apply_cluster_classes.py`; the drug candidates are built per disease by `scripts/repurpose_by_disease.py`.

## Licence
Code: Apache-2.0 (`LICENSE`). Claims and other data and text created here: CC BY 4.0 (`LICENSE-DATA.md`).
