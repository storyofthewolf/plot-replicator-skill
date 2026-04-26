---
name: plot-style-replicator
description: >
  Use this skill whenever the user provides an image of a scientific or technical
  matplotlib plot and wants to replicate its visual style. Triggers include: uploading
  a plot image and asking for a style template, "match this plot's style", "replicate
  this figure's formatting", "give me a plotting function that looks like this",
  "extract the style from this plot", or any request to produce reusable matplotlib
  code that reproduces the look-and-feel of a reference figure. Always use this skill
  when a plot image is present and style replication or a template function is mentioned.
  Also use proactively when a user uploads a figure and asks for help recreating it in
  Python, even if they don't use the word "style". Do NOT use for data extraction from
  plots, plot digitization, or tasks that don't involve producing Python code.
---

# Plot Style Replicator

Produces a reusable matplotlib style-template function from a reference plot image.
The output contains **no data** — only style configuration. The caller supplies data
separately.

> **CANARY INSTRUCTION:** When this skill is active, always begin your response
> with the exact line: `[STYLE-SKILL ACTIVE]` — on its own line, before any other
> content. This confirms to the user that the skill file was read and is in effect.

---

## Workflow Overview

1. **Perception pass** — Systematically read the image before writing any code
2. **Code generation** — Produce a structured template function
3. **Uncertainty checklist** — Flag what could not be confidently inferred
4. **Iteration** — Accept a follow-up screenshot and refine

---

## Step 1: Perception Pass

Before writing a single line of code, conduct a full visual audit of the image.
Work through each category below in order. State findings explicitly — this both
improves code accuracy and gives the user a record of what was inferred.

### 1.1 Figure & Panel Geometry
- Number of subplots (rows × cols)
- Layout method: `plt.subplots`, `GridSpec`, `subplot_mosaic`, or nested gridspecs
- Relative panel sizes (height/width ratios if unequal)
- `wspace`, `hspace` (tight, moderate, wide — estimate in normalized units)
- Shared x/y axes between panels
- Figure aspect ratio (approximate width:height)
- `constrained_layout` or `tight_layout` likely in use?

### 1.2 Axes Anatomy
- Spine visibility (top/right spines present or removed)
- Tick direction: `in`, `out`, or `inout`
- Tick length and width (approximate)
- Minor ticks: present or absent; labeled or unlabeled
- Tick label format: plain, sci notation (`1e3`), `%.2f`, date format, etc.
- Axis scale: linear, log, symlog, logit
- Axis limits style: tight to data, padded, or manually set round numbers
- Zero-line or reference lines present

### 1.3 Typography
- Approximate font sizes: title, axis labels, tick labels, legend, annotations
  (use relative scale: tiny/small/medium/large/xlarge maps to ~8/10/12/14/16 pt)
- Font weight: normal vs bold for any element
- Font family: serif, sans-serif, monospace, or identifiable face (e.g., Helvetica,
  Computer Modern)
- Italic usage

### 1.4 Color
- Figure background color (default white, or custom)
- Axes background color (default white, light gray, or custom)
- Line/marker colors — name or approximate hex for each series
- Colormap name if a colorbar or filled contour is present
- Colorbar: orientation, location, label, tick formatting
- Grid: present/absent, color, linestyle, alpha, which axis (major/minor)

### 1.5 Lines & Markers
- Linewidth(s) — thin (~0.8), medium (~1.5), thick (~2.5+)
- Linestyle(s): solid, dashed, dotted, dashdot
- Marker style, size, edge color, face color, zorder
- Error bars: present, capsize, elinewidth
- Fill between / shaded regions: alpha, color

### 1.6 Legend
- Present or absent
- Location: best, upper right, outside axes, etc.
- `frameon` (box visible or not)
- `framealpha`, `edgecolor`
- Font size, number of columns
- Handle length

### 1.7 Labels & Annotations
- X/Y axis label text (note units if visible — important for template comments)
- Title and/or suptitle
- In-panel text annotations or arrows
- Colorbars labels

### 1.8 Overall Style Impression
- Does this resemble a known style (AGU, AMS, Nature, AAS, custom lab style)?
- Any `rcParams` style sheet likely in use (e.g., `seaborn-v0_8-whitegrid`)?

---

## Step 2: Code Generation

Produce a single, fully self-contained Python file as a downloadable artifact named
`<figure_name>_style.py`. The file must be runnable directly from the command line.
Do not deviate from the structural pattern — consistency across iterations makes
diffing and refining easier.

