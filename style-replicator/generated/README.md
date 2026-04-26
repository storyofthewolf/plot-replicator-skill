# generated/

This directory contains style template functions produced by the
`plot-style-replicator` Claude skill.

## What lives here

Each file is a self-contained Python module named after its reference figure:

```
generated/
├── wolszczan1992_fig3_style.py
├── turbet2021_fig2_style.py
└── my_agu_poster_panel_style.py
```

## Rules

- **Do not edit generated files by hand** to fix style issues.
  Instead, iterate via the skill (provide a follow-up screenshot) and
  let Claude regenerate the file. This keeps the reference image and
  the template in sync.
- **Do commit generated files** to version control. They are reproducible
  artifacts but committing them means collaborators can use a style without
  re-running the skill.
- **Naming convention:** `{first_author}{year}_{fig_label}_style.py`
  or a descriptive label for non-paper figures.

## Using a generated template

```python
from generated.turbet2021_fig2_style import plot_template
from templates.style_presets import AGU_SINGLE

fig, axes = plot_template(
    data_dict={
        'panel_0': {'x': wavelength, 'y': flux},
        'panel_1': {'x': wavelength, 'y': residuals},
    },
    style_override=AGU_SINGLE,   # optionally layer a journal preset on top
)

fig.savefig('my_output.pdf', dpi=300, bbox_inches='tight')
```

## Iteration log

For each generated file, record the iteration history in a comment block
at the top of the file. Example:

```python
# Reference: figures/wolszczan1992_fig3.png
# Generated: 2026-04-17  iter1 — initial generation
# Revised:   2026-04-18  iter2 — corrected wspace, tick direction
# Revised:   2026-04-19  iter3 — font size and colorbar label fixed
```
