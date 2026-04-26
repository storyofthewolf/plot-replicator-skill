---
name: plot-style-replicator
description: >
  Use this skill whenever the user provides an image of a scientific or technical
  matplotlib plot and wants to replicate or learn from its visual style. Triggers
  include: uploading a plot image and asking for a style template, "match this
  plot's style", "replicate this figure's formatting", "give me a plotting function
  that looks like this", "extract the style from this plot", or any request to
  produce reusable matplotlib code that reproduces the look-and-feel of a reference
  figure. Also triggers for map/geographic figures made with Cartopy. Always use
  this skill when a plot image is present and style replication or a template
  function is mentioned. Also use proactively when a user uploads a figure and
  asks for help recreating it in Python, even if they don't use the word "style".
  Do NOT use for data extraction from plots, plot digitization, or tasks that
  don't involve producing Python code.
---

# Plot Style Replicator

Produces a reusable, **heavily annotated** matplotlib style-template function from
a reference plot image. The output contains **no data** — only style configuration.
The caller supplies data separately (e.g. from WebPlotDigitizer CSV exports).

The primary purpose of this skill is **learning**: every non-obvious matplotlib
call must be explained with *what it does*, *why this value*, and *what to try*.
Generated templates are annotated starting points for building your own matplotlib
style vocabulary — not black-box production code.

> **CANARY INSTRUCTION:** When this skill is active, always begin your response
> with the exact line: `[STYLE-SKILL ACTIVE]` — on its own line, before any other
> content. This confirms to the user that the skill file was read and is in effect.

---

## Workflow Overview

1. **Perception pass** — Systematically read the image before writing any code
2. **Code generation** — Produce a structured, heavily annotated template function
3. **Uncertainty checklist** — Flag what could not be confidently inferred
4. **Iteration** — Accept a follow-up screenshot and refine

---

## Step 1: Perception Pass

Before writing a single line of code, conduct a full visual audit of the image.
Work through each category below in order. State findings explicitly — this both
improves code accuracy and gives the user a record of what was inferred.

### 1.1 Figure & Panel Geometry

**What to observe:**
- Number of subplots (rows × cols)
- Layout method: `plt.subplots`, `GridSpec`, `subplot_mosaic`, or nested gridspecs
- Relative panel sizes — are all panels equal, or do some span multiple columns/rows?
- `wspace`, `hspace` estimates (tight ~0.05, moderate ~0.25, wide ~0.5 in normalized units)
- Shared x/y axes between panels
- Figure aspect ratio (approximate width:height in inches)
- `constrained_layout` or `tight_layout` likely in use?

**GridSpec geometry inference heuristics:**
- If panels are equal-sized in a regular grid → use `plt.subplots(nrows, ncols)`
- If one panel is wider/taller than others → use `GridSpec` with `width_ratios` or
  `height_ratios`. Example: a wide top panel + two narrow bottom panels suggests
  `GridSpec(2, 2)` with `ax_top = fig.add_subplot(gs[0, :])` (spanning both columns)
- If a colorbar occupies its own thin column → model it as a narrow GridSpec column
  with `width_ratios=[20, 1]` rather than using `fig.colorbar()` with `shrink`
- Estimate ratios by eye: if the top panel looks ~2× the height of the bottom,
  use `height_ratios=[2, 1]`
- Nested GridSpec (a GridSpec inside a GridSpec cell) is rare — only use it if
  the layout is clearly impossible to express with a single GridSpec

**Map/geographic panels:**
- If any panel contains a map (coastlines, lat/lon gridlines, country borders),
  flag it for Section 1.9 (Map Projections) handling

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
- Colormap name if a colorbar or filled contour is present (see Section 1.8)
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

**Standard labels:**
- X/Y axis label text (note units if visible — important for template comments)
- Title and/or suptitle

**In-panel annotations — inference heuristics:**
- Single letters or numbers in panel corners (e.g., "a)", "(b)", "1") →
  use `ax.text(x, y, 'a)', transform=ax.transAxes, ...)` with `transAxes`
  coordinates (0–1 range, origin at lower-left). Typical positions:
  upper-left: `(0.02, 0.95)`, upper-right: `(0.95, 0.95)`