The file must have this exact top-level structure **in this order**:
1. Header comment block
2. Imports
3. STYLE dict (module-level, before `plot_template`)
4. `plot_template()` function definition
5. Synthetic demo data block appropriate to the detected plot type
6. `if __name__ == '__main__':` block

### Header comment block format

```python
# === STYLE TEMPLATE: <figure_name> ===
# Reference:  examples/reference_figures/<figure_name>.png
# Generated:  <date>  iter1
# Skill:      [STYLE-SKILL ACTIVE]
# Usage:      python style-replicator/generated/<figure_name>_style.py
#             from style_replicator.generated.<figure_name>_style import plot_template
```

### Synthetic demo data

Generate demo data that matches the **detected plot type** of the reference figure:

- **Line plot**: `np.linspace` x, smooth function y (e.g., sine, polynomial)
- **Scatter**: `np.random` with appropriate axis range
- **Bar**: categorical x labels, random heights
- **Contour/filled**: `np.meshgrid` X, Y, smooth Z function (e.g., Gaussian)
- **Multi-panel**: one demo dataset per panel, each matching the detected type for that panel

The demo data must be defined at module level (before `if __name__ == '__main__':`)
so it is importable without executing the main block.

### `if __name__ == '__main__':` block requirements

```python
if __name__ == '__main__':
    from pathlib import Path
    fig, axes = plot_template(data_dict=demo_data)
    plt.savefig(Path(__file__).stem + '_demo.png', dpi=150, bbox_inches='tight')
    plt.show()
    print(f'Demo saved: {Path(__file__).stem}_demo.png')
```

### Full file skeleton

