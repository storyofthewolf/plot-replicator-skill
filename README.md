# plot-replicator

A two-skill Claude system for extracting data and visual style from scientific
matplotlib figures, and reconstructing them with your own data.

## Two composable skills

```
plot-replicator/
├── style-replicator/    ← reads figure image → produces plot_template() function
└── data-extractor/      ← reads figure image → extracts numerical data_dict
```

Both skills share a `data_dict` contract. Run them on the same reference figure
and chain the outputs through `verification/reconstruct.py` for full reconstruction:

```
reference figure
    ├── style-replicator  →  style-replicator/generated/<name>_style.py
    └── data-extractor    →  data-extractor/extracted/<name>_extracted.py
                                          ↓
                             verification/reconstruct.py
                                          ↓
                             reconstructed figure (compare against original)
```

## Repository structure

```
plot-replicator/
├── style-replicator/
│   ├── SKILL.md                   # install this skill in Claude.ai
│   ├── templates/
│   │   ├── base_template.py       # canonical empty template skeleton
│   │   └── style_presets.py       # AGU, AMS, Nature, TALK, DARK, EXOCAM presets
│   └── generated/
│       └── <name>_style.py        # Claude-generated style templates land here
├── data-extractor/
│   ├── SKILL.md                   # install this skill in Claude.ai
│   ├── extractor_output_template.py  # save/load extracted data_dict
│   └── extracted/
│       └── <name>_extracted.py    # Claude-generated extraction scripts land here
├── verification/
│   └── reconstruct.py             # composability bridge: data + style → figure
├── examples/
│   ├── reference_figures/         # input images fed to both skills
│   └── example_outputs/           # rendered reconstructions for visual comparison
├── .gitignore
└── README.md
```

## Installation

**Install both skills in Claude.ai:**
- Settings → Claude Skills → Install from file → `style-replicator/SKILL.md`
- Settings → Claude Skills → Install from file → `data-extractor/SKILL.md`

**Add repo root to Python path:**
```python
import sys
sys.path.insert(0, '/path/to/plot-replicator')
```

## Workflows

### Style template only

Upload a reference figure to Claude and ask:
> *"Give me a style template for this figure."*

Claude responds with `[STYLE-SKILL ACTIVE]` and generates a `plot_template()` function.
Save it to `style-replicator/generated/<figure_name>_style.py`.

```python
from style_replicator.generated.my_figure_style import plot_template

fig, axes = plot_template(
    data_dict={'panel_0': {'series': {'data': {'x': x, 'y': y}}}},
    style_override={'linewidth': 2.0},
)
```

### Data extraction only

Upload a reference figure to Claude and ask:
> *"Extract the data from this figure."*

Claude responds with `[DATA-EXTRACTOR ACTIVE]` and produces a `data_dict` with
confidence ratings per series. Save via `data-extractor/extractor_output_template.py`.

### Full reconstruction (both skills)

Run both skills on the same reference figure, then:

```bash
python verification/reconstruct.py --figure turbet2021_fig2 --iter 1
```

This imports `data_dict` from the extracted `.py` file, imports the style template, renders the figure,
and saves to `verification/turbet2021_fig2_reconstruction_iter1.png`.
Compare visually against `examples/reference_figures/turbet2021_fig2.png`.

## The shared data_dict contract

Both skills speak this format. The extractor produces it; the style template
consumes it. The structure must never diverge between the two skills.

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
            'xscale': 'linear',            # or 'log', 'symlog'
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

Panel keys: always `panel_0`, `panel_1`, ... left-to-right, top-to-bottom.
Series names: from legend labels; fall back to `series_0`, `series_1` if absent.

## style_override

Every style parameter lives in a `STYLE` dict at the top of each generated
template — analogous to a Fortran namelist where you specify only what you
want to change and everything else keeps its default:

```python
fig, axes = plot_template(
    data_dict=data_dict,
    style_override={'linewidth': 2.0, 'tick_labelsize': 9},
)
```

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

```python
from style_replicator.templates.style_presets import AGU_DOUBLE
fig, axes = plot_template(data_dict=data_dict, style_override=AGU_DOUBLE)
```

## Confirming skill activation

Both skills emit a canary line at the start of every response when active:

| Skill | Canary |
|-------|--------|
| style-replicator | `[STYLE-SKILL ACTIVE]` |
| data-extractor | `[DATA-EXTRACTOR ACTIVE]` |

If the canary is absent the skill did not trigger. Use explicit phrasing
("style template", "extract the data from this figure") and ensure the
image is attached in the same message as the request.

## Iteration

Both skills are designed for iterative refinement. After a first pass:
- Render the output
- Screenshot it alongside the reference
- Send both images back to Claude with specific corrections

Each skill tracks revision history via inline comments:
`# REVISED iter2: wspace corrected from 0.3 → 0.15`

## Naming convention

Use `{first_author}{year}_{fig_label}` consistently across all three artifact types
so extractions, style templates, and reference figures are unambiguously linked:

```
examples/reference_figures/turbet2021_fig2.png
style-replicator/generated/turbet2021_fig2_style.py
data-extractor/extracted/turbet2021_fig2_extracted.py
```

## Precision note

Data extraction from rasterized images is approximate — typically ±1–3% of axis
range. The data-extractor skill always reports a per-series confidence rating
(high / medium / low) and a precision estimate. Never treat extracted values as
ground truth without visual verification via the reconstruction workflow.

## Dependencies

```
matplotlib >= 3.7
numpy
pandas
```