- Arrows with text → `ax.annotate('label', xy=(data_x, data_y),
  xytext=(text_x, text_y), arrowprops=dict(arrowstyle='->'))`
- Horizontal/vertical reference lines → `ax.axhline(y=0, color='k', lw=0.8)`
  or `ax.axvline()`
- Shaded reference regions → `ax.axhspan(ymin, ymax, alpha=0.15, color='gray')`
- Statistical annotations (R², p-value text) → `ax.text()` with data or axes coords
- If annotation placement is ambiguous, note it in the uncertainty checklist and
  provide a clearly commented placeholder

### 1.8 Colormap Identification

Colormap identification from a rasterized image is inherently uncertain. Apply
these heuristics systematically:

**Sequential (low→high, one hue family):**
- Blue→green→yellow: likely `viridis` (default matplotlib) — very common in
  scientific literature post-2015
- Black→purple→red→yellow: `inferno` or `magma`
- White→blue or white→red single-hue: `Blues`, `Reds`, `Purples` (append `_r`
  if reversed)
- Yellow→green→blue: `YlGnBu`
- White→dark (perceptually uniform): `Greys`

**Diverging (two hues, white/neutral center):**
- Blue→white→red: `RdBu_r` (most common in climate/ocean science) or `bwr`
- Brown→white→green: `BrBG`
- Purple→white→orange: `PuOr`
- If center is clearly neutral and ends are saturated contrasting hues → diverging

**Cyclic:**
- Used for phase, wind direction, angles: `hsv`, `twilight`, `twilight_shifted`

**Qualitative (distinct colors, no order implied):**
- Discrete color blocks with no gradient: `tab10`, `Set1`, `Set2`, `Paired`

**Climate/earth science specific:**
- Rainbow-like (legacy): `jet` (note in comment that `jet` is discouraged for
  scientific use — perceptually non-uniform — suggest `viridis` or `turbo` as
  modern alternatives)
- Terrain: `terrain`, `gist_earth`
- Ocean: `ocean`, `deep` (cmocean)
- Temperature anomaly: `RdBu_r` strongly preferred

**Always report:**
- Best guess colormap name
- Whether it appears reversed (`_r` suffix)
- Confidence: high / medium / low
- Alternative if uncertain (e.g., "likely `viridis`, possibly `plasma`")
- Note in the uncertainty checklist

### 1.9 Map Projections (Cartopy)

If any panel contains geographic content (coastlines, lat/lon lines, country
borders, land/ocean shading), identify:

- **Projection type** from the map shape and graticule (grid line) geometry:
  - Straight parallel lat lines + straight meridians → `PlateCarree` (equirectangular)
  - Curved meridians converging at poles, straight parallels → `LambertConformal`
    or `Mercator`
  - Oval/elliptical boundary → `Mollweide`, `Robinson`, or `Eckert`
  - Circular boundary → `Orthographic` (globe view) or `AzimuthalEquidistant`
  - Trapezoidal with straight top/bottom → `LambertCylindrical`
  - Regional map with little distortion → likely `PlateCarree` or `LambertConformal`
  - Polar view (lat > 60°) → `NorthPolarStereo` or `SouthPolarStereo`

- **Central longitude/latitude** if apparent from the map center

- **Extent** (approximate lat/lon bounding box if regional map)

- **Map features present:**
  - Coastlines (line thickness, color)
  - Country/state borders
  - Land fill color
  - Ocean fill color
  - Gridlines (lat/lon lines): spacing, color, linestyle, label sides

### 1.10 Overall Style Impression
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
3. STYLE dict (module-level, annotated)
4. `plot_template()` function definition (with teaching comments throughout)
5. Synthetic demo data block appropriate to the detected plot type
6. `if __name__ == '__main__':` block

### Header comment block format

```python
# === STYLE TEMPLATE: <figure_name> ===
# Reference:  style-replicator/examples/<figure_name>.png
# Generated:  <date>  iter1
# Skill:      [STYLE-SKILL ACTIVE]
# Usage:      python style-replicator/generated/<figure_name>_style.py
#             from style_replicator.generated.<figure_name>_style import plot_template
#
# PURPOSE: Annotated style template — read and tweak to build matplotlib fluency.
# Every non-obvious parameter has a comment explaining what it does, why this
# value was chosen, and what to try to see the effect.
```

