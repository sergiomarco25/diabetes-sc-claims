"""Drug candidates per disease: type 1 and type 2 are never pooled.

Usage: python scripts/repurpose_by_disease.py t1d|t2d [--offline] [extra oktopy repurpose arguments]

`oktopy repurpose` (0.10.0) picks its targets from every claim, consensus statement and survey finding that holds in
the configured species, filtering by organism only. In this field that would put type 1 and type 2 evidence into one
ranked drug list, against the rule that the two diseases are kept apart everywhere (EFFORT.md, config/project.toml).

So this script, for the disease named:
  1. copies results/store/claim_store.sqlite and deletes from the copy every human claim whose contrast belongs to the
     other disease, every synthesis statement of the other disease's stratum and its members (claims with the
     contrasts `within` and `not_available` are cell-identity or marker claims of neither disease and stay in both
     copies, as do the `across` statements and the mouse strata, which the species filter drops anyway);
  2. writes a findings file holding only the survey findings of this disease's contrasts;
  3. runs `oktopy repurpose` on those two inputs with this disease's Open Targets ids and search terms, into
     results/repurpose_<disease>/.

The atlas tab reads one folder: results/repurpose, or $OKTOPY_REPURPOSE_DIR when set (the atlas here is built with
it set to results/repurpose_t2d). The engine is not
changed; a later oktopy that can filter targets by contrast would make this script unnecessary.
"""
import os
import shutil
import sqlite3
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
os.environ.setdefault("OKTOPY_PROJECT", str(ROOT))

import pandas as pd  # noqa: E402

from oktopy import config as cfg  # noqa: E402

# Per disease: the human claim contrasts and survey contrasts that are its own, its synthesis stratum, the Open
# Targets ids (checked against the name the run prints) and the terms for ClinicalTrials.gov and Europe PMC.
DISEASES = {
    "t1d": dict(
        contrasts=["T1D_vs_control", "AAb_vs_control"],
        stratum="human_t1d",
        efo="EFO_0001359",                      # type I diabetes mellitus
        related_efo=["MONDO_0005147"],
        disease_terms=["type 1 diabetes", "type 1 diabetes mellitus", "insulin-dependent diabetes"],
        model_terms=["NOD mouse", "streptozotocin", "autoimmune diabetes", "insulitis"],
    ),
    "t2d": dict(
        contrasts=["T2D_vs_control", "preT2D_vs_control", "T2D_vs_preT2D", "hba1c", "stage"],
        stratum="human_t2d",
        efo="MONDO_0005148",                    # type II diabetes mellitus
        related_efo=["EFO_0001360", "EFO_0004593"],
        disease_terms=["type 2 diabetes", "type 2 diabetes mellitus", "prediabetes"],
        model_terms=["db/db", "high-fat diet", "streptozotocin", "beta-cell dysfunction"],
    ),
}
NEUTRAL = {"within", "not_available", ""}       # cell identity and marker claims: neither disease's, kept in both


def filtered_store(disease, src, dst):
    """Copy the store, keeping this disease's human claims and statements (and everything of neither disease)."""
    shutil.copy(src, dst)
    mine, stratum = set(DISEASES[disease]["contrasts"]), DISEASES[disease]["stratum"]
    others = {c for d in DISEASES.values() for c in d["contrasts"]} - mine
    strata = {d["stratum"] for d in DISEASES.values()} - {stratum}
    con = sqlite3.connect(dst)
    before = con.execute("select count(*) from claim").fetchone()[0]
    con.execute(f"delete from claim where contrast in ({','.join('?' * len(others))})", tuple(others))
    con.execute(f"delete from synthesis_statement where stratum in ({','.join('?' * len(strata))})", tuple(strata))
    con.execute("delete from synthesis_member where statement_id not in (select statement_id from synthesis_statement)")
    after = con.execute("select count(*) from claim").fetchone()[0]
    kept = pd.read_sql("select contrast, count(*) n from claim where organisms like '%human%' group by 1 order by n desc",
                       con)
    con.commit()
    con.close()
    print(f"{disease}: store {before} -> {after} claims; human contrasts kept: "
          f"{', '.join(f'{r.contrast or chr(45)} {r.n}' for r in kept.itertuples())}")
    return dst


def filtered_findings(disease, src, dst):
    """Survey findings of this disease's contrasts only (an empty file when it has none)."""
    t = pd.read_csv(src, sep="\t", dtype=str).fillna("")
    keep = t[t.contrast.isin(DISEASES[disease]["contrasts"])]
    keep.to_csv(dst, sep="\t", index=False)
    print(f"{disease}: survey findings {len(t)} -> {len(keep)} "
          f"({', '.join(sorted(set(keep.kind))) if len(keep) else 'none'})")
    return dst


def main(argv=None):
    argv = sys.argv[1:] if argv is None else argv
    if not argv or argv[0] not in DISEASES:
        raise SystemExit(f"usage: {Path(__file__).name} {'|'.join(DISEASES)} [oktopy repurpose arguments]")
    disease, extra = argv[0], argv[1:]
    d = DISEASES[disease]
    work = cfg.RESULTS / f"repurpose_{disease}"
    work.mkdir(parents=True, exist_ok=True)
    db = filtered_store(disease, cfg.RESULTS / "store" / "claim_store.sqlite", work / "claims.sqlite")
    findings = filtered_findings(disease, cfg.RESULTS / "survey" / "findings.tsv", work / "findings.tsv")

    def rel(path):
        """Relative to the working folder where it stays inside it: the run's settings are written into meta.json and
        from there into the public atlas page, which must carry no absolute path of this machine."""
        r = os.path.relpath(path, os.getcwd())
        return path if r.startswith("..") else r

    from oktopy import repurpose as R
    args = ["--db", str(rel(db)), "--survey", str(rel(findings)), "--out", str(rel(work)),
            "--efo", d["efo"], "--related-efo", *d["related_efo"],
            "--disease-terms", *d["disease_terms"], "--model-terms", *d["model_terms"], *extra]
    print(f"{disease}: oktopy repurpose {' '.join(args)}", flush=True)
    return R.main(args)


if __name__ == "__main__":
    sys.exit(main())
