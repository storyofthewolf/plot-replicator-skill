# CLAUDE.md

This file provides guidance to Claude Code (claude.ai/code) when working with
code in this repository.

## What this repo is

A single Claude.ai skill for replicating the visual style of scientific matplotlib
figures. There is no build system, test suite, or package install.

The workflow is:
1. Upload a reference figure to Claude.ai with the skill installed
2. Claude produces a `<name>_style.py` file in `generated/`
3. Run it directly to see the style applied to synthetic demo data
4. Load your own data (from WebPlotDigitizer or your analysis pipelines) into
   `data_dict` and call `plot_template()`

## Running a generated template

```bash
# Add repo root to sys.path first (one-time, in your script or notebook)
import sys; sys.path.insert(0, '/path/to/plot-style-replicator')

# Run the demo directly
python generated/turbet2021_fig2_style.py
# → saves turbet2021_fig2_style_demo.png
```

## Dependencies

```
matplotlib >= 3.7
numpy
pandas
cartopy   # optional — only if map figures are being styled
```

## Architecture

One skill, one output type:

```
reference figure (image)
        │
        ▼
SKILL.md (Claude.ai skill)
        │
        ▼
generated/<name>_style.py   ← plot_template(data_dict, style_override)
```

**`SKILL.md`** — The Claude skill instructions. Contains the perception pass
checklist, code generation pattern, annotated STYLE dict format, map/Cartopy
handling, colormap inference heuristics, and GridSpec geometry inference rules.

**`templates/base_template.py`** — Empty skeleton. Reference when creating a
template by hand rather than from an image.

**`templates/style_presets.py`** — Ready-made `style_override` dicts for AGU,
AMS, Nature, TALK, DARK, EXOCAM. Pass as `style_override` to any template.

**`generated/`** — All Claude-generated `plot_template()` functions land here.
Each file is self-contained and runnable.

## Generated file structure

Every `plot_template()` function has a `STYLE` dict at the top containing all
magic numbers, each with an annotated comment explaining what it controls, why
the inferred value was chosen, and what to try. The goal is that reading the
generated file teaches matplotlib — not just replicates a figure.

```python
fig, axes = plot_template(
    data_dict=data_dict,
    style_override={'linewidth': 2.0, 'tick_labelsize': 9},
)
```

`STYLE.update(...)` filters to known keys — safe to pass a full preset dict.
`plt.rcParams` are set inside the function, not at module level, to avoid
polluting caller state.

## The shared data_dict contract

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

Panel keys: `panel_0`, `panel_1`, ... left-to-right, top-to-bottom.
Series names: from legend labels; fall back to `series_0`, `series_1`.

## Naming convention

```
examples/reference_figures/turbet2021_fig2.png
generated/turbet2021_fig2_style.py
```

## Iteration tracking

Revisions are tracked via inline comments in generated files:
```python
# REVISED iter2: wspace corrected from 0.3 → 0.15
```

## Skill activation canary

| Skill | Canary line |
|-------|-------------|
| style-replicator | `[STYLE-SKILL ACTIVE]` |

If the canary is absent the skill did not trigger — attach the image in the
same message as the request and use explicit phrasing ("style template",
"give me a plotting function for this figure").
