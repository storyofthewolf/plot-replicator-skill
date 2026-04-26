# data-extractor/extracted/

This directory holds data extracted from reference figures by the
`plot-data-extractor` Claude skill.

## What lives here

One `_extracted.py` file per reference figure (the primary output), plus optional
`.npz` and `.csv` files produced by running `python <name>_extracted.py`:

```
extracted/
├── turbet2021_fig2_extracted.py       ← Claude-generated (primary artifact)
├── turbet2021_fig2_extracted.npz      ← produced by running the .py file
└── turbet2021_fig2_panel_0.csv        ← produced by running the .py file
```

All three are excluded from version control by default (`.gitignore`).
Commit `_extracted.py` files manually if you want to preserve an extraction.

## Naming convention

`{first_author}{year}_{fig_label}_extracted.py`

Matches the naming used in `examples/reference_figures/` and
`style-replicator/generated/` so all three artifacts for a given
figure are unambiguously linked by name.

## Loading extracted data

The simplest path — import `data_dict` directly from the generated file:

```python
from data_extractor.extracted.turbet2021_fig2_extracted import data_dict
```

Or use `reconstruct.py`, which handles the import automatically:

```bash
python verification/reconstruct.py --figure turbet2021_fig2
```

## Passing directly to a style template

```python
from data_extractor.extracted.turbet2021_fig2_extracted import data_dict
from style_replicator.generated.turbet2021_fig2_style import plot_template

fig, axes = plot_template(data_dict=data_dict)
```

See `verification/reconstruct.py` for the full automated workflow.
