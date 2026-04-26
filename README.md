# plot-style-replicator

A Claude skill for extracting visual style from scientific matplotlib figures
and generating reusable, **heavily annotated** Python template functions.

## Purpose

After years in IDL, rebuilding a personal plotting style vocabulary in matplotlib
from scratch is slow. This skill accelerates that by:

1. Reading a reference figure image and inferring its style
2. Generating a `plot_template()` function that reproduces that style
3. Annotating every non-obvious matplotlib call with *what it does*, *why this
   value*, and *what to try* — so the template teaches as you tweak it

The output is not a black-box replicator. It is an **annotated starting point**
you read, modify, and learn from.

## Workflow

```
reference figure (image)
        │
        ▼
Claude (style-replicator skill)
        │
        ▼
style-replicator/generated/<name>_style.py
        │
        ├── run directly:  python <name>_style.py
        ├── tweak STYLE dict, re-run, observe effect
        └── import into your project:
                from style_replicator.generated.<name>_style import plot_template
                fig, axes = plot_template(data_dict=my_data)
```

**Data comes from WebPlotDigitizer** (or your own analysis pipelines) — not from
Claude. Digitize your reference figure there, export CSV, load into `data_dict`.

## Repository structure

```
plot-style-replicator/
├── SKILL.md                      # install this skill in Claude.ai
├── templates/
│   ├── base_template.py          # canonical empty template skeleton
│   └── style_presets.py          # AGU, AMS, Nature, TALK, DARK, EXOCAM presets
├── generated/
│   └── <name>_style.py           # Claude-generated style templates land here
├── examples/
│   ├── reference_figures/        # input images fed to the skill
│   └── example_outputs/          # rendered demo outputs for visual reference
├── .gitignore
└── README.md
```

## Installation

Install the skill in Claude.ai:
- Settings → Claude Skills → Install from file → `SKILL.md`

Add repo root to Python path (one-time, in your script or notebook):
```python
import sys
sys.path.insert(0, '/path/to/plot-style-replicator')
```

## Usage

### Getting a style template

Upload a reference figure to Claude and ask:
> *"Give me a style template for this figure."*

Claude responds with `[STYLE-SKILL ACTIVE]` and produces a `<name>_style.py` file.
Save it to `generated/`.

### Running the demo

```bash
python generated/myplot_style.py
# → renders myplot_style_demo.png with synthetic data
# → prints: "Tweak STYLE dict values and re-run to explore the parameter space."
```

### Using in your own scripts

```python
from style_replicator.generated.myplot_style import plot_template
import numpy as np

# Load your data (e.g. from WebPlotDigitizer CSV)
import pandas as pd
df = pd.read_csv('mydata.csv')

data_dict = {
    'panel_0': {
        'series': {
            'my_series': {
                'x': df['x'].values,
                'y': df['y'].values,
            },
        },
        'meta': {
            'xlabel': 'Temperature [K]',
            'ylabel': 'Flux [W m⁻²]',
            'xlim': [200, 320],
            'ylim': [0, 500],
            'xscale': 'linear',
            'yscale': 'linear',
        },
    },
}

fig, axes = plot_template(data_dict=data_dict)
fig.savefig('my_figure.pdf', dpi=300, bbox_inches='tight')
```

### Overriding style parameters

```python
fig, axes = plot_template(
    data_dict=data_dict,
    style_override={
        'linewidth': 2.0,
        'font_family': 'serif',
        'tick_direction': 'out',
    },
)
```

### Using a preset

```python
from style_replicator.templates.style_presets import AGU_DOUBLE
fig, axes = plot_template(data_dict=data_dict, style_override=AGU_DOUBLE)
```

## The data_dict contract

`plot_template()` expects this structure. Populate it from your own data pipelines
or WebPlotDigitizer CSV exports.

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
        },
    },
    'panel_1': { ... },
}
```

Panel keys: always `panel_0`, `panel_1`, ... left-to-right, top-to-bottom.
Series names: from legend labels; fall back to `series_0`, `series_1` if absent.

## Style presets

| Preset | Description |
|--------|-------------|
| `AGU_SINGLE` | AGU single-column (3.5 in) |
| `AGU_DOUBLE` | AGU double-column (7.0 in) |
| `AMS` | American Meteorological Society |
| `NATURE` | Nature / Science approximate |
| `TALK` | Presentation — large fonts, thick lines |
| `DARK` | Dark background for poster/slides |
| `EXOCAM` | ExoCAM/ExoRT lab default (customize) |

## Confirming skill activation

Claude emits a canary line at the start of every response when the skill is active:

```
[STYLE-SKILL ACTIVE]
```

If the canary is absent the skill did not trigger. Use explicit phrasing
("style template", "give me a plotting function for this figure") and ensure
the image is attached in the same message as the request.

## Iteration

After a first pass:
1. Run the generated script: `python generated/<name>_style.py`
2. Screenshot the output alongside the reference figure
3. Send both images back to Claude with specific corrections

Each revision is tracked with inline comments:
```python
# REVISED iter2: wspace corrected from 0.3 → 0.15
```

## Map figures (Cartopy)

The skill supports geographic figures made with Cartopy. When a map panel is
detected, the generated template includes:
- Projection detection and `GeoAxes` setup
- Coastlines, land/ocean fill, and gridline configuration
- `pcolormesh` / `contourf` with `transform=ccrs.PlateCarree()`
- Annotated comments explaining every Cartopy call

Cartopy must be installed separately: `conda install -c conda-forge cartopy`

## Naming convention

Use `{first_author}{year}_{fig_label}` consistently:

```
examples/reference_figures/turbet2021_fig2.png
generated/turbet2021_fig2_style.py
```

## Dependencies

```
matplotlib >= 3.7
numpy
pandas
cartopy   # optional — only needed for map figures
```