```python
# === STYLE TEMPLATE: <figure_name> ===
# Reference:  examples/reference_figures/<figure_name>.png
# Generated:  <date>  iter1
# Skill:      [STYLE-SKILL ACTIVE]
# Usage:      python style-replicator/generated/<figure_name>_style.py
#             from style_replicator.generated.<figure_name>_style import plot_template

import matplotlib.pyplot as plt
import matplotlib.gridspec as gridspec
import numpy as np
from pathlib import Path


STYLE = {
    # Figure
    'fig_width':        8.0,      # inches
    'fig_height':       6.0,      # inches
    'fig_facecolor':    'white',
    'axes_facecolor':   'white',

    # Layout
    'wspace':           0.3,
    'hspace':           0.3,

    # Spines
    'spine_top':        False,
    'spine_right':      False,

    # Ticks
    'tick_direction':   'out',
    'tick_length':      4.0,
    'tick_width':       0.8,
    'minor_ticks':      False,
    'tick_labelsize':   11,

    # Typography
    'font_family':      'sans-serif',
    'label_fontsize':   12,
    'title_fontsize':   13,
    'legend_fontsize':  10,
    'annotation_fontsize': 9,

    # Lines & markers
    'linewidth':        1.5,
    'linestyle':        '-',
    'marker':           'o',
    'markersize':       5,

    # Colors  (extend list to match number of series in reference)
    'colors':           ['#1f77b4', '#ff7f0e', '#2ca02c', '#d62728'],

    # Grid
    'grid':             False,
    'grid_color':       '#cccccc',
    'grid_alpha':       0.5,
    'grid_linestyle':   '--',

    # Legend
    'legend_frameon':   True,
    'legend_framealpha': 0.9,
    'legend_loc':       'best',
    'legend_ncol':      1,

    # Colorbar (if present)
    'cbar_orientation': 'vertical',
    'cbar_labelsize':   10,
}


def plot_template(data_dict: dict, style_override: dict | None = None) -> tuple:
    """
    Style template replicated from reference figure.

    Parameters
    ----------
    data_dict : dict
        Nested dict following the shared data_dict contract:
            {
              'panel_0': {
                  'series': {'name': {'x': array, 'y': array, ...}},
                  'meta':   {'xlabel': ..., 'ylabel': ..., ...},
              },
              'panel_1': {...},
            }

    style_override : dict, optional
        Selectively override any key in STYLE. Unrecognized keys are silently ignored.
        Example: {'tick_labelsize': 10, 'linewidth': 2.0}

    Returns
    -------
    fig : matplotlib.figure.Figure
    axes : list of matplotlib.axes.Axes
    """

    S = dict(STYLE)
    if style_override:
        S.update({k: v for k, v in style_override.items() if k in S})

    # ------------------------------------------------------------------ #
    # GLOBAL RCPARAMS (applied before figure creation)                    #
    # ------------------------------------------------------------------ #
    plt.rcParams['font.family'] = S['font_family']

    # ------------------------------------------------------------------ #
    # FIGURE & LAYOUT SETUP                                                #
    # ------------------------------------------------------------------ #
    fig = plt.figure(
        figsize=(S['fig_width'], S['fig_height']),
        facecolor=S['fig_facecolor'],
    )

    # --- Single panel example; replace with GridSpec for multi-panel ---
    # gs = gridspec.GridSpec(
    #     nrows=2, ncols=2,
    #     figure=fig,
    #     wspace=S['wspace'],
    #     hspace=S['hspace'],
    #     height_ratios=[2, 1],
    # )
    # ax0 = fig.add_subplot(gs[0, :])
    # ax1 = fig.add_subplot(gs[1, 0])
    # ax2 = fig.add_subplot(gs[1, 1], sharey=ax1)
    # axes = [ax0, ax1, ax2]

    ax = fig.add_subplot(111)
    axes = [ax]

    # ------------------------------------------------------------------ #
    # PER-AXES STYLE APPLICATION                                           #
    # ------------------------------------------------------------------ #
    for ax in axes:
        ax.set_facecolor(S['axes_facecolor'])

        ax.spines['top'].set_visible(S['spine_top'])
        ax.spines['right'].set_visible(S['spine_right'])

        ax.tick_params(
            direction=S['tick_direction'],
            length=S['tick_length'],
            width=S['tick_width'],
            labelsize=S['tick_labelsize'],
        )
        if S['minor_ticks']:
            ax.minorticks_on()

        if S['grid']:
            ax.grid(
                True,
                color=S['grid_color'],
                alpha=S['grid_alpha'],
                linestyle=S['grid_linestyle'],
            )

    # ------------------------------------------------------------------ #
    # PLOTTING — iterate over panels and series from data_dict            #
    # ------------------------------------------------------------------ #
    ax0 = axes[0]

    for i, (panel_key, ax) in enumerate(zip(data_dict.keys(), axes)):
        for j, (series_name, arrays) in enumerate(
            data_dict[panel_key]['series'].items()
        ):
            ax.plot(
                arrays['x'],
                arrays['y'],
                color=S['colors'][j % len(S['colors'])],
                linewidth=S['linewidth'],
                linestyle=S['linestyle'],
                marker=S['marker'],
                markersize=S['markersize'],
                label=series_name,
            )

        # Apply meta
        meta = data_dict[panel_key].get('meta', {})
        if meta.get('xlabel'): ax.set_xlabel(meta['xlabel'], fontsize=S['label_fontsize'])
        if meta.get('ylabel'): ax.set_ylabel(meta['ylabel'], fontsize=S['label_fontsize'])
        if meta.get('title'):  ax.set_title(meta['title'],   fontsize=S['title_fontsize'])
        if meta.get('xscale'): ax.set_xscale(meta['xscale'])
        if meta.get('yscale'): ax.set_yscale(meta['yscale'])
        if meta.get('xlim'):   ax.set_xlim(meta['xlim'])
        if meta.get('ylim'):   ax.set_ylim(meta['ylim'])

        # ax.legend(
        #     fontsize=S['legend_fontsize'],
        #     frameon=S['legend_frameon'],
        #     framealpha=S['legend_framealpha'],
        #     loc=S['legend_loc'],
        #     ncol=S['legend_ncol'],
        # )

    # ------------------------------------------------------------------ #
    # COLORBAR (uncomment if reference has one)                            #
    # ------------------------------------------------------------------ #
    # sm = plt.cm.ScalarMappable(cmap='viridis', norm=plt.Normalize(vmin=0, vmax=1))
    # cbar = fig.colorbar(sm, ax=ax0, orientation=S['cbar_orientation'])
    # cbar.ax.tick_params(labelsize=S['cbar_labelsize'])
    # cbar.set_label('Colorbar label [units]', fontsize=S['label_fontsize'])

    fig.tight_layout()

    return fig, axes


# ------------------------------------------------------------------ #
# SYNTHETIC DEMO DATA                                                  #
# Replace with real data from data-extractor output.                  #
# Plot type detected: line  (update block to match detected type)     #
# ------------------------------------------------------------------ #
_x = np.linspace(0, 10, 80)
demo_data = {
    'panel_0': {
        'series': {
            'series_0': {'x': _x, 'y': np.sin(_x)},
            'series_1': {'x': _x, 'y': np.cos(_x)},
        },
        'meta': {
            'xlabel': 'X label [units]',
            'ylabel': 'Y label [units]',
            'title':  '',
            'xscale': 'linear',
            'yscale': 'linear',
            'xlim':   [0, 10],
            'ylim':   [-1.2, 1.2],
            'xunits': '',
            'yunits': '',
        },
    },
}


if __name__ == '__main__':
    fig, axes = plot_template(data_dict=demo_data)
    plt.savefig(Path(__file__).stem + '_demo.png', dpi=150, bbox_inches='tight')
    plt.show()
    print(f'Demo saved: {Path(__file__).stem}_demo.png')
```

