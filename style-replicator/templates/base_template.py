"""
base_template.py
================
Canonical empty style template produced by the plot-style-replicator skill.

This file is the ground truth skeleton. Do not edit generated copies here —
edit the SKILL.md instead, then regenerate.

Usage
-----
Claude generates a filled copy of this template and places it in generated/.
You then call it with your own data:

    from generated.my_figure_style import plot_template

    fig, axes = plot_template(
        data_dict={
            'panel_0': {'x': my_x, 'y': my_y},
        },
        style_override={'linewidth': 2.0, 'tick_labelsize': 9},
    )
    plt.savefig('my_figure.pdf', dpi=300, bbox_inches='tight')
"""

import matplotlib.pyplot as plt
import matplotlib.gridspec as gridspec
import numpy as np  # only for placeholder shapes — remove if unused


def plot_template(data_dict: dict, style_override: dict | None = None) -> tuple:
    """
    Style template replicated from a reference figure.

    Parameters
    ----------
    data_dict : dict
        Keys correspond to each subplot panel. Expected structure:
            {
              'panel_0': {'x': array-like, 'y': array-like, ...},
              'panel_1': {...},
              ...
            }
        Caller is responsible for populating with real data.
        See inline comments for expected array shapes per panel.

    style_override : dict, optional
        Selectively override any style parameter defined in STYLE below.
        Example: {'tick_labelsize': 10, 'linewidth': 2.0}
        Unrecognized keys are silently ignored.

    Returns
    -------
    fig : matplotlib.figure.Figure
    axes : list of matplotlib.axes.Axes
    """

    # ------------------------------------------------------------------ #
    # STYLE DEFAULTS                                                       #
    # All magic numbers live here. Pass style_override to change any of   #
    # these without editing the function body.                             #
    # ------------------------------------------------------------------ #
    STYLE = {
        # Figure
        'fig_width':          8.0,       # inches
        'fig_height':         6.0,       # inches
        'fig_facecolor':      'white',
        'axes_facecolor':     'white',

        # Layout
        'wspace':             0.3,
        'hspace':             0.3,

        # Spines
        'spine_top':          False,
        'spine_right':        False,

        # Ticks
        'tick_direction':     'out',
        'tick_length':        4.0,
        'tick_width':         0.8,
        'minor_ticks':        False,
        'tick_labelsize':     11,

        # Typography
        'font_family':        'sans-serif',
        'label_fontsize':     12,
        'title_fontsize':     13,
        'legend_fontsize':    10,
        'annotation_fontsize': 9,

        # Lines & markers
        'linewidth':          1.5,
        'linestyle':          '-',
        'marker':             'None',
        'markersize':         5,

        # Colors (extend list to match number of series in reference)
        'colors':             ['#1f77b4', '#ff7f0e', '#2ca02c', '#d62728'],

        # Grid
        'grid':               False,
        'grid_color':         '#cccccc',
        'grid_alpha':         0.5,
        'grid_linestyle':     '--',

        # Legend
        'legend_frameon':     True,
        'legend_framealpha':  0.9,
        'legend_loc':         'best',
        'legend_ncol':        1,

        # Colorbar (if present in reference)
        'cbar_orientation':   'vertical',
        'cbar_labelsize':     10,
    }

    # Apply overrides — unrecognized keys are silently ignored
    if style_override:
        STYLE.update({k: v for k, v in style_override.items() if k in STYLE})

    # ------------------------------------------------------------------ #
    # GLOBAL RCPARAMS                                                      #
    # Set inside function to avoid polluting caller's global state.        #
    # ------------------------------------------------------------------ #
    plt.rcParams['font.family'] = STYLE['font_family']

    # ------------------------------------------------------------------ #
    # FIGURE & LAYOUT SETUP                                                #
    # ------------------------------------------------------------------ #
    fig = plt.figure(
        figsize=(STYLE['fig_width'], STYLE['fig_height']),
        facecolor=STYLE['fig_facecolor'],
    )

    # Single panel — replace with GridSpec block for multi-panel layouts.
    # See commented GridSpec example below.
    ax = fig.add_subplot(111)
    axes = [ax]

    # --- Multi-panel GridSpec example (uncomment and adapt) -------------
    # gs = gridspec.GridSpec(
    #     nrows=2, ncols=2,
    #     figure=fig,
    #     wspace=STYLE['wspace'],
    #     hspace=STYLE['hspace'],
    #     height_ratios=[2, 1],     # unequal panel heights
    #     width_ratios=[1, 1],
    # )
    # ax0 = fig.add_subplot(gs[0, :])          # top: full width
    # ax1 = fig.add_subplot(gs[1, 0])          # bottom-left
    # ax2 = fig.add_subplot(gs[1, 1], sharey=ax1)  # bottom-right, shared y
    # axes = [ax0, ax1, ax2]
    # --------------------------------------------------------------------

    # ------------------------------------------------------------------ #
    # PER-AXES STYLE APPLICATION                                           #
    # ------------------------------------------------------------------ #
    for _ax in axes:
        _ax.set_facecolor(STYLE['axes_facecolor'])

        # Spines
        _ax.spines['top'].set_visible(STYLE['spine_top'])
        _ax.spines['right'].set_visible(STYLE['spine_right'])

        # Ticks
        _ax.tick_params(
            direction=STYLE['tick_direction'],
            length=STYLE['tick_length'],
            width=STYLE['tick_width'],
            labelsize=STYLE['tick_labelsize'],
        )
        if STYLE['minor_ticks']:
            _ax.minorticks_on()

        # Grid
        if STYLE['grid']:
            _ax.grid(
                True,
                color=STYLE['grid_color'],
                alpha=STYLE['grid_alpha'],
                linestyle=STYLE['grid_linestyle'],
            )

    # ------------------------------------------------------------------ #
    # PLACEHOLDER PLOTTING CALLS                                           #
    # Replace with real calls using data_dict values.                     #
    # Expected shapes documented per panel below.                          #
    # ------------------------------------------------------------------ #
    ax0 = axes[0]

    # Panel 0 — expected: data_dict['panel_0']['x'] shape (N,)
    #                      data_dict['panel_0']['y'] shape (N,) or (N, n_series)
    #
    # ax0.plot(
    #     data_dict['panel_0']['x'],
    #     data_dict['panel_0']['y'],
    #     color=STYLE['colors'][0],
    #     linewidth=STYLE['linewidth'],
    #     linestyle=STYLE['linestyle'],
    #     marker=STYLE['marker'],
    #     markersize=STYLE['markersize'],
    #     label='Series label',
    # )

    # ------------------------------------------------------------------ #
    # LABELS & TITLES                                                      #
    # Applied from data_dict['panel_N']['meta'] if present (populated     #
    # automatically when data comes from the plot-data-extractor skill),  #
    # otherwise falls back to placeholder strings.                         #
    # ------------------------------------------------------------------ #
    for panel_key, _ax in (zip(data_dict.keys(), axes) if data_dict else []):
        meta = data_dict[panel_key].get('meta', {})
        if meta.get('xlabel'): _ax.set_xlabel(meta['xlabel'], fontsize=STYLE['label_fontsize'])
        if meta.get('ylabel'): _ax.set_ylabel(meta['ylabel'], fontsize=STYLE['label_fontsize'])
        if meta.get('title'):  _ax.set_title(meta['title'],   fontsize=STYLE['title_fontsize'])
        if meta.get('xscale'): _ax.set_xscale(meta['xscale'])
        if meta.get('yscale'): _ax.set_yscale(meta['yscale'])
        if meta.get('xlim'):   _ax.set_xlim(meta['xlim'])
        if meta.get('ylim'):   _ax.set_ylim(meta['ylim'])

    # Fallback labels (used when data_dict is empty or has no meta)
    if not data_dict:
        ax0.set_xlabel('X label [units]', fontsize=STYLE['label_fontsize'])
        ax0.set_ylabel('Y label [units]', fontsize=STYLE['label_fontsize'])
        ax0.set_title('Panel title',      fontsize=STYLE['title_fontsize'])
    # fig.suptitle('Figure title', fontsize=STYLE['title_fontsize'] + 1)

    # ------------------------------------------------------------------ #
    # LEGEND (uncomment if reference has one)                              #
    # ------------------------------------------------------------------ #
    # ax0.legend(
    #     fontsize=STYLE['legend_fontsize'],
    #     frameon=STYLE['legend_frameon'],
    #     framealpha=STYLE['legend_framealpha'],
    #     loc=STYLE['legend_loc'],
    #     ncol=STYLE['legend_ncol'],
    # )

    # ------------------------------------------------------------------ #
    # COLORBAR (uncomment if reference has one)                            #
    # ------------------------------------------------------------------ #
    # sm = plt.cm.ScalarMappable(cmap='viridis', norm=plt.Normalize(vmin=0, vmax=1))
    # sm.set_array([])
    # cbar = fig.colorbar(sm, ax=ax0, orientation=STYLE['cbar_orientation'])
    # cbar.ax.tick_params(labelsize=STYLE['cbar_labelsize'])
    # cbar.set_label('Colorbar label [units]', fontsize=STYLE['label_fontsize'])

    fig.tight_layout()

    return fig, axes
