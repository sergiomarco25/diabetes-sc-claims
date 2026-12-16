"""mia_stz: multiple low-dose streptozotocin (mSTZ) from the Mouse Islet Atlas (Hrovatin 2023; read with
dbclaims.build._mia, see its docstring for the file, the low-quality filter and the label columns). Atlas study `mSTZ`
= Sachs et al. 2020, GEO GSE128565: islets of male C57BL/6J mice, 182 days (26 weeks) old at sampling.

Each library pools the islets of 3 mice and has no per-cell animal assignment, so donor = the library (a pool of 3
mice, not an animal); one library per treatment arm, so the STZ contrast has 1 control unit vs 1 STZ unit (no
within-group replication).
Disease (decision 2026-12-16): design `control` (G1, healthy) -> control; `STZ` (G2, untreated mSTZ-diabetic) -> STZ;
mSTZ plus a treatment (`STZ_insulin` G3, `STZ_GLP-1` G4, `STZ_estrogen` G5, `STZ_GLP-1_estrogen` G6,
`STZ_GLP-1_estrogen+insulin` G8) -> other (kept, outside the contrast). 7 units: 1 control, 1 STZ, 5 other.
model "STZ"; model_age 26 (weeks). All male.
"""
from dbclaims.build import _mia

AUTHOR_TO_CLASS = {}
DESIGN = {"control": "control", "STZ": "STZ", "STZ_insulin": "other", "STZ_GLP-1": "other", "STZ_estrogen": "other",
          "STZ_GLP-1_estrogen": "other", "STZ_GLP-1_estrogen+insulin": "other"}


def load():
    return _mia.load_study("mia_stz", "mSTZ", DESIGN, "STZ", donor_of_sample=lambda s: f"mia_stz_pool-{s}",
                           author_to_class=AUTHOR_TO_CLASS)