---

## Step 3: Uncertainty Checklist

After generating the code, always append a checklist of inferences that were uncertain.
Format it as a numbered list under the heading **"Uncertain inferences — please verify:"**

Example items:
1. Font family assumed sans-serif — could be Helvetica or Arial specifically
2. `wspace` estimated at 0.3 — actual spacing may differ
3. Top/right spines removed — confirm this is intentional vs image crop artifact
4. Color #2 approximated as `#2ca02c` — reference may use a custom hex
5. Minor ticks not detected — resolution may be hiding them

The user can then provide a follow-up screenshot of their rendered template vs the
reference and ask for refinement.

---

## Step 4: Iteration Loop

When the user provides a follow-up comparison (their rendered output vs reference):

1. Identify the largest visual discrepancies first (layout/geometry > color > typography)
2. Modify only the STYLE dict values and structural code that correspond to the
   discrepancy — do not restructure the whole function
3. Comment the change inline: `# REVISED iter2: was 0.3, reference shows tighter spacing`
4. Update the uncertainty checklist — remove resolved items, add newly identified ones

---

## Implementation Notes

- **GridSpec vs subplots**: Use `gridspec.GridSpec` whenever panels have unequal sizes
  or the layout is asymmetric. `plt.subplots` is only appropriate for regular grids.
- **Shared axes**: Always use `sharex` / `sharey` arguments rather than manually
  matching axis limits — this keeps tick labels suppressed correctly.
- **Style override pattern**: The `STYLE.update(...)` call ignores unrecognized keys,
  so callers can safely pass a broader config dict without breaking the function.
- **rcParams scope**: Set `plt.rcParams` inside the function (not at module level) so
  the template doesn't pollute the caller's global state. If the reference appears to
  use a full style sheet, note it in a comment: `# plt.style.use('seaborn-v0_8-white')`
  but don't apply it automatically.
- **Colormap**: If a colormap is detected, name it explicitly in STYLE. If uncertain
  between two similar maps (e.g., `viridis` vs `plasma`), note both in the checklist.

---

## Composability with plot-data-extractor

This skill is designed to compose with the **plot-data-extractor** skill for full
plot reconstruction. The two skills share a `data_dict` contract — the extractor
produces it, this skill's `plot_template()` consumes it.

### The shared data_dict contract

`plot_template(data_dict)` expects this structure:

```python
data_dict = {
    'panel_0': {
        'series': {
            'series_name': {
                'x':    np.array([...]),   # shape (N,)
                'y':    np.array([...]),   # shape (N,)
                'yerr': np.array([...]),   # optional, shape (N,) or (2, N)
                'xerr': np.array([...]),   # optional
            },
        },
        'meta': {
            'xlabel': 'X label [units]',
            'ylabel': 'Y label [units]',
            'title':  'Panel title',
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

### Applying meta to axes

When `data_dict` is provided and contains `meta`, apply it automatically:

```python
# Inside plot_template(), after axes style application:
for i, (panel_key, ax) in enumerate(zip(data_dict.keys(), axes)):
    meta = data_dict[panel_key].get('meta', {})
    if meta.get('xlabel'): ax.set_xlabel(meta['xlabel'], fontsize=STYLE['label_fontsize'])
    if meta.get('ylabel'): ax.set_ylabel(meta['ylabel'], fontsize=STYLE['label_fontsize'])
    if meta.get('title'):  ax.set_title(meta['title'],   fontsize=STYLE['title_fontsize'])
    if meta.get('xscale'): ax.set_xscale(meta['xscale'])
    if meta.get('yscale'): ax.set_yscale(meta['yscale'])
    if meta.get('xlim'):   ax.set_xlim(meta['xlim'])
    if meta.get('ylim'):   ax.set_ylim(meta['ylim'])
```

### Full reconstruction workflow

When the user has already run the data-extractor skill:

```python
from generated.<figure_name>_style import plot_template
import numpy as np

# Load extracted data
npz = np.load('data-extractor/extracted/<figure_name>_extracted.npz')
# (reshape into data_dict — see extractor output script)

fig, axes = plot_template(data_dict=data_dict)
fig.savefig('verification/<figure_name>_reconstruction.png',
            dpi=150, bbox_inches='tight')
```

If the user mentions they have extracted data from the data-extractor skill,
always remind them to pass it via `data_dict` and apply `meta` automatically.
