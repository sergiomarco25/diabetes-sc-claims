"""mia_dbdb: leptin-receptor-deficient db/db mice from the Mouse Islet Atlas (Hrovatin 2023; read with
dbclaims.build._mia, see its docstring for the file, the low-quality filter and the label columns). Atlas study `db/db`
= the VSG study, GEO GSE174194: islets of male BKS.Cg-Dock7m +/+ Leprdb/J mice at 16-18 weeks (model_age 17), one 10x
library per mouse (donor = the library, one animal).

Disease (decision 2026-12-16): `chow_WT` (wild-type littermates) -> control; `sham_Lepr-/-` (db/db, sham surgery) and
`PF_Lepr-/-` (db/db pair-fed to the VSG mice) -> db_db; `VSG_Lepr-/-` (db/db after vertical sleeve gastrectomy) ->
other (kept, outside the contrast). 8 mice: 2 control, 4 db_db (2 sham, 2 pair-fed), 2 other. Pair feeding restricts
food intake, so the pair-fed db/db mice are less hyperglycaemic than sham: disease_raw keeps the design.
model "db/db"; all male.
"""
from dbclaims.build import _mia

AUTHOR_TO_CLASS = {}
DESIGN = {"chow_WT": "control", "sham_Lepr-/-": "db_db", "PF_Lepr-/-": "db_db", "VSG_Lepr-/-": "other"}


def load():
    return _mia.load_study("mia_dbdb", "db/db", DESIGN, "db/db", author_to_class=AUTHOR_TO_CLASS)