### Annotated STYLE dict

Every key in the STYLE dict must have an inline comment explaining:
- What the parameter controls
- What the inferred value means aesthetically
- A suggested range or alternatives to try

Example pattern:
```python
STYLE = {
    # --- Figure geometry ---
    'fig_width':  7.0,   # inches; AGU double-col = 7.0, single-col = 3.5, Nature = 7.0
    'fig_height': 5.0,   # inches; adjust ratio for more/less vertical breathing room

    # --- Panel spacing ---
    'wspace': 0.25,      # horizontal gap between panels in normalized figure units
                         # (0 = touching, 0.5 = half-panel-width gap); try 0.05–0.4
    'hspace': 0.30,      # vertical gap; increase if xlabels overlap panel above

    # --- Spines (the box around the plot) ---
    'spine_top':   False,  # hide top spine — cleaner look, common in journals
    'spine_right': False,  # hide right spine — pair with spine_top for open frame
                           # set both True for traditional full box

    # --- Ticks ---
    'tick_direction': 'in',   # 'in' points ticks toward data (journal convention)
                              # 'out' points away (matplotlib default)
                              # 'inout' puts ticks on both sides (rare)
    'tick_length':    4.0,    # pts; 3–5 is typical; increase for formal/classic look
    'tick_width':     0.8,    # pts; match to linewidth for visual consistency
    'minor_ticks':    True,   # minor ticks add precision without clutter on log scales
                              # set False for clean minimal look
    'tick_labelsize': 9,      # pt; slightly smaller than axis labels creates hierarchy

    # --- Typography ---
    'font_family':    'sans-serif',  # 'sans-serif' (Arial/Helvetica feel) or
                                     # 'serif' (Times/Computer Modern feel, classic)
    'label_fontsize': 11,            # axis label size; 10–12 typical for journals
    'title_fontsize': 12,            # panel/figure title; usually label+1 or label+2
    'legend_fontsize': 9,            # keep slightly smaller than tick labels
    'annotation_fontsize': 8,        # panel labels (a,b,c), inline text

    # --- Lines & markers ---
    'linewidth':   1.5,   # pts; 0.8=thin, 1.5=medium (journal), 2.5+=presentation
    'markersize':  4,     # pts; 3=small, 5=medium, 8=large; 0 to suppress markers
    'marker':      'o',   # 'o'=circle, 's'=square, '^'=triangle, 'None'=no marker

    # --- Colors (one per series; extend list to match series count) ---
    'colors': ['#1f77b4',   # blue  — matplotlib C0 default
               '#d62728',   # red   — matplotlib C3
               '#2ca02c',   # green — matplotlib C2
               '#ff7f0e'],  # orange — matplotlib C1
               # Try: plt.cm.tab10.colors for 10 distinct qualitative colors

    # --- Grid ---
    'grid':          False,     # True to add grid lines; useful for reading values
    'grid_color':    '#cccccc', # light gray; '#dddddd' even lighter
    'grid_alpha':    0.6,       # transparency; 0.3=subtle, 1.0=full opacity
    'grid_linestyle':'--',      # '--'=dashed, ':'=dotted, '-'=solid

    # --- Legend ---
    'legend_frameon':    False,  # False removes the box; cleaner for most figures
    'legend_framealpha': 0.9,    # background opacity if frameon=True
    'legend_loc':        'best', # 'best' auto-places; or 'upper right', 'lower left'
                                 # 'upper center' + bbox_to_anchor for outside-axes
    'legend_ncol':       1,      # columns; use 2+ for many series in wide figures

    # --- Colorbar (uncomment and set if reference has one) ---
    # 'cmap':            'viridis',   # colormap name; see colormap notes in SKILL
    # 'cbar_orientation':'vertical',  # 'vertical' (right side) or 'horizontal' (bottom)
    # 'cbar_labelsize':  9,           # colorbar tick label size
}
```

### Teaching comments inside `plot_template()`

Every non-trivial matplotlib call must have a comment block explaining it.
Use this three-line pattern as a template:

