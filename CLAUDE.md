# CLAUDE.md

This file provides guidance to Claude Code (claude.ai/code) when working with code in this repository.

## What this repo is

A two-skill Claude.ai system for extracting data and visual style from scientific matplotlib figures and reconstructing them with new data. There is no build system, test suite, or package install — the workflow is:

1. Upload a reference figure to Claude.ai with both skills installed
2. Run extracted data + generated style template through `verification/reconstruct.py`

## Running a reconstruction

```bash
# Add repo root to sys.path first (one-time, in your script or notebook)
import sys; sys.path.insert(0, '/path/to/plot-replicator')

# Then from the repo root:
python verification/reconstruct.py --figure turbet2021_fig2 --iter 1
```

Outputs to `verification/<figure_name>_reconstruction_iter<N>.png`. Compare visually against `examples/reference_figures/<figure_name>.png`.

## Dependencies

```
matplotlib >= 3.7
numpy
pandas
```

## Architecture

Two independent Claude.ai skills share a `data_dict` contract and compose through `verification/reconstruct.py`:

```
reference figure
    ├── style-replicator/SKILL.md  →  style-replicator/generated/<name>_style.py
    └── data-extractor/SKILL.md    →  data-extractor/extracted/<name>_extracted.py
                                              ↓
                                 verification/reconstruct.py
```

**`data-extractor/`** — The Claude skill (SKILL.md) instructs Claude to digitize plot data from an image and produce a self-contained `<name>_extracted.py` file containing a `data_dict` and a `save()` function. Running the file writes `.npz` and `.csv` outputs alongside it. `reconstruct.py` imports `data_dict` directly from the `.py` file.

**`style-replicator/`** — The Claude skill (SKILL.md) instructs Claude to produce a `plot_template(data_dict, style_override)` function. Generated templates land in `style-replicator/generated/`. `templates/style_presets.py` contains ready-made `style_override` dicts for AGU, AMS, Nature, TALK, DARK, EXOCAM conventions.

**`verification/reconstruct.py`** — The composability bridge. Calls `load_extraction()` then dynamically imports the style module (`style_replicator.generated.<name>_style`) and calls its `plot_template()`.

## The shared data_dict contract

This structure is the interface between the two skills. The extractor produces it; `plot_template()` consumes it. **Do not let the two diverge.**

```python
data_dict = {
    'panel_0': {
        'series': {
            'series_name': {
                'x':    np.array([...]),   # shape (N,)
                'y':    np.array([...]),   # shape (N,)
                'yerr': np.array([...]),   # optional — shape (N,) or (2, N)
                'xerr': np.array([...]),   # optional
            },
        },
        'meta': {
            'xlabel': 'X label [units]',
            'ylabel': 'Y label [units]',
            'title':  '',
            'xscale': 'linear',   # or 'log', 'symlog'
            'yscale': 'linear',
            'xlim':   [xmin, xmax],
            'ylim':   [ymin, ymax],
            'xunits': 'K',
            'yunits': 'W m-2',
        },
    },
    'panel_1': { ... },
}
```

Panel keys: always `panel_0`, `panel_1`, ... left-to-right, top-to-bottom. Series names from legend labels; fall back to `series_0`, `series_1` if absent.

## Naming convention

Use `{first_author}{year}_{fig_label}` across all artifact types:

```
examples/reference_figures/turbet2021_fig2.png
style-replicator/generated/turbet2021_fig2_style.py
data-extractor/extracted/turbet2021_fig2_extracted.py
```

## Generated style template structure

Every `plot_template()` function has a `STYLE` dict at the top containing all magic numbers. Override any key without editing the function body:

```python
fig, axes = plot_template(
    data_dict=data_dict,
    style_override={'linewidth': 2.0, 'tick_labelsize': 9},
)
```

`STYLE.update(...)` ignores unrecognized keys, so passing a full preset dict is safe. `plt.rcParams` are set inside the function (not at module level) to avoid polluting caller state.

## Iteration tracking

Both skills track revisions via inline comments in generated files:
`# REVISED iter2: wspace corrected from 0.3 → 0.15`

## Skill activation canaries

| Skill | Canary line |
|-------|-------------|
| style-replicator | `[STYLE-SKILL ACTIVE]` |
| data-extractor | `[DATA-EXTRACTOR ACTIVE]` |

If the canary is absent the skill did not trigger — attach the image in the same message as the request and use explicit phrasing ("style template", "extract the data from this figure").
