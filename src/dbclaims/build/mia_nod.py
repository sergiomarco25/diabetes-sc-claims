"""mia_nod: NOD diabetes progression from the Mouse Islet Atlas (Hrovatin 2023; read with dbclaims.build._mia, see its
docstring for the file, the low-quality filter and the label columns). Atlas study `8-16wNOD` = NOD_elimination,
Thompson et al. 2019, GEO GSE117770: islets of female NOD/ShiLtJ mice, CD45-depleted (immune cells under-sampled by
design), one 10x library per mouse.

Donors (decision 2026-12-16, as the atlas authors did): NOD at 8 weeks (design `8w`, atlas "T1D_NOD_prediabetic") ->
control (healthy prediabetic baseline of the same strain); NOD at 14 and 16 weeks (designs `14w`, `16w`, atlas
"T1D_NOD") -> NOD. Age and disease are confounded: the contrast is late vs early NOD, not NOD vs a non-autoimmune strain.
donor = the library (SRR run, one mouse each): 9 mice, 3 control (8 w) and 6 NOD (3 at 14 w, 3 at 16 w).
The 5-week IRE1a study (atlas `5wNOD`, GSE144471) is left out (another design: knockout vs floxed at 5 weeks).
model "NOD"; model_age = age in weeks (8, 14, 16). All female.
"""
from dbclaims.build import _mia

AUTHOR_TO_CLASS = {}
DESIGN = {"8w": "control", "14w": "NOD", "16w": "NOD"}


def load():
    return _mia.load_study("mia_nod", "8-16wNOD", DESIGN, "NOD", author_to_class=AUTHOR_TO_CLASS)
