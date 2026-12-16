# Region glossary

One row per region code of `config/schema.toml` and `config/harmonise.toml`. Islet papers name tissue by preparation
(isolated islets, whole pancreas, laser-captured islets) rather than by anatomy; claims and datasets must agree on what
a code means. Mouse islets are `islet`.

| code | full name | also called (in papers and datasets) | definition | datasets |
|---|---|---|---|---|
| `islet` | Isolated pancreatic islets | islets, human islets, dispersed islet cells, islet cells | Islets isolated by enzymatic digestion and purification (from organ donors, or from mice), dissociated to cells or nuclei; carry exocrine and ductal contaminants | (filled as datasets are added) |
| `pancreas` | Whole pancreas tissue | pancreas, pancreatic tissue, snRNA of frozen pancreas | Pancreas tissue without islet isolation (mostly acinar and ductal cells) | (none yet) |
| `pancreatic_lymph_node` | Pancreatic lymph node | pLN | Lymph nodes draining the pancreas | (none yet) |
| `blood` | Peripheral blood | PBMC | Peripheral blood cells | (none yet) |

Notes:
- Islet isolation enriches endocrine cells: the share of a class among all islet cells depends on islet purity, so
  composition claims about acinar or ductal cells in `islet` data are about the preparation, not the gland.
- A claim on `pancreas` tested in `islet` data (or the reverse) is indirect.