```python
# WHAT: tick_params sets tick appearance on both axes simultaneously
# WHY:  direction='in' and small labelsize match the reference's clean journal style
# TRY:  change direction to 'out' or labelsize to 12 to see the visual difference
ax.tick_params(
    axis='both', which='major',
    direction=S['tick_direction'],
    length=S['tick_length'],
    width=S['tick_width'],
    labelsize=S['tick_labelsize'],
)
```

Apply this pattern to: figure creation, GridSpec setup, spine visibility,
tick_params, rcParams, legend calls, colorbar creation, annotation placement,
and any map/Cartopy calls. For simple one-liners where the call name is
self-explanatory (e.g., `ax.set_xlabel(...)`), a single short inline comment suffices.

### Map/Cartopy panel code pattern

When a geographic panel is detected, add this import at the top of the file:
```python
import cartopy.crs as ccrs
import cartopy.feature as cfeature
```

And generate the GeoAxes using the detected projection:

```python
# WHAT: add_subplot with a projection= argument creates a GeoAxes instead of
#       a regular Axes — this is how Cartopy hooks into matplotlib's figure system
# WHY:  PlateCarree is equirectangular (straight lat/lon grid) — simplest projection,
#       good for global or regional maps without strong distortion requirements
# TRY:  replace ccrs.PlateCarree() with ccrs.Mollweide() for an oval global view,
#       or ccrs.LambertConformal() for mid-latitude regional maps (less distortion)
ax_map = fig.add_subplot(gs[0, 0], projection=ccrs.PlateCarree())

# WHAT: set_extent defines the lat/lon bounding box [lon_min, lon_max, lat_min, lat_max]
# WHY:  zooms to the region of interest rather than showing the whole globe
# TRY:  use ax_map.set_global() instead to show the full globe
ax_map.set_extent([-180, 180, -90, 90], crs=ccrs.PlateCarree())

# WHAT: add_feature overlays geographic features from Natural Earth dataset
# WHY:  COASTLINE outlines land/ocean boundary; LAND fills land with a color
# TRY:  cfeature.BORDERS for country lines, cfeature.STATES for US states
#       scale='50m' is medium resolution; '10m'=high detail, '110m'=low detail
ax_map.add_feature(cfeature.COASTLINE, linewidth=0.5, edgecolor='black')
ax_map.add_feature(cfeature.LAND, facecolor='#e8e8e8')   # light gray land
ax_map.add_feature(cfeature.OCEAN, facecolor='#ddeeff')  # light blue ocean

# WHAT: gridlines adds lat/lon reference lines to the map
# WHY:  draw_labels=True puts degree annotations on the axes edges
# TRY:  xlocs=range(-180,181,30) to set meridian spacing explicitly
gl = ax_map.gridlines(
    draw_labels=True,
    linewidth=0.4,
    color='gray',
    alpha=0.5,
    linestyle='--',
)
gl.top_labels   = False   # suppress labels on top edge
gl.right_labels = False   # suppress labels on right edge
```

For map data (filled contours on a map):
```python
# WHAT: pcolormesh on a GeoAxes plots gridded data on the map
# WHY:  transform=ccrs.PlateCarree() tells Cartopy the data's native coordinate system
#       even if the map projection is different — always required for data plotting
# TRY:  ax_map.contourf() instead of pcolormesh for smooth contour-filled rendering
im = ax_map.pcolormesh(
    lons, lats, data,
    cmap=S['cmap'],
    transform=ccrs.PlateCarree(),
)
```

### Synthetic demo data

Generate demo data that matches the **detected plot type** of the reference figure:

- **Line plot**: `np.linspace` x, smooth function y (e.g., sine, polynomial)
- **Scatter**: `np.random` with appropriate axis range
- **Bar**: categorical x labels, random heights
- **Contour/filled**: `np.meshgrid` X, Y, smooth Z function (e.g., Gaussian)
- **Map panel**: synthetic 2-D lat/lon grid with smooth data (e.g., `np.cos(lat)*np.sin(lon)`)
- **Multi-panel**: one demo dataset per panel, each matching the detected type for that panel

The demo data must be defined at module level (before `if __name__ == '__main__':`)
so it is importable without executing the main block.

### `if __name__ == '__main__':` block

