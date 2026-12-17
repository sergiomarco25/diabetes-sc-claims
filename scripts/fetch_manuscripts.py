"""oktopy 0.10.0 `manuscripts --fetch` writes index.tsv with the first row's keys as columns, so a later paper whose
full-text download failed (an extra "error" key) crashes the write. Add the column; the engine is unchanged."""
import csv, sys
import oktopy.manuscripts as m
class DW(csv.DictWriter):
    def __init__(self, f, fieldnames, **k):
        fieldnames = list(fieldnames) + (["error"] if "error" not in fieldnames else [])
        super().__init__(f, fieldnames=fieldnames, restval="", **k)
m.csv.DictWriter = DW
sys.argv = ["oktopy", "--fetch"]
m.main()