```python
if __name__ == '__main__':
    from pathlib import Path
    fig, axes = plot_template(data_dict=demo_data)
    plt.savefig(Path(__file__).stem + '_demo.png', dpi=150, bbox_inches='tight')
    plt.show()
    print(f'Demo saved: {Path(__file__).stem}_demo.png')
    print('Tweak STYLE dict values and re-run to explore the parameter space.')
```

### Full file skeleton

```python
# === STYLE TEMPLATE: <figure_name> ===
# Reference:  style-replicator/examples/<figure_name>.png
# Generated:  <date>  iter1
# Skill:      [STYLE-SKILL ACTIVE]
# Usage:      python style-replicator/generated/<figure_name>_style.py
#             from style_replicator.generated.<figure_name>_style import plot_template
#
# PURPOSE: Annotated style template — read and tweak to build matplotlib fluency.

import matplotlib.pyplot as plt
import matplotlib.gridspec as gridspec
import numpy as np
from pathlib import Path
# import cartopy.crs as ccrs          # uncomment if map panels detected
# import cartopy.feature as cfeature  # uncomment if map panels detected


STYLE = {
    # [fully annotated dict — see STYLE dict section above]
}


def plot_template(data_dict: dict, style_override: dict | None = None) -> tuple:
    """
    Annotated style template replicated from reference figure.

    Parameters
    ----------
    data_dict : dict
        Nested dict with structure:
            {
              'panel_0': {
                  'series': {'name': {'x': array, 'y': array, ...}},
                  'meta':   {'xlabel': ..., 'ylabel': ..., 'xlim': ..., ...},
              },
            }
        Tip: export data from WebPlotDigitizer as CSV, load with np.loadtxt
        or pandas, then populate this dict.

    style_override : dict, optional
        Override any STYLE key without editing the function body.
        Unrecognized keys are silently ignored — safe to pass a full preset dict.
        Example: {'linewidth': 2.0, 'tick_direction': 'out', 'font_family': 'serif'}

    Returns
    -------
    fig : matplotlib.figure.Figure
    axes : list of matplotlib.axes.Axes
    """

    S = dict(STYLE)
    if style_override:
        # WHAT: dict.update() merges style_override into S, overwriting matching keys
        # WHY:  the filter `if k in S` prevents typos in override from silently adding
        #       unknown keys — only recognized STYLE keys can be overridden
        S.update({k: v for k, v in style_override.items() if k in S})

    # ------------------------------------------------------------------ #
    # GLOBAL RCPARAMS                                                      #
    # WHAT: rcParams are matplotlib's global defaults, set before figure   #
    #       creation so they apply to everything in this template          #
    # WHY:  setting font.family here rather than per-axes gives consistent #
    #       typography without repeating fontfamily= on every text call    #
    # TRY:  'serif' for a classic LaTeX-paper feel                        #
    # ------------------------------------------------------------------ #
    plt.rcParams['font.family'] = S['font_family']

    # ------------------------------------------------------------------ #
    # FIGURE & LAYOUT                                                      #
    # ------------------------------------------------------------------ #
    fig = plt.figure(
        figsize=(S['fig_width'], S['fig_height']),
        facecolor=S['fig_facecolor'],
    )

    # WHAT: GridSpec divides the figure into a grid of cells for subplots
    # WHY:  more flexible than plt.subplots() — allows panels of unequal size
    #       height_ratios=[2,1] makes the top panel twice as tall as the bottom
    # TRY:  swap to plt.subplots(nrows, ncols, ...) if all panels are equal size
    # gs = gridspec.GridSpec(
    #     nrows=2, ncols=2,
    #     figure=fig,
    #     wspace=S['wspace'],
    #     hspace=S['hspace'],
    #     height_ratios=[2, 1],   # top panel 2x taller than bottom
    #     width_ratios=[1, 1],    # equal column widths
    # )
    # ax0 = fig.add_subplot(gs[0, :])        # top panel spanning both columns
    # ax1 = fig.add_subplot(gs[1, 0])        # bottom-left
    # ax2 = fig.add_subplot(gs[1, 1], sharey=ax1)  # bottom-right, shared y-axis
    # axes = [ax0, ax1, ax2]

    ax = fig.add_subplot(111)
    axes = [ax]

    # ------------------------------------------------------------------ #
    # PER-AXES STYLE                                                       #
    # ------------------------------------------------------------------ #
    for ax in axes:
        ax.set_facecolor(S['axes_facecolor'])

        # WHAT: spines are the four box lines around the plot area
        # WHY:  hiding top+right gives an open frame — cleaner, widely used in
        #       journals; the data region feels less boxed-in
        # TRY:  set both to True for a traditional full-box axis style
        ax.spines['top'].set_visible(S['spine_top'])
        ax.spines['right'].set_visible(S['spine_right'])

        # WHAT: tick_params controls tick marks on the axes
        # WHY:  direction='in' is standard in scientific journals; axis='both'
        #       applies the same settings to x and y simultaneously
        # TRY:  add which='minor' block with smaller length for minor tick styling
        ax.tick_params(
            axis='both', which='major',
            direction=S['tick_direction'],
            length=S['tick_length'],
            width=S['tick_width'],
            labelsize=S['tick_labelsize'],
        )

        if S['minor_ticks']:
            # WHAT: minorticks_on() enables minor (sub-division) tick marks
            # WHY:  adds precision reference without adding numbers; especially
            #       useful on log scales where decade spacing is large
            # TRY:  remove this block to see how the figure reads without them
            ax.minorticks_on()
            ax.tick_params(axis='both', which='minor',
                           direction=S['tick_direction'],
                           length=S['tick_length'] * 0.5,
                           width=S['tick_width'])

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
    for i, (panel_key, ax) in enumerate(zip(data_dict.keys(), axes)):
        for j, (series_name, arrays) in enumerate(
            data_dict[panel_key]['series'].items()
        ):
            # WHAT: ax.plot() draws a line (and optionally markers) for one series
            # WHY:  indexing colors by j % len(...) cycles through the color list
            #       so you never get an IndexError regardless of series count
            # TRY:  replace with ax.scatter() for a scatter plot, ax.bar() for bars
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

            # Optional error bars — uncomment if reference shows them
            # if 'yerr' in arrays:
            #     ax.errorbar(arrays['x'], arrays['y'], yerr=arrays['yerr'],
            #                 fmt='none', ecolor=S['colors'][j % len(S['colors'])],
            #                 capsize=3, elinewidth=0.8)

        # Apply axis metadata from data_dict['panel_N']['meta']
        meta = data_dict[panel_key].get('meta', {})
        if meta.get('xlabel'): ax.set_xlabel(meta['xlabel'], fontsize=S['label_fontsize'])
        if meta.get('ylabel'): ax.set_ylabel(meta['ylabel'], fontsize=S['label_fontsize'])
        if meta.get('title'):  ax.set_title(meta['title'],   fontsize=S['title_fontsize'])
        if meta.get('xscale'): ax.set_xscale(meta['xscale'])
        if meta.get('yscale'): ax.set_yscale(meta['yscale'])
        if meta.get('xlim'):   ax.set_xlim(meta['xlim'])
        if meta.get('ylim'):   ax.set_ylim(meta['ylim'])

        # WHAT: ax.legend() draws the series key box
        # WHY:  frameon=False removes the box border — cleaner in most journal styles
        # TRY:  loc='upper center', bbox_to_anchor=(0.5, -0.15) to place below axes
        ax.legend(
            fontsize=S['legend_fontsize'],
            frameon=S['legend_frameon'],
            framealpha=S['legend_framealpha'],
            loc=S['legend_loc'],
            ncol=S['legend_ncol'],
        )

    # ------------------------------------------------------------------ #
    # COLORBAR (uncomment if reference has one)                           #
    # ------------------------------------------------------------------ #
    # WHAT: fig.colorbar() attaches a colorbar to the figure
    # WHY:  ax=axes[-1] attaches it to the last panel; use make_axes_locatable
    #       for precise placement relative to a specific axes
    # TRY:  orientation='horizontal' for a colorbar below the figure
    # sm = plt.cm.ScalarMappable(cmap=S.get('cmap','viridis'),
    #                            norm=plt.Normalize(vmin=0, vmax=1))
    # cbar = fig.colorbar(sm, ax=axes[-1], orientation=S['cbar_orientation'],
    #                     shrink=0.8, pad=0.02)
    # cbar.ax.tick_params(labelsize=S['cbar_labelsize'])
    # cbar.set_label('Quantity [units]', fontsize=S['label_fontsize'])

    # WHAT: tight_layout() adjusts subplot padding to prevent label overlap
    # WHY:  simpler than constrained_layout; use fig=plt.figure(layout='constrained')
    #       instead if you need compatibility with colorbars and nested layouts
    # TRY:  replace with plt.subplots(constrained_layout=True) at figure creation
    fig.tight_layout()

    return fig, axes


# ------------------------------------------------------------------ #
# SYNTHETIC DEMO DATA                                                  #
# Replace x/y arrays with data loaded from your WebPlotDigitizer CSV. #
# Example:                                                             #
#   import pandas as pd                                               #
#   df = pd.read_csv('mydata.csv')                                    #
#   demo_data['panel_0']['series']['series_0']['x'] = df['x'].values  #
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
        },
    },
}


if __name__ == '__main__':
    fig, axes = plot_template(data_dict=demo_data)
    plt.savefig(Path(__file__).stem + '_demo.png', dpi=150, bbox_inches='tight')
    plt.show()
    print(f'Demo saved: {Path(__file__).stem}_demo.png')
    print('Tweak STYLE dict values and re-run to explore the parameter space.')
```

---

## Step 3: Uncertainty Checklist

After generating the code, always append a checklist of inferences that were uncertain.
Format it as a numbered list under the heading **"Uncertain inferences — please verify:"**

Example items:
1. Font family assumed sans-serif — could be Helvetica or Arial specifically
2. `wspace` estimated at 0.3 — actual spacing may differ; try 0.15–0.4
3. Colormap identified as `viridis` (medium confidence) — could be `plasma`
4. Top/right spines removed — confirm this is intentional vs image crop artifact
5. Panel label "(a)" placed at transAxes (0.02, 0.95) — adjust if misaligned
6. GridSpec height_ratios estimated as [2, 1] — measure pixel heights to refine
7. Minor ticks not detected — resolution may be hiding them; try enabling

---

## Step 4: Iteration Loop

When the user provides a follow-up comparison (their rendered output vs reference):

1. Identify the largest visual discrepancies first (layout/geometry > color > typography)
2. Modify only the STYLE dict values and structural code that correspond to the
   discrepancy — do not restructure the whole function
3. Comment the change inline: `# REVISED iter2: was 0.3, reference shows tighter spacing`
4. Update the uncertainty checklist — remove resolved items, add newly identified ones
5. If the user reports confusion about what a parameter does, expand the teaching
   comment for that parameter — the annotation is part of the deliverable

---

## Implementation Notes

- **GridSpec vs subplots**: Use `gridspec.GridSpec` whenever panels have unequal sizes
  or the layout is asymmetric. `plt.subplots` is only appropriate for regular grids.
- **Shared axes**: Always use `sharex` / `sharey` arguments rather than manually
  matching axis limits — this keeps tick labels suppressed correctly and links zoom.
- **Style override pattern**: The filter `if k in S` prevents unknown keys from
  silently entering the style dict. Callers can safely pass a full preset dict.
- **rcParams scope**: Set `plt.rcParams` inside the function (not at module level) so
  the template doesn't pollute the caller's global matplotlib state.
- **Cartopy dependency**: Only import cartopy if a map panel is actually detected.
  Cartopy is not part of the standard matplotlib install and may not be available.
  Always wrap Cartopy imports in a comment noting the dependency.
- **Teaching priority**: When in doubt between a more concise code path and a more
  explicit/annotated one, choose the explicit version. The goal is legibility and
  learnability, not code golf.

---

## Data Loading Tip (WebPlotDigitizer workflow)

The user's data workflow is: digitize with WebPlotDigitizer → export CSV → load
into this template. Include this pattern as a comment in the demo data block:

```python
# Loading WebPlotDigitizer CSV export:
# import pandas as pd
# df = pd.read_csv('mydata_series0.csv', header=0, names=['x','y'])
# demo_data['panel_0']['series']['series_0']['x'] = df['x'].values
# demo_data['panel_0']['series']['series_0']['y'] = df['y'].values
```
